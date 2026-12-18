from pathlib import Path
import pandas as pd,numpy as np
from scipy.stats import t as student
import itertools
root=Path(__file__).parent
def load(p):return pd.concat([pd.read_csv(root/f'{p}{k}.csv') for k in range(2)],ignore_index=True)
x=load('check')
actions='HDSIXY'
def key(a,b):
    send=dict(zip(actions,'HDSSDH'))
    return ('S' if b in 'IXY' else send[a])+('S' if a in 'IXY' else send[b])
def ci(d):
    m=d.mean();r=student.ppf(.975,len(d)-1)*d.sem()
    return '%.3f [%.3f,%.3f]'%(m,m-r,m+r)
out=[]
for pre,rule,start in [('part','avoid',10001),('repeat','rule',51001)]:
    v=load(pre);v=v[(v[rule]==0)&(v.seed>=start)&(~v.policy.str.contains('I'))].set_index(['seed','policy']).sort_index()
    for h in (200,300,450,600):
        y=x[(x.t==h)&x.seed.between(start,start+99)].set_index(['seed','policy']).sort_index()
        assert len(y)==900 and y.index.is_unique
        if h==300:
            assert y.index.equals(v.index)
            err=(v[['e1','e2']]-y[['e1','e2']]).abs().max().max()
            print('max error',err);assert err<1e-7
        e=y.unstack()
        w={a+b:(e.e1[key(a,b)]+e.e2[key(b,a)])/2 for a,b in itertools.product(actions,repeat=2)}
        u={k:d.mean() for k,d in w.items()}
        for k,m in u.items():out.append((pre,h,*k,key(*k),m))
        print(pre,h,'I-D vs D',ci(w['ID']-w['DD']),'X-D vs H',ci(w['XH']-w['DH']),'X-I vs D',ci(w['XD']-w['ID']),'D-S vs D',ci(w['DD']-w['SD']),'min pair',min(y.e1+y.e2))
        for A in ('HDS','HDSI','HDSIX','HDSIXY'):
            best=lambda a,b:u[a+b]>=max(u[c+b] for c in A)-1e-8
            print(A,' '.join(a+b for a in A for b in A if best(a,b) and best(b,a)))
pd.DataFrame(out,columns=['sample','time','row','column','equivalent','payoff']).to_csv(root/'payoffs.csv',index=False)
