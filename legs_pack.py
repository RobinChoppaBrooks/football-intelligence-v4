"""legs_pack.py  -  TRIAL (Rob, 14 Dec 2026): every fixture with five legs and each leg's record in counts.
Record = how often fixtures that scored in the same band for that leg landed on 2025-26 and 2026-27 (models trained on 2023-24 and
2024-25 only). Castle (V5.1 rule) shown on the Under 3.5 leg with its own record. Nothing here changes selection or the repository run.
    python legs_pack.py RUN_DIR legs.json out.pdf "window"
"""
import sys, glob, pickle, os, json, sqlite3
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import SimpleDocTemplate, Spacer, Flowable, KeepTogether, PageBreak, Table, TableStyle
import castles as C, one_card as O

run_dir, legs_path, out, window = sys.argv[1:5]
LEGS = json.load(open(legs_path)); LEGS = {int(k): v for k, v in LEGS.items()}
NAMES = [("o15", "Over 1.5"), ("o25", "Over 2.5"), ("btts", "BTTS"), ("o25btts", "Over 2.5 + BTTS"), ("u35", "Under 3.5")]
CASTLE_U35 = (107, 136)   # V5.1 castle rule as Under 3.5, four seasons
comp = json.load(open("config/competitions.json")); ORDER = [c["name"] for c in comp["english"] + comp["european"]]
rows = {}
for f in glob.glob(os.path.join(run_dir, "analysis_*.pkl")):
    for r in pickle.load(open(f, "rb")): rows[r["fixture_id"]] = r
db = sqlite3.connect("football.db"); now = pd.Timestamp.now(tz="UTC")
ko = {fid: pd.Timestamp(db.execute("select kickoff_utc from fixtures where fixture_id=?", (fid,)).fetchone()[0]) for fid in rows}
ONLY = os.environ.get("ONLY_COMP")   # optional: one competition only (e.g. Eredivisie)
live = {fid: r for fid, r in rows.items() if ko[fid] > now and (not ONLY or r["comp"] == ONLY)}
started = sum(1 for fid, r in rows.items() if ko[fid] <= now and (not ONLY or r["comp"] == ONLY))

def legs_for(fid, r):
    hk, ak = C.counts(r["hr"]), C.counts(r["ar"])
    if min(len(r["hr"]), len(r["ar"])) < 3: return None, False
    st = C.assess(hk, ak, r["home"], r["away"])[0]
    L = {m: dict(LEGS[fid][m]) for m, _ in NAMES}
    castle = st == "PICK"
    if castle: L["u35"].update(landed=CASTLE_U35[0], n=CASTLE_U35[1], castle=True)
    for v in L.values(): v["rate"] = v["landed"] / v["n"]
    return L, castle

cards, nodata = [], []
for fid, r in live.items():
    L, castle = legs_for(fid, r)
    if L is None: nodata.append(r); continue
    best = max(L, key=lambda m: (L[m]["rate"], L[m]["p"]))
    cards.append(dict(fid=fid, r=r, L=L, best=best, castle=castle))
cards.sort(key=lambda c: (-c["L"][c["best"]]["rate"], -c["L"][c["best"]]["p"]))
HIGH = os.environ.get("HIGH_ONLY")   # Over 2.5 view: V4.1 High fixtures only, Over 2.5 box highlighted, ranked by V4.1 score
ABOVE = os.environ.get("ABOVE_LINE")   # Over 2.5 view: V4.1 High and Medium (above the line)
COMPS = [x for x in os.environ.get("COMPS", "").split("|") if x]; KO = os.environ.get("KICKOFF")
if ABOVE:
    HIGH = "1"
    cards = [c for c in cards if c["r"]["light"] in ("GREEN", "AMBER") and (not COMPS or c["r"]["comp"] in COMPS) and (not KO or c["r"]["kickoff"] == KO)]
    cards = sorted(cards, key=lambda c: -c["r"]["p"])
    for c in cards:
        c["best"] = "o25"
        c["note"] = (f"V4.1 High  ·  score {c['r']['p']:.3f}  ·  High picks landed 141 of 210" if c["r"]["light"] == "GREEN"
                     else f"V4.1 Medium  ·  score {c['r']['p']:.3f}  ·  Medium picks landed 549 of 904")
    nodata = []
elif HIGH:
    cards = sorted([c for c in cards if c["r"]["light"] == "GREEN"], key=lambda c: -c["r"]["p"])
    nodata = []
    for c in cards: c["best"] = "o25"; c["note"] = f"V4.1 High  ·  score {c['r']['p']:.3f}  ·  High picks landed 141 of 210"
for i, c in enumerate(cards): c["rank"] = i + 1
if os.environ.get("HIGH_ONLY"): pass
label = dict(NAMES)
# Rob's route (18 Dec 2026): the stronger of (home scored + away let in) and (away scored + home let in), last 5 league games each.
# Record: Over 2.5 landed for fixtures in the same route band, league games in Rob's 14 leagues, 2023-24 to 10 Dec 2026, both sides 5 games.
ROUTE_BANDS = [(0, 13, 1162, 2387), (13, 15, 1553, 3019), (15, 17, 1930, 3666), (17, 19, 1773, 3274), (19, 21, 1255, 2266),
               (21, 23, 863, 1451), (23, 26, 526, 846), (26, 999, 235, 363)]
def route(r):
    hr, ar = r["hr"], r["ar"]
    if len(hr) < 5 or len(ar) < 5: return None
    hs, hc = sum(g["gf"] for g in hr), sum(g["ga"] for g in hr); as_, ac = sum(g["gf"] for g in ar), sum(g["ga"] for g in ar)
    a = (hs + ac, r["home"], hs, r["away"], ac); b = (as_ + hc, r["away"], as_, r["home"], hc)
    t, att, sc, dfn, lt = max(a, b)
    lo, hi, ld, n = next(x for x in ROUTE_BANDS if x[0] <= t < x[1])
    return f"Route: {att} scored {sc} + {dfn} let in {lt} = {t} in last 5  ·  this route band landed Over 2.5 {ld:,} of {n:,}"

class LegsCard(O.OneCard):
    def __init__(s, d): super().__init__(d); s.height = 85 * mm
    def draw(s):
        cv, d = s.canv, s.d; W, H = s.width, s.height
        cv.setFillColor(O.CARD); cv.setStrokeColor(O.LINE); cv.setLineWidth(1); cv.roundRect(0, 0, W, H, 3 * mm, fill=1, stroke=1)
        top = H; nx = 6 * mm
        rk = f"#{d['rank']}"; rw = pdfmetrics.stringWidth(rk, "DVB", 9.5) + 4 * mm
        cv.setFillColor(O.GREEN); cv.roundRect(nx, top - 10.6 * mm, rw, 5.6 * mm, 1.4 * mm, fill=1, stroke=0)
        cv.setFillColor(O.BG); cv.setFont("DVB", 9.5); cv.drawCentredString(nx + rw / 2, top - 9 * mm, rk); nx += rw + 2.5 * mm
        cv.setFillColor(O.TXT); cv.setFont("DVB", 12.5); cv.drawString(nx, top - 9 * mm, d["fixture"])
        cv.setFont("DVB", 8.5); cv.drawRightString(W - 6 * mm, top - 9 * mm, f"{d['kickoff']} UK")
        cv.setFillColor(O.MUTED); cv.setFont("DV", 7.5); cv.drawRightString(W - 6 * mm, top - 13 * mm, d["comp"])
        if d.get("note"): cv.setFillColor(O.GREEN); cv.setFont("DVB", 7.5); cv.drawString(6 * mm, top - 14.5 * mm, d["note"])
        # five leg boxes
        y = top - 24 * mm; bw = (W - 12 * mm - 4 * 2.5 * mm) / 5
        for i, (m, nm) in enumerate(NAMES):
            L = d["L"][m]; x = 6 * mm + i * (bw + 2.5 * mm); best = m == d["best"]
            cv.setFillColor(O.GREEN if best else O.BG); cv.setStrokeColor(O.GREEN if best else O.LINE); cv.roundRect(x, y, bw, 9.5 * mm, 1.4 * mm, fill=1, stroke=1)
            ink = O.BG if best else O.TXT
            t = nm + ("  CASTLE" if L.get("castle") else "")
            cv.setFillColor(ink); cv.setFont("DVB", 7.6); cv.drawCentredString(x + bw / 2, y + 6 * mm, t)
            cv.setFont("DVB" if best else "DV", 7.8); cv.drawCentredString(x + bw / 2, y + 2.2 * mm, f"landed {L['landed']} of {L['n']}")
        if d.get("route"):
            cv.setFillColor(O.TXT); cv.setFont("DV", 7.6); cv.drawString(6 * mm, y - 4.5 * mm, d["route"])
            y -= 5 * mm
        cv.setStrokeColor(O.LINE); cv.setLineWidth(0.6); cv.line(6 * mm, y - 3 * mm, W - 6 * mm, y - 3 * mm)
        y -= 9 * mm
        for k, (name, ven, rs, vs, vlab) in enumerate(((d["home"], "home", d["hr"], d["hv5"], "At home, 3+"), (d["away"], "away", d["ar"], d["av5"], "Away, 3+"))):
            px = 6 * mm + k * (W / 2)
            lab = f"{name.upper()}  {ven}"; cv.setFillColor(O.TXT); cv.setFont("DVB", 9); cv.drawString(px, y, lab)
            ix = px + pdfmetrics.stringWidth(lab, "DVB", 9) + 3 * mm
            if sum(g["gf"] for g in rs) >= O.FLAME_GOALS: O.flame(cv, ix + 1.6 * mm, y + 1.2 * mm); ix += 5 * mm
            cs = O.n_(rs, lambda g: g["ga"] == 0); C.shield(cv, ix + 1.9 * mm, y + 1.2 * mm, O.shield_col(cs), cs)
            if cs >= 4: cv.setFillColor(O.GREEN); cv.setFont("DVB", 7); cv.drawString(ix + 5 * mm, y, "FORTRESS")
            cv.setFillColor(O.TXT); cv.setFont("DVB", 10.5); cv.drawString(px, y - 5.5 * mm, "   ".join(f"{g['gf']}-{g['ga']}" for g in rs))
            yy = y - 12.5 * mm
            for lab2, f, rr, big in (("SCORED 2+", lambda g: g["gf"] >= 2, rs, True), ("LET IN 2+", lambda g: g["ga"] >= 2, rs, True),
                                     ("Game had 3+", lambda g: g["gf"] + g["ga"] >= 3, rs, False), ("Clean sheet", lambda g: g["ga"] == 0, rs, False),
                                     (vlab, lambda g: g["gf"] + g["ga"] >= 3, vs, False)):
                cv.setFillColor(O.TXT if big else O.MUTED); cv.setFont("DVB" if big else "DV", 9 if big else 8); cv.drawString(px, yy - 1 * mm, lab2)
                s.dots(px + 31 * mm, yy, rr, f, big)
                cv.setFillColor(O.TXT if big else O.MUTED); cv.setFont("DVB" if big else "DV", 9 if big else 8); cv.drawString(px + 66 * mm, yy - 1 * mm, f"{O.n_(rr, f)} of {len(rr)}")
                yy -= 7.2 * mm if big else 5.8 * mm
            if k == 0: cv.setStrokeColor(O.LINE); cv.line(W / 2 - 2 * mm, y + 3 * mm, W / 2 - 2 * mm, yy + 2 * mm)

def card_d(c):
    r = c["r"]
    return dict(rank=c["rank"], fixture=r["fixture"], comp=r["comp"], kickoff=r["kickoff"], home=r["home"], away=r["away"], hr=r["hr"], ar=r["ar"],
                hv5=r.get("hv5", r["hv"]), av5=r.get("av5", r["av"]), L=c["L"], best=c["best"], note=c.get("note"), route=route(r))

el = [C.P("Football Intelligence: legs pack (trial)", "h1"), Spacer(1, 2 * mm),
      C.P(f"{window}  ·  {len(cards)} {'fixtures above the Over 2.5 line (V4.1 High or Medium)' if ABOVE else 'V4.1 High fixtures (the strongest 3+ goal group)' if HIGH else 'fixtures with cards'}  ·  {len(nodata)} without enough league form  ·  {started} already kicked off when built", "mut"), Spacer(1, 2 * mm),
      C.P(("Fixtures above V4.1's Over 2.5 line (High or Medium). On seasons the model never trained on, High picks landed Over 2.5 in 141 of 210 and Medium picks 549 of 904; "
           "no fixture is close to certain." if ABOVE else "Only V4.1 High fixtures: the group most likely to have 3+ goals. High picks landed Over 2.5 in 141 of 210 on seasons the model never trained on, "
           "about 2 in 3; no fixture is close to certain.") + ("  #rank = V4.1 score order. The green box is Over 2.5. The other boxes show the same fixture's other legs: "
           "'landed X of Y' = how often fixtures that scored the same way for that leg landed on 2025-26 and 2026-27. No prices are used.") if HIGH else
          ("Each card shows five legs. 'Landed X of Y' = how often fixtures that scored the same way for that leg landed on 2025-26 and 2026-27, seasons the models "
          "never trained on. The green box is the fixture's strongest leg; #rank orders every fixture by its strongest leg (1 = most likely to "
          "land). CASTLE on Under 3.5 = your Castle rule, record over four seasons. Over 2.5 + BTTS = both must land. No prices are used."), "sm"), Spacer(1, 4 * mm),
      C.P(("3+ goals: fixtures above the line, ranked by model score" if ABOVE else "3+ goals: V4.1 High fixtures, ranked by model score" if HIGH else "All fixtures ranked by strongest leg" if ONLY else "Top 20 legs this window"), "h2"), Spacer(1, 2 * mm)]
t = [["#", "Fixture", "Competition", "Kick-off", ("Leg" if HIGH else "Strongest leg"), ("V4.1 band record" if ABOVE else "Over 2.5 leg record" if HIGH else "Record")]]
for c in (cards if (ONLY or HIGH) else cards[:20]):
    L = c["L"][c["best"]]; t.append([str(c["rank"]), c["r"]["fixture"], c["r"]["comp"], c["r"]["kickoff"], (f"Over 2.5, {'High' if c['r']['light'] == 'GREEN' else 'Medium'} {c['r']['p']:.3f}" if HIGH else label[c["best"]] + (" (Castle)" if L.get("castle") else "")), (("141 of 210" if c["r"]["light"] == "GREEN" else "549 of 904") if ABOVE else f"{L['landed']} of {L['n']}")])
tb = Table([[C.P(x, "smb" if i == 0 else "sm") for x in row] for i, row in enumerate(t)], colWidths=[9 * mm, 58 * mm, 32 * mm, 27 * mm, 32 * mm, 26 * mm], repeatRows=1)
tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), C.CARD), ("LINEBELOW", (0, 0), (-1, -1), 0.4, C.LINE)]))
el += [tb, PageBreak()]
by = lambda x: ORDER.index(x) if x in ORDER else 99
for lg in sorted({c["r"]["comp"] for c in cards}, key=by):
    cs_ = sorted([c for c in cards if c["r"]["comp"] == lg], key=lambda c: c["rank"])
    for i, c in enumerate(cs_):
        el += [KeepTogether(([C.P(lg, "h2"), Spacer(1, 2 * mm)] if i == 0 else []) + [LegsCard(card_d(c))]), Spacer(1, 4 * mm)]
if nodata:
    el += [PageBreak(), C.P("Not enough league form for a card (a side with fewer than 3 league games in your data)", "h2"), Spacer(1, 2 * mm)]
    t = [["Competition", "Fixture", "Kick-off"]] + [[r["comp"], r["fixture"], r["kickoff"]] for r in sorted(nodata, key=lambda r: (by(r["comp"]), r["kickoff"]))]
    tb = Table([[C.P(x, "smb" if i == 0 else "sm") for x in row] for i, row in enumerate(t)], colWidths=[45 * mm, 95 * mm, 40 * mm], repeatRows=1)
    tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), C.CARD), ("LINEBELOW", (0, 0), (-1, -1), 0.4, C.LINE)]))
    el.append(tb)
doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=12 * mm, rightMargin=12 * mm, topMargin=12 * mm, bottomMargin=14 * mm)
def bg(cv, doc):
    cv.setFillColor(O.BG); cv.rect(0, 0, A4[0], A4[1], fill=1, stroke=0); cv.setFillColor(O.MUTED); cv.setFont("DV", 7)
    cv.drawString(12 * mm, 8 * mm, f"Football Intelligence: legs pack (trial)  |  {window}"); cv.drawRightString(A4[0] - 12 * mm, 8 * mm, f"Page {doc.page}")
doc.build(el, onFirstPage=bg, onLaterPages=bg)
print(json.dumps(dict(cards=len(cards), nodata=len(nodata), started=started, top5=[(c["r"]["fixture"], c["best"], c["L"][c["best"]]["landed"], c["L"][c["best"]]["n"]) for c in cards[:5]])))
