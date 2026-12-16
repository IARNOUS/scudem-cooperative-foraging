from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

p = Path(__file__).resolve().parent.parent / "data"


def paired(x, i, j):
    d = x[i] - x[j]
    assert not d.isna().any()
    h = t.ppf(0.975, len(d) - 1) * d.sem()
    return [len(d), d.mean(), d.sem(), d.mean() - h, d.mean() + h]


v = pd.read_csv(p / "validation_results.csv")
x = v.pivot(index="seed", columns="candidate", values="J300")
print("Table 6: candidate, intake, early score, time to 90%, N, gap, SE, lower, upper")
for i in [1, 4, 7, 10]:
    print(
        i,
        *v.loc[v.candidate == i, ["J300", "AUC300", "t90"]].mean(),
        *paired(x, i, i + 1),
    )
q = pd.read_csv(p / "questions_results.csv")
ref = pd.read_csv(p / "robustness.csv")
for k, (i, j) in enumerate(
    [(54, 57), (59, 62), (64, 67), (69, 72), (74, 77), (78, 79), (80, 81), (82, 83)]
):
    x = q[q.candidate.isin([i, j])].pivot(
        index="seed", columns="candidate", values="J300"
    )
    r = paired(x, i, j)
    np.testing.assert_allclose(r, ref.iloc[k, 2:].astype(float), atol=1e-7)
print("Table 7: all eight contrasts verified")
