function all_paths(worker)
c=SCUDEM_Foraging_v4('config');c.T=600;c.initialSeparation=50;c.R=60;
k='HDSIXY';sent='HDSSDH';
f=fopen(sprintf('direct%d.csv',worker),'w');
fprintf(f,'seed,policy,equivalent,events,t,e1,e2\n');
for s=[10001+worker:2:10100 51001+worker:2:51100]
 c.seed=s;
 for i=1:3
  for j=1:3
   c.strategy=[k(i),k(j)];q=SCUDEM_Foraging_v4('single',c);base{i,j}=q.history;
  end
 end
 for i=1:6
  for j=1:6
   c.strategy=[k(i),k(j)];r=extended_model('single',c);
   a=sent(i);b=sent(j);
   if j>3,a='S';end
   if i>3,b='S';end
   h=r.history;
   assert(isequal(h,base{find(k==a),find(k==b)}));
   for t=[200 300 450 600]
    ix=find(h(:,1)>=t-1e-9,1);assert(abs(h(ix,1)-t)<1e-8);
    fprintf(f,'%d,%s,%s,%d,%d,%.15g,%.15g\n',s,c.strategy,[a b],size(h,1)-1,t,h(ix,end-1:end));
   end
  end
 end
 fflush(f);
end
fclose(f);
end
