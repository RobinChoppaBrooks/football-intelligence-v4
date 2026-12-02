"""all_cards.py  -  display only (Rob, 2 Dec 2026): keep every fixture in Rob's 15 leagues from a run's analysis pickle, drop only castle fixtures
(either side 3+ clean sheets in its last 5, counted from the stored scores, not the castle flag, which marks only changed selections).
    python3 all_cards.py runs/RUN/analysis_combined.pkl out.pkl   then   python3 report_v4.py out.pkl football.db out.pdf out.csv "window" --all-cards"""
import pickle,sys
LEAGUES=["Premier League","Championship","League One","League Two","National League","National League North","National League South",
 "Bundesliga","La Liga","Eredivisie","Primeira Liga","Super Lig","Serie A","Scottish Premiership","Ligue 1"]
cs=lambda rs: sum(1 for x in rs if x["ga"]==0)
castle=lambda d: cs(d["hr"])>=3 or cs(d["ar"])>=3
rows=[d for d in pickle.load(open(sys.argv[1],"rb")) if d["comp"] in LEAGUES]
keep=[d for d in rows if not castle(d)]; out=[d for d in rows if castle(d)]
pickle.dump(keep,open(sys.argv[2],"wb"))
print(len(rows),"league fixtures;",len(keep),"kept;",len(out),"castle")
for d in sorted(out,key=lambda d:d["comp"]): print(" ",d["comp"],"|",d["fixture"],"|",d["home"],cs(d["hr"]),"CS,",d["away"],cs(d["ar"]),"CS")
