"""Verify sufficient inequalities for all mixed equilibria from paired world data."""
from itertools import product
from statistics import mean,stdev
from pathlib import Path
import csv,sys
root=Path(__file__).resolve().parent
A='HDSIXY'
def read(prefix):
    d={}
    for i in range(2):
        with open(root/f'{prefix}{i}.csv') as f:
            for row in csv.DictReader(f):
                key=int(row['seed']),int(row['t']),row['policy']
                assert key not in d
                d[key]=float(row['e1']),float(row['e2'])
    return d
def base(p):
    a,b=p
    send=dict(zip(A,'HDSSDH'))
    return ('S' if b in 'IXY' else send[a])+('S' if a in 'IXY' else send[b])
def stats(x):
    m=mean(x);r=1.9842169515086827*stdev(x)/10 # pointwise 95% t, 99 df
    return m,m-r,m+r
orig=read('check')
direct='--direct' in sys.argv
if direct:
    data=read('direct')
    assert len(data)==28800
    err=max(abs(e-orig[s,t,base(p)][i]) for (s,t,p),v in data.items() for i,e in enumerate(v))
    print('maximum absolute difference from archived paths at four deadlines',err)
    assert err<1e-8
def get(s,t,p):return data[s,t,p] if direct else orig[s,t,base(p)]
with open(root/'payoffs.csv') as f:
    published={(sample,int(time),a+b):float(value) for sample,time,a,b,_,value in list(csv.reader(f))[1:]}
assert len(published)==288
rows=[]
for name,start in [('original',10001),('fresh',51001)]:
    for t in [200,300,450,600]:
        w={p:[(get(s,t,p)[0]+get(s,t,p[::-1])[1])/2 for s in range(start,start+100)] for p in map(''.join,product(A,repeat=2))}
        def diff(p,q):return stats([a-b for a,b in zip(w[p],w[q])])
        u={p:mean(x) for p,x in w.items()}
        for p in u:
            assert abs(u[p]-published['part' if start==10001 else 'repeat',t,p])<1e-8
        best=lambda p:u[p]>=max(u[a+p[1]] for a in A)-1e-8
        assert {p for p in u if best(p) and best(p[::-1])}=={a+b for a,b in product('IXY',repeat=2)}
        for a in A:assert abs(u[a+'I']-u['II'])<1e-8
        for a,b in product('IXY',repeat=2):assert abs(u[a+b]-u['II'])<1e-8
        print(name,t)
        # Exclude listening independently of the ranking in column Y.
        for b in 'HDS':
            assert all(u['X'+b]>u[a+b]+1e-8 for a in 'HSIY')
        for b in 'DX':
            assert all(u['X'+b]>u[a+b]+1e-8 for a in 'HDS')
        if t==600:
            for b in 'HDS':
                assert abs(u['Y'+b]+u[b+'Y']-360)<1e-8
                print('Y-I vs',b,'%.2f [%.2f, %.2f]'%(diff('Y'+b,'I'+b)))
                print('X-Y vs',b,'%.2f [%.2f, %.2f]'%(diff('X'+b,'Y'+b)))

        for choices,opponents in [('HSIY','HDS'),('HDS','DX'),('HDS','XY')]:
            vals=[]
            for a,b in product(choices,opponents):
                z=diff('X'+b,a+b)
                assert z[0]>1e-8
                rows.append([name,t,choices,opponents,a,b,*z])
                vals.append((z,a,b))
            print(' minimum',min(vals))
        for p,q in [('DH','IH'),('XD','DD'),('XX','DX'),('XY','DY'),('XS','IS')]:
            print(p,q,'%.2f [%.2f, %.2f]'%diff(p,q))
        print('SY %.2f [%.2f, %.2f]'%stats(w['SY']))
with open(root/'margins.csv','w') as f:
    wr=csv.writer(f);wr.writerow(['sample','T','alternative_set','opponent_set','alternative','opponent','X_minus_alternative','low','high']);wr.writerows(rows)
