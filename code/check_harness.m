function check_harness(root)
addpath(fullfile(root,'code'));
SCUDEM_Foraging_v4('test');SCUDEM_Foraging_v4('optimize_test');
a=dlmread(fullfile(root,'data','training_tasks.csv'),',',1,0);
ids=[1 1000 2500 4000 5000 5800];a=a(ids,:);
f=fullfile(root,'data','harness_check_input.csv');fid=fopen(f,'w');fprintf(fid,'task,candidate,seed,interval,R,initialSeparation,reportWidth,deceptionProbability,negativeReports,strategy,stock,T,positivePriority,reportLifetime,observationMemory\n');fclose(fid);dlmwrite(f,a,'-append','precision',15);
out=fullfile(root,'data','harness_check_results.csv');run_batch(f,out);b=dlmread(out,',',1,0);
for k=1:size(a,1)
 z=a(k,:);c=SCUDEM_Foraging_v4('config');c.seed=z(3);c.interval=z(4);c.R=z(5);c.initialSeparation=z(6);c.deceptionProbability=z(8);c.negativeReports=logical(z(9));c.strategy='DD';c.T=1500;
 if z(7)>0,c.detail='coarse';c.cellWidth=z(7);end
 r=SCUDEM_Foraging_v4('single',c);j=sum(r.history(:,end-1:end),2);
 assert(max(abs(interp1(r.history(:,1),j,[150 300 600 1500])-b(k,4:7)))<1e-7);
end
fprintf('PASS: full-horizon simulator matches accelerated summary at all four times for six diverse configurations.\n');
end
