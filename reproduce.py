"""Rebuild the two-forager study from checked-in data in an isolated directory."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "build"


def stage():
    for folder in ("data", "study", "figures"):
        (OUT / folder).mkdir(parents=True, exist_ok=True)
    for pattern, target in [
        ("analysis/*.py", OUT),
        ("analysis/*.m", OUT),
        ("study/*.py", OUT / "study"),
        ("study/*.m", OUT / "study"),
        ("code/SCUDEM_Foraging_v4.m", OUT / "study"),
        ("code/run_batch.m", OUT / "study"),
        ("data/*_tasks.csv", OUT / "data"),
        ("data/*_results.csv", OUT / "data"),
        ("data/*_design.csv", OUT / "data"),
        ("data/grid.csv", OUT / "data"),
        ("data/sensitivity.csv", OUT / "data"),
        ("data/extended/part?.csv", OUT / "study"),
        ("data/extended/repeat?.csv", OUT / "study"),
    ]:
        for source in ROOT.glob(pattern):
            shutil.copyfile(source, target / source.name)
    shutil.copyfile(ROOT / "data/robustness_contrasts.csv", OUT / "data/robustness.csv")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--octave", action="store_true", help="also replay 37 simulator tasks")
    parser.add_argument("--no-plots", action="store_true", help="skip figure generation")
    args = parser.parse_args()
    os.environ["MPLBACKEND"] = "Agg"
    os.environ.setdefault("MPLCONFIGDIR", str(OUT / ".matplotlib"))
    if os.environ.get("PYTHONOPTIMIZE") or not __debug__:
        parser.error("Run with Python assertions enabled.")
    stage()
    scripts = [
        "check_archive.py", "study/instrument.py", "study/track.py",
        "study/analyze_extension.py", "study/check_tables.py",
        "study/followup.py", "table8.py",
    ]
    if not args.no_plots:
        scripts.append("plots.py")
    for script in scripts:
        print(f"Running {script}", flush=True)
        subprocess.run([sys.executable, script], cwd=OUT, check=True)
    expected = ROOT / "data/extended/table8.csv"
    if expected.read_text() != (OUT / "table8.csv").read_text():
        raise ValueError("Reconstructed payoffs differ from the archived table.")
    if args.octave:
        exe = shutil.which("octave-cli") or shutil.which("octave")
        if not exe:
            parser.error("GNU Octave is required for --octave.")
        subprocess.run([exe, "-q", "--no-history", "--eval", "replay_sample"], cwd=OUT, check=True)
    print("Checks passed. Outputs are in build/.")


if __name__ == "__main__":
    main()
