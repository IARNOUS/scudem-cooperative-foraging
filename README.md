# Cooperative foraging: communication, distance and information accuracy

SCUDEM XI 2026, Problem B — Team 26038. A two-forager model connecting spatial movement, finite food stocks and information-sharing policies to individual game-theoretic payoffs.

**Team:** Ibrahim Arnous, Nikhil Amin and Yaohua Zhao. **Coach:** Dr. Ronald Adams. Embry-Riddle Aeronautical University.

## Status and main result

This private repository preserves the competition model and subsequent analysis and manuscript preparation. The manuscript is an unpublished author-review draft, not a revised competition submission. The unchanged v4 simulator was replayed over all **10,392 archived tasks** in GNU Octave 10.3.0; all outputs matched to numerical precision.

DD is the unique Nash equilibrium of the estimated H/D mean payoff table. One unilateral-deviation confidence interval includes zero. HH gives both animals higher estimated mean intake than DD, but those improvements also have intervals including zero. Silence has the highest baseline pair total. These are conditional simulation results, not calibrated predictions of spider-monkey behavior.

## Run the model

In MATLAB or Octave, from this repository:

```matlab
addpath('code');
SCUDEM_Foraging_v4('test');
c = SCUDEM_Foraging_v4('config');
c.R = 60; c.initialSeparation = 50;
c.seed = 10001; c.strategy = 'HH';
r = SCUDEM_Foraging_v4('single', c);
```

The archived baseline overrides the default range and separation. To replay the entire archived experiment, run `run_all` after adding `code` to the path. This overwrites the three result CSVs in `data`; commit or copy them first if you need to preserve your working files. Exact reference results were generated in Octave 10.3.0; MATLAB execution has not been verified and random-number sequences may differ.

## Rebuild the analysis

```bash
python -m pip install -r requirements.txt
python code/analyze.py
```

This regenerates statistical tables and plots from per-world results. Task generation scripts are included; validation selections must come from training results rather than validation-based retuning.

## Contents

- `code/`: unchanged v4 model, tests, batch harness and analysis scripts.
- `data/`: archived tasks, world-level outcomes and derived summaries.
- `figures/`: competition analysis plots.
- `paper/`: later manuscript draft; its four figures are embedded in the Word/PDF files.
- `verification/`: replay comparisons, data checks, equation/source map and verification report.

Food is finite and nonrenewable. The v5 replenishment extension is not included. No bonuses for honesty, penalties for deception, learned trust or calibrated biological units are imposed.

## Attribution and AI assistance

The manuscript contains the scientific and software bibliography. External repositories were consulted as implementation references; they are not runtime dependencies of the self-contained simulator. AI assistance supported research, equations, model/code development, debugging, analysis and manuscript/figure preparation. See `AI_USE.md`.

## Competition visibility and reuse

Keep this repository private while judging is ongoing. See `COMPETITION_STATUS.md` for the checked rules and their limits. No open-source license has been assigned; a team-approved license can be added later. Inclusion in this repository does not grant redistribution rights to third-party materials.
