function run_batch(inputFile,outputFile)
% Reproducible analysis harness. The underlying v4 simulator is unchanged.
% Input columns documented in make_tasks.py; numerical units are model units.
a=dlmread(inputFile,',',1,0); c0=SCUDEM_Foraging_v4('config');
f=fopen(outputFile,'w');
fprintf(f,'task,candidate,seed,J150,J300,J600,J1500,E1_300,E2_300,AUC300,t90,t90Reached,reports,correct,accuracy,intendedDeceptive,positive,negative,meanDistance,contactFraction,conservation\n');
for k=1:size(a,1)
 z=a(k,:); c=c0;c.seed=z(3);c.interval=z(4);c.R=z(5);c.initialSeparation=z(6);
 if z(7)==0,c.detail='precise';else,c.detail='coarse';c.cellWidth=z(7);end
 c.deceptionProbability=z(8);c.negativeReports=logical(z(9));
 pairs={'SS','HH','HD','DH','DD'};c.strategy=pairs{z(10)};
 c.stock=z(11);c.T=z(12);c.positivePriority=logical(z(13));c.reportLifetime=z(14);c.observationMemory=z(15);
 requestedT=c.T;c.T=min(requestedT,600);
 r=SCUDEM_Foraging_v4('single',c);
 if requestedT>600 && r.J<c.foodSites*c.stock-1e-7,c.T=requestedT;r=SCUDEM_Foraging_v4('single',c);end
 h=r.history;t=h(:,1);j=sum(h(:,end-1:end),2);
 times=[150 300 600 1500];jj=nan(1,4);
 for q=1:4,if times(q)<=c.T,jj(q)=interp1(t,j,times(q));elseif times(q)<=requestedT && r.J>=c.foodSites*c.stock-1e-7,jj(q)=r.J;end,end
 ei=interp1(t,h(:,end-1:end),min(300,c.T));
 ix=t<min(300,c.T);tt=[t(ix);min(300,c.T)];yy=[j(ix);sum(ei)];auc=trapz(tt,yy)/(min(300,c.T)*c.foodSites*c.stock);
 threshold=.9*c.foodSites*c.stock;idx=find(j>=threshold,1);reached=~isempty(idx);t90=c.T;
 if reached,if idx==1,t90=0;else,t90=t(idx-1)+(threshold-j(idx-1))*(t(idx)-t(idx-1))/(j(idx)-j(idx-1));end,end
 % Time-weighted geometry over first 300 units, Simpson quadrature per segment.
 xx=interp1(t,h(:,2:5),tt);d=xx(:,1:2)-xx(:,3:4);dt=diff(tt);
 da=sqrt(sum(d(1:end-1,:).^2,2));db=sqrt(sum(d(2:end,:).^2,2));dm=sqrt(sum(((d(1:end-1,:)+d(2:end,:))/2).^2,2));
 md=sum(dt.*(da+4*dm+db)/6)/tt(end);contact=sum(dt.*((da<=c.R)+4*(dm<=c.R)+(db<=c.R))/6)/tt(end);
 m=r.messages(r.messages(:,1)<=min(300,c.T),:);nr=size(m,1);nc=sum(m(:,6));acc=NaN;if nr>0,acc=nc/nr;end
 vals=[z(1:3),jj,ei,auc,t90,reached,nr,nc,acc,sum(m(:,3)),sum(m(:,4)==1),sum(m(:,4)==0),md,contact,r.error];
 fprintf(f,'%.12g',vals(1));fprintf(f,',%.12g',vals(2:end));fprintf(f,'\n');
 if mod(k,50)==0,fprintf('%s: %d/%d\n',inputFile,k,size(a,1));if exist('OCTAVE_VERSION','builtin'),fflush(f);end;end
end
fclose(f);
end
