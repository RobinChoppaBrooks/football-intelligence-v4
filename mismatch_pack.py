import sys,os,pickle,glob,csv
R='/home/claude/football-intelligence-v4'; sys.path.insert(0,R); os.chdir(R)
import castles as C, one_card as O
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate,Spacer,KeepTogether,PageBreak,Table,TableStyle
rows=pickle.load(open('/tmp/mismatch_rows.pkl','rb'))
fixn=lambda n:'St '+n[3:] if n.startswith('ST ') else n
for d in rows:
    d['home'],d['away']=fixn(d['home']),fixn(d['away'])
    for b in d['routes']: b['att'],b['dfn']=fixn(b['att']),fixn(b['dfn'])
    d['best']=next(b for b in d['routes'] if (b['att'],b['s2'],b['c2'])==(fixn(d['best']['att']),d['best']['s2'],d['best']['c2']))
v={}
for f in glob.glob('runs/range_20261228_1017/analysis_*.pkl'):
    for r in pickle.load(open(f,'rb')): v[r['fixture_id']]=r
sel=sorted([r for r in v.values() if r['light']!='RED'],key=lambda r:-r['p']); rk={r['fixture_id']:i+1 for i,r in enumerate(sel)}
sc=lambda rs:[(g['gf'],g['ga']) for g in rs]
bad=0
for d in rows:
    r=v.get(d['fid']); d['v']=r
    if r and (sc(r['hr'])!=sc(d['hr']) or sc(r['ar'])!=sc(d['ar'])): bad+=1; print('MISMATCH',d['home'],d['away'],sc(r['hr']),sc(d['hr']),sc(r['ar']),sc(d['ar']))
    d['band']={'GREEN':'High','AMBER':'Medium','RED':'Not picked'}[r['light']] if r else 'Not covered'
    d['strong']=d['tier']>=2
print('mismatches',bad)
key=lambda d:(not d['strong'],-(d['best']['s2']+d['best']['c2']),-(d['best']['gf']+d['best']['ga']))
now=sorted([d for d in rows if d['tier'] and not d['prov']],key=key); prov=sorted([d for d in rows if d['tier'] and d['prov']],key=key)
for i,d in enumerate(now): d['rank']=i+1
con,fx,teams=C.load('football.db')
def ven(name_id,season,ko,home):
    s=fx[(fx.season==season)&(fx.ko<ko)&fx.ft_home.notna()&fx.status.isin(C.FIN)&(fx.is_cup==0)]
    g=s[(s.home_id if home else s.away_id)==name_id].sort_values('ko').tail(5)
    return [dict(gf=int(x.ft_home if home else x.ft_away),ga=int(x.ft_away if home else x.ft_home)) for x in g.itertuples()]
def rl(b): return f"{b['att']} scored 2+ in {b['s2']} of 5 ({b['gf']} goals)  v  {b['dfn']} let in 2+ in {b['c2']} of 5 ({b['ga']} goals)"
def band(d): return f"V4.1 {d['band']}"+(f", rank {rk[d['fid']]} of {len(rk)} in the full run" if d['fid'] in rk else '')
def card(d):
    b=d['best']; x=fx[fx.fixture_id==d['fid']].iloc[0]; o=[z for z in d['routes'] if z is not b][0]; k={d['home']:d['hk'],d['away']:d['ak']}
    risk=[]
    for n in (d['home'],d['away']):
        if k[n]['cs']>=2: risk.append(f"{n} kept {k[n]['cs']} clean sheets")
    if o['s2']<=1: risk.append(f"{o['att']} scored 2+ in {'none' if o['s2']==0 else '1'} of 5")
    if d['band']=='Not picked': risk.append('V4.1 did not pick it for Over 2.5')
    c=O.OneCard(dict(rank=d['rank'],fixture=f"{d['home']} v {d['away']}",comp=d['comp'],kickoff=d['ko'].strftime('%a %d %b %H:%M'),home=d['home'],away=d['away'],hr=d['hr'],ar=d['ar'],
      hv5=ven(x.home_id,x.season,x.ko,True),av5=ven(x.away_id,x.season,x.ko,False),lane='OVER' if d['strong'] else 'UNDER',
      verdict=('STRONG' if d['strong'] else 'SOLID')+f"  ·  {b['s2']} of 5  v  {b['c2']} of 5",verdict_note=band(d),why=rl(b),risk='; '.join(risk) or 'none flagged in the counts')); c.height=82.5*mm; return c
P=C.P
def tab(ds,rank=True):
    t=[["#","Kick-off","Fixture","League","Scoring a lot","Conceding a lot","V4.1"]]
    for d in ds:
        b=d['best']; t.append([str(d['rank']) if rank else '',d['ko'].strftime('%a %d %H:%M'),f"{d['home']} v {d['away']}",d['comp'],f"{b['att']}: 2+ in {b['s2']} of 5, {b['gf']} goals",f"{b['dfn']}: 2+ in {b['c2']} of 5, {b['ga']} goals",d['band']])
    T=Table([[P(x,'smb' if i==0 else 'sm') for x in r] for i,r in enumerate(t)],colWidths=[8*mm,20*mm,42*mm,28*mm,35*mm,35*mm,18*mm],repeatRows=1)
    st=[("BACKGROUND",(0,0),(-1,-1),C.CARD),("LINEBELOW",(0,0),(-1,-1),.4,C.LINE),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3)]
    for i,d in enumerate(ds): st.append(("LINEBEFORE",(0,i+1),(0,i+1),2.5,C.GREEN if d['strong'] else C.AMBER))
    T.setStyle(TableStyle(st)); return T
full=[d for d in rows if d['hk']['n']==5 and d['ak']['n']==5]
vol=[]
for d in full:
    x=max(d['routes'],key=lambda x:x['gf']+x['ga'])
    if not d['tier'] and x['gf']+x['ga']>=21 and not d['prov']: vol.append((d,x))
W="Mon 28 Dec 2026 to Sun 3 Jan 2027"
el=[P("Hot attacks v leaky defences","h1"),Spacer(1,2*mm),P(f"UK and Portugal  ·  {W}  ·  {len(rows)} fixtures checked  ·  results in to Sun 27 Dec","mut"),Spacer(1,3*mm),
 P("STRONG (green): one side scored 2+ in 4 or 5 of its last 5 league games, and the opponent let in 2+ in 3 or more. Fixtures like this went over 2.5 in 845 of 1,398."),Spacer(1,1*mm),
 P("SOLID (amber): the same test at 3 of 5 for the attack. Over 2.5 landed in 1,272 of 2,286. Every fixture: 9,422 of 17,503."),Spacer(1,1*mm),
 P("Record covers your 14 leagues, 2023-24 to 27 Dec 2026, league games where both sides had 5 played. No prices used.","mut"),Spacer(1,4*mm)]
import itertools
for day,g in itertools.groupby(sorted(now,key=lambda d:(d['ko'].date(),d['rank'])),key=lambda d:d['ko'].strftime('%A %d %B')):
    g=list(g); el+=[P(f"{day}: {len(g)}","h2"),Spacer(1,1.5*mm),tab(g),Spacer(1,4*mm)]
el.append(PageBreak())
order=list(C.ORDER)+['Scottish Championship','Scottish League One','Scottish League Two']
for lg in sorted({d['comp'] for d in now},key=order.index):
    for i,d in enumerate([d for d in now if d['comp']==lg]): el+=[KeepTogether(([P(lg,"h2"),Spacer(1,1*mm)] if i==0 else [])+[card(d)]),Spacer(1,3*mm)]
el+=[PageBreak(),P("Watch only: these sides play again first","h2"),Spacer(1,1.5*mm),P("At least one side has a game between now and this one, so the counts will move. Re-run Thursday morning before picking any of these."),Spacer(1,2*mm),tab(prov,False),Spacer(1,3*mm),
 P("High goal totals that missed the test","h2"),Spacer(1,1.5*mm),P("Attack goals plus opponent goals let in reach 21 or more, but the 2+ counts are not steady enough on both sides."),Spacer(1,2*mm)]
for d,x in sorted(vol,key=lambda z:z[0]['ko']): el+=[P(f"{d['ko']:%a %d %H:%M}  ·  {d['home']} v {d['away']}  ·  {d['comp']}  ·  {rl(x)}  ·  V4.1 {d['band']}","sm"),Spacer(1,.3*mm)]
def bg(cv,doc):
    cv.setFillColor(C.BG);cv.rect(0,0,A4[0],A4[1],fill=1,stroke=0);cv.setFillColor(C.MUTED);cv.setFont("DV",7);cv.drawString(12*mm,8*mm,f"Football Intelligence  ·  hot attacks v leaky defences  ·  {W}");cv.drawRightString(A4[0]-12*mm,8*mm,f"page {doc.page}")
os.makedirs('reports/range/2026-12-28',exist_ok=True)
out='reports/range/2026-12-28/hot_attacks_v_leaky_defences.pdf'
SimpleDocTemplate(out,pagesize=A4,leftMargin=12*mm,rightMargin=12*mm,topMargin=12*mm,bottomMargin=14*mm,title="Hot attacks v leaky defences").build(el,onFirstPage=bg,onLaterPages=bg)
with open(out.replace('.pdf','.csv'),'w',newline='') as f:
    w=csv.writer(f);w.writerow('rank,status,provisional,fixture_id,kickoff_uk,competition,home,away,attack,scored2_of5,goals_scored,defence,let_in2_of5,goals_let_in,v41_band'.split(','))
    for d in now+prov: b=d['best'];w.writerow([d.get('rank',''),'STRONG' if d['strong'] else 'SOLID',d['prov'],d['fid'],d['ko'].isoformat(),d['comp'],d['home'],d['away'],b['att'],b['s2'],b['gf'],b['dfn'],b['c2'],b['ga'],d['band']])
print(len(now),sum(d['strong'] for d in now),len(prov),sum(d['strong'] for d in prov),len(vol))
for d in now+prov: print(d.get('rank'),'S' if d['strong'] else '-',d['ko'].strftime('%a %d %H:%M'),d['home'],'v',d['away'],d['band'],rk.get(d['fid']),round(d['v']['p'],3) if d['v'] else '')
print('V41 UK/PT sel, not prov:',[(rk[d['fid']],d['home'],d['away'],d['band'],d['tier'],d['ko'].strftime('%a %d')) for d in sorted(rows,key=lambda d:rk.get(d['fid'],99)) if d['fid'] in rk and not d['prov']])
print([(d['home'],d['away'],d['ko'].strftime('%a %d %H:%M'),d['band']) for d,x in vol])
