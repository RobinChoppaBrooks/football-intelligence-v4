"""castles_backtest.py  -  research: do 'castle' sides (lots of clean sheets, few goals) predict Under 2.5? (Rob, 11 Dec 2026)

For every finished league fixture in Rob's 14 leagues where both sides have 5 league games this season before kick-off,
count each side's last-5 league record (same rule as analyse_fixtures.last_n: same season, league only, FT/AET/PEN), then
score each pre-declared Castle rule on Under 2.5 (2 goals or fewer, FT result only). Counts only.

    python castles_backtest.py football.db > docs/research/castles/backtest_YYYY-MM-DD.md
"""
import sys, json, sqlite3, os
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
comp = json.load(open(os.path.join(HERE, "config", "competitions.json")))
LEAGUES = {c["league_id"]: c["name"] for c in comp["english"] + comp["european"] if not c["is_cup"]}
FIN = ("FT", "AET", "PEN")

def profiles(db):
    c = sqlite3.connect(db)
    fx = pd.read_sql("select fixture_id, league_id, season, kickoff_utc, home_id, away_id, status, ft_home, ft_away from fixtures", c)
    fx = fx[fx.league_id.isin(LEAGUES)].sort_values("kickoff_utc")
    done = fx[fx.status.isin(FIN) & fx.ft_home.notna()]
    # team-game rows, one per side, in kick-off order
    h = done.assign(tid=done.home_id, gf=done.ft_home, ga=done.ft_away)
    a = done.assign(tid=done.away_id, gf=done.ft_away, ga=done.ft_home)
    tg = pd.concat([h, a])[["fixture_id", "season", "kickoff_utc", "tid", "gf", "ga"]].sort_values(["tid", "season", "kickoff_utc"])
    tg["cs"] = (tg.ga == 0).astype(int); tg["fts"] = (tg.gf == 0).astype(int)
    tg["tot"] = tg.gf + tg.ga
    tg["s2"] = (tg.gf >= 2).astype(int); tg["c2"] = (tg.ga >= 2).astype(int); tg["o3"] = ((tg.gf + tg.ga) >= 3).astype(int)
    grp = tg.groupby(["tid", "season"])
    out = {}
    for k in ["cs", "fts", "s2", "c2", "o3"]:
        out[k] = grp[k].transform(lambda s: s.shift(1).rolling(5, min_periods=5).sum())   # the 5 games BEFORE this one
    out["mx"] = grp["tot"].transform(lambda s: s.shift(1).rolling(5, min_periods=5).max())   # biggest game total in the last 5
    for k, v in out.items(): tg["l5_" + k] = v
    return fx, done, tg

def table(done, tg):
    keyed = tg.set_index(["fixture_id", "tid"])
    rows = []
    for r in done.itertuples():
        try: H = keyed.loc[(r.fixture_id, r.home_id)]; A = keyed.loc[(r.fixture_id, r.away_id)]
        except KeyError: continue
        if pd.isna(H.l5_cs) or pd.isna(A.l5_cs): continue
        rows.append(dict(fixture_id=r.fixture_id, league=LEAGUES[r.league_id], season=r.season, tot=int(r.ft_home + r.ft_away),
                         **{f"h_{k}": int(H["l5_" + k]) for k in ["cs", "fts", "s2", "c2", "o3", "mx"]},
                         **{f"a_{k}": int(A["l5_" + k]) for k in ["cs", "fts", "s2", "c2", "o3", "mx"]}))
    d = pd.DataFrame(rows); d["under"] = (d.tot <= 2).astype(int); return d

def castle_side(d, side, cs=3, s2max=None):
    m = d[f"{side}_cs"] >= cs
    if s2max is not None: m &= d[f"{side}_s2"] <= s2max
    return m

def rules(d):
    other = {"h": "a", "a": "h"}
    def either(cs=3, s2max=None, opp=None):
        m = pd.Series(False, index=d.index)
        for s in ("h", "a"):
            x = castle_side(d, s, cs, s2max)
            if opp is not None: x &= opp(d, other[s])
            m |= x
        return m
    return {
        "R0 every fixture (base rate)": pd.Series(True, index=d.index),
        "R1 either side 3+ clean sheets": either(3),
        "R2 either side 4+ clean sheets": either(4),
        "R3 either side 5 clean sheets": either(5),
        "R4 true castle: 3+ clean sheets AND scored 2+ in 1 or fewer": either(3, 1),
        "R5 true castle v blunt attack (opponent scored 2+ in 1 or fewer)": either(3, 1, lambda d, o: d[f"{o}_s2"] <= 1),
        "R6 true castle v opponent with 3+ goal games in 2 or fewer": either(3, 1, lambda d, o: d[f"{o}_o3"] <= 2),
        "R7 double castle: both sides 3+ clean sheets": castle_side(d, "h") & castle_side(d, "a"),
        "R8 castle v castle-lite: one 3+, other 2+ clean sheets": either(3, None, lambda d, o: d[f"{o}_cs"] >= 2),
        "R9 castle (3+) v leaky side (opponent let in 2+ in 3+ of 5)": either(3, None, lambda d, o: d[f"{o}_c2"] >= 3),
        "R10 true castle, castle side no game over 3 goals": either(3, 1, None) & pd.Series(False, index=d.index) | (castle_side(d, "h", 3, 1) & (d.h_mx <= 3)) | (castle_side(d, "a", 3, 1) & (d.a_mx <= 3)),
        "R11 V5.1 Rob's rule: true castle, BOTH sides no game over 3 goals": (castle_side(d, "h", 3, 1) | castle_side(d, "a", 3, 1)) & (d.h_mx <= 3) & (d.a_mx <= 3),
        "R12 V5.1 fortress: as R11 with 4+ clean sheets": (castle_side(d, "h", 4, 1) | castle_side(d, "a", 4, 1)) & (d.h_mx <= 3) & (d.a_mx <= 3),
        "R13 both sides no game over 3 goals (no castle needed)": (d.h_mx <= 3) & (d.a_mx <= 3),
    }

def main():
    db = sys.argv[1] if len(sys.argv) > 1 else "football.db"
    fx, done, tg = profiles(db); d = table(done, tg)
    R = rules(d)
    seasons = sorted(d.season.unique())
    lab = {s: f"{s}-{str(s + 1)[2:]}" for s in seasons}
    print("# Castles backtest: Under 2.5 (2 goals or fewer) by Castle rule\n")
    print(f"Fixtures: {len(d)} finished league games in Rob's 14 leagues where both sides had 5 league games this season before kick-off. "
          "Form = each side's previous 5 league games in the same season. Result = Under 2.5 landed (counts: landed of fixtures).\n")
    print("| Rule | " + " | ".join(lab[s] for s in seasons) + " | All |")
    print("|---|" + "---|" * (len(seasons) + 1))
    for name, m in R.items():
        cells = []
        for s in seasons:
            x = d[m & (d.season == s)]; cells.append(f"{x.under.sum()} of {len(x)}")
        x = d[m]; cells.append(f"{x.under.sum()} of {len(x)}")
        print(f"| {name} | " + " | ".join(cells) + " |")
    # rate view for the researcher (not for cards)
    print("\nShare landed (research reference only, not for cards):\n")
    print("| Rule | " + " | ".join(lab[s] for s in seasons) + " | All |")
    print("|---|" + "---|" * (len(seasons) + 1))
    for name, m in R.items():
        cells = []
        for s in list(seasons) + ["all"]:
            x = d[m] if s == "all" else d[m & (d.season == s)]
            cells.append(f"{x.under.mean():.0%}" if len(x) else "-")
        print(f"| {name} | " + " | ".join(cells) + " |")
    print("\n## By league, all seasons\n")
    keyrules = ["R0 every fixture (base rate)", "R4 true castle: 3+ clean sheets AND scored 2+ in 1 or fewer", "R7 double castle: both sides 3+ clean sheets"]
    print("| League | " + " | ".join(k.split(" ")[0] for k in keyrules) + " |"); print("|---|" + "---|" * len(keyrules))
    for lg in LEAGUES.values():
        cells = []
        for k in keyrules:
            x = d[R[k] & (d.league == lg)]; cells.append(f"{x.under.sum()} of {len(x)}")
        print(f"| {lg} | " + " | ".join(cells) + " |")
    d.to_csv(os.environ.get("CASTLES_TABLE", "/tmp/castles_table.csv"), index=False)

if __name__ == "__main__": main()
