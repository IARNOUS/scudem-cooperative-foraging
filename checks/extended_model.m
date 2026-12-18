function bundle=extended_model(action,c)
% SCUDEM_FORAGING_V3 Single-file, signed-information foraging model.
% Original implementation, NOT official COMAP software or fitted biology.
% Optimization: c=extended_model('config'); r=extended_model('optimize',c);
% Run: extended_model('test'); b=extended_model;
% Config: c=extended_model('config'); c.N=80; b=extended_model('run',c);
% Numeric only: b=extended_model('numeric',c);
% Plot an existing numeric bundle: figs=extended_model('plot',b);
% One run: c.seed=1; c.strategy='HD'; r=extended_model('single',c);
%
% MODEL CHANGE: candidate tree/site coordinates are known to both animals,
% but current food stocks are not. Some sites are EMPTY from the start.
% This is a deliberate new ecological assumption, not a numerical bug fix.
% Arrival reveals food/absence without a sensing field. Own observations and
% signed social messages update a categorical location list, NOT trust weights.
% Geometry is 2-D; travel and feeding ODEs are integrated exactly between events.
% v, a, site geometry, initial food, horizon, contact range: scenario inputs.
% NO bonus for honesty, penalty for lies, or preset treatment ranking.
%
% Evidence: Ramos-Fernandez et al. (2026), doi:10.1038/s44260-025-00060-0
% supports complementary knowledge, NOT these exact equations.
% Falcon-Cortes et al. (2019), doi:10.1098/rsif.2018.0803 supports memory/social
% information, NOT this categorical update policy.
% Ordonez-Gomez et al. (2019), doi:10.1371/journal.pone.0213914 motivates contact;
% hard range cutoff is assumed, not a calibrated hearing threshold.
% Wheeler (2009), doi:10.1098/rspb.2009.0544: deceptive capuchin alarms, not
% established false food coordinates in spider monkeys.
% Nash (1951), Non-Cooperative Games: unilateral payoff comparisons.
% MathWorks ODE Event Location: https://www.mathworks.com/help/matlab/math/ode-event-location.html
% Event architecture reference; exact segments replace ode45 here.
% No third-party source code copied. AI-assisted draft; review and disclose.
%
% Main assumptions: identical agents; finite food; no renewal; no energetic
% calling cost; constant feeding; no trust; geometric site knowledge; direct
% observations dominate reports until observationMemory expires. In a static
% nonregrowing world, directly observed emptiness remains permanent.
% Full personal knowledge is not assumed: only initial one stocked site each.
% 'coarse' positive reports make candidate sites in a grid region eligible;
% physical inspection narrows those claims; coarse negative reports require observed absence at
% EVERY site in that region. This evidence rule prevents honest overclaiming.
% No raw-coordinate false positives guaranteed empty by a global-map check.
% Agent-specific streams are pre-generated and swappable for symmetry tests.
% MATLAB plotting checked separately from Octave numerical execution.
if nargin<1,action='run';end
if nargin<2,c=config();end
switch lower(action)
 case 'config',bundle=c;return;
 case 'plot',bundle=charts(c);return;
 case 'optimize',bundle=optimize_model(c);return;
 case 'optimize_test',bundle=optimization_tests();return;
 case 'test',bundle=tests();return;
 case 'single',bundle=simulate(c,world(c,c.seed),c.strategy);return;
 case {'run','numeric'}
 otherwise,error('Use config/test/single/run/numeric/plot/optimize/optimize_test');
end
bundle=experiment(c);
if strcmpi(action,'run')
 folder=tempname(c.outputRoot);mkdir(folder);bundle.folder=folder;
 save(fullfile(folder,'results.mat'),'bundle');
 fid=fopen(fullfile(folder,'results.csv'),'w');
 fprintf(fid,'seed,treatment,E1,E2,total,positiveReports,negativeReports,correctReports,conservation\n');
 for s=1:c.N,for j=1:5
  r=bundle.runs{s,j};fprintf(fid,'%d,%s,%.12g,%.12g,%.12g,%d,%d,%d,%.12g\n',s,bundle.names{j},r.E,r.J,r.positive,r.negative,r.correct,r.error);
 end,end
 fclose(fid);figs=charts(bundle);
 for k=1:numel(figs),print(figs{k},fullfile(folder,sprintf('figure_%02d.png',k)),'-dpng','-r160');end
 fprintf('Saved data and figures: %s\n',folder);
end
end
function c=config()
c.L=100;c.sites=24;c.foodSites=6;c.stock=60;c.v=2;c.a=1;c.T=300;
c.radius=1;c.R=100;c.interval=10;c.N=30;c.seed=1;c.strategy='HH';
c.initialSeparation=80;c.initialKnowledge=true;
c.positivePriority=true; % false: nearest nonexcluded site, whether positive or unknown
c.negativeReports=true;c.detail='precise';c.cellWidth=25;
c.deceptionProbability=1;c.falseNegativeFraction=.5;
c.observationMemory=30; % protection of recent direct positive observation
c.reportLifetime=60; % expiration of UNVERIFIED report claims, not trust learning
c.dedupWindow=20;c.tol=1e-8;c.maxEvents=100000;
c.doSweep=true;c.sweepN=10;c.sweepStock=[15 60 180];c.sweepRange=[25 60 140];
c.outputRoot=pwd;
% Finite-grid, toolbox-free optimization. Fixed environment; fresh validation seeds.
c.opt.fields={'interval','R','initialSeparation','reportWidth','deceptionProbability','negativeReports'};
c.opt.values={[2 10 30],[25 60 100],[20 50 80],[0 10 25],[0 .5 1],[0 1]};
% reportWidth=0 precise, >0 coarse. No independent accidental-noise variable.
c.opt.budget=48;c.opt.trainSeeds=1:10;c.opt.validationSeeds=1001:1040;
c.opt.searchSeed=8765;c.opt.strategy='DD';
% For DD, deceptionProbability=0 is HH; =1 is DD. HD/DH allowed too.
c.opt.objective='total'; % total, minimumIndividual, gainVsSilent
c.opt.makePlots=true;c.opt.save=true;

end
function w=world(c,seed)
assert(c.sites>=c.foodSites && c.foodSites>=2 && c.stock>0);
assert(c.v>0 && c.a>0 && c.T>0 && c.interval>0 && c.R>=0);
assert(c.initialSeparation>=0 && c.initialSeparation<=c.L);
assert(c.N>=1 && c.N==floor(c.N) && c.radius>0 && c.L>2*c.radius);
assert(c.deceptionProbability>=0 && c.deceptionProbability<=1);
assert(c.falseNegativeFraction>=0 && c.falseNegativeFraction<=1);
assert(c.reportLifetime>0 && c.observationMemory>=0 && c.dedupWindow>=0);
assert(any(strcmp(c.detail,{'precise','coarse'})) && c.cellWidth>0);
saved=rng;cleanup=onCleanup(@()rng(saved));rng(100000+seed,'twister');
w.p=zeros(c.sites,2);
for k=1:c.sites
 for tr=1:100000
  z=c.radius+(c.L-2*c.radius)*rand(1,2);
  if k==1 || all(sqrt(sum((w.p(1:k-1,:)-z).^2,2))>2*c.radius),break;end
 end
 assert(tr<100000);w.p(k,:)=z;
end
ids=randperm(c.sites,c.foodSites);w.F=zeros(c.sites,1);w.F(ids)=c.stock;
w.initial=ids(1:2);w.x=[(c.L-c.initialSeparation)/2,c.L/2;(c.L+c.initialSeparation)/2,c.L/2];
for i=1:2
 rng(200000+100000*i+seed,'twister');w.random{i}=rand(20000,4);
end
end
function out=simulate(c,w,strategies)
K=numel(w.F);x=w.x;F=w.F;E=zeros(2,1);t=0;next=c.interval;
% observation: NaN never inspected, 0 empty, 1 positive. Social claims separate.
obs=nan(2,K);obsTime=-inf(2,K);belief=zeros(2,K);expires=-inf(2,K);
lastSent=-inf(2,K);feed=zeros(2,1);ri=ones(2,1);
if c.initialKnowledge
 for i=1:2,obs(i,w.initial(i))=1;obsTime(i,w.initial(i))=0;end
end
history=[0,x(1,:),x(2,:),F',E'];messages=zeros(0,8);events=0;
while t<c.T-c.tol
 events=events+1;assert(events<c.maxEvents,'Event limit');
 % On-site information is physical evidence. No report can hide food underfoot.
 for i=1:2
  if feed(i)>0 && F(feed(i))<=c.tol
   F(feed(i))=0;obs(i,feed(i))=0;obsTime(i,feed(i))=t;feed(i)=0;
  end
  at=find(sqrt(sum((w.p-x(i,:)).^2,2))<=c.radius+c.tol,1);
  if ~isempty(at)
   obs(i,at)=double(F(at)>c.tol);obsTime(i,at)=t;
   belief(i,at)=0;expires(i,at)=-inf;
   if F(at)>c.tol,feed(i)=at;end
  end
 end
 belief(expires<=t+c.tol)=0;
 if t>=next-c.tol
  if norm(x(1,:)-x(2,:))<=c.R+c.tol
   % Snapshot sender observations; no message can become firsthand evidence.
   for i=1:2
    if any(strategies(i)=='SI'),continue;end
    eligible=find(~isnan(obs(i,:)) & t-lastSent(i,:)>=c.dedupWindow-c.tol);
    if ~c.negativeReports,eligible=eligible(obs(i,eligible)==1);end
    if isempty(eligible),continue;end
    [~,h]=min(lastSent(i,eligible));source=eligible(h);lastSent(i,source)=t;
    assert(ri(i)<=size(w.random{i},1),'Random stream exhausted');
    u=w.random{i}(ri(i),:);ri(i)=ri(i)+1;
    deceptive=any(strategies(i)=='DX') && u(1)<c.deceptionProbability;
    site=source;claim=obs(i,source);
    if deceptive
     if claim==1 && u(2)<c.falseNegativeFraction && c.negativeReports
      claim=0; % knowingly hide personally known food
     else
      unknown=find(isnan(obs(i,:)));
      if isempty(unknown),unknown=find(obs(i,:)==0);end
      if isempty(unknown),unknown=1:K;end
      site=unknown(min(numel(unknown),1+floor(u(3)*numel(unknown))));claim=1;
     end
    end
    region=site;
    if strcmp(c.detail,'coarse')
     cellID=floor(w.p(site,:)/c.cellWidth);
     region=find(all(floor(w.p/c.cellWidth)==cellID,2))';
     if claim==0 && ~deceptive && ~all(obs(i,region)==0),continue;end
    end
    correct=(claim==1 && any(F(region)>c.tol)) || (claim==0 && all(F(region)<=c.tol));
    j=3-i;
    % Do not overwrite direct empty observations or recent positive evidence.
    accepted=region(isnan(obs(j,region)) | (obs(j,region)==1 & t-obsTime(j,region)>c.observationMemory));
    if any(strategies(j)=='IXY'),accepted=[];end;belief(j,accepted)=2*claim-1;expires(j,accepted)=t+c.reportLifetime;
    messages(end+1,:)=[t,i,deceptive,claim,site,correct,numel(accepted),norm(x(1,:)-x(2,:))];
   end
  end
  next=next+c.interval;
 end
 uvel=zeros(2,2);arrival=inf(2,1);target=x;waiting=inf;
 for i=1:2
  if feed(i)>0,continue;end
  % Direct-empty sites never become candidates in this nonregrowing world.
  available=find(obs(i,:)~=0); % includes NaN
  positive=available(obs(i,available)==1 | belief(i,available)==1);
  positive=positive(belief(i,positive)~=-1);
  unknown=available(belief(i,available)~=-1);
  if c.positivePriority && ~isempty(positive), candidates=positive;else,candidates=unknown;end
  if isempty(candidates)
   future=expires(i,expires(i,:)>t+c.tol & isfinite(expires(i,:)));
   if ~isempty(future),waiting=min(waiting,min(future)-t);end
   continue;
  end
  [~,h]=min(sqrt(sum((w.p(candidates,:)-x(i,:)).^2,2)));k=candidates(h);
  target(i,:)=w.p(k,:);delta=target(i,:)-x(i,:);D=norm(delta);
  assert(D>c.radius,'Unresolved arrival');
  uvel(i,:)=c.v*delta/D;arrival(i)=(D-c.radius)/c.v;
 end
 n=zeros(K,1);for i=1:2,if feed(i)>0,n(feed(i))=n(feed(i))+1;end,end
 dt=min([c.T-t;next-t;arrival;waiting]);
 for k=find(n>0)',dt=min(dt,F(k)/(c.a*n(k)));end
 % Intercept any site physically crossed, not just selected destination.
 for i=1:2
  if feed(i)>0,continue;end
  for k=1:K
   if obs(i,k)==0,continue;end
   q=x(i,:)-w.p(k,:);aa=dot(uvel(i,:),uvel(i,:));bb=dot(q,uvel(i,:));dd=bb^2-aa*(dot(q,q)-c.radius^2);
   if aa>0 && dd>=0
    entry=(-bb-sqrt(dd))/aa;
    if entry>c.tol,dt=min(dt,entry);end
   end
  end
 end
 assert(dt>0 && isfinite(dt));
 x=x+dt*uvel;F=F-dt*c.a*n;E=E+dt*c.a*(feed>0);t=t+dt;
 assert(min(F)>-1e-6);F(abs(F)<c.tol)=0;
 assert(abs(sum(F)+sum(E)-sum(w.F))<1e-6);
 history(end+1,:)=[t,x(1,:),x(2,:),F',E'];
end
out.E=E;out.J=sum(E);out.history=history;out.messages=messages;out.world=w;
out.error=abs(sum(F)+sum(E)-sum(w.F));out.positive=sum(messages(:,4)==1);
out.negative=sum(messages(:,4)==0);out.correct=sum(messages(:,6)==1);out.events=events;
end
function b=experiment(c)
names={'Silent','HH','HD','DH','DD'};pairs={'SS','HH','HD','DH','DD'};
b.config=c;b.names=names;b.runs=cell(c.N,5);b.total=zeros(c.N,5);b.individual=zeros(c.N,5,2);
for s=1:c.N
 w=world(c,s);
 for j=1:5
  r=simulate(c,w,pairs{j});b.runs{s,j}=r;b.total(s,j)=r.J;b.individual(s,j,:)=r.E;
 end
end
fprintf('N=%d matched worlds; initial food %.3g; T=%.3g\n',c.N,c.foodSites*c.stock,c.T);
for j=1:5
 d=b.total(:,j)-b.total(:,1);fprintf('%s total %.3f; paired gain %.3f +/- SE %.3f\n',names{j},mean(b.total(:,j)),mean(d),std(d)/sqrt(c.N));
end
b.sweep=[];
if c.doSweep
 for a=1:numel(c.sweepStock),for z=1:numel(c.sweepRange)
  cc=c;cc.stock=c.sweepStock(a);cc.R=c.sweepRange(z);cc.N=c.sweepN;cc.doSweep=false;
  bb=experiment(cc);b.sweep(a,z)=mean(bb.total(:,2)-bb.total(:,5));
 end,end
end
end
function figs=charts(b)
c=b.config;names=b.names;figs={};
f=figure('Color','w','Name','Performance and paired effects');figs{end+1}=f;
subplot(1,2,1);bar(mean(b.total));hold on;errorbar(1:5,mean(b.total),std(b.total)/sqrt(c.N),'.k');set(gca,'XTick',1:5,'XTickLabel',names);ylabel('Mean collected food +/- SE');title('Matched worlds');
subplot(1,2,2);d=b.total-b.total(:,1);bar(mean(d));hold on;errorbar(1:5,mean(d),std(d)/sqrt(c.N),'.k');set(gca,'XTick',1:5,'XTickLabel',names);ylabel('Paired gain versus Silent +/- SE');title('No preferred outcome imposed');
f=figure('Color','w','Name','Payoffs');figs{end+1}=f;
subplot(1,2,1);v=[mean(b.individual(:,:,1));mean(b.individual(:,:,2))]';bar(v,'stacked');set(gca,'XTick',1:5,'XTickLabel',names);legend('Monkey 1','Monkey 2');ylabel('Food');title('Individual shares');
subplot(1,2,2);ids=[2 3;4 5];A=zeros(2);for i=1:2,for j=1:2,A(i,j)=mean(b.total(:,ids(i,j)));end,end
imagesc(A);colorbar;set(gca,'XTick',1:2,'XTickLabel',{'H','D'},'YTick',1:2,'YTickLabel',{'H','D'});xlabel('Monkey 2');ylabel('Monkey 1');title('Joint payoff; text = individual payoffs');
for i=1:2,for j=1:2,k=ids(i,j);text(j,i,sprintf('%.1f, %.1f',mean(b.individual(:,k,1)),mean(b.individual(:,k,2))),'HorizontalAlignment','center','BackgroundColor','w');end,end
f=figure('Color','w','Name','Representative trajectories');figs{end+1}=f;
for j=1:5
 subplot(2,3,j);r=b.runs{1,j};w=r.world;scatter(w.p(:,1),w.p(:,2),20,[.6 .6 .6],'o');hold on;k=w.F>0;scatter(w.p(k,1),w.p(k,2),60,[.1 .6 .2],'filled');plot(r.history(:,2),r.history(:,3),'-b',r.history(:,4),r.history(:,5),'-r');axis equal;xlim([0 c.L]);ylim([0 c.L]);title(names{j});
end
subplot(2,3,6);hold on;for j=1:5,r=b.runs{1,j};plot(r.history(:,1),sum(r.history(:,end-1:end),2));end;legend(names,'Location','best');xlabel('Time');ylabel('Combined food');title('World 1 only');
if ~isempty(b.sweep)
 f=figure('Color','w','Name','Parameter effects');figs{end+1}=f;imagesc(b.sweep);colorbar;set(gca,'XTick',1:numel(c.sweepRange),'XTickLabel',c.sweepRange,'YTick',1:numel(c.sweepStock),'YTickLabel',c.sweepStock);xlabel('Communication range');ylabel('Initial stock per food site');title('Mean HH minus DD food (positive favors HH)');
 lim=max(abs(b.sweep(:)));if lim>0,caxis([-lim lim]);end
 colormap([linspace(.2,1,128)',linspace(.4,1,128)',ones(128,1);ones(128,1),linspace(1,.4,128)',linspace(1,.2,128)']);
 for a=1:size(b.sweep,1),for z=1:size(b.sweep,2),text(z,a,sprintf('%+.1f',b.sweep(a,z)),'HorizontalAlignment','center','BackgroundColor','w');end,end
end
end
function report=tests()
c=config();c.doSweep=false;c.N=3;c.T=100;
for s=1:3
 w=world(c,s);
 for st={'SS','HH','HD','DH','DD'}
  a=simulate(c,w,st{1});bb=simulate(c,w,st{1});assert(isequal(a.history,bb.history));
  assert(a.error<1e-6 && all(diff(a.history(:,end-1))>=-1e-7));
  z=w;z.x=flipud(w.x);z.initial=w.initial([2 1]);z.random=w.random([2 1]);
  d=simulate(c,z,fliplr(st{1}));assert(max(abs(a.E-flipud(d.E)))<1e-5);
 end
 cc=c;cc.R=0;a=simulate(cc,w,'HH');bb=simulate(cc,w,'SS');assert(max(abs(a.E-bb.E))<1e-7);
 cc.detail='coarse';a=simulate(cc,w,'DD');assert(a.error<1e-6);
end
% Analytic shared feeding.
c.T=5;w=world(c,7);w.x=[w.p(w.initial(1),:);w.p(w.initial(1),:)];
a=simulate(c,w,'SS');assert(max(abs(a.E-c.a*c.T))<1e-7);
% A fabricated positive can accidentally point at food: change only unknown stock.
cc=c;cc.T=2;cc.interval=1;cc.R=200;cc.falseNegativeFraction=0;
w=world(cc,33);a=simulate(cc,w,'DH');
id=find(a.messages(:,2)==1,1);assert(~isempty(id));site=a.messages(id,5);
z=w;z.F(site)=cc.stock;b=simulate(cc,z,'DH');
assert(a.messages(id,5)==b.messages(id,5) && b.messages(id,6)==1);
% Shared negative message really exists, no global-map knowledge in generation.
c.T=150;c.R=200;c.interval=2;c.initialKnowledge=false;w=world(c,9);
a=simulate(c,w,'HH');assert(a.negative>0);
report.passed=true;report.runtime=version;
fprintf('PASS: replay, label symmetry (all strategies), conservation, nondecreasing intake, no-contact equivalence, coarse case, analytic feeding, honest absence messages.\n');
end

function result=optimize_model(c)
% Best TESTED grid point, not a guaranteed continuous/global optimum.
o=c.opt;assert(numel(o.fields)==numel(o.values));
assert(isempty(intersect(o.trainSeeds,o.validationSeeds)),'Training/validation seeds must be disjoint');
assert(~isempty(o.trainSeeds)&&~isempty(o.validationSeeds));
assert(numel(unique(o.trainSeeds))==numel(o.trainSeeds)&&numel(unique(o.validationSeeds))==numel(o.validationSeeds));
assert(any(strcmp(o.objective,{'total','minimumIndividual','gainVsSilent'})));
allowed={'interval','R','initialSeparation','reportWidth','deceptionProbability','negativeReports','falseNegativeFraction','reportLifetime','observationMemory','dedupWindow','positivePriority'};
assert(all(ismember(o.fields,allowed)),'Keep environment/physical capacity fixed; use separate scenarios');
assert(numel(unique(o.fields))==numel(o.fields));assert(numel(o.strategy)==2&&all(ismember(o.strategy,'HD')));
counts=cellfun(@numel,o.values);assert(all(counts>0));
assert(all(cellfun(@(v)isnumeric(v)&&isvector(v)&&numel(unique(v))==numel(v),o.values)));
G=prod(counts);assert(G<=1e7);assert(o.budget>=1&&o.budget==floor(o.budget));B=min(G,o.budget);
saved=rng;cleanup=onCleanup(@()rng(saved));rng(o.searchSeed,'twister');
if B==G,ids=1:G;else,ids=sort(randperm(G,B));end
candidates=zeros(B,numel(counts));
for k=1:B
 code=ids(k)-1;
 for j=1:numel(counts),pos=mod(code,counts(j))+1;code=floor(code/counts(j));candidates(k,j)=o.values{j}(pos);end
end
scores=zeros(B,numel(o.trainSeeds));totals=scores;means=zeros(B,2);
for k=1:B
 cc=apply_candidate(c,o.fields,candidates(k,:));
 [scores(k,:),totals(k,:),individual]=evaluate_candidate(cc,o.trainSeeds,o.strategy,o.objective);
 means(k,:)=mean(individual,1);
 if mod(k,10)==0||k==B,fprintf('Search %d/%d complete\n',k,B);end
end
mu=mean(scores,2);se=std(scores,0,2)/sqrt(numel(o.trainSeeds));[~,rank]=sort(mu,'descend');best=rank(1);
bestConfig=apply_candidate(c,o.fields,candidates(best,:));
[vscore,vtotal,vindividual,vsilent]=evaluate_candidate(bestConfig,o.validationSeeds,o.strategy,o.objective);
[~,htotal]=evaluate_candidate(bestConfig,o.validationSeeds,'HH','total');
result.config=c;result.fields=o.fields;result.candidates=candidates;result.gridIDs=ids;
result.gridSize=G;result.tested=B;result.exhaustive=B==G;result.trainScores=scores;
result.trainMean=mu;result.trainSE=se;result.rank=rank;result.trainTotal=totals;
result.trainIndividualMean=means;result.bestIndex=best;result.bestConfig=bestConfig;result.bestStrategy=o.strategy;
result.validation.score=vscore;result.validation.total=vtotal;result.validation.individual=vindividual;
result.validation.silent=vsilent;result.validation.honest=htotal;
result.validation.mean=mean(vscore);result.validation.SE=std(vscore)/sqrt(numel(vscore));
result.validation.gainVsSilent=vtotal-vsilent;result.validation.gainVsHonest=vtotal-htotal;
result.boundary=false(1,numel(o.fields));
fprintf('\nBest TESTED (%d/%d grid points; %s):\n',B,G,o.objective);
for j=1:numel(o.fields)
 val=candidates(best,j);result.boundary(j)=val==min(o.values{j})||val==max(o.values{j});
 fprintf(' %s = %g\n',o.fields{j},val);
end
fprintf('Training objective %.4f; fresh-world validation %.4f (SE %.4f)\n',mu(best),mean(vscore),result.validation.SE);
fprintf('Validation food %.4f; Silent %.4f; HH %.4f\n',mean(vtotal),mean(vsilent),mean(htotal));
fprintf('Not a certified continuous/global optimum. Endpoints need interpretation.\n');
folder='';
if o.save
 folder=tempname(c.outputRoot);mkdir(folder);result.folder=folder;
 fid=fopen(fullfile(folder,'search_results.csv'),'w');fprintf(fid,'gridID');
 for j=1:numel(o.fields),fprintf(fid,',%s',o.fields{j});end
 fprintf(fid,',trainObjective,trainSE,meanFood,meanE1,meanE2\n');
 for k=1:B
  fprintf(fid,'%d',ids(k));fprintf(fid,',%.12g',candidates(k,:));
  fprintf(fid,',%.12g,%.12g,%.12g,%.12g,%.12g\n',mu(k),se(k),mean(totals(k,:)),means(k,:));
 end
 fclose(fid);fid=fopen(fullfile(folder,'validation.csv'),'w');fprintf(fid,'seed,objective,E1,E2,total,silent,HH\n');
 for k=1:numel(vscore),fprintf(fid,'%d,%.12g,%.12g,%.12g,%.12g,%.12g,%.12g\n',o.validationSeeds(k),vscore(k),vindividual(k,:),vtotal(k),vsilent(k),htotal(k));end
 fclose(fid);save(fullfile(folder,'optimization.mat'),'result');
end
if o.makePlots
 figs=optimization_charts(result);
 if o.save,for k=1:numel(figs),print(figs{k},fullfile(folder,sprintf('optimization_%d.png',k)),'-dpng','-r160');end,end
end
if o.save,fprintf('Saved: %s\n',folder);end
end
function cc=apply_candidate(c,fields,vals)
cc=c;cc.strategy=c.opt.strategy;
for j=1:numel(fields)
 if strcmp(fields{j},'reportWidth')
  assert(vals(j)>=0);if vals(j)==0,cc.detail='precise';else,cc.detail='coarse';cc.cellWidth=vals(j);end
 else,cc.(fields{j})=vals(j);end
end
end
function [scores,totals,individual,silent]=evaluate_candidate(c,seeds,strategy,objective)
scores=zeros(1,numel(seeds));totals=scores;silent=scores;individual=zeros(numel(seeds),2);
for n=1:numel(seeds)
 w=world(c,seeds(n));a=simulate(c,w,strategy);b=simulate(c,w,'SS');
 totals(n)=a.J;silent(n)=b.J;individual(n,:)=a.E';
 switch objective
  case 'total',scores(n)=a.J;
  case 'minimumIndividual',scores(n)=min(a.E);
  case 'gainVsSilent',scores(n)=a.J-b.J;
 end
end
end
function figs=optimization_charts(r)
figs={};o=r.config.opt;top=r.rank(1:min(12,r.tested));
f=figure('Color','w','Name','Search and held-out performance');figs{end+1}=f;
subplot(1,2,1);bar(r.trainMean(top));hold on;errorbar(1:numel(top),r.trainMean(top),r.trainSE(top),'.k');xlabel('Candidate rank (training)');ylabel(o.objective);title('Top tested candidates; selection affects estimates');
subplot(1,2,2);v=[r.validation.total(:),r.validation.silent(:),r.validation.honest(:)];bar(mean(v));hold on;errorbar(1:3,mean(v),std(v)/sqrt(size(v,1)),'.k');set(gca,'XTick',1:3,'XTickLabel',{'Selected','Silent','HH'});ylabel('Food +/- SE');title('Fresh worlds; same selected settings');
f=figure('Color','w','Name','Parameter coverage');figs{end+1}=f;
for j=1:numel(o.fields)
 subplot(ceil(numel(o.fields)/3),3,j);scatter(r.candidates(:,j),r.trainMean,20,r.trainMean,'filled');hold on;
 plot(r.candidates(r.bestIndex,j),r.trainMean(r.bestIndex),'rp','MarkerSize',12,'MarkerFaceColor','r');
 xlabel(o.fields{j});ylabel('Training objective');title('Other parameters also vary');
end
end
function out=optimization_tests()
c=config();c.T=20;c.sites=8;c.foodSites=2;c.opt.fields={'interval','R','reportWidth'};
c.opt.values={[5 10],[0 100],[0 25]};c.opt.budget=8;c.opt.trainSeeds=1:2;c.opt.validationSeeds=101:102;
c.opt.save=false;c.opt.makePlots=false;
a=optimize_model(c);b=optimize_model(c);
assert(a.exhaustive&&a.tested==8&&size(unique(a.candidates,'rows'),1)==8);
assert(isequal(a.trainScores,b.trainScores)&&isequal(a.validation.total,b.validation.total));
assert(a.trainMean(a.bestIndex)==max(a.trainMean));
[score,total,ind]=evaluate_candidate(a.bestConfig,c.opt.validationSeeds,c.opt.strategy,c.opt.objective);
assert(isequal(score,a.validation.score)&&isequal(total,a.validation.total)&&isequal(ind,a.validation.individual));
c.opt.budget=3;a=optimize_model(c);assert(~a.exhaustive&&a.tested==3);
c.opt.validationSeeds=1:2;failed=false;try,optimize_model(c);catch,failed=true;end;assert(failed);
out.passed=true;fprintf('PASS: enumeration, replay, argmax, fresh-world rerun, budget, seed separation.\n');
end
