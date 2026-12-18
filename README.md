# Cooperative foraging and information sharing

**Ibrahim Arnous, Nikhil Amin and Yaohua Zhao** · Embry-Riddle Aeronautical University<br>
Project advisor: Ronald Adams · SCUDEM XI 2026, Problem B · Team 26038

A silent forager can still follow a misleading report. We modeled two animals competing for a finite food supply to ask how much each gains by changing what it sends and what it listens to.

**Research software · 4.2.0-rc.1** · [Reproduce the results](#reproduce-the-analysis) · [Data and methods](REPLICATION.md) · [Verification](verification/README.md)

[Original competition model](https://github.com/IARNOUS/scudem-cooperative-foraging/tree/efb0e4c621db869158405db3295d03ea970d0c41) · [Payoff matrices](checks/payoffs.csv) · [Software citation](CITATION.cff)

## Reporting and listening

The original model gave each animal two reporting choices. Both animals could act on incoming reports. The follow-up kept the movement, food and feeding rules fixed and changed the choices available to each animal.

| Policy | What the animal sends | What it does with incoming reports |
|---|---|---|
| H | Honest reports based on its observations | Applies the standard receiver rule |
| D | Attempts to mislead | Applies the standard receiver rule |
| S | Nothing | Applies the standard receiver rule |
| I | Nothing | Ignores all reports |
| X | Attempts to mislead | Ignores all reports |
| Y | Honest reports based on its observations | Ignores all reports |

## Six-action game

At times 200, 300, 450 and 600, both samples give the same nine pure equilibria. Both animals ignore incoming reports. The fresh-sample advantage of ignoring Y at time 600 is 1.91 units with a paired 95% interval of [−0.53, 4.35]. The five pure profiles involving Y depend on this comparison.

For the expanded Table 8, use [the six-action analysis](checks/README.txt). The following commands check all 288 entries against 7,200 direct simulations and regenerate the typeset tables from the supplied data.

```sh
cd checks
python equilibrium.py --direct
python tables.py
pdflatex tables.tex
```

## Restricted games at time 300

Mutual deception (DD) is the unique Nash equilibrium of the estimated H/D and H/D/S games. When the partner attempts deception, the choice between D and S is close. The table shows how much individual intake changes against that partner. Each column uses 100 landscapes and paired 95% intervals.

| Change in policy | Original validation | Independent replication |
|---|---:|---:|
| S → D | +2.31 [−2.51, 7.13] | +0.10 [−5.31, 5.50] |
| D → I | +17.44 [12.22, 22.66] | **+14.89 [10.62, 19.16]** |

![Matched intake differences and 95% intervals. Against deception, ignoring incoming reports increases individual intake in both samples. The pair advantage of the short-range policy does not replicate.](figures/replication.svg)

*Panel A compares individual choices. Panel B compares mutual silence with mutual honesty, first under the baseline and then with occupied-site avoidance. The last row compares the policy selected to collect 90% of the food fastest with its own silent control.*

When players can opt out of receiving reports, the estimated four-action intake game has three pure equilibria, II, ID and DI. Each produces the same paths as mutual silence because neither animal acts on a message and sending has no direct cost.

These comparisons use simulated food intake through time 300. They do not establish how wild spider monkeys communicate. The model assumes finite food, equal feeding rates, known site locations and no learning of a partner’s reliability.

## Reproduce the analysis

For the six-action game use the commands above. The commands below reproduce the earlier study through the four-action game.

From the repository root in a Python 3.12 environment, run

```sh
python -m pip install -r requirements-tested.txt
python reproduce.py
```

The command verifies the input checksums and experimental design, checks the archived data, reconstructs policy selection and sensitivity estimates, verifies the payoff matrices and writes eight figures in PDF and PNG formats. It stages working files under `build/` and leaves the archived inputs untouched.

| Output | Contents |
|---|---|
| `build/table8.csv` | Legacy four-action subset only |
| `build/study/estimates.csv` | Original role averages and search diagnostics |
| `build/study/followup_estimates.csv` | Fresh replication, travel and adjusted comparisons |
| `build/figures/` | Eight figures from the expanded analysis |

For a quick check, run `python reproduce.py --no-plots`. With GNU Octave installed, `python reproduce.py --octave` also tests the simulator and replays 37 original tasks and all 15 treatments on one replication landscape. The [replication guide](REPLICATION.md) explains how to regenerate all simulation rows.

## Run a single baseline world

From the repository root in GNU Octave or MATLAB, enter

```matlab
addpath('code');
c = SCUDEM_Foraging_v4('config');
c.T = 300;
c.R = 60;
c.initialSeparation = 50;
c.seed = 10001;
c.strategy = 'HH';
r = SCUDEM_Foraging_v4('single', c);
disp(r.E)
disp(r.J)
```

The reference runs used GNU Octave 10.3.0. MATLAB random streams can differ. The original simulator accepts H, D and S. Use the instrumented version described in the guide for I.

## Repository map

| Directory | Purpose |
|---|---|
| [code](code/) | Original simulator, task generators and competition analysis |
| [data](data/) | Original designs, world-level outcomes and summaries |
| [data/extended](data/extended/) | Follow-up observations, fresh replication and four-action payoffs |
| [study](study/) | Simulation extensions, paired estimates and diagnostic checks |
| [analysis](analysis/) | Data checks, payoff reconstruction, replay and plotting |
| [figures](figures/) | Replication comparison and numbered figures from the original study |
| [verification](verification/) | Historical verification of the original 10,392 tasks |

## Citation and scope

Use [CITATION.cff](CITATION.cff) for author information. Cite the commit used for your analysis. The archived v4 snapshot above contains the original study. The extended analysis requires this revision or a later compatible version.

The code and data are shared for research verification. The authors have not assigned an open-source license. This is an independent student project.
