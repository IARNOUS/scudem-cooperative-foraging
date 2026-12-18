function verify()
src=fileread('SCUDEM_Foraging_v4.m');
src=strrep(src,'SCUDEM_Foraging_v4','extended_model');
src=strrep(src,"if strategies(i)=='S'","if any(strategies(i)=='SI')");
src=strrep(src,"strategies(i)=='D' &&","any(strategies(i)=='DX') &&");
src=strrep(src,'belief(j,accepted)=','if any(strategies(j)==''IXY''),accepted=[];end;belief(j,accepted)=');
f=fopen('extended_model.m','w');fputs(f,src);fclose(f);rehash;
c=SCUDEM_Foraging_v4('config');c.T=600;c.initialSeparation=50;c.R=60;
for s=[10001 51001]
 c.seed=s;
 for a='HDSIXY'
  for b='HDSIXY'
   c.strategy=[a b];r=extended_model('single',c);
   sent='HDSSDH';k='HDSIXY';
   c.strategy=[sent(k==a),sent(k==b)];
   if any(b=='IXY'),c.strategy(1)='S';end
   if any(a=='IXY'),c.strategy(2)='S';end
   q=SCUDEM_Foraging_v4('single',c);
   assert(isequal(q.history,r.history));
  end
 end
end
disp('72 path checks passed');
end
