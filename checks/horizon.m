function horizon(worker)
c=SCUDEM_Foraging_v4('config');c.T=600;c.initialSeparation=50;c.R=60;
f=fopen(sprintf('check%d.csv',worker),'w');fprintf(f,'seed,policy,t,e1,e2\n');
for s=[10001+worker:2:10100,51001+worker:2:51100]
 c.seed=s;
 for a='HDS'
  for b='HDS'
   c.strategy=[a b];r=SCUDEM_Foraging_v4('single',c);h=r.history;
   for t=[200 300 450 600]
    E=interp1(h(:,1),h(:,end-1:end),t,'linear','extrap');
    fprintf(f,'%d,%s,%d,%.14g,%.14g\n',s,c.strategy,t,E);
   end
  end
 end
 fflush(f);
end
fclose(f);
end
