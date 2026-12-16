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
replay_replication();
end

function replay_replication()
% Exercise all fresh-world treatments and compare the two animals' paths.
fid = fopen(fullfile('study','repeat0.csv'),'r');
assert(fid >= 0);
rows = textscan(fid, ['%f%s' repmat('%f',1,13)], 'Delimiter',',','HeaderLines',1);
fclose(fid);
indices = find(rows{1} == 51001);
assert(numel(indices) == 15);
paths = struct();
for i = indices'
    c = tracked('config');
    c.seed = 51001;
    c.T = 300;
    c.initialSeparation = 50;
    c.R = 60;
    c.strategy = rows{2}{i};
    rule = rows{3}(i);
    c.avoid = (rule == 1);
    if rule == 2
        c.initialSeparation = 20;
        c.interval = 2;
        c.R = 25;
        c.detail = 'coarse';
        c.cellWidth = 25;
    end
    r = tracked('single',c);
    early = trapz(r.history(:,1),r.history(:,end-1:end))/(c.T*c.stock*c.foodSites);
    actual = [r.E(:)' early r.shared r.both r.distinct r.empty r.error ...
              r.lost r.redirect r.arrEmpty];
    expected = cellfun(@(col) col(i), rows(4:end));
    assert(all(abs(actual-expected) <= 1e-9 + 1e-10*abs(expected)));
    if rule == 0
        paths.(c.strategy) = r.history;
    end
end
assert(isequal(paths.SS, paths.ID, paths.DI));
fprintf('Replication: 15 rows match. SS, ID and DI histories agree on seed 51001.\n');
end
