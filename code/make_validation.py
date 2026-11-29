from make_tasks import *
r=ROOT/'data';d=pd.read_csv(r/'training_results.csv');g=pd.read_csv(r/'grid.csv');means=d.groupby('candidate').mean(numeric_only=True)
honest=g.loc[g.deceptionProbability.eq(0),'candidate']
choices={'food300':int(means.J300.idxmax()),'honest_food300':int(means.loc[honest].J300.idxmax()),'early_collection':int(means.AUC300.idxmax()),'fast90':int(means.t90.idxmin())}
rows=[];meta=[];cid=0
for label,selected in choices.items():
 config=g.set_index('candidate').loc[selected,FIELDS].tolist()
 for st,typ in [(5,'selected'),(1,'silent_same'),(2,'honest_same')]:
  cid+=1;meta.append([cid,label+'_'+typ,selected,*config,st])
  for seed in range(10001,10101):rows.append([len(rows)+1,cid,seed,*config,st,60,1500,1,60,30])
for st,label in enumerate(['Silent','HH','HD','DH','DD'],1):
 cid+=1;config=[10,60,50,0,1,1];meta.append([cid,'baseline_'+label,0,*config,st])
 for seed in range(10001,10101):rows.append([len(rows)+1,cid,seed,*config,st,60,1500,1,60,30])
d=write('validation',rows)
for k in range(3):d.iloc[k::3].to_csv(r/f'validation_tasks_{k}.csv',index=False)
pd.DataFrame(meta,columns=['candidate','label','trainingCandidate']+FIELDS+['strategy']).to_csv(r/'validation_design.csv',index=False)
import json
(r/'selections.json').write_text(json.dumps(choices,indent=2));print(choices)
