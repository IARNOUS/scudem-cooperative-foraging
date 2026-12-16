"""Verify archived outputs, training selections and sensitivity intervals."""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

p = Path(__file__).resolve().parent / "data"


def read(name):
    return pd.read_csv(p / (name + ".csv"))


grid = read("grid")
assert len(grid) == 486 and not grid.iloc[:, :6].duplicated().any()
for name, n in [("training", 5832), ("validation", 1700), ("questions", 2860)]:
    d = read(name + "_results")
    tasks = read(name + "_tasks")
    assert (
        len(tasks) == n
        and len(tasks.merge(d, on=["task", "candidate", "seed"], validate="one_to_one"))
        == n
    )
    assert len(d) == n and not d.duplicated(["candidate", "seed"]).any()
    assert (d.t90Reached == 1).all() and (d.conservation.abs() < 1e-8).all()
    assert np.allclose(d.E1_300 + d.E2_300, d.J300, atol=2e-8, rtol=0)
    assert (
        (d[["J150", "J300", "J600", "J1500"]].diff(axis=1).iloc[:, 1:] >= -1e-8)
        .all()
        .all()
    )
    assert (d.positive + d.negative == d.reports).all()
    assert np.allclose(d.accuracy, d.correct / d.reports, equal_nan=True)
    print(name, n, "largest conservation residual:", d.conservation.abs().max())
    if name == "training":
        tr = d.merge(grid, validate="many_to_one", on="candidate")
    if name == "validation":
        v = d.pivot(index="seed", columns="candidate")
    if name == "questions":
        q = d.merge(read("question_design"), on="candidate", validate="many_to_one")
assert tr.J600.eq(360).all() and v.J600.eq(360).all().all()
g = tr.groupby("candidate").mean()
chosen = [
    g.J300.idxmax(),
    g[g.deceptionProbability == 0].J300.idxmax(),
    g.AUC300.idxmax(),
    g.t90.idxmin(),
]
assert chosen == read("validation_design").iloc[[0, 3, 6, 9]].trainingCandidate.tolist()
print("Selections", list(map(int, chosen)))
draws = np.random.default_rng(4501).integers(0, 12, (2000, 12))
for row in read("sensitivity").itertuples():
    m = tr.groupby([row.field, "seed"]).J300.mean().unstack().to_numpy()
    boot = np.ptp(m[:, draws].mean(axis=2), axis=0)
    stat = [np.ptp(m.mean(axis=1)), *np.quantile(boot, [0.025, 0.975])]
    np.testing.assert_allclose(stat, [row.range, row.lo, row.hi], atol=1e-8, rtol=0)
    print(row.field, np.round(stat, 4))


def check(z, expected):
    h = t.ppf(0.975, len(z) - 1) * z.sem()
    actual = [z.mean(), z.mean() - h, z.mean() + h]
    np.testing.assert_allclose(actual, expected, atol=0.00501, rtol=0)


for a, b, x in [
    (13, 14, [25.96, 19.22, 32.71]),
    (13, 17, [34.88, 24.44, 45.32]),
    (14, 17, [8.91, -0.77, 18.59]),
]:
    check(v.J300[a] - v.J300[b], x)
assert (v.t90[[13, 14, 17]] <= 300).sum().tolist() == [40, 16, 15]
for group, f, x in [
    ("distance_accuracy", "initialSeparation", [4.84, -15.50, 25.18]),
    ("reach_accuracy", "R", [-20.16, -37.61, -2.72]),
]:
    m = q[q.group == group].pivot(
        index="seed", columns=[f, "deceptionProbability"], values="J300"
    )
    gains = m.xs(1, axis=1, level=1) - m.xs(0, axis=1, level=1)
    check(gains.iloc[:, -1] - gains.iloc[:, 0], x)
    check(gains[50 if f == "initialSeparation" else 60], [0.39, -18.67, 19.45])
x = (
    q.query("group=='distance_accuracy' and initialSeparation==50")
    .groupby("deceptionProbability")
    .agg({"J300": "mean", "accuracy": "mean"})
)
print(x)
print("Archive checks passed.")
