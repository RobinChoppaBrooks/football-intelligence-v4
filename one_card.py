"""
one_card.py  -  PROTOTYPE (Rob, 11 Dec 2026): one card per fixture for both lanes.
Verdict: OVER 2.5 from the locked V4.1 model (High / Medium, ranked), or UNDER 2.5 from the V5.1 Castle rule, or NO BET.
Display: V4 flame (on fire) and V4 clean-sheet shield (grey 0-1, amber 2, red 3, green FORTRESS 4+) on each side.
Nothing here changes selection. Reuses V4.1's analysis pickle and castles.py.

    python one_card.py RUN_DIR FIXTURE_ID out.pdf
"""
import sys, glob, pickle, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import SimpleDocTemplate, Spacer, Flowable
import castles as C

FLAME_GOALS = 15   # V4 flame: 15+ goals scored in the last 5 league games (Rob, 27 Nov 2026)
GREEN, AMBER, RED, MUTED, TXT, LINE, EMPTY, CARD, BG = C.GREEN, C.AMBER, C.RED, C.MUTED, C.TXT, C.LINE, C.EMPTY, C.CARD, C.BG
from reportlab.lib import colors
ORANGE, YELLOW = colors.HexColor("#FF8A3D"), colors.HexColor("#FFD166")

def flame(cv, cx, cy, h=4.2 * mm):
    """V4 flame (report_v4.py), unchanged."""
    for col, sc in ((ORANGE, 1.0), (YELLOW, 0.55)):
        hh, w = h * sc, h * 0.42 * sc; top, bot = cy + hh / 2 - (h - hh) / 2, cy - h / 2
        p = cv.beginPath(); p.moveTo(cx, top)
        p.curveTo(cx + w * 0.4, top - hh * 0.3, cx + w, top - hh * 0.45, cx + w * 0.8, bot + hh * 0.25)
        p.curveTo(cx + w * 0.6, bot, cx - w * 0.6, bot, cx - w * 0.8, bot + hh * 0.25)
        p.curveTo(cx - w, top - hh * 0.5, cx - w * 0.2, top - hh * 0.35, cx, top); p.close()
        cv.setFillColor(col); cv.setStrokeColor(col); cv.drawPath(p, fill=1, stroke=0)

def shield_col(n): return GREEN if n >= 4 else RED if n == 3 else AMBER if n == 2 else MUTED
def wrap(txt, width, font="DV", size=7.5):
    line, out = "", []
    for w in str(txt).split():
        if pdfmetrics.stringWidth((line + " " + w).strip(), font, size) > width: out.append(line); line = w
        else: line = (line + " " + w).strip()
    return out + [line]
n_ = lambda rs, f: sum(1 for r in rs if f(r))

class OneCard(Flowable):
    def __init__(s, d): super().__init__(); s.d = d; s.width, s.height = A4[0] - 24 * mm, 92 * mm
    def dots(s, x, y, rs, f, big):
        r = 2.6 * mm if big else 2.1 * mm; step = 6.6 * mm if big else 5.8 * mm
        for i, g in enumerate(rs):
            on = f(g); s.canv.setFillColor(GREEN if on else EMPTY); s.canv.setStrokeColor(GREEN if on else LINE); s.canv.circle(x + i * step, y, r, fill=1, stroke=1)
    def draw(s):
        cv, d = s.canv, s.d; W, H = s.width, s.height
        vcol = {"OVER": GREEN, "UNDER": AMBER, "NONE": MUTED}[d["lane"]]
        cv.setFillColor(CARD); cv.setStrokeColor(vcol); cv.setLineWidth(1.3); cv.roundRect(0, 0, W, H, 3 * mm, fill=1, stroke=1)
        top = H; nx = 6 * mm
        if d.get("rank"):
            rk = f"#{d['rank']}"; rw = pdfmetrics.stringWidth(rk, "DVB", 9.5) + 4 * mm
            cv.setFillColor(GREEN); cv.roundRect(nx, top - 10.6 * mm, rw, 5.6 * mm, 1.4 * mm, fill=1, stroke=0)
            cv.setFillColor(BG); cv.setFont("DVB", 9.5); cv.drawCentredString(nx + rw / 2, top - 9 * mm, rk); nx += rw + 2.5 * mm
        cv.setFillColor(TXT); cv.setFont("DVB", 12.5); cv.drawString(nx, top - 9 * mm, d["fixture"])
        cv.setFont("DVB", 8.5); cv.drawRightString(W - 6 * mm, top - 9 * mm, f"{d['kickoff']} UK")
        cv.setFillColor(MUTED); cv.setFont("DV", 7.5); cv.drawRightString(W - 6 * mm, top - 13 * mm, d["comp"])
        # verdict bar
        y = top - 19 * mm
        cv.setFillColor(vcol); cv.roundRect(6 * mm, y - 1.8 * mm, 62 * mm, 6.4 * mm, 1.4 * mm, fill=1, stroke=0)
        cv.setFillColor(BG); cv.setFont("DVB", 9.5); cv.drawString(8.5 * mm, y, d["verdict"])
        cv.setFillColor(MUTED); cv.setFont("DV", 7.8); cv.drawString(72 * mm, y, d["verdict_note"])
        cv.setStrokeColor(LINE); cv.setLineWidth(0.6); cv.line(6 * mm, y - 5 * mm, W - 6 * mm, y - 5 * mm)
        # team panels
        y -= 11 * mm
        for k, (name, ven, rs, vs, vlab) in enumerate(((d["home"], "home", d["hr"], d["hv5"], "At home, 3+"), (d["away"], "away", d["ar"], d["av5"], "Away, 3+"))):
            px = 6 * mm + k * (W / 2)
            lab = f"{name.upper()}  {ven}"; cv.setFillColor(TXT); cv.setFont("DVB", 9); cv.drawString(px, y, lab)
            ix = px + pdfmetrics.stringWidth(lab, "DVB", 9) + 3 * mm
            if sum(g["gf"] for g in rs) >= FLAME_GOALS: flame(cv, ix + 1.6 * mm, y + 1.2 * mm); ix += 5 * mm
            cs = n_(rs, lambda g: g["ga"] == 0)
            C.shield(cv, ix + 1.9 * mm, y + 1.2 * mm, shield_col(cs), cs)
            if cs >= 4: cv.setFillColor(GREEN); cv.setFont("DVB", 7); cv.drawString(ix + 5 * mm, y, "FORTRESS")
            cv.setFillColor(TXT); cv.setFont("DVB", 10.5); xx = px
            cv.drawString(px, y - 5.5 * mm, "   ".join(f"{g['gf']}-{g['ga']}" for g in rs))   # last 5 in bold, oldest first
            yy = y - 12.5 * mm
            for lab2, f, rr, big in (("SCORED 2+", lambda g: g["gf"] >= 2, rs, True), ("LET IN 2+", lambda g: g["ga"] >= 2, rs, True),
                                     ("Game had 3+", lambda g: g["gf"] + g["ga"] >= 3, rs, False), ("Clean sheet", lambda g: g["ga"] == 0, rs, False),
                                     (vlab, lambda g: g["gf"] + g["ga"] >= 3, vs, False)):
                cv.setFillColor(TXT if big else MUTED); cv.setFont("DVB" if big else "DV", 9 if big else 8); cv.drawString(px, yy - 1 * mm, lab2)
                s.dots(px + 31 * mm, yy, rr, f, big)
                cv.setFillColor(TXT if big else MUTED); cv.setFont("DVB" if big else "DV", 9 if big else 8); cv.drawString(px + 66 * mm, yy - 1 * mm, f"{n_(rr, f)} of {len(rr)}")
                yy -= 7.2 * mm if big else 5.8 * mm
            if k == 0: cv.setStrokeColor(LINE); cv.line(W / 2 - 2 * mm, y + 3 * mm, W / 2 - 2 * mm, yy + 2 * mm)
        yw = yy - 0.5 * mm; cv.setStrokeColor(LINE); cv.line(6 * mm, yw + 3 * mm, W - 6 * mm, yw + 3 * mm)
        cv.setFillColor(MUTED); cv.setFont("DVB", 7.5); cv.drawString(6 * mm, yw - 1.5 * mm, "Why:"); cv.setFillColor(TXT); cv.setFont("DV", 7.5)
        for ln in wrap(d["why"], W - 24 * mm)[:2]: cv.drawString(17 * mm, yw - 1.5 * mm, ln); yw -= 3.6 * mm
        cv.setFillColor(MUTED if d["risk"].startswith("none flagged") else RED); cv.setFont("DVB", 7.5); cv.drawString(6 * mm, yw - 1.5 * mm, "Risk:"); cv.setFont("DV", 7.5)
        for ln in wrap(d["risk"], W - 24 * mm)[:2]: cv.drawString(17 * mm, yw - 1.5 * mm, ln); yw -= 3.6 * mm

def bg(cv, doc):
    cv.setFillColor(BG); cv.rect(0, 0, A4[0], A4[1], fill=1, stroke=0); cv.setFillColor(MUTED); cv.setFont("DV", 7)
    cv.drawString(12 * mm, 8 * mm, "Football Intelligence: one card (Over 2.5 V4.1 + Under 2.5 Castles V5.1)  |  prototype")

def build(run_dir, fid):
    rows = {}
    for f in glob.glob(os.path.join(run_dir, "analysis_*.pkl")):
        for r in pickle.load(open(f, "rb")): rows[r["fixture_id"]] = r
    sel = sorted([r for r in rows.values() if r["light"] != "RED"], key=lambda r: -r["p"])
    rank = {r["fixture_id"]: i + 1 for i, r in enumerate(sel)}
    r = rows[fid]; hk, ak = C.counts(r["hr"]), C.counts(r["ar"])
    st, sides, why_not = C.assess(hk, ak, r["home"], r["away"])
    d = dict(fixture=r["fixture"], comp=r["comp"], kickoff=r["kickoff"], home=r["home"], away=r["away"], hr=r["hr"], ar=r["ar"],
             hv5=r.get("hv5", r["hv"]), av5=r.get("av5", r["av"]), rank=rank.get(fid))
    if r["light"] != "RED":
        band = "HIGH" if r["light"] == "GREEN" else "MEDIUM"
        d.update(lane="OVER", verdict=f"OVER 2.5  ·  {band}", verdict_note=f"Model rank {rank[fid]} of {len(sel)} this weekend  ·  not a Castle")
    elif st == "PICK":
        tier = "FORTRESS" if any((hk if s == "home" else ak)["cs"] >= 4 for s in sides) else "CASTLE"
        d.update(lane="UNDER", verdict=f"UNDER 2.5  ·  {tier}", verdict_note="Castle rule met: no game over 3 goals for either side")
        ks = {"home": hk, "away": ak}; nm = {"home": r["home"], "away": r["away"]}
        d["why"] = "; ".join(f"{nm[x]} kept {ks[x]['cs']} clean sheets and scored 2+ in {ks[x]['s2']} of 5" for x in sides) + \
                   f"; biggest game in the last 5: {r['home']} {hk['mx']} goals, {r['away']} {ak['mx']} goals"
        risk = [f"{nm[x]} scored 2+ in {ks[x]['s2']} of 5" for x in ("home", "away") if ks[x]["s2"] >= 3] + \
               [f"{nm[x]} let in 2+ in {ks[x]['c2']} of 5" for x in ("home", "away") if ks[x]["c2"] >= 2] + \
               [f"{nm[x]} games had 3 goals in {ks[x]['o3']} of 5" for x in ("home", "away") if ks[x]["o3"] >= 3]
        d["risk"] = "; ".join(risk) if risk else "none flagged in the counts"
        return d
    else:
        d.update(lane="NONE", verdict="NO BET", verdict_note="Below the Over 2.5 line and not a Castle")
    d["why"] = r.get("why", ""); d["risk"] = r.get("risk", "") or "none flagged"
    return d

if __name__ == "__main__":
    out, pairs = sys.argv[-1], sys.argv[1:-1]   # RUN_DIR FIXTURE_ID [RUN_DIR FIXTURE_ID ...] out.pdf
    el = [C.P("One card prototype", "h2"), Spacer(1, 4 * mm)]
    for i in range(0, len(pairs), 2):
        d = build(pairs[i], int(pairs[i + 1])); el += [OneCard(d), Spacer(1, 5 * mm)]; print(d["verdict"], "|", d["fixture"])
    doc = SimpleDocTemplate(out, pagesize=A4, leftMargin=12 * mm, rightMargin=12 * mm, topMargin=12 * mm, bottomMargin=14 * mm)
    doc.build(el, onFirstPage=lambda cv, dc: bg(cv, dc), onLaterPages=lambda cv, dc: bg(cv, dc))
