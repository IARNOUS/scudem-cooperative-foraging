from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import Rectangle
from scipy.stats import t

P = Path(__file__).resolve().parent
F = P / "figures"
F.mkdir(exist_ok=True)
v = pd.read_csv(P / "data/validation_results.csv").pivot(
    index="seed", columns="candidate"
)
q = pd.read_csv(P / "data/questions_results.csv").merge(
    pd.read_csv(P / "data/question_design.csv"), on="candidate"
)
s = pd.read_csv(P / "data/sensitivity.csv")
ink = "#172d40"
teal = "#007568"
rust = "#aa4920"
blue = "#3359a6"
grid = "#d8e1e6"
plt.rcParams.update(
    {
        "font.size": 11,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.edgecolor": "#82929c",
        "axes.labelcolor": "black",
        "pdf.fonttype": 42,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "xtick.major.pad": 6,
        "ytick.major.pad": 6,
    }
)


def save(n):
    if n == "replication":
        with plt.rc_context({"svg.hashsalt": "two-forager-4.1"}):
            plt.savefig(
                F / "replication.svg",
                metadata={"Date": None},
                bbox_inches="tight",
                pad_inches=0.08,
            )
    for ext in ["pdf", "png"]:
        plt.savefig(F / (n + "." + ext), dpi=360, bbox_inches="tight", pad_inches=0.08)
    plt.close()


def ci(x):
    return x.mean(), t.ppf(0.975, len(x) - 1) * x.sem()


def base(a, title):
    a.set_title(title, loc="left", fontweight="bold", fontsize=12, pad=12)
    a.grid(axis="x", color=grid, lw=0.75)
    a.set_axisbelow(True)


def dot(a, y, x, c, mark):
    m, h = ci(x)
    a.errorbar(m, y, xerr=h, color=c, fmt=mark, capsize=4, lw=2, ms=7)
    return m, h


f, ax = plt.subplots(figsize=(7.3, 2.85))
for l, r, lab in [
    (0, 2, "Travel"),
    (2, 4.5, "Animal 2 feeds"),
    (4.5, 5.75, "Both feed"),
]:
    ax.axvspan(l, r, color=("#eff3f6" if l == 2 else "#fafafa"))
    ax.text((l + r) / 2, 5.55, lab, ha="center", fontsize=10, weight="bold")
for y, l, c, marker in zip(
    [[5, 5, 2.5, 0], [0, 0, 0, 1.25], [0, 0, 2.5, 3.75]],
    ["Stock   0", "Animal 1   1.25", "Animal 2   3.75"],
    [ink, rust, teal],
    ["o", "s", "^"],
):
    ax.plot([0, 2, 4.5, 5.75], y, color=c, lw=2, marker=marker)
    ax.text(5.92, y[-1], l, va="center", fontsize=10)
for x in [2, 4.5, 5.75]:
    ax.axvline(x, color=".6", ls=":", zorder=0)
ax.set(
    xlim=(0, 5.75),
    ylim=(-0.2, 6),
    xticks=[0, 2, 4.5, 5.75],
    xticklabels=["0", "2", "4.5", "5.75"],
    xlabel="Time",
    ylabel="Food units",
)
save("feeding")
f, (a, b) = plt.subplots(
    1, 2, figsize=(8.1, 3.05), gridspec_kw={"wspace": 0.42, "width_ratios": [1.12, 1]}
)
a.axis("off")
a.set(xlim=(-0.36, 2), ylim=(-0.14, 2.35))
a.set_title(
    "A   Individual payoffs", loc="left", fontweight="bold", fontsize=12, pad=11
)
for i in range(2):
    a.text(0.5 + i, 2.13, "Animal 2   " + "HD"[i], ha="center", fontsize=10)
    a.text(
        -0.16,
        1.5 - i,
        "Animal 1   " + "HD"[i],
        rotation=90,
        ha="center",
        va="center",
        fontsize=10,
    )
for k in range(4):
    x = k % 2
    y = 1 - k // 2
    c = 14 + k
    a.add_patch(
        Rectangle(
            (x + 0.03, y + 0.03),
            0.94,
            0.94,
            fc=["#e1f2ed", "#f0f3f7", "#f0f3f7", "#fae5d6"][k],
            ec="none",
        )
    )
    a.text(
        x + 0.5,
        y + 0.65,
        ["HH", "HD", "DH", "DD"][k],
        ha="center",
        weight="bold",
        fontsize=12,
    )
    a.text(
        x + 0.5,
        y + 0.36,
        f"{v.E1_300[c].mean():.1f}, {v.E2_300[c].mean():.1f}",
        ha="center",
        fontsize=10.3,
    )
base(b, "B   Pair intake relative to silence")
b.axvline(0, color=ink, ls="--", lw=1)
for y, c in enumerate([17, 14, 16, 15]):
    m, h = dot(b, y, v.J300[c] - v.J300[13], {14: teal, 17: rust}.get(c, blue), "o")
    b.text(m, y + 0.23, f"{m:.1f}", ha="center", va="bottom", fontsize=10)
b.set(
    xlim=(-50, 3),
    xticks=[-45, -30, -15, 0],
    ylim=(-0.46, 3.72),
    yticks=range(4),
    yticklabels=["DD", "HH", "DH", "HD"],
    xlabel="Paired difference (food units)",
)
save("payoffs")
f, a = plt.subplots(figsize=(6.3, 2.65))
a.axvspan(-4, 0, color="#f3f3f3")
a.axvline(0, color=ink, lw=1)
a.set_axisbelow(True)
a.grid(axis="x", color=grid)
for i, (series, k, l) in enumerate(
    [(v.E1_300, 16, 14), (v.E2_300, 15, 14), (v.E1_300, 17, 15), (v.E2_300, 17, 16)]
):
    y = [4, 3, 1, 0][i]
    m, h = dot(a, y, series[k] - series[l], [teal, blue][i % 2], "os"[i % 2])
    a.text(
        31,
        y,
        f"{m:.2f}   [{m - h:.2f}, {m + h:.2f}]".replace("-", "−"),
        va="center",
        fontsize=10,
    )
a.text(31, 5, "Mean and 95% interval", weight="bold", fontsize=10)
a.axhline(2, color=grid)
a.set(
    yticks=[4, 3, 1, 0],
    yticklabels=["1 against H", "2 against H", "1 against D", "2 against D"],
    xlim=(-4, 30),
    ylim=(-0.55, 5.4),
    xlabel="Gain from switching to D (food units)",
)
a.text(-4, 5, "Switching animal", weight="bold", ha="right", fontsize=10)
save("gains")
f, a = plt.subplots(figsize=(6.45, 3.05))
for i, r in s.iterrows():
    y = 5 - i
    a.plot([r.lo, r.hi], [y, y], color=blue, lw=2)
    a.scatter(r["range"], y, color=ink, s=35, zorder=3)
    a.text(26.8, y, f"{r['range']:.2f}", va="center", ha="right", fontsize=10)
a.grid(axis="x", color=grid)
a.set_axisbelow(True)
a.set(
    yticks=range(6),
    xlim=(-0.3, 27),
    ylim=(-0.55, 5.55),
    xlabel="Range of mean pair intake (food units)",
)
a.set_yticklabels(
    [
        "Absence reports",
        "Report width",
        "Message interval",
        "Deception probability",
        "Starting distance",
        "Communication range",
    ]
)
save("sensitivity")
f, axs = plt.subplots(
    1, 2, figsize=(7.8, 3.1), sharey=True, gridspec_kw={"wspace": 0.13}
)
for i, (ax, (group, k, label)) in enumerate(
    zip(
        axs,
        [
            ("reach_accuracy", "R", "A   Communication range"),
            ("distance_accuracy", "initialSeparation", "B   Starting distance"),
        ],
    )
):
    base(ax, label)
    ax.axvline(0, color=ink, lw=1.1)
    a = q[q.group == group].pivot(
        index="seed", columns=[k, "deceptionProbability"], values="J300"
    )
    x = a.xs(1, axis=1, level=1) - a.xs(0, axis=1, level=1)
    ax.clear()
    ax.set_title(label, weight="bold", fontsize=11, loc="left", pad=12)
    ax.axhspan(0, 32, color="#fcf1e9")
    ax.axhspan(-32, 0, color="#e9f4ef")
    ax.axhline(0, color=ink, lw=1)
    ax.errorbar(
        x.columns,
        x.mean(),
        yerr=x.sem() * t.ppf(0.975, 39),
        fmt="o",
        color=ink,
        capsize=4,
        lw=1.7,
    )
    ax.set(xticks=x.columns, ylim=(-32, 32), yticks=range(-30, 31, 10))
    ax.margins(x=0.13)
axs[0].set_ylabel("DD minus HH (food units)")
axs[1].text(97, 25, "DD higher", ha="right", fontsize=10)
axs[1].text(72, -28, "HH higher", ha="right", fontsize=10)
save("geometry")
f, a = plt.subplots(figsize=(7.1, 3.3))
for k, n, c, ls in [
    (13, "Silence", ink, "-"),
    (14, "HH", teal, "--"),
    (17, "DD", rust, "-."),
]:
    x = np.sort(v.t90[k])
    assert len(x) == 100 and v.t90Reached[k].eq(1).all()
    a.step(
        np.r_[0, x, 600],
        np.r_[0, np.arange(1, 101), 100],
        where="post",
        lw=2,
        color=c,
        label=n,
        ls=ls,
    )
    print(n, (x <= 300).sum(), np.median(x))
a.axvline(300, color="#687581", ls=":", lw=1.5)
a.set(
    xlim=(150, 550),
    ylim=(-2, 104),
    yticks=[0, 25, 50, 75, 100],
    xlabel="Time",
    ylabel="Pairs reaching 324 units (%)",
)
a.grid(axis="y", color=grid)
a.legend(frameon=False, loc="lower right")
save("threshold")
r = pd.read_csv(P / "study/estimates.csv")
fig, axs = plt.subplots(1, 2, figsize=(8.2, 3.1), sharey=True, layout="constrained")
for ax, m, xlab in zip(
    axs, ["e", "b"], ["Intake gain (food units)", "Early intake gain (index × 100)"]
):
    z = r[r.metric == m].set_index("contrast")
    ax.axvline(0, color=ink, lw=1, ls="--")
    for j, o in enumerate("HDS"):
        for k, (c, col, mk) in enumerate([("H", teal, "o"), ("S", rust, "s")]):
            v, l, h = z.loc[
                "D-" + c + " vs " + o, ["mean", "low", "high"]
            ].to_numpy() * (100 if m == "b" else 1)
            ax.errorbar(
                v,
                2 - j + 0.13 - 0.26 * k,
                xerr=[[v - l], [h - v]],
                fmt=mk,
                color=col,
                capsize=3,
                lw=1.8,
                label="From " + c if j == 0 else None,
            )
    ax.set(
        yticks=[2, 1, 0],
        yticklabels=["Against H", "Against D", "Against S"],
        ylim=(-0.46, 2.82),
        xlabel=xlab,
    )
    ax.grid(axis="x", color=grid)
    ax.legend(loc="upper center", ncol=2, frameon=False, fontsize=10)
save("switching")
# Independent matched comparisons on the original and replication landscapes
stats = pd.read_csv(P / "study/followup_estimates.csv").set_index("contrast")
f, axes = plt.subplots(1, 2, figsize=(8.7, 3.45), layout="constrained")
for j, (ax, title, labels, keys) in enumerate(
    zip(
        axes,
        ["A   Facing a deceptive partner", "B   Pair intake"],
        [
            ["D minus H", "D minus S", "I minus D"],
            ["SS minus HH", "With avoidance", "Fast minus SS"],
        ],
        [["eD-H vs D", "eD-S vs D", "eI-D vs D"], ["0gap", "1gap", "fast J"]],
    )
):
    base(ax, title)
    ax.axvline(0, lw=1, ls="--", color=ink)
    for k, key in enumerate(keys):
        for a, (col, mark, tag) in enumerate(
            [(teal, "o", "Original"), (rust, "s", "Fresh")]
        ):
            name = (("original " if j == 0 else "old ") if a == 0 else "fresh ") + key
            if j == 1 and k < 2 and a == 0:
                df = pd.concat(
                    [pd.read_csv(P / f"study/part{i}.csv") for i in range(2)]
                )
                df = df[df.avoid == k]
                x = df.assign(J=df.e1 + df.e2).pivot(
                    index="seed", columns="policy", values="J"
                )
                m, h = ci(x.SS - x.HH)
                l = m - h
                u = m + h
            else:
                m, l, u = stats.loc[name, ["mean", "lo", "hi"]]
            ax.errorbar(
                m,
                2 - k + 0.13 - 0.26 * a,
                xerr=[[m - l], [u - m]],
                color=col,
                fmt=mark,
                capsize=3,
                lw=1.7,
                label=tag if k == 0 else None,
            )
    ax.set(
        yticks=[2, 1, 0],
        yticklabels=labels,
        ylim=(-0.48, 2.82),
        xlabel="Difference in food units",
        xlim=[(-8, 25), (-12, 35)][j],
    )
    ax.legend(loc="upper center", frameon=False, ncol=2, fontsize=10)
save("replication")
