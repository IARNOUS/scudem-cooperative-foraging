function run_extension(worker)
c=measured('config');c.T=300;c.initialSeparation=50;c.R=60;
f=fopen(sprintf('part%d.csv',worker),'w');
fprintf(f,'seed,policy,avoid,e1,e2,b1,b2,shared,both,distinct,empty,error\n');
for seed=10001+worker:2:10100
 c.seed=seed;
 for j=1:11
  profiles={'HH','HD','DH','DD','SS','HS','SH','DS','SD','HH','SS'};
  c.strategy=profiles{j};c.avoid=j>9;r=measured('single',c);
  b=trapz(r.history(:,1),r.history(:,end-1:end))/(300*360);
  fprintf(f,'%d,%s,%d,%.15g,%.15g,%.15g,%.15g,%.15g,%d,%d,%d,%.15g\n',seed,c.strategy,c.avoid,r.E(1),r.E(2),b(1),b(2),r.shared,r.both,r.distinct,r.empty,r.error);
 end
 fflush(f);
end
fclose(f);
end
