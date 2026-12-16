function replay_sample()
% Run from the staged build directory in Octave 10.3.0. Does not overwrite archived data.
addpath('study');
SCUDEM_Foraging_v4('test');
for stage={'training','validation','questions'}
 name=stage{1};
 tasks=dlmread(['data/' name '_tasks.csv'],',',1,0);
 archived=dlmread(['data/' name '_results.csv'],',',1,0,'emptyvalue',NaN);
 tasks=sortrows(tasks,1);archived=sortrows(archived,1);
 assert(isequal(tasks(:,1:3),archived(:,1:3)));
 idx=round(linspace(1,size(tasks,1),10));
 if strcmp(name,'validation')
   [~,idx]=unique(tasks(:,2));
   idx=idx+mod((0:numel(idx)-1)'*17,100);
 end
 in=tempname();out=tempname();
 f=fopen(in,'w');fprintf(f,'sample rows\n');fclose(f);
 dlmwrite(in,tasks(idx,:),'-append','delimiter',',','precision',16);
 run_batch(in,out);
 result=dlmread(out,',',1,0);expected=archived(idx,:);
 delete(in);delete(out);
 assert(isequal(isnan(result),isnan(expected)));
 assert(all(all(isnan(expected) | abs(result-expected)<=1e-9+1e-10*abs(expected))));
 fprintf('%s: %d complete rows match\n',name,numel(idx));
end
end
