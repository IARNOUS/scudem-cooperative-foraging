function followup(worker)
f=fopen(sprintf('repeat%d.csv',worker),'w');
fprintf(f,'seed,policy,rule,e1,e2,b1,b2,shared,both,distinct,empty,error,lost,redirect,arrEmpty\n');
profiles={'HH','HD','DH','DD','SS','HS','SH','DS','SD','HH','SS','DD','SS','ID','DI'};
for seed=[51001+worker:2:51100,10001+worker:2:10100]
 jobs=1:15;if seed<51001,jobs=[1,10,12,13];end
 for j=jobs
  c=tracked('config');c.T=300;c.initialSeparation=50;c.R=60;c.seed=seed;c.strategy=profiles{j};c.avoid=(j==10||j==11);rule=double(c.avoid);
  if j==12 || j==13
   c.initialSeparation=20;c.interval=2;c.R=25;c.detail='coarse';c.cellWidth=25;rule=2;
  end
  r=tracked('single',c);b=trapz(r.history(:,1),r.history(:,end-1:end))/(300*360);
  fprintf(f,'%d,%s,%d,%.15g,%.15g,%.15g,%.15g,%.15g,%d,%d,%d,%.15g,%.15g,%d,%d\n',seed,c.strategy,rule,r.E(1),r.E(2),b(1),b(2),r.shared,r.both,r.distinct,r.empty,r.error,r.lost,r.redirect,r.arrEmpty);
 end
 fflush(f);
end
fclose(f);
end
