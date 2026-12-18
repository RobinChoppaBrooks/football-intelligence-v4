"""
castles.py  -  Football Intelligence V5: the Castle lane (Under 2.5), Rob's idea of 11 Dec 2026. Display and tracking only.

V4.1's Over 2.5 model, cut points, castle red flag and reports are untouched. This adds a second, separate lane: low-scoring
fixtures built around a 'castle' side, picked as UNDER 2.5 (2 goals or fewer). Counts only, no prices, no averages.

Rule (pre-registered 11 Dec 2026; never tuned on live results; docs/research/castles/):
  Form = each side's previous 5 league games this season (FT/AET/PEN results; same as V4.1's last_n). Both sides need 5.
  CASTLE     a side with 3 or more clean sheets in its last 5 AND scored 2+ in 1 or fewer (it keeps them out and does not score many)
  FORTRESS   a castle with 4 or 5 clean sheets
  PICK       a castle (or fortress), and no game in EITHER side's last 5 had more than 3 goals (2-1 or 3-0 fine; 2-2, 3-1, 4-2, 5-0
             void) -> UNDER 2.5. V5.1, Rob, 11 Dec 2026 (replaces the 11 Dec morning opponent test "3+ goals in 2 or fewer of 5").
  Backtest (Rob's 14 leagues, 2023-24 to 10 Dec 2026): castle picks landed Under 2.5 in 76 of 136; fortress picks 30 of 44.
  Every fixture: 7,930 of 17,166. Clean sheets on their own (either side 3+) landed 1,843 of 4,023, no better than every fixture.

    python castles.py cards YYYY-MM-DD YYYY-MM-DD [--db football.db]   cards PDF + CSV for fixtures not yet kicked off, pre-match log
    python castles.py review [--db football.db]                       settles logged picks into data/castles/castles_tracker.md
"""
import os, sys, csv, json, sqlite3, argparse, datetime as dt
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Flowable, KeepTogether, Table, TableStyle

HERE = os.path.dirname(os.path.abspath(__file__))
FIN = ("FT", "AET", "PEN")
CS_MIN, S2_MAX, MAX_GOALS, FORTRESS_CS = 3, 1, 3, 4
NO_RISK = "none flagged in the counts"
LOG, TRACK = "data/castles/castles_log.csv", "data/castles/castles_tracker.md"
BACKTEST = ("Backtest, 14 leagues, 2023-24 to now: castle picks landed Under 2.5 in 76 of 136, fortress picks 30 of 44. "
            "Every fixture: 7,930 of 17,166.")

comp = json.load(open(os.path.join(HERE, "config", "competitions.json")))
COMPS = {c["league_id"]: c["name"] for c in comp["english"] + comp["european"]}
ORDER = {c["name"]: i for i, c in enumerate(comp["english"] + comp["european"])}

# ---------------- data ----------------
def load(db):
    c = sqlite3.connect(db)
    fx = pd.read_sql("select f.*, cp.is_cup from fixtures f join competitions cp on cp.league_id=f.league_id", c)
    fx["ko"] = pd.to_datetime(fx.kickoff_utc, utc=True)
    return c, fx, dict(c.execute("select team_id, name from teams"))

def last5(fx, tid, season, before):
    g = fx[(fx.season == season) & (fx.ko < before) & fx.ft_home.notna() & fx.status.isin(FIN) & (fx.is_cup == 0)
           & ((fx.home_id == tid) | (fx.away_id == tid))].sort_values("ko").tail(5)
    return [dict(gf=int(r.ft_home if r.home_id == tid else r.ft_away), ga=int(r.ft_away if r.home_id == tid else r.ft_home),
                 ven="H" if r.home_id == tid else "A") for r in g.itertuples()]

def counts(rs):
    return dict(cs=sum(r["ga"] == 0 for r in rs), fts=sum(r["gf"] == 0 for r in rs), s2=sum(r["gf"] >= 2 for r in rs),
                c2=sum(r["ga"] >= 2 for r in rs), o3=sum(r["gf"] + r["ga"] >= 3 for r in rs), mx=max((r["gf"] + r["ga"] for r in rs), default=0),
                big=[f"{r['gf']}-{r['ga']}" for r in rs if r["gf"] + r["ga"] > MAX_GOALS], n=len(rs))

def is_castle(k): return k["n"] == 5 and k["cs"] >= CS_MIN and k["s2"] <= S2_MAX

def assess(hk, ak, hn="home", an="away"):
    """returns (status, castle sides, reason). status: PICK | NEAR | NONE"""
    sides = [s for s, k in (("home", hk), ("away", ak)) if is_castle(k)]
    if hk["n"] < 5 or ak["n"] < 5: return "NONE", [], ""
    if sides:
        if hk["mx"] <= MAX_GOALS and ak["mx"] <= MAX_GOALS: return "PICK", sides, ""
        bad = [f"{nm} {', '.join(k['big'])}" for nm, k in ((hn, hk), (an, ak)) if k["big"]]
        return "NEAR", sides, "game over 3 goals: " + "; ".join(bad)
    cs_only = [s for s, k in (("home", hk), ("away", ak)) if k["cs"] >= CS_MIN]
    if cs_only: return "NEAR", cs_only, "scores too freely (scored 2+ in 2 or more), not a castle"
    return "NONE", [], ""

def fixtures(fx, start, end):
    s = pd.Timestamp(start, tz="Europe/London").tz_convert("UTC"); e = (pd.Timestamp(end, tz="Europe/London") + pd.Timedelta(days=1)).tz_convert("UTC")
    return fx[(fx.status == "NS") & (fx.ko >= s) & (fx.ko < e) & fx.league_id.isin(COMPS)].sort_values("ko")

# ---------------- PDF ----------------
_f = next(p for p in (os.path.join(HERE, "fonts"), "/usr/share/fonts/truetype/dejavu") if os.path.exists(os.path.join(p, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DV", os.path.join(_f, "DejaVuSans.ttf"))); pdfmetrics.registerFont(TTFont("DVB", os.path.join(_f, "DejaVuSans-Bold.ttf")))
BG, CARD, LINE, TXT, MUTED, EMPTY = (colors.HexColor(x) for x in ("#0F1117", "#1A1D26", "#2A2E3A", "#E6E8EF", "#8B90A0", "#3A3F4C"))
GREEN, AMBER, RED = (colors.HexColor(x) for x in ("#3DDC97", "#F5B942", "#FF6B6B"))
W, H = A4; CW = W - 24 * mm; CH = 76 * mm
st = {k: ParagraphStyle(k, fontName=f, fontSize=s, textColor=cl, leading=s * 1.35) for k, f, s, cl in
      (("h1", "DVB", 17, TXT), ("h2", "DVB", 12, TXT), ("body", "DV", 8.5, TXT), ("mut", "DV", 7.8, MUTED), ("sm", "DV", 7.2, TXT), ("smb", "DVB", 7.2, TXT))}
def P(t, s="body"): return Paragraph(str(t).replace("&", "&amp;"), st[s])

def shield(cv, cx, cy, col, num, h=4.4 * mm):
    """V4 clean-sheet shield (report_v4.py), unchanged: count inside, grey 0 or 1, amber 2, red 3 or more."""
    w = h * 0.86; top, bot = cy + h / 2, cy - h / 2
    p = cv.beginPath(); p.moveTo(cx - w / 2, top); p.lineTo(cx + w / 2, top); p.lineTo(cx + w / 2, cy)
    p.curveTo(cx + w / 2, bot + h * 0.2, cx + w * 0.15, bot + h * 0.05, cx, bot)
    p.curveTo(cx - w * 0.15, bot + h * 0.05, cx - w / 2, bot + h * 0.2, cx - w / 2, cy); p.close()
    cv.setFillColor(col); cv.setStrokeColor(col); cv.drawPath(p, fill=1, stroke=0)
    cv.setFillColor(BG); cv.setFont("DVB", 7); cv.drawCentredString(cx, cy - 1.0 * mm, str(num))

class Card(Flowable):
    def __init__(s, d): super().__init__(); s.d = d; s.width, s.height = CW, CH
    def dots(s, x, y, rs, f, col):
        for i in range(5):
            if i < len(rs):
                on = f(rs[i]); s.canv.setFillColor(col if on else EMPTY); s.canv.setStrokeColor(col if on else LINE); s.canv.circle(x + i * 6.2 * mm, y, 2.3 * mm, fill=1, stroke=1)
    def draw(s):
        cv, d = s.canv, s.d
        fort = d["tier"] == "FORTRESS"; edge = GREEN if fort else AMBER
        cv.setFillColor(CARD); cv.setStrokeColor(edge); cv.setLineWidth(1.2); cv.roundRect(0, 0, s.width, s.height, 3 * mm, fill=1, stroke=1)
        top = s.height
        cv.setFillColor(TXT); cv.setFont("DVB", 12.5); cv.drawString(6 * mm, top - 9 * mm, d["fixture"])
        cv.setFont("DVB", 8.5); cv.drawRightString(s.width - 6 * mm, top - 9 * mm, f"{d['kickoff']} UK")
        cv.setFillColor(MUTED); cv.setFont("DV", 7.5); cv.drawRightString(s.width - 6 * mm, top - 13 * mm, d["comp"])
        y = top - 16 * mm
        cv.setFillColor(edge); cv.setFont("DVB", 9.5); cv.drawString(6 * mm, y, f"UNDER 2.5  ·  {d['tier']}: {d['castle_names']}")
        cv.setStrokeColor(LINE); cv.setLineWidth(0.6); cv.line(6 * mm, y - 3.5 * mm, s.width - 6 * mm, y - 3.5 * mm)
        y -= 10 * mm
        for k, (name, ven, rs, kk, cas) in enumerate(((d["home"], "home", d["hr"], d["hk"], "home" in d["sides"]),
                                                      (d["away"], "away", d["ar"], d["ak"], "away" in d["sides"]))):
            px = 6 * mm + k * (s.width / 2)
            lab = f"{name.upper()}  {ven}"; cv.setFillColor(TXT); cv.setFont("DVB", 9); cv.drawString(px, y, lab)
            shield(cv, px + pdfmetrics.stringWidth(lab, "DVB", 9) + 4.5 * mm, y + 1.2 * mm, RED if kk["cs"] >= 3 else (AMBER if kk["cs"] == 2 else MUTED), kk["cs"])
            cv.setFillColor(TXT); cv.setFont("DVB", 10.5); cv.drawString(px, y - 5.5 * mm, "   ".join(f"{r['gf']}-{r['ga']}" for r in rs))
            yy = y - 12.5 * mm
            for lab2, f, col, big in (("CLEAN SHEET", lambda r: r["ga"] == 0, GREEN, True), ("FAILED TO SCORE", lambda r: r["gf"] == 0, GREEN, True),
                                      ("Scored 2+", lambda r: r["gf"] >= 2, AMBER, False), ("Game had 3+", lambda r: r["gf"] + r["ga"] >= 3, RED, False)):
                cv.setFillColor(TXT if big else MUTED); cv.setFont("DVB" if big else "DV", 8.5 if big else 8); cv.drawString(px, yy - 1 * mm, lab2)
                s.dots(px + 34 * mm, yy, rs, f, col)
                cv.setFillColor(TXT if big else MUTED); cv.drawString(px + 67 * mm, yy - 1 * mm, f"{sum(map(f, rs))} of 5")
                yy -= 7 * mm if big else 6 * mm
            if k == 0: cv.setStrokeColor(LINE); cv.line(s.width / 2 - 2 * mm, y + 3 * mm, s.width / 2 - 2 * mm, yy + 2 * mm)
        yw = yy - 1 * mm; cv.setStrokeColor(LINE); cv.line(6 * mm, yw + 3 * mm, s.width - 6 * mm, yw + 3 * mm)
        cv.setFillColor(MUTED); cv.setFont("DVB", 7.5); cv.drawString(6 * mm, yw - 1.5 * mm, "Why:"); cv.setFillColor(TXT); cv.setFont("DV", 7.5)
        cv.drawString(17 * mm, yw - 1.5 * mm, d["why"][:150])
        cv.setFillColor(RED if d["risk"] != NO_RISK else MUTED); cv.setFont("DVB", 7.5); cv.drawString(6 * mm, yw - 5.5 * mm, "Risk:"); cv.setFont("DV", 7.5)
        cv.drawString(17 * mm, yw - 5.5 * mm, d["risk"][:150])

def bg(cv, doc, window):
    cv.setFillColor(BG); cv.rect(0, 0, W, H, fill=1, stroke=0); cv.setFillColor(MUTED); cv.setFont("DV", 7)
    cv.drawString(12 * mm, 8 * mm, f"Football Intelligence V5 Castles (Under 2.5)  |  {window}  |  generated {dt.date.today():%d %b %Y}")
    cv.drawRightString(W - 12 * mm, 8 * mm, f"Page {doc.page}")

# ---------------- commands ----------------
def cards(start, end, db):
    c, fx, teams = load(db)
    up = fixtures(fx, start, end)
    picks, near, n = [], [], 0
    for r in up.itertuples():
        hr, ar = last5(fx, r.home_id, r.season, r.ko), last5(fx, r.away_id, r.season, r.ko)
        hk, ak = counts(hr), counts(ar); n += 1
        status, sides, why_not = assess(hk, ak, teams[r.home_id], teams[r.away_id])
        if status == "NONE": continue
        home, away = teams[r.home_id], teams[r.away_id]
        d = dict(fixture_id=int(r.fixture_id), fixture=f"{home} v {away}", home=home, away=away, comp=COMPS[r.league_id],
                 kickoff=r.ko.tz_convert("Europe/London").strftime("%a %d %b %H:%M"), ko=r.ko, hr=hr, ar=ar, hk=hk, ak=ak, sides=sides)
        if status == "NEAR": d["why_not"] = why_not; near.append(d); continue
        ks = {"home": hk, "away": ak}
        d["tier"] = "FORTRESS" if any(ks[s]["cs"] >= FORTRESS_CS for s in sides) else "CASTLE"
        d["castle_names"] = " and ".join(home if s == "home" else away for s in sides)
        parts = []
        for s in sides:
            k, o, on = ks[s], ks["away" if s == "home" else "home"], away if s == "home" else home
            parts.append(f"{home if s == 'home' else away} kept {k['cs']} clean sheets and scored 2+ in {k['s2']} of 5")
        d["why"] = "; ".join(parts) + "; no game over 3 goals for either side"
        risk = []
        for s, nm in (("home", home), ("away", away)):
            k = ks[s]
            if k["s2"] >= 3: risk.append(f"{nm} scored 2+ in {k['s2']} of 5")
            if k["c2"] >= 2: risk.append(f"{nm} let in 2+ in {k['c2']} of 5")
        if len(sides) == 1:
            o = ks["away" if sides[0] == "home" else "home"]
            if o["fts"] == 0: risk.append(("away" if sides[0] == "home" else "home").capitalize() + " side scored in every one of its last 5")
        d["risk"] = "; ".join(risk) if risk else NO_RISK
        picks.append(d)
    key = lambda d: (0 if d["tier"] == "FORTRESS" else 1, ORDER.get(d["comp"], 99), d["ko"])
    picks.sort(key=key); near.sort(key=lambda d: (ORDER.get(d["comp"], 99), d["ko"]))
    stamp = dt.datetime.now(dt.timezone.utc); run_id = f"castles_{stamp:%Y%m%d_%H%M}"
    outdir = os.path.join("reports", "castles", start); os.makedirs(outdir, exist_ok=True)
    window = f"{pd.Timestamp(start):%a %d %b} to {pd.Timestamp(end):%a %d %b %Y}"
    pdf = os.path.join(outdir, f"castles_{start}.pdf")
    doc = SimpleDocTemplate(pdf, pagesize=A4, leftMargin=12 * mm, rightMargin=12 * mm, topMargin=12 * mm, bottomMargin=14 * mm)
    el = [P("Football Intelligence V5: Castles", "h1"), Spacer(1, 2 * mm),
          P(f"UNDER 2.5 lane  ·  {window}  ·  {n} fixtures checked in your competitions  ·  "
            f"{sum(d['tier'] == 'FORTRESS' for d in picks)} fortress, {sum(d['tier'] == 'CASTLE' for d in picks)} castle picks", "mut"), Spacer(1, 2 * mm),
          P("Castle: 3+ clean sheets in the last 5 AND scored 2+ in 1 or fewer. Fortress: a castle with 4 or 5 clean sheets. "
            "Pick: no game in either side's last 5 had more than 3 goals (2-1 or 3-0 fine; 2-2, 3-1, 5-0 void). Separate from the V4.1 Overs pool; "
            "a castle fixture is never in both.", "sm"), Spacer(1, 1.5 * mm), P(BACKTEST, "mut"), Spacer(1, 4 * mm)]
    if not picks: el.append(P("No fixture meets the Castle rule in this window. None padded in.", "h2"))
    for d in picks: el += [KeepTogether([Card(d)]), Spacer(1, 4 * mm)]
    if near:
        el += [Spacer(1, 2 * mm), P("Near misses (not picks): a clean-sheet side, rule not met", "h2"), Spacer(1, 2 * mm)]
        data = [["Fixture", "Comp", "Kick-off", "Side", "Clean sheets", "Scored 2+", "Why not"]]
        for d in near:
            for s in d["sides"]:
                k = d["hk"] if s == "home" else d["ak"]
                data.append([d["fixture"], d["comp"], d["kickoff"], d["home"] if s == "home" else d["away"], f"{k['cs']} of 5", f"{k['s2']} of 5", d["why_not"]])
        t = Table([[P(x, "smb" if i == 0 else "sm") for x in row] for i, row in enumerate(data)], colWidths=[38 * mm, 25 * mm, 19 * mm, 24 * mm, 15 * mm, 15 * mm, 50 * mm], repeatRows=1)
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), CARD), ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        el.append(t)
    doc.build(el, onFirstPage=lambda cv, dc: bg(cv, dc, window), onLaterPages=lambda cv, dc: bg(cv, dc, window))
    # CSV and the pre-match log (earlier rows never edited)
    rows = [dict(run_id=run_id, generated_at=stamp.isoformat(timespec="seconds"), rule="v5.1_castle_2026-12-11", fixture_id=d["fixture_id"],
                 kickoff_utc=d["ko"].isoformat(), comp=d["comp"], home=d["home"], away=d["away"], tier=d["tier"], castle=d["castle_names"],
                 home_last5=" ".join(f"{r['gf']}-{r['ga']}" for r in d["hr"]), away_last5=" ".join(f"{r['gf']}-{r['ga']}" for r in d["ar"]),
                 home_cs=d["hk"]["cs"], away_cs=d["ak"]["cs"], home_s2=d["hk"]["s2"], away_s2=d["ak"]["s2"], home_o3=d["hk"]["o3"], away_o3=d["ak"]["o3"])
            for d in picks]
    pd.DataFrame(rows).to_csv(os.path.join(outdir, f"castles_{start}.csv"), index=False)
    if rows:
        os.makedirs(os.path.dirname(LOG), exist_ok=True); new = not os.path.exists(LOG)
        with open(LOG, "a", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); new and w.writeheader(); w.writerows(rows)
    json.dump(dict(run_id=run_id, generated_at=stamp.isoformat(timespec="seconds"), window=window, checked=n, pdf=pdf,
                   picks=[dict(fixture=d["fixture"], comp=d["comp"], kickoff=d["kickoff"], tier=d["tier"], castle=d["castle_names"], why=d["why"]) for d in picks]),
              open(os.path.join("reports", "castles", "latest.json"), "w"), indent=1)
    print(json.dumps(dict(run_id=run_id, checked=n, picks=len(picks), fortress=sum(d["tier"] == "FORTRESS" for d in picks), near=len(near), pdf=pdf)))

def review(db):
    if not os.path.exists(LOG): print("no castle picks logged yet"); return
    log = pd.read_csv(LOG)
    log = log.sort_values("generated_at").drop_duplicates("fixture_id", keep="first")   # the first pre-match record of a fixture counts
    c = sqlite3.connect(db)
    res = pd.read_sql(f"select fixture_id, status, ft_home, ft_away from fixtures where fixture_id in ({','.join(map(str, log.fixture_id))})", c)
    m = log.merge(res, on="fixture_id", how="left")
    m["result"] = m.apply(lambda r: "open" if r.status not in ("FT", "AET", "PEN", "ABD", "AWD", "CANC", "PST") else
                          ("void" if r.status not in ("FT",) else ("landed" if r.ft_home + r.ft_away <= 2 else "lost")), axis=1)
    m["score"] = m.apply(lambda r: f"{int(r.ft_home)}-{int(r.ft_away)}" if r.result in ("landed", "lost") else "", axis=1)
    s = m[m.result.isin(["landed", "lost"])]
    L = ["# V5 Castles tracker (Under 2.5, research only)", "",
         "Pre-registered 11 Dec 2026 (castles.py). Rule is not changed on what this shows. Only FT results count; AET, PEN, abandoned, awarded, postponed are void.", "",
         f"Settled: {len(s)}. Landed Under 2.5: {int((s.result == 'landed').sum())} of {len(s)}.  "
         f"Fortress: {int(((s.tier == 'FORTRESS') & (s.result == 'landed')).sum())} of {int((s.tier == 'FORTRESS').sum())}.  "
         f"Castle: {int(((s.tier == 'CASTLE') & (s.result == 'landed')).sum())} of {int((s.tier == 'CASTLE').sum())}.  "
         f"Open: {int((m.result == 'open').sum())}. Void: {int((m.result == 'void').sum())}.", "",
         "Backtest reference (V5.1 rule): castle picks 76 of 136, fortress picks 30 of 44 (2023-24 to 10 Dec 2026).", "",
         "| Kick-off | Comp | Fixture | Tier | Score | Result |", "|---|---|---|---|---|---|"]
    for r in m.sort_values("kickoff_utc").itertuples():
        L.append(f"| {r.kickoff_utc[:16].replace('T', ' ')} | {r.comp} | {r.home} v {r.away} | {r.tier} | {r.score} | {r.result} |")
    os.makedirs(os.path.dirname(TRACK), exist_ok=True); open(TRACK, "w").write("\n".join(L) + "\n"); print("\n".join(L[:6]))

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cmd", choices=["cards", "review"]); ap.add_argument("dates", nargs="*"); ap.add_argument("--db", default="football.db")
    a = ap.parse_args()
    if a.cmd == "cards": cards(a.dates[0], a.dates[1], a.db)
    else: review(a.db)
