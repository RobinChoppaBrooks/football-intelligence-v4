"""pack.py  -  one pack per window (Rob, 11 Dec 2026): Over 2.5 (V4.1) and Under 2.5 (Castles V5.1) on the one card, grouped by
league in Rob's order, Over cards by model rank then Castle cards, then a No bet list of every other fixture. Selection unchanged.

    python pack.py RUN_DIR out.pdf "window text"
"""
import sys, glob, pickle, os, json
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Spacer, Table, TableStyle, KeepTogether, PageBreak
import castles as C, one_card as O

run_dir, out, window = sys.argv[1], sys.argv[2], sys.argv[3]
comp = json.load(open("config/competitions.json")); ORDER = [c["name"] for c in comp["english"] + comp["european"]]
rows = {}
for f in glob.glob(os.path.join(run_dir, "analysis_*.pkl")):
    for r in pickle.load(open(f, "rb")): rows[r["fixture_id"]] = r
cards = [O.build(run_dir, fid) for fid in rows]
for d, fid in zip(cards, rows): d["fid"] = fid; d["ko"] = rows[fid].get("kickoff")
# clash check: a team with two fixtures in the window less than 48 hours apart (e.g. a cup final added on top of a league game)
import sqlite3, pandas as pd
_c = sqlite3.connect("football.db")
_k = {fid: pd.Timestamp(_c.execute("select kickoff_utc from fixtures where fixture_id=?", (fid,)).fetchone()[0]) for fid in rows}
warn, clash = {}, {}
for a in rows:
    for b in rows:
        if a >= b: continue
        for t in {rows[a]["home"], rows[a]["away"]} & {rows[b]["home"], rows[b]["away"]}:
            if abs(_k[a] - _k[b]) < pd.Timedelta(hours=48): clash.setdefault(t, set()).update({a, b})
for t, fids in clash.items():
    txt = f"DATE CHECK: {t} is listed twice: " + " and ".join(f"{rows[f]['fixture']} ({rows[f]['comp']}, {rows[f]['kickoff']})" for f in sorted(fids, key=lambda f: _k[f])) + "; one date may be wrong, check before picking"
    for f in fids: warn[f] = txt
for d in cards:
    if d["fid"] in warn: d["risk"] = warn[d["fid"]] + ("; " + d["risk"] if d["risk"] and not d["risk"].startswith("none flagged") else "")
by = lambda c: ORDER.index(c) if c in ORDER else 99
lanes = {k: [d for d in cards if d["lane"] == k] for k in ("OVER", "UNDER", "NONE")}
nH = sum("HIGH" in d["verdict"] for d in lanes["OVER"]); nM = len(lanes["OVER"]) - nH
nF = sum("FORTRESS" in d["verdict"] for d in lanes["UNDER"]); nC = len(lanes["UNDER"]) - nF
leagues = sorted({d["comp"] for d in cards}, key=by)
el = [C.P("Football Intelligence: weekend pack", "h1"), Spacer(1, 2 * mm),
      C.P(f"{window}  ·  {len(cards)} fixtures in {len(leagues)} competitions  ·  Over 2.5: {nH} High, {nM} Medium  ·  Under 2.5: {nF} Fortress, {nC} Castle  ·  No bet: {len(lanes['NONE'])}", "mut"),
      Spacer(1, 2 * mm),
      C.P("One card per pick. Green bar = OVER 2.5 from the V4.1 model (#rank across the whole window, 1 = strongest). Amber bar = UNDER 2.5 from the Castle rule "
          "(3+ clean sheets and scored 2+ in 1 or fewer; no game over 3 goals for either side; Fortress = 4+ clean sheets). Flame = 15+ goals in the last 5. "
          "Shield = clean sheets: grey 0 or 1, amber 2, red 3, green FORTRESS 4+. Grouped by league in your order; every other fixture is in the No bet list at the end.", "sm"),
      Spacer(1, 3 * mm)] + ([C.P(x, "sm") for x in sorted(set(warn.values()))] + [Spacer(1, 3 * mm)] if warn else [])
t = [["League", "Over High", "Over Medium", "Under (Castle / Fortress)", "No bet"]]
for lg in leagues:
    L = [d for d in cards if d["comp"] == lg]
    t.append([lg, str(sum(d["lane"] == "OVER" and "HIGH" in d["verdict"] for d in L)), str(sum(d["lane"] == "OVER" and "MEDIUM" in d["verdict"] for d in L)),
              str(sum(d["lane"] == "UNDER" for d in L)), str(sum(d["lane"] == "NONE" for d in L))])
tb = Table([[C.P(x, "smb" if i == 0 else "sm") for x in r] for i, r in enumerate(t)], colWidths=[60 * mm, 25 * mm, 28 * mm, 42 * mm, 22 * mm], repeatRows=1)
tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), C.CARD), ("LINEBELOW", (0, 0), (-1, -1), 0.4, C.LINE)]))
el += [tb, PageBreak()]
for lg in leagues:
    picks = sorted([d for d in lanes["OVER"] if d["comp"] == lg], key=lambda d: d["rank"]) + [d for d in lanes["UNDER"] if d["comp"] == lg]
    if not picks: continue
    for i, d in enumerate(picks):
        el += [KeepTogether(([C.P(lg, "h2"), Spacer(1, 2 * mm)] if i == 0 else []) + [O.OneCard(d)]), Spacer(1, 4 * mm)]
el += [PageBreak(), C.P("No bet: below the Over 2.5 line and not a Castle", "h2"), Spacer(1, 2 * mm)]
nb = [["League", "Fixture", "Kick-off", "Why no bet"]]
for lg in leagues:
    for d in [d for d in lanes["NONE"] if d["comp"] == lg]:
        r = rows[d["fid"]]
        hk, ak = C.counts(r["hr"]), C.counts(r["ar"])
        why = "fewer than 3 league games for one side" if min(hk["n"], ak["n"]) < 3 else (
              "castle side but a game over 3 goals" if C.assess(hk, ak)[0] == "NEAR" and any(C.is_castle(k) for k in (hk, ak)) else
              ("3+ clean sheets side (Overs red flag)" if max(hk["cs"], ak["cs"]) >= 3 else f"model score below the line"))
        nb.append([lg, d["fixture"], d["kickoff"], why + (" (date check)" if d["fid"] in warn else "")])
tb = Table([[C.P(x, "smb" if i == 0 else "sm") for x in r] for i, r in enumerate(nb)], colWidths=[38 * mm, 70 * mm, 28 * mm, 50 * mm], repeatRows=1)
tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), C.CARD), ("LINEBELOW", (0, 0), (-1, -1), 0.4, C.LINE), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
el.append(tb)
doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=12 * mm, rightMargin=12 * mm, topMargin=12 * mm, bottomMargin=14 * mm)
doc.build(el, onFirstPage=O.bg, onLaterPages=O.bg)
print(json.dumps(dict(fixtures=len(cards), high=nH, medium=nM, fortress=nF, castle=nC, no_bet=len(lanes["NONE"]), leagues=leagues)))
