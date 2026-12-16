"""Check lengths, identities and file integrity before the analysis runs."""

import csv
import hashlib
import itertools
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify_files():
    manifest = ROOT / "verification" / "inputs.sha256"
    lines = manifest.read_text(encoding="utf-8").splitlines()
    for line in lines:
        expected, name = line.split("  ", 1)
        digest = hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
        if digest != expected:
            raise ValueError(
                f"Input changed: {name}. Compare with the original checkout."
            )
    print(f"Validated {len(lines)} input checksums.")


def verify_design():
    baseline = {"".join(pair) for pair in itertools.product("HDS", repeat=2)}
    for prefix, field, groups in [
        ("part", "avoid", [(10001, ["HH", "SS"], baseline, set())]),
        (
            "repeat",
            "rule",
            [
                (10001, ["HH"], {"HH"}, {"DD", "SS"}),
                (51001, ["HH", "SS"], baseline | {"ID", "DI"}, {"DD", "SS"}),
            ],
        ),
    ]:
        expected = {
            (seed, rule, pair)
            for start, avoid, normal, fast in groups
            for seed in range(start, start + 100)
            for rule, policies in enumerate((normal, avoid, fast))
            for pair in policies
        }
        for worker in (0, 1):
            path = ROOT / "data" / "extended" / f"{prefix}{worker}.csv"
            with path.open(newline="", encoding="utf-8") as handle:
                for row in csv.DictReader(handle):
                    seed = int(row["seed"])
                    key = (seed, int(row[field]), row["policy"])
                    if key not in expected or (seed - 1) % 2 != worker:
                        raise ValueError(
                            f"Duplicate or misplaced row in {path.name}: {key}"
                        )
                    expected.remove(key)
        if expected:
            raise ValueError(f"Missing {prefix} design rows, including {min(expected)}")
    print("All 3,000 extension rows match their intended world, policy and rule.")


if __name__ == "__main__":
    verify_files()
    verify_design()
