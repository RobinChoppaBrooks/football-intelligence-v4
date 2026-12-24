"""
fivex5_v6.py  -  5x5 V6 (Rob, 24 Dec 2026). Weekend cards built from the patterns that beat bookmaker prices:

  Strike Force   one side scored 2+ in 4 or more of its last 5 league games, or both sides did in 3 or more   -> eligible
  Fool's Gold    both defences let in 2+ in 3 or more of 5 (leaky v leaky)                                   -> left out
  Hidden Castle  a side with 3+ clean sheets stays eligible (bookies underprice the goals in these games)     -> kept, badged
  Dead Zone      Over 2.5 priced 1.90 to 2.19 was the worst-value band in both test periods                   -> price check on card
  Best Price     shop every leg across bookmakers                                                             -> price check on card

Ranking: scored-2+ count of both sides (then average match goals). Suggested 5x5: ranks 1-5 make acca 1, 6-10 acca 2 and so on
(up to 5 accas); in each acca the two strongest go in as Over 2.5 and the other three as Over 1.5.
Backtest (weekends 30 Aug 2025 to 14 Nov 2026, 12 leagues with stored prices, patterns found on 2023-25 data first):
37 of 161 accas landed, GBP 1.07 back per GBP 1 at best price. Not proven: small sample, Over 1.5 prices estimated.
Both sides need 3+ league games this season. Never uses odds to select (no prices on cards yet).

    python fivex5_v6.py START END out.pdf ["window label"]      (dates YYYY-MM-DD, UK)
"""
import sys, os, csv
import pandas as pd
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import SimpleDocTemplate, Spacer, Flowable, KeepTogether, PageBreak, Table, TableStyle
import castles as C, one_card as O

GREEN, AMBER, RED, MUTED, TXT, LINE, EMPTY, CARD, BG = C.GREEN, C.AMBER, C.RED, C.MUTED, C.TXT, C.LINE, C.EMPTY, C.CARD, C.BG
TESTED = {"Premier League", "Championship", "League One", "League Two", "National League", "Bundesliga", "Eredivisie", "Ligue 1",
          "Super Lig", "Scottish Premiership", "La Liga", "Primeira Liga"}
RECORD = "Backtest: 37 of 161 5x5 accas landed, £1.07 back per £1 at best price (weekends Aug 2025 to Nov 2026). Promising, not proven."
LOG = "data/v6/fivex5_v6_log.csv"

def strike(hk, ak):
    if hk["n"] < 3 or ak["n"] < 3: return "THIN"
    scoring = hk["s2"] >= 4 or ak["s2"] >= 4 or (hk["s2"] >= 3 and ak["s2"] >= 3)
    leaky = hk["c2"] >= 3 and ak["c2"] >= 3
    if scoring and leaky: return "FOOLS_GOLD"
    return "STRIKE" if scoring else "NO"

def kick(ts): return ts.tz_convert("Europe/London").strftime("%a %d %b %H:%M")

class V6Card(Flowable):
    def __init__(s, d): super().__init__(); s.d = d; s.width, s.height = A4[0] - 24 * mm, 77 * mm
    def dots(s, x, y, rs, f, big):
        r = 2.5 * mm if big else 2.0 * mm; step = 6.4 * mm if big else 5.6 * mm
        for i, g in enumerate(rs):
            on = f(g); s.canv.setFillColor(GREEN if on else EMPTY); s.canv.setStrokeColor(GREEN if on else LINE); s.canv.circle(x + i * step, y, r, fill=1, stroke=1)
    def draw(s):
        cv, d = s.canv, s.d; W, H = s.width, s.height
        col = GREEN if d["market"] == "OVER 2.5" else AMBER if d["market"] == "OVER 1.5" else MUTED
        cv.setFillColor(CARD); cv.setStrokeColor(col); cv.setLineWidth(1.3); cv.roundRect(0, 0, W, H, 3 * mm, fill=1, stroke=1)
        top = H; nx = 6 * mm
        rk = f"#{d['rank']}"; rw = pdfmetrics.stringWidth(rk, "DVB", 9.5) + 4 * mm
        cv.setFillColor(col); cv.roundRect(nx, top - 10.6 * mm, rw, 5.6 * mm, 1.4 * mm, fill=1, stroke=0)
        cv.setFillColor(BG); cv.setFont("DVB", 9.5); cv.drawCentredString(nx + rw / 2, top - 9 * mm, rk); nx += rw + 2.5 * mm
        cv.setFillColor(TXT); cv.setFont("DVB", 12.5); cv.drawString(nx, top - 9 * mm, f"{d['home']} v {d['away']}")
        cv.setFont("DVB", 8.5); cv.drawRightString(W - 6 * mm, top - 9 * mm, f"{d['kickoff']} UK")
        cv.setFillColor(MUTED if d["tested"] else AMBER); cv.setFont("DV", 7.5)
        cv.drawRightString(W - 6 * mm, top - 13 * mm, d["comp"] + ("" if d["tested"] else "  ·  league not in the backtest"))
        y = top - 19 * mm
        bar = f"STRIKE FORCE  ·  {d['slot']}"
        bw = pdfmetrics.stringWidth(bar, "DVB", 9.5) + 5 * mm
        cv.setFillColor(col); cv.roundRect(6 * mm, y - 1.8 * mm, bw, 6.4 * mm, 1.4 * mm, fill=1, stroke=0)
        cv.setFillColor(BG); cv.setFont("DVB", 9.5); cv.drawString(8.5 * mm, y, bar)
        cv.setFillColor(MUTED); cv.setFont("DV", 7.8); cv.drawString(6 * mm + bw + 4 * mm, y, d["note"])
        cv.setStrokeColor(LINE); cv.setLineWidth(0.6); cv.line(6 * mm, y - 5 * mm, W - 6 * mm, y - 5 * mm)
        y -= 11 * mm
        for k, (name, ven, rs, vs, vlab) in enumerate(((d["home"], "home", d["hr"], d["hv5"], "At home, 3+"), (d["away"], "away", d["ar"], d["av5"], "Away, 3+"))):
            px = 6 * mm + k * (W / 2)
            lab = f"{name.upper()}  {ven}"; cv.setFillColor(TXT); cv.setFont("DVB", 9); cv.drawString(px, y, lab)
            ix = px + pdfmetrics.stringWidth(lab, "DVB", 9) + 3 * mm
            if sum(g["gf"] for g in rs) >= O.FLAME_GOALS: O.flame(cv, ix + 1.6 * mm, y + 1.2 * mm); ix += 5 * mm
            cs = O.n_(rs, lambda g: g["ga"] == 0)
            C.shield(cv, ix + 1.9 * mm, y + 1.2 * mm, O.shield_col(cs), cs)
            if cs >= 3:
                cv.setFillColor(GREEN if cs >= 4 else AMBER); cv.setFont("DVB", 7)
                cv.drawString(ix + 5 * mm, y, ("FORTRESS · " if cs >= 4 else "") + "HIDDEN CASTLE")
            cv.setFillColor(TXT); cv.setFont("DVB", 10.5)
            cv.drawString(px, y - 5.5 * mm, "   ".join(f"{g['gf']}-{g['ga']}" for g in rs))
            yy = y - 12.5 * mm
            for lab2, f, rr, big in (("SCORED 2+", lambda g: g["gf"] >= 2, rs, True), ("Clean sheet", lambda g: g["ga"] == 0, rs, False),
                                     ("Game had 3+", lambda g: g["gf"] + g["ga"] >= 3, rs, False), (vlab, lambda g: g["gf"] + g["ga"] >= 3, vs, False)):
                cv.setFillColor(TXT if big else MUTED); cv.setFont("DVB" if big else "DV", 9 if big else 8); cv.drawString(px, yy - 1 * mm, lab2)
                s.dots(px + 31 * mm, yy, rr, f, big)
                cv.setFillColor(TXT if big else MUTED); cv.drawString(px + 66 * mm, yy - 1 * mm, f"{O.n_(rr, f)} of {len(rr)}")
                yy -= 7.2 * mm if big else 5.8 * mm
            if k == 0: cv.setStrokeColor(LINE); cv.line(W / 2 - 2 * mm, y + 3 * mm, W / 2 - 2 * mm, yy + 2 * mm)
        yw = yy - 0.5 * mm; cv.setStrokeColor(LINE); cv.line(6 * mm, yw + 3 * mm, W - 6 * mm, yw + 3 * mm)
        for lab, txt, c in (("Why:", d["why"], TXT), ("Price:", d["price"], TXT)):
            cv.setFillColor(MUTED); cv.setFont("DVB", 7.5); cv.drawString(6 * mm, yw - 1.5 * mm, lab); cv.setFillColor(c); cv.setFont("DV", 7.5)
            for ln in O.wrap(txt, W - 24 * mm)[:2]: cv.drawString(18 * mm, yw - 1.5 * mm, ln); yw -= 3.6 * mm

def bg(cv, doc, window):
    cv.setFillColor(BG); cv.rect(0, 0, A4[0], A4[1], fill=1, stroke=0); cv.setFillColor(MUTED); cv.setFont("DV", 7)
    cv.drawString(12 * mm, 8 * mm, f"Football Intelligence  ·  5x5 V6  ·  {window}  ·  scoring patterns, no odds used to select")
    cv.drawRightString(A4[0] - 12 * mm, 8 * mm, f"page {doc.page}")

def select(start, end, db="football.db"):
    con, fx, teams = C.load(db)
    up = C.fixtures(fx, start, end); up = up[up.is_cup == 0]
    rows = []
    for r in up.itertuples():
        hr, ar = C.last5(fx, r.home_id, r.season, r.ko), C.last5(fx, r.away_id, r.season, r.ko)
        hk, ak = C.counts(hr), C.counts(ar)
        sel = fx[(fx.season == r.season) & (fx.ko < r.ko) & fx.ft_home.notna() & fx.status.isin(C.FIN) & (fx.is_cup == 0)]
        def ven(tid, side):
            g = sel[sel.home_id == tid] if side == "H" else sel[sel.away_id == tid]
            return [dict(gf=int(x.ft_home if side == "H" else x.ft_away), ga=int(x.ft_away if side == "H" else x.ft_home)) for x in g.sort_values("ko").tail(5).itertuples()]
        goals = (sum(g["gf"] + g["ga"] for g in hr) / max(len(hr), 1)) + (sum(g["gf"] + g["ga"] for g in ar) / max(len(ar), 1))
        rows.append(dict(fid=int(r.fixture_id), comp=C.COMPS[r.league_id], ko=r.ko, kickoff=kick(r.ko), home=teams[r.home_id], away=teams[r.away_id],
                         hr=hr, ar=ar, hv5=ven(r.home_id, "H"), av5=ven(r.away_id, "A"), hk=hk, ak=ak, sc=hk["s2"] + ak["s2"], goals=goals,
                         status=strike(hk, ak)))
    return rows

def build(start, end, out, window):
    rows = select(start, end)
    sf = sorted([r for r in rows if r["status"] == "STRIKE"], key=lambda r: (-r["sc"], -r["goals"], r["ko"]))
    fg = sorted([r for r in rows if r["status"] == "FOOLS_GOLD"], key=lambda r: r["ko"])
    n_acc = min(5, len(sf) // 5)
    for i, r in enumerate(sf):
        r["rank"] = i + 1; acc = i // 5
        if acc < n_acc:
            block = sorted(sf[acc * 5: acc * 5 + 5], key=lambda x: (-x["sc"], -x["goals"], x["ko"]))
            r["market"] = "OVER 2.5" if r in block[:2] else "OVER 1.5"; r["slot"] = f"ACCA {acc + 1}  ·  {r['market']}"
        else:
            r["market"] = "RESERVE"; r["slot"] = "RESERVE"
        r["note"] = f"Scoring rank {i + 1} of {len(sf)}  ·  scored 2+ in {r['hk']['s2']} + {r['ak']['s2']} of their last 5"
        bits = [f"{r['home']} scored 2+ in {r['hk']['s2']} of {r['hk']['n']}, {r['away']} in {r['ak']['s2']} of {r['ak']['n']}"]
        castle = [f"{nm} kept {k['cs']} clean sheets" for nm, k in ((r["home"], r["hk"]), (r["away"], r["ak"])) if k["cs"] >= 3]
        if castle: bits.append("Hidden Castle: " + " and ".join(castle) + ", kept in because bookies tend to underprice the goals in these games")
        r["why"] = "; ".join(bits)
        r["price"] = "Take the best price across bookmakers. Over 2.5 at 1.90 to 2.19 is the Dead Zone: swap it for a reserve or use Over 1.5."
        r["tested"] = r["comp"] in TESTED
    # pre-match log (append only)
    os.makedirs(os.path.dirname(LOG), exist_ok=True); new = not os.path.exists(LOG)
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["logged_utc", "window", "fixture_id", "kickoff_utc", "competition", "home", "away", "rank", "slot", "home_s2", "away_s2", "home_cs", "away_cs"])
        now = pd.Timestamp.now(tz="UTC").strftime("%Y-%m-%d %H:%M")
        for r in sf: w.writerow([now, window, r["fid"], r["ko"].isoformat(), r["comp"], r["home"], r["away"], r["rank"], r["slot"], r["hk"]["s2"], r["ak"]["s2"], r["hk"]["cs"], r["ak"]["cs"]])
    # PDF
    el = [C.P(f"5x5 V6  ·  {window}", "h1"), Spacer(1, 2 * mm),
          C.P(f"{len(rows)} league fixtures checked  ·  {len(sf)} Strike Force  ·  {len(fg)} Fool's Gold left out  ·  "
              f"{sum(r['status'] == 'THIN' for r in rows)} with too few games  ·  suggested accas: {n_acc}", "body"), Spacer(1, 1.5 * mm),
          C.P(RECORD, "mut"), Spacer(1, 4 * mm), C.P("Suggested 5x5 (two strongest as Over 2.5, the rest Over 1.5). You pick: swap any leg for a reserve.", "h2"), Spacer(1, 2 * mm)]
    data = [["Acca", "Leg", "Fixture", "Kick-off (UK)", "Competition"]]
    for a in range(n_acc):
        for j, r in enumerate(sorted(sf[a * 5: a * 5 + 5], key=lambda x: (x["market"] != "OVER 2.5", x["ko"]))):
            data.append([str(a + 1) if j == 0 else "", r["market"].title(), f"#{r['rank']}  {r['home']} v {r['away']}", r["kickoff"], r["comp"]])
    if n_acc:
        t = Table(data, colWidths=[12 * mm, 20 * mm, 78 * mm, 30 * mm, 46 * mm])
        t.setStyle(TableStyle([("FONT", (0, 0), (-1, -1), "DV", 7.6), ("FONT", (0, 0), (-1, 0), "DVB", 7.6), ("TEXTCOLOR", (0, 0), (-1, -1), TXT),
                               ("TEXTCOLOR", (0, 0), (-1, 0), MUTED), ("LINEBELOW", (0, 0), (-1, 0), 0.6, LINE),
                               *[("LINEABOVE", (0, 1 + 5 * a), (-1, 1 + 5 * a), 0.4, LINE) for a in range(1, n_acc)],
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2), ("TOPPADDING", (0, 0), (-1, -1), 2.2)]))
        el.append(t)
    else:
        el.append(C.P("Not enough Strike Force fixtures for a full 5-leg acca in this window.", "body"))
    el += [Spacer(1, 4 * mm), C.P("How V6 picks", "h2"), Spacer(1, 1.5 * mm)]
    for line in ("Strike Force: one side scored 2+ in 4 or more of its last 5 league games, or both did in 3 or more. Ranked by scored 2+ for both sides.",
                 "Fool's Gold: when both defences let in 2+ in 3 or more of 5, the fixture is left out. Bookies price these too short.",
                 "Hidden Castle: a side with 3+ clean sheets no longer removes the fixture. Bookies underprice the goals in these games.",
                 "Dead Zone and Best Price: avoid Over 2.5 at 1.90 to 2.19, and take the best price on every leg.",
                 "Castles (Under picks) are not part of V6 and are not shown."):
        el += [C.P("•  " + line, "sm"), Spacer(1, 1 * mm)]
    if fg:
        el += [Spacer(1, 3 * mm), C.P("Fool's Gold, left out", "h2"), Spacer(1, 1.5 * mm)]
        for r in fg:
            el += [C.P(f"{r['home']} v {r['away']}  ·  {r['comp']}  ·  {r['kickoff']}  ·  let in 2+ in {r['hk']['c2']} and {r['ak']['c2']} of 5", "sm"), Spacer(1, 0.8 * mm)]
    el.append(PageBreak())
    for r in sf: el += [KeepTogether([V6Card(r), Spacer(1, 4 * mm)])]
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=12 * mm, rightMargin=12 * mm, topMargin=12 * mm, bottomMargin=14 * mm)
    doc.build(el, onFirstPage=lambda cv, dc: bg(cv, dc, window), onLaterPages=lambda cv, dc: bg(cv, dc, window))
    return rows, sf, fg, n_acc

if __name__ == "__main__":
    start, end, out = sys.argv[1:4]; window = sys.argv[4] if len(sys.argv) > 4 else f"{start} to {end}"
    rows, sf, fg, n_acc = build(start, end, out, window)
    print(f"{len(rows)} fixtures, {len(sf)} Strike Force, {len(fg)} Fool's Gold, {n_acc} accas -> {out}")
    for r in sf: print(r["rank"], r["slot"], "|", r["home"], "v", r["away"], "|", r["comp"], "|", r["kickoff"], "| s2", r["hk"]["s2"], r["ak"]["s2"], "cs", r["hk"]["cs"], r["ak"]["cs"], "c2", r["hk"]["c2"], r["ak"]["c2"])
