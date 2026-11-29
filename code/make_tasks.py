from pathlib import Path
import itertools,numpy as np,pandas as pd
ROOT=Path(__file__).resolve().parents[1]
FIELDS=['interval','R','initialSeparation','reportWidth','deceptionProbability','negativeReports']
VALS=[[2,10,30],[25,60,100],[20,50,80],[0,10,25],[0,.5,1],[0,1]]
COLS=['task','candidate','seed']+FIELDS+['strategy','stock','T','positivePriority','reportLifetime','observationMemory']
def write(stage,rows):
 d=pd.DataFrame(rows,columns=COLS);d.to_csv(ROOT/'data'/f'{stage}_tasks.csv',index=False)
 for k in range(3):d.iloc[k::3].to_csv(ROOT/'data'/f'{stage}_tasks_{k}.csv',index=False)
 return d
if __name__=='__main__':
 rows=[];grid=list(itertools.product(*VALS));pd.DataFrame(grid,columns=FIELDS).assign(candidate=np.arange(1,len(grid)+1)).to_csv(ROOT/'data/grid.csv',index=False)
 for i,config in enumerate(grid,1):
  for seed in range(1,13):rows.append([len(rows)+1,i,seed,*config,5,60,1500,1,60,30])
 write('training',rows)
