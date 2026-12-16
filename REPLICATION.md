# Replication guide

Run commands from the repository root unless a step says otherwise. Use Python with assertions enabled. The tested environment used Python 3.12, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Matplotlib 3.10.8 and GNU Octave 10.3.0.

## 1. Check the supplied results

```sh
python -m pip install -r requirements-tested.txt
python reproduce.py --octave
```

The tested requirements pin the four direct dependencies. For an existing environment, [requirements.txt](requirements.txt) lists the same packages without pins.

Omit `--octave` for analysis from CSVs alone. Each invocation refreshes the working copies under `build/`. Save any custom runs elsewhere before repeating it. The original model in [code](code/) is preserved byte for byte. The v3 wording in its first comment is historical. The entry point and checked SHA-256 identify v4.

Before staging, the script checks input hashes and matches each follow-up row to a seed, treatment and rule. Run `python analysis/check_inputs.py` for this check alone, using only the Python standard library. The script stages the archived CSVs and code, verifies the original 486-setting search and bootstrap intervals, checks the 500 common baseline runs, and rebuilds the expanded matrices. The optional Octave check compares all recorded fields for 10 training tasks, all 17 validation configurations with one seed each and 10 controlled tasks. It also replays the 15 treatments on seed 51001 and compares the entire SS, ID and DI histories for that world. Blank accuracy denotes zero messages. The comparison accepts absolute error up to 1e-9 plus relative error of 1e-10.

## 2. Understand the data

| Study | Seed IDs | Rows | Design |
|---|---|---:|---|
| Training | 1–12 | 5,832 | 486 settings per world |
| Validation | 10001–10100 | 1,700 | 17 configurations per world |
| Controlled sweeps | 20001–20040 | 2,080 | 52 conditions per world |
| Robustness | 30001–30020, 31001–31030, 32001–32030 | 780 | Stock, destination priority and claim lifetime |
| First extension | 10001–10100 | 1,100 | Nine profiles plus HH and SS with occupancy avoidance |
| Diagnostic replays | 10001–10100 | 400 | Four runs per world with trip tracking |
| Independent replication | 51001–51100 | 1,500 | Fifteen runs per fresh world |

A landscape is the sampling unit. Rows for the same seed share that landscape. Join original inputs and outputs by task, candidate and seed because file order differs. For extensions, join by seed, policy and rule within each run family. The two numbered files split odd and even seeds.

- `part0.csv` and `part1.csv` use `avoid=0` for baseline and `avoid=1` to exclude a partner’s occupied site when an alternative is available.
- `repeat0.csv` and `repeat1.csv` use `rule=0` for baseline, `1` for avoidance and `2` for the policy selected to minimize time to 90% collection and its matched silent control. Rule 2 uses initial distance 20, range 25, interval 2 and cell width 25.
- `policy` lists animal 1 first. `e1,e2` are cumulative intake at 300. `b1,b2` integrate individual cumulative intake through 300 and divide by 108,000. `error` is absolute food imbalance.
- `shared` is simultaneous feeding time at the same site. `both` and `distinct` count sites inspected by both and by either animal. `empty` counts initially barren sites visited by both.
- `redirect` counts trips launched by a report that changes the destination relative to both the previous target and the choice before applying the message. `arrEmpty` counts such trips completed at an empty destination. `lost` sums animal-time on those trips. It does not measure food forgone.

In [the payoff file](data/extended/table8.csv), rows give the focal policy, columns give the partner policy and values are individual intake. Each world contributes the average of the two role assignments. With I, neither player acts on information and the trajectories equal SS. The analysis derives these cells from SS and verifies ID and DI directly on fresh worlds. Confidence intervals use matched landscape differences. Only the four adjusted selection comparisons use Bonferroni correction.

## 3. Optional full simulator replay

After step 1, run the following in Octave from the repository root. It uses working copies and leaves the archived results unchanged.

```matlab
cd build
addpath(fullfile(pwd, 'study'));
for stage = {'training','validation','questions'}
    name = stage{1};
    run_batch(fullfile('data',[name '_tasks.csv']), fullfile('data',[name '_results.csv']));
end
cd study
run_extension(0)
run_extension(1)
followup(0)
followup(1)
cd ..
```

The extension drivers use generated `measured.m` and `tracked.m` from the original source. Only `tracked.m` implements I. The original simulator should never be passed I. To analyze the regenerated rows, open a shell in `build/` and run the commands below directly. Running the root entry point again would restore the bundled inputs.

```sh
python check_archive.py
python study/analyze_extension.py
python study/check_tables.py
python study/followup.py
python table8.py
python plots.py
```

The [original full replay comparison](verification/replay_comparison.json) covers the 10,392 original tasks. The expanded checks and plots use the later runs as well. The [archived competition snapshot](https://github.com/IARNOUS/scudem-cooperative-foraging/tree/efb0e4c621db869158405db3295d03ea970d0c41) preserves the original materials.
