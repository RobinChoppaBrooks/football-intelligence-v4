import sys,os; sys.path.insert(0,'/home/claude/football-intelligence-v4')
import pandas as pd, collections, json, pickle
import castles as C
con,fx,teams=C.load('/home/claude/football-intelligence-v4/football.db')
UK=[39,40,41,42,43,50,51,179,94]; EXTRA=[180,183,184]
NM={**C.COMPS,180:'Scottish Championship',183:'Scottish League One',184:'Scottish League Two'}
rows=[]
s=pd.Timestamp('2026-12-28',tz='Europe/London');e=pd.Timestamp('2027-01-04',tz='Europe/London')
up=fx[(fx.ko>=s)&(fx.ko<e)&fx.league_id.isin(UK+EXTRA+[96,45,48,181,185])]
print(up.groupby(['league_id','status']).size())
up=up[up.status=='NS'].sort_values('ko')
# every NS fixture for the club in any competition in db, for provisional flag
allup=fx[(fx.ko>=s)&(fx.ko<e)&(fx.status=='NS')]
for r in up.itertuples():
    h=C.last5(fx,r.home_id,r.season,r.ko);a=C.last5(fx,r.away_id,r.season,r.ko)
    prov=bool(((allup.ko<r.ko)&(allup.home_id.isin([r.home_id,r.away_id])|allup.away_id.isin([r.home_id,r.away_id]))).any())
    rows.append(dict(fid=r.fixture_id,lid=r.league_id,comp=NM[r.league_id],ko=r.ko.tz_convert('Europe/London'),home=teams[r.home_id],away=teams[r.away_id],hr=h,ar=a,prov=prov,hk=C.counts(h),ak=C.counts(a)))
def routes(d):
    o=[]
    for at,ak,ar,df,dk,dr in ((d['home'],d['hk'],d['hr'],d['away'],d['ak'],d['ar']),(d['away'],d['ak'],d['ar'],d['home'],d['hk'],d['hr'])):
        o.append(dict(att=at,dfn=df,s2=ak['s2'],gf=sum(g['gf'] for g in ar),c2=dk['c2'],ga=sum(g['ga'] for g in dr),n=min(ak['n'],dk['n'])))
    return o
def tier(x):
    if x['n']<5: return 0
    if x['s2']>=4 and x['c2']>=4: return 3
    if x['s2']>=4 and x['c2']>=3: return 2
    if x['s2']>=3 and x['c2']>=3: return 1
    return 0
for d in rows:
    d['routes']=routes(d); d['tier']=max(map(tier,d['routes'])); d['best']=max(d['routes'],key=lambda x:(tier(x),x['s2']+x['c2'],x['gf']+x['ga'])); d['both']=all(tier(x)>=1 for x in d['routes'])
pickle.dump(rows,open('/tmp/mismatch_rows.pkl','wb'))
print(len(rows),collections.Counter((d['prov'],d['tier']) for d in rows))
for d in sorted(rows,key=lambda d:(d['prov'],-d['tier'],-(d['best']['s2']+d['best']['c2']),-(d['best']['gf']+d['best']['ga']))):
    b=d['best']
    if d['tier']: print(d['tier'],'BOTH' if d['both'] else '','PROV' if d['prov'] else '',d['comp'],d['ko'].strftime('%a %d %H:%M'),d['home'],'v',d['away'],'|',b['att'],b['s2'],b['gf'],'->',b['dfn'],b['c2'],b['ga'],'| cs',d['hk']['cs'],d['ak']['cs'],'|',' '.join(f"{g['gf']}-{g['ga']}" for g in d['hr']),'/',' '.join(f"{g['gf']}-{g['ga']}" for g in d['ar']))
print('thin',[(d['comp'],d['home'],d['away']) for d in rows if d['hk']['n']<5 or d['ak']['n']<5])
# history
f=fx[fx.league_id.isin([l for l in C.COMPS])&(fx.is_cup==0)&fx.ft_home.notna()&fx.status.isin(C.FIN)&(fx.season>=2023)].sort_values('ko')
hist=collections.defaultdict(lambda:collections.deque(maxlen=5)); res=collections.defaultdict(lambda:[0,0,0,0])
for r in f.itertuples():
    H,A=hist[(r.home_id,r.season)],hist[(r.away_id,r.season)]
    if len(H)==5 and len(A)==5:
        t=0
        for P,Q in ((H,A),(A,H)):
            x=dict(s2=sum(g[0]>=2 for g in P),c2=sum(g[1]>=2 for g in Q),n=5);t=max(t,tier(x))
        g=r.ft_home+r.ft_away
        for k in (('all',),('tier',t),('tier',t,int(r.season)),('all',int(r.season))):
            v=res[k];v[0]+=1;v[1]+=g>=2;v[2]+=g>=3;v[3]+=(r.ft_home>0 and r.ft_away>0)
    H.append((r.ft_home,r.ft_away));A.append((r.ft_away,r.ft_home))
print('n, o1.5, o2.5, btts')
for k in sorted(res,key=str): print(k,[int(z) for z in res[k]])
