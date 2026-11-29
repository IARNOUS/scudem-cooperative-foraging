from pathlib import Path
import json, numpy as np, pandas as pd
from scipy.stats import t
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'data';F=ROOT/'figures'
FIELDS=['interval','R','initialSeparation','reportWidth','deceptionProbability','negativeReports']
LABELS=['Communication interval','Communication reach','Initial separation','Report width','Deception probability','Negative reports']
plt.rcParams.update({'figure.figsize':(8,6),'figure.dpi':150,'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.titleweight':'bold','axes.labelcolor':'#253c34','text.color':'#253c34','axes.prop_cycle':plt.cycler(color=['#21634d','#e2a137','#477da5','#9f5b75','#7c827b'])})
def save(name):
 plt.tight_layout(pad=1.5,rect=(0,.13 if plt.gcf().texts else .03,1,.96));plt.savefig(F/f'{name}.png',dpi=150);plt.savefig(F/f'{name}.pdf');plt.close()
def stat(x):
 a=np.asarray(x);a=a[np.isfinite(a)];n=len(a);
 if n==0:return {'n':0,'mean':float('nan'),'se':float('nan'),'lo':float('nan'),'hi':float('nan')}
 m=float(a.mean());se=float(a.std(ddof=1)/np.sqrt(n)) if n>1 else 0;ci=t.ppf(.975,n-1)*se if n>1 else 0
 return {'n':n,'mean':m,'se':se,'lo':m-ci,'hi':m+ci}
def summarize(d,keys,metrics):
 rows=[]
 for k,g in d.groupby(keys):
  if not isinstance(k,tuple):k=(k,)
  for met in metrics:rows.append(dict(zip(keys,k))|{'metric':met}|stat(g[met]))
 return pd.DataFrame(rows)
def merged(stage,design):
 return pd.read_csv(D/f'{stage}_results.csv').merge(pd.read_csv(D/design),on='candidate',validate='many_to_one')
tr=merged('training','grid.csv');va=merged('validation','validation_design.csv');qu=merged('questions','question_design.csv')
assert len(tr)==5832 and tr[['candidate','seed']].duplicated().sum()==0
assert set(tr.seed).isdisjoint(set(va.seed)) and set(tr.seed).isdisjoint(set(qu.seed))
assert (tr.conservation<1e-6).all() and (va.conservation<1e-6).all() and (qu.conservation<1e-6).all()
for d in [tr,va,qu]:
 assert (d.J150<=d.J300+1e-7).all() and (d.J300<=d.J600+1e-7).all() and (d.J600<=d.J1500+1e-7).all()
 assert (d.J1500<=360+1e-6).all() if d is not qu else (d.J1500<=6*d.stock+1e-6).all()
 assert np.allclose(d.E1_300+d.E2_300,d.J300)
vs=summarize(va,['label'],['J150','J300','J600','J1500','AUC300','t90','E1_300','E2_300','accuracy','reports','meanDistance','contactFraction']);vs.to_csv(D/'validation_summary.csv',index=False)
qs=summarize(qu,['candidate','group'],['J300','J1500','accuracy','reports','meanDistance','contactFraction','t90']);qs.to_csv(D/'question_summary.csv',index=False)
# Paired validation comparisons, each using exactly the same world seeds.
pairs=[]
for label in ['food300','honest_food300','early_collection','fast90']:
 for control in ['silent_same','honest_same']:
  for metric in ['J300','AUC300','t90','J1500']:
   a=va[va.label.eq(label+'_selected')].set_index('seed')[metric];b=va[va.label.eq(label+'_'+control)].set_index('seed')[metric]
   pairs.append({'selection':label,'control':control,'metric':metric}|stat(a-b))
pd.DataFrame(pairs).to_csv(D/'paired_validation.csv',index=False)
# Sensitivity across a uniformly weighted finite factorial, bootstrap worlds.
mu=tr.groupby('candidate').J300.mean();grand=mu.mean();totalvar=np.var(mu);rng=np.random.default_rng(4501);boot=rng.integers(0,12,(2000,12));sens=[];effects={};mainvarsum=0
for field,label in zip(FIELDS,LABELS):
 a=tr.groupby([field,'seed']).J300.mean().unstack('seed').sort_index();level=a.mean(axis=1).values;effects[field]=dict(zip(map(str,a.index),map(float,level)))
 b=a.values[:,boot].mean(axis=2);ranges=np.ptp(b,axis=0);mv=np.var(level);mainvarsum+=mv
 sens.append({'field':field,'label':label,'range':np.ptp(level),'lo':np.quantile(ranges,.025),'hi':np.quantile(ranges,.975),'variance_fraction':mv/totalvar})
sens=pd.DataFrame(sens).sort_values('range',ascending=False);sens.to_csv(D/'sensitivity.csv',index=False)
(F/'effects.json').write_text(json.dumps(effects,indent=2))
fig,ax=plt.subplots();a=sens.iloc[::-1];ax.barh(a.label,a['range'],color='#21634d');ax.errorbar(a['range'],a.label,xerr=[a['range']-a.lo,a.hi-a['range']],fmt='none',ecolor='#172d25',capsize=4);ax.set_xlabel('Range of conditional mean food at T = 300');ax.set_title('Which parameter changes food collection most?');fig.text(.5,.01,'Full factorial; 12 matched worlds; world-bootstrap 95% intervals.\nRanking depends on the specified parameter ranges.',ha='center',fontsize=9);fig.subplots_adjust(bottom=.2);save('03_sensitivity')
# Independent validation at selected settings, same geometry controls.
labels=['food300_selected','food300_silent_same','food300_honest_same','honest_food300_selected'];names=['Food-selected','Silent, same\nsettings','HH, same\nsettings','Honesty-selected']
a=vs[vs.metric.eq('J300')].set_index('label').loc[labels];fig,ax=plt.subplots();ax.bar(names,a['mean'],color=['#21634d','#7c827b','#e2a137','#477da5']);ax.errorbar(range(len(a)),a['mean'],yerr=a.hi-a['mean'],fmt='none',ecolor='black',capsize=5);ax.set_ylim(0,380);ax.axhline(360,color='gray',ls='--');ax.set_ylabel('Combined food at T = 300');ax.set_title('Fresh worlds test the selected configurations');fig.text(.5,.015,'100 validation worlds; bars show means with 95% t intervals.\nOnly the middle two bars share all settings with Food-selected.',ha='center',fontsize=9);save('01_validation')
fig,ax=plt.subplots();
for label in ['baseline_Silent','baseline_HH','baseline_HD','baseline_DH','baseline_DD']:
 a=vs[vs.label.eq(label)].set_index('metric').loc[['J150','J300','J600','J1500']];ax.errorbar([150,300,600,1500],a['mean'],yerr=a.hi-a['mean'],marker='o',capsize=3,label=label.replace('baseline_',''))
ax.axhline(360,color='gray',ls='--',label='Initial food = 360');ax.set_xlabel('Time (model units)');ax.set_ylabel('Mean combined food');ax.set_title('Finite food limits the long-run distinction');ax.legend();save('02_horizon')
def heat(group,x,y,name,title,xlabel,ylabel,filterfun=None):
 d=qu[qu.group.eq(group)];d=d if filterfun is None else filterfun(d);a=d.groupby([y,x]).J300.mean().unstack(x);fig,ax=plt.subplots();im=ax.imshow(a,cmap='YlGn',aspect='auto',vmin=min(a.min()),vmax=max(a.max()));ax.set_xticks(range(len(a.columns)),a.columns);ax.set_yticks(range(len(a.index)),a.index);ax.set_xlabel(xlabel);ax.set_ylabel(ylabel);ax.set_title(title)
 for i in range(a.shape[0]):
  for j in range(a.shape[1]):ax.text(j,i,f'{a.iloc[i,j]:.1f}',ha='center',va='center',color='black',bbox=dict(facecolor='white',alpha=.65,edgecolor='none',pad=2))
 fig.colorbar(im,ax=ax,label='Mean combined food at T = 300');save(name)
heat('distance_accuracy','deceptionProbability','initialSeparation','05_distance_accuracy','Initial distance and deception act together','Intended deception probability','Initial separation (model units)')
heat('reach_accuracy','deceptionProbability','R','06_reach_accuracy','Communication reach changes exposure to reports','Intended deception probability','Communication reach (model units)')
fig,axes=plt.subplots(1,2,sharey=True);d=qu[qu.group.eq('communication_detail')];lo=d.groupby(['deceptionProbability','interval','reportWidth']).J300.mean().min();hi=d.groupby(['deceptionProbability','interval','reportWidth']).J300.mean().max()
for ax,p in zip(axes,[0,1]):
 a=d[d.deceptionProbability.eq(p)].groupby(['interval','reportWidth']).J300.mean().unstack();im=ax.imshow(a,cmap='YlGn',vmin=lo,vmax=hi,aspect='auto');ax.set_xticks(range(3),['Exact','10','25']);ax.set_yticks(range(3),a.index);ax.set_xlabel('Report width');ax.set_title('Honest' if p==0 else 'Deceptive')
 for i in range(3):
  for j in range(3):ax.text(j,i,f'{a.iloc[i,j]:.1f}',ha='center',va='center',fontsize=9,bbox=dict(facecolor='white',alpha=.7,edgecolor='none',pad=1))
axes[0].set_ylabel('Communication interval');fig.suptitle('Communication frequency and detail');fig.text(.5,.015,'Cell values: mean food at T = 300, 40 matched worlds per cell.\nSmaller interval means more opportunities; width 0 means exact location.',ha='center',fontsize=9);save('04_communication_detail')
fig,axes=plt.subplots(2,1,sharex=True);d=qu[qu.group.eq('distance_accuracy') & qu.initialSeparation.eq(50)]
for ax,metric,ylabel in zip(axes,['accuracy','J300'],['Mean realized accuracy','Mean combined food']):
 a=summarize(d,['deceptionProbability'],[metric]);ax.errorbar(a.deceptionProbability,a['mean'],yerr=a.hi-a['mean'],marker='o',capsize=4);ax.set_ylabel(ylabel)
axes[0].set_ylim(0,1.05);axes[0].set_title('Intent to deceive is not the same as inaccuracy');axes[1].set_xlabel('Intended deception probability');save('07_accuracy')
# Negative reports are not a separate mechanism from lie type in this model.
a=tr.groupby(['deceptionProbability','negativeReports','seed']).J300.mean().unstack('negativeReports');a['difference']=a[1]-a[0];a.reset_index().to_csv(D/'negative_report_contrasts.csv',index=False)
fig,ax=plt.subplots();v=summarize(a.reset_index(),['deceptionProbability'],['difference']);ax.errorbar(v.deceptionProbability,v['mean'],yerr=v.hi-v['mean'],marker='o',capsize=5);ax.axhline(0,color='gray',ls='--');ax.set_xlabel('Intended deception probability');ax.set_ylabel('Food change: negative reports on minus off');ax.set_title('Reports of absence can change the outcome');fig.text(.5,.015,'Factorial average, 12 worlds; exploratory 95% t intervals.\nTurning absence reports off also removes the false-negative lie option.',ha='center',fontsize=9);save('10_negative_reports')
# Robustness contrasts.
rob=[]
for group,field in [('food_robustness','stock'),('policy_robustness','positivePriority'),('memory_robustness','reportLifetime')]:
 d=qu[qu.group.eq(group)]
 for val,g in d.groupby(field):
  if group=='memory_robustness':a=g[g.deceptionProbability.eq(0)].set_index('seed').J300;b=g[g.deceptionProbability.eq(1)].set_index('seed').J300
  else:a=g[g.strategy.eq(2)].set_index('seed').J300;b=g[g.strategy.eq(5)].set_index('seed').J300
  rob.append({'group':group,'value':val}|stat(a-b))
rob=pd.DataFrame(rob);rob.to_csv(D/'robustness_contrasts.csv',index=False)
fig,axes=plt.subplots(3,1,figsize=(8,6));
for ax,group,title in zip(axes,['food_robustness','policy_robustness','memory_robustness'],['Food per stocked site','Prefer positive reports (0 = nearest eligible site)','Lifetime of unverified reports']):
 a=rob[rob.group.eq(group)];ax.errorbar(range(len(a)),a['mean'],yerr=a.hi-a['mean'],fmt='o',capsize=4);ax.set_xticks(range(len(a)),a.value.astype(int));ax.axhline(0,color='gray',ls='--');ax.set_xlabel(title);ax.set_ylabel('HH − DD food')
fig.suptitle('Strategy rankings depend on model assumptions');save('08_robustness')
# Game-theoretic individual incentives, fixed baseline configuration only.
b=va[va.label.str.startswith('baseline_')];pay={x:b[b.label.eq('baseline_'+x)][['E1_300','E2_300']].mean().tolist() for x in ['HH','HD','DH','DD']};incent=[]
for agent,col,pair in [(1,'E1_300',('DH','HH')),(1,'E1_300',('DD','HD')),(2,'E2_300',('HD','HH')),(2,'E2_300',('DD','DH'))]:
 a=b[b.label.eq('baseline_'+pair[0])].set_index('seed')[col];c=b[b.label.eq('baseline_'+pair[1])].set_index('seed')[col];incent.append({'agent':agent,'contrast':pair[0]+' minus '+pair[1]}|stat(a-c))
pd.DataFrame(incent).to_csv(D/'deception_incentives.csv',index=False)
fig,ax=plt.subplots();mat=np.array([[sum(pay['HH']),sum(pay['HD'])],[sum(pay['DH']),sum(pay['DD'])]]);im=ax.imshow(mat,cmap='YlGn');ax.set_xticks([0,1],['Honest','Deceptive']);ax.set_yticks([0,1],['Honest','Deceptive']);ax.set_xlabel('Monkey 2');ax.set_ylabel('Monkey 1');ax.set_title('Individual food payoffs at T = 300')
for i,row in enumerate([['HH','HD'],['DH','DD']]):
 for j,key in enumerate(row):ax.text(j,i,f'{key}\n({pay[key][0]:.1f}, {pay[key][1]:.1f})',ha='center',va='center',fontsize=16,bbox=dict(facecolor='white',alpha=.8,edgecolor='none'))
fig.colorbar(im,ax=ax,label='Combined food');save('09_payoffs')
# Search profile, all configurations have equal training replication.
ranks=tr.groupby('candidate').J300.agg(['mean','std']).sort_values('mean',ascending=False).head(15);fig,ax=plt.subplots();ax.errorbar(range(1,16),ranks['mean'],yerr=ranks['std']/np.sqrt(12),fmt='o',capsize=3);ax.set_xlabel('Rank among 486 tested configurations');ax.set_ylabel('Mean training food ± standard error');ax.set_title('A leading grid point is not a proven global optimum');fig.text(.5,.015,'Ranking uses 12 training worlds. Nearby ranks are highly uncertain;\nindependent validation is reported separately.',ha='center',fontsize=9);save('11_search')
# Fast collection: time to 90% food; no successful-only filtering.
a=vs[vs.metric.eq('t90')].set_index('label').loc[['fast90_selected','fast90_silent_same','fast90_honest_same']];fig,ax=plt.subplots();ax.bar(['Speed-selected','Silent, same settings','HH, same settings'],a['mean']);ax.errorbar(range(3),a['mean'],yerr=a.hi-a['mean'],fmt='none',ecolor='black',capsize=5);ax.set_ylabel('Time to collect 90% of initial food');ax.set_title('Collection time distinguishes long-run ties');save('12_collection_time')
# Controlled endpoint contrasts and difference-in-differences preserve seed pairing.
contrasts=[]
for group,field in [('distance_accuracy','initialSeparation'),('reach_accuracy','R')]:
 d=qu[qu.group.eq(group)]
 matrix=d.pivot(index='seed',columns=[field,'deceptionProbability'],values='J300')
 levels=sorted(d[field].unique())
 for lev in levels:
  contrasts.append({'group':group,'contrast':f'DD minus HH at {field}={lev:g}'}|stat(matrix[(lev,1)]-matrix[(lev,0)]))
 for prob in [0,.5,1]:
  contrasts.append({'group':group,'contrast':f'{field} {levels[-1]:g} minus {levels[0]:g} at p={prob:g}'}|stat(matrix[(levels[-1],prob)]-matrix[(levels[0],prob)]))
 effect=(matrix[(levels[-1],1)]-matrix[(levels[-1],0)])-(matrix[(levels[0],1)]-matrix[(levels[0],0)])
 contrasts.append({'group':group,'contrast':'Interaction: change in DD minus HH from lowest to highest geometry level'}|stat(effect))
d=qu[qu.group.eq('communication_detail')]
for prob in [0,1]:
 a=d[d.deceptionProbability.eq(prob)]
 mat=a.pivot(index='seed',columns=['interval','reportWidth'],values='J300')
 contrasts.append({'group':'communication_detail','contrast':f'Interval 2 minus 30, exact reports, p={prob}'}|stat(mat[(2,0)]-mat[(30,0)]))
 contrasts.append({'group':'communication_detail','contrast':f'Width 25 minus exact, interval 10, p={prob}'}|stat(mat[(10,25)]-mat[(10,0)]))
pd.DataFrame(contrasts).to_csv(D/'controlled_contrasts.csv',index=False)
summary={'train_runs':len(tr),'validation_runs':len(va),'question_runs':len(qu),'max_conservation_error':float(max(tr.conservation.max(),va.conservation.max(),qu.conservation.max())),'train_J1500_min':float(tr.J1500.min()),'train_J1500_max':float(tr.J1500.max()),'validation_J1500_min':float(va.J1500.min()),'validation_J1500_max':float(va.J1500.max()),'main_effect_variance_fraction':float(mainvarsum/totalvar),'interaction_variance_fraction':float(1-mainvarsum/totalvar),'all_validation_t90_reached':bool(va.t90Reached.eq(1).all()),'sensitivity':sens.to_dict('records'),'payoffs':pay}
(D/'analysis_summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2));print(vs[vs.metric.eq('J300')].to_string(index=False));print(pd.DataFrame(pairs).query("selection=='food300' and metric=='J300'").to_string(index=False));print(rob.to_string(index=False))
