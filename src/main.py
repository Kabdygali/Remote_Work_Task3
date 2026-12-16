"""Reproducible execution of the burnout analysis."""

import argparse
import os
import subprocess
import sys
from pathlib import Path

from prepare_data import prepare_data, load_config

ROOT = Path(__file__).resolve().parents[1]


def main():

    config = load_config()

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--dataset",
        default=config["dataset"]["path"]
    )

    args = parser.parse_args()

    dataset = Path(args.dataset)

    if not dataset.is_absolute():
        dataset = ROOT / dataset

    dataset = dataset.resolve()

    for folder in ["results", "figures", "logs"]:
        (ROOT / folder).mkdir(
            parents=True,
            exist_ok=True
        )

    print("STEP 1: DATA VALIDATION")
    prepare_data(dataset)

    notebook = ROOT / "notebooks" / "Final_Analysis.ipynb"

    if not notebook.exists():
        raise FileNotFoundError(notebook)

    env = os.environ.copy()
    env["BURNOUT_DATA_PATH"] = str(dataset)

    command = [
        sys.executable,
        "-m",
        "nbconvert",
        "--to", "notebook",
        "--execute",
        str(notebook),
        "--output", "Executed_Analysis.ipynb",
        "--output-dir", str(ROOT / "results"),
        "--ExecutePreprocessor.timeout=600",
        "--ExecutePreprocessor.kernel_name=python3"
    ]

    print("STEP 2: RUNNING ANALYSIS")

    log_path = ROOT / "logs" / "run.txt"

    with open(log_path, "w", encoding="utf-8") as log:

        subprocess.run(
            command,
            cwd=ROOT,
            env=env,
            stdout=log,
            stderr=subprocess.STDOUT,
            check=True
        )

    print("ANALYSIS COMPLETED SUCCESSFULLY")
    print(f"Results: {ROOT / 'results'}")
    print(f"Logs: {log_path}")


if __name__ == "__main__":
    main()
