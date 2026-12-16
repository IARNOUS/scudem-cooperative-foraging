# Verification and provenance

The original simulator and the extensions share the same movement and food accounting rules. Results come from computer simulations. A match here establishes reproducibility under the tested environment, not biological validity.

## Checks in this revision

| Command from the repository root | What it checks |
|---|---|
| `python analysis/check_inputs.py` | SHA-256 digests of the two original MATLAB files and 17 CSV inputs, plus the allocation of all 3,000 follow-up rows |
| `python reproduce.py --no-plots` | Original run identifiers, conservation and monotonicity, four selected policies, sensitivity intervals, common baseline runs, extended contrasts and pure best responses |
| `python reproduce.py` | The same checks and eight figures, including the comparison in the README |
| `python reproduce.py --octave` | The above, simulator tests, 37 original tasks and 15 treatments on replication seed 51001 |

The last check compares recorded fields and tests whether ID and DI reproduce the entire SS history on one landscape. Across all 100 fresh landscapes, the Python checks compare the stored individual intakes, early intake indices and overlap measures. The remaining I cells follow from the model rules. No estimate treats the two players on one world as independent samples.

[Input manifest](inputs.sha256) · [Extended payoff table](../data/extended/table8.csv) · [Full replay instructions](../REPLICATION.md)

## Original study records

The [full replay](replay_comparison.json), [design checks](design_rebuild_checks.json), [source audit](source_audit.json), [verification report](Verification_Report.pdf) and associated logs document the archived competition analysis. They precede the expanded game. The [equation map](equation_code_map.csv) describes the original implementation. The [competition visibility note](competition-status.md) records the historical decision to keep the repository public.

## Reuse

Cite the authors in [CITATION.cff](../CITATION.cff) and record the exact commit with `git rev-parse HEAD`. The version in that file identifies a software release candidate. It does not indicate journal acceptance or publication.
