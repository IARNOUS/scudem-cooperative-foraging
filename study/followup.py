from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

p = Path(__file__).resolve().parent
v = pd.read_csv(p.parent / "data/validation_results.csv").pivot(
    index="seed", columns="candidate"
)
a = pd.concat([pd.read_csv(p / f"part{i}.csv") for i in range(2)])
d = pd.concat([pd.read_csv(p / f"repeat{i}.csv") for i in range(2)])
d["J"] = d.e1 + d.e2
rows = []


def ci(tag, z, family=1):
    h = t.ppf(1 - 0.025 / family, len(z) - 1) * z.sem()
    rows.append([tag, len(z), z.mean(), z.mean() - h, z.mean() + h])


for i in (1, 4, 7, 10):
    ci("adjusted " + str(i), v.J300[i] - v.J300[i + 1], 4)


def game(g, tag):
    x = g.pivot(index="seed", columns="policy")
    for m in ["e", "b"]:
        u = {
            i + j: (x[m + "1"][i + j] + x[m + "2"][j + i]) / 2
            for i in "HDS"
            for j in "HDS"
        }
        for k, z in u.items():
            ci(tag + m + k, z)
        for j in "HDS":
            for i, k in ["DH", "DS", "SH"]:
                ci(tag + m + i + "-" + k + " vs " + j, u[i + j] - u[k + j])
        ci(tag + m + "I-D vs D", u["SS"] - u["DD"])
    return x


game(a[a.avoid == 0], "original ")
for name, g in [("fresh ", d[d.seed > 50000]), ("old ", d[d.seed < 50000])]:
    for rule in [0, 1, 2]:
        w = g[g.rule == rule]
        x = w.pivot(index="seed", columns="policy")
        if rule == 0 and name == "fresh ":
            x = game(w, name)
            for pol in ["ID", "DI"]:
                for m in ["e1", "e2", "b1", "b2", "both", "distinct", "shared"]:
                    np.testing.assert_allclose(x[m][pol], x[m].SS, rtol=0, atol=1e-8)
        if rule < 2 and name == "old ":
            y = a[(a.avoid == rule) & (a.policy == "HH")].set_index("seed").sort_index()
            np.testing.assert_allclose(x.e1.HH, y.e1, rtol=0, atol=1e-8)
            np.testing.assert_allclose(x.e2.HH, y.e2, rtol=0, atol=1e-8)
        if rule == 2 and name == "old ":
            for n, j in [("DD", 10), ("SS", 11)]:
                np.testing.assert_allclose(x.J[n], v.J300[j], atol=1e-7, rtol=0)
        for m in [
            "J",
            "shared",
            "both",
            "distinct",
            "empty",
            "redirect",
            "arrEmpty",
            "lost",
        ]:
            for j in x[m]:
                ci(name + str(rule) + m + j, x[m][j])
            if rule == 2:
                ci(name + "fast " + m, x[m].DD - x[m].SS)
        if name == "fresh " and rule < 2:
            gap = x.J.SS - x.J.HH
            ci(name + str(rule) + "gap", gap)
            if rule == 0:
                base = gap
            else:
                ci(name + "reduction", base - gap)
r = pd.DataFrame(rows, columns=["contrast", "N", "mean", "lo", "hi"])
assert (
    len(d) == 1900
    and d.error.abs().max() < 1e-6
    and not d.isna().any().any()
    and (r.N == 100).all()
)
r.to_csv(p / "followup_estimates.csv", index=False)
print(
    r[
        r.contrast.str.contains(
            "adjusted|fresh [eb].-.*vs|gap|reduction|fast |lostHH|arrEmptyHH|original eI|fresh e..$"
        )
    ]
    .round(5)
    .to_string(index=False)
)
