# Cooperative foraging and information sharing

**Ibrahim Arnous, Nikhil Amin and Yaohua Zhao** · Embry-Riddle Aeronautical University<br>
Project advisor: Ronald Adams · SCUDEM XI 2026, Problem B · Team 26038

What happens when a forager can decide whether to listen to a competitor? This repository contains the original two-forager simulation, the expanded game, and the data and scripts needed to reproduce both analyses.

[Original competition model](https://github.com/IARNOUS/scudem-cooperative-foraging/tree/efb0e4c621db869158405db3295d03ea970d0c41) · [Payoff matrices](data/extended/table8.csv) · [Replication guide](REPLICATION.md) · [Software citation](CITATION.cff)

## What changed after the competition

The original model gave each animal two reporting choices. Both animals could act on incoming reports. The follow-up kept the movement, food and feeding rules fixed and changed the choices available to each animal.

| Policy | What the animal sends | What it does with incoming reports |
|---|---|---|
| H | Honest reports based on its observations | Applies the standard receiver rule |
| D | Attempts to mislead | Applies the standard receiver rule |
| S | Nothing | Applies the standard receiver rule |
| I | Nothing | Ignores all reports |

In the estimated H/D game, mutual deception (DD) is the unique Nash equilibrium. Allowing either animal to remain silent while listening leaves this result in place, although the advantage over silence against a deceptive partner is uncertain.

Allowing an animal to ignore reports changes the result. Against a deceptive partner, switching from D to I increased individual intake by **14.89 food units** on 100 fresh landscapes (paired 95% interval 10.62 to 19.16). The four-action intake game has three pure equilibria, II, ID and DI. Each produces the same paths as mutual silence because neither animal acts on a message and sending has no direct cost.

These comparisons use simulated food intake through time 300. They do not establish how wild spider monkeys communicate. The model assumes finite food, equal feeding rates, known site locations and no learning of a partner’s reliability.

## Reproduce the analysis

From the repository root in a Python environment, run

```sh
python -m pip install -r requirements.txt
python reproduce.py
```

The command checks the archived data, reconstructs policy selection and sensitivity estimates, verifies the payoff matrices and writes eight figures in PDF and PNG formats. It stages working files under `build/` and leaves the archived inputs untouched.

| Output | Contents |
|---|---|
| `build/table8.csv` | Both four-action intake matrices |
| `build/study/estimates.csv` | Original role averages and search diagnostics |
| `build/study/followup_estimates.csv` | Fresh replication, travel and adjusted comparisons |
| `build/figures/` | Eight figures from the expanded analysis |

For a quick check, run `python reproduce.py --no-plots`. With GNU Octave installed, `python reproduce.py --octave` also tests the simulator and replays 37 archived tasks. The [replication guide](REPLICATION.md) explains how to regenerate all simulation rows.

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
| [figures](figures/) | Original competition figures, retained for comparison |
| [verification](verification/) | Historical verification of the original 10,392 tasks |

## Citation and scope

Use [CITATION.cff](CITATION.cff) for author information. Cite the commit used for your analysis. The archived v4 snapshot above contains the original study. The extended analysis requires this revision or a later compatible version.

The manuscript and journal correspondence are kept outside the public repository. This project is independent of COMAP. No open-source license has been assigned.
