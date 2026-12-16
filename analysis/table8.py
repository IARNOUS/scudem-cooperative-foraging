"""Construct the four-action payoff tables from staged world-level data."""

import csv
import pathlib
import statistics

root = pathlib.Path(__file__).resolve().parent
actions = "HDSI"


def sample(prefix, rule, first):
    worlds = {}
    for i in range(2):
        with (root / "study" / f"{prefix}{i}.csv").open() as f:
            for r in csv.DictReader(f):
                if r[rule] != "0" or int(r["seed"]) < first:
                    continue
                w = worlds.setdefault(int(r["seed"]), {})
                assert r["policy"] not in w
                w[r["policy"]] = (float(r["e1"]), float(r["e2"]))
    assert set(worlds) == set(range(first, first + 100))
    if prefix == "repeat":
        for w in worlds.values():
            assert w["ID"] == w["DI"] == w["SS"]

    def payoff(w, a, b):
        if "I" in a + b:
            return sum(w["SS"]) / 2
        return (w[a + b][0] + w[b + a][1]) / 2

    u = {
        a + b: statistics.mean(payoff(w, a, b) for w in worlds.values())
        for a in actions
        for b in actions
    }
    best = lambda a, b: u[a + b] == max(u[c + b] for c in actions)
    equilibria = {a + b for a in actions for b in actions if best(a, b) and best(b, a)}
    assert equilibria == {"II", "ID", "DI"}
    totals = {
        k: statistics.mean(sum(w[k]) for w in worlds.values())
        for k in next(iter(worlds.values()))
        if "I" not in k
    }
    assert len(totals) == 9 and max(totals, key=totals.get) == "SS"
    print(prefix, sorted(equilibria), totals["SS"], u["ID"] - u["DD"])
    return u


if __name__ == "__main__":
    samples = [sample("part", "avoid", 10001), sample("repeat", "rule", 51001)]
    with (root / "table8.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(
            ["Own"] + [s + " vs " + b for s in ["Original", "Fresh"] for b in actions]
        )
        for a in actions:
            writer.writerow([a] + [f"{u[a + b]:.2f}" for u in samples for b in actions])
