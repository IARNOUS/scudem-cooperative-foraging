from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import t

P = Path(__file__).resolve().parent
d = pd.concat([pd.read_csv(P / f"part{i}.csv") for i in range(2)]).sort_values(
    ["seed", "avoid", "policy"]
)
assert (
    len(d) == 1100
    and d.error.abs().max() < 1e-6
    and not d.duplicated(["seed", "avoid", "policy"]).any()
)
d["pair"] = d.e1 + d.e2
v = pd.read_csv(P.parent / "data/validation_results.csv")
x = d[d.avoid == 0].pivot(index="seed", columns="policy")
y = d[d.avoid == 1].pivot(index="seed", columns="policy")
for i, k in enumerate(["SS", "HH", "HD", "DH", "DD"], 13):
    a = v[v.candidate == i].set_index("seed").sort_index()
    assert np.allclose(
        a[["E1_300", "E2_300"]], np.c_[x.e1[k], x.e2[k]], atol=1e-7, rtol=0
    )
    assert np.allclose(a.AUC300, x.b1[k] + x.b2[k], rtol=0, atol=1e-8)


def stat(z):
    h = t.ppf(0.975, len(z) - 1) * z.sem()
    return [z.mean(), z.mean() - h, z.mean() + h]


rows = []
for m in ["e", "b"]:
    u = {
        a + b: (x[m + "1"][a + b] + x[m + "2"][b + a]) / 2 for a in "HDS" for b in "HDS"
    }
    for k, z in u.items():
        rows.append([m, k, *stat(z)])
    for b in "HDS":
        for a, c in ["DH", "DS", "SH"]:
            rows.append([m, a + "-" + c + " vs " + b, *stat(u[a + b] - u[c + b])])
    rows.append([m, "HH-DD", *stat(u["HH"] - u["DD"])])
    rows.append([m, "alternation-HH", *stat((u["HD"] + u["DH"]) / 2 - u["HH"])])
for m in ["pair", "both", "shared", "distinct", "empty"]:
    for label, z in [("base", x), ("avoid", y)]:
        for k in ["HH", "SS"]:
            rows.append([m, label + k, *stat(z[m][k])])
        rows.append([m, label + "SS-HH", *stat(z[m].SS - z[m].HH)])
    rows.append([m, "gap change", *stat((y[m].SS - y[m].HH) - (x[m].SS - x[m].HH))])
rows.append(["pair", "mixed-HH", *stat((x.pair.HD + x.pair.DH) / 2 - x.pair.HH)])
r = pd.DataFrame(rows, columns=["metric", "contrast", "mean", "low", "high"])
r.to_csv(P / "estimates.csv", index=False)
print(r.round(5).to_string(index=False))
