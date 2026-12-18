Independent sending and listening choices, Sections 4.9 and 4.10
Use this folder as the working directory. Numerical runs use GNU Octave 10.3.0. Python analysis needs pandas, NumPy and SciPy. The direct audit uses only Python's standard library.

Recalculate the tables and verify the supplied data

python analyze.py
python equilibrium.py --direct
python tables.py
pdflatex tables.tex

Regenerate simulation data before analysis (optional)

octave-cli --eval 'horizon(0); horizon(1)'
octave-cli --eval 'verify()'
octave-cli --eval 'all_paths(0); all_paths(1)'

The two workers split odd and even seeds. They may also be run in separate processes after verify() has generated extended_model.m. The original v4 simulator remains unchanged. The part and repeat files are copies of the validation and replication archives from study.

horizon.m writes check0.csv and check1.csv from 1,800 baseline trajectories. analyze.py compares time 300 with the original outputs, applies the path identities to build payoffs.csv, and enumerates pure equilibria. For each ordered profile the equivalent column gives the effective two-player baseline profile. We pool the first animal's intake with the second animal's intake in the transposed game, within each landscape. Paired intervals use 99 degrees of freedom. Best responses allow numerical ties within 1e-8.

verify.m generates extended_model.m and runs a preliminary two-landscape check. It implements ignoring by clearing the list of accepted sites before updating any social belief or expiration time. Reports can still be logged. X sends as D, Y as H, and I as S.

all_paths.m directly runs all 36 six-action profiles for each of the 200 seeds through time 600. It also regenerates the nine baseline histories per seed for comparison. Each of the 7,200 comparisons requires exact equality of the complete history matrices before anything is written. A row of a history contains event time, two position coordinates per animal, 24 remaining stocks and two individual intakes. The test excludes message logs, random counters and private beliefs. Each trajectory contributes four observations to direct0.csv or direct1.csv. These files contain the horizon outcomes and event counts. Running all_paths regenerates the event histories in memory.

equilibrium.py --direct compares the new outputs with the baseline archive at all four deadlines, then independently recomputes role averages from direct runs. It checks the inequalities and ties used to characterize mixed equilibria and enumerates pure equilibria. margins.csv gives pointwise paired 95% intervals for X minus the alternative row. Its three groups compare X with H,S,I,Y against H,D,S, with all listeners against D,X, and with all listeners against X,Y. These intervals are descriptive and do not jointly certify the equilibrium set. Without --direct the same calculations use only the original nine profiles and the path identities.
