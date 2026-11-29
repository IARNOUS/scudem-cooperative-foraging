from make_tasks import *
rows=[];meta=[];cid=0
base=[10,60,50,0,0,1]
def add(group,config,strategy=5,seeds=range(20001,20041),stock=60,priority=1,lifetime=60,memory=30):
 global cid
 cid+=1;meta.append([cid,group,*config,strategy,stock,priority,lifetime,memory])
 for seed in seeds:rows.append([len(rows)+1,cid,seed,*config,strategy,stock,1500,priority,lifetime,memory])
for dist,p in itertools.product([0,20,50,80,100],[0,.25,.5,.75,1]):
 x=base.copy();x[2]=dist;x[4]=p;add('distance_accuracy',x)
for interval,width,p in itertools.product([2,10,30],[0,10,25],[0,1]):
 x=base.copy();x[0]=interval;x[3]=width;x[4]=p;add('communication_detail',x)
for reach,p in itertools.product([25,60,100],[0,.5,1]):
 x=base.copy();x[1]=reach;x[4]=p;add('reach_accuracy',x)
for stock,st in itertools.product([15,60,180],[1,2,3,4,5]):
 x=base.copy();x[4]=1;add('food_robustness',x,st,range(30001,30021),stock=stock)
for priority,st in itertools.product([0,1],[1,2,3,4,5]):
 x=base.copy();x[4]=1;add('policy_robustness',x,st,range(31001,31031),priority=priority)
for lifetime,p in itertools.product([20,60,180],[0,1]):
 x=base.copy();x[4]=p;add('memory_robustness',x,seeds=range(32001,32031),lifetime=lifetime)
d=write('questions',rows)
# Interleave to distribute expensive frequent communication evenly.
for k in range(3):d.iloc[k::3].to_csv(ROOT/'data'/f'questions_tasks_{k}.csv',index=False)
pd.DataFrame(meta,columns=['candidate','group']+FIELDS+['strategy','stock','positivePriority','reportLifetime','observationMemory']).to_csv(ROOT/'data/question_design.csv',index=False)
