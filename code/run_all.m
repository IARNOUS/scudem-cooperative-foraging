function run_all()
% Run from this package's code directory, or add it to the MATLAB path.
% Replays the completed experiment design, including preselected validation.
% This can take substantial time; no MATLAB toolboxes are required.
root=fileparts(fileparts(mfilename('fullpath')));addpath(fullfile(root,'code'));
check_harness(root);
for stage={'training','validation','questions'}
 name=stage{1};run_batch(fullfile(root,'data',[name '_tasks.csv']),fullfile(root,'data',[name '_results.csv']));
end
fprintf('CSV files recreated. Run python code/analyze.py from the repository root for the original analysis.\n');
end
