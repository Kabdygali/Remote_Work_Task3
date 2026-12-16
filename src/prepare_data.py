"""Dataset loading and validation for burnout analysis."""

from pathlib import Path

import pandas as pd
import yaml


ROOT = Path(__file__).resolve().parents[1]


def load_config():
    with open(ROOT / "config.yaml", encoding="utf-8") as file:
        return yaml.safe_load(file)


def prepare_data(file_path):
    config = load_config()
    file_path = Path(file_path)

    if not file_path.is_absolute():
        file_path = ROOT / file_path

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    # Load the original dataset
    if file_path.suffix.lower() == ".csv":
        df = pd.read_csv(file_path)

    elif file_path.suffix.lower() == ".xlsx":
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Unsupported dataset format.")

    # Validate required variables
    required_columns = list(
        config["variables"].values()
    )

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Data quality assessment
    print("DATA QUALITY REPORT")
    print(f"Observations: {df.shape[0]}")
    print(f"Variables: {df.shape[1]}")
    print(f"Missing values: {df.isna().sum().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

    expected_shape = (
        config["dataset"]["expected_rows"],
        config["dataset"]["expected_columns"]
    )

    if df.shape != expected_shape:
        raise ValueError(
            f"Unexpected dataset shape: {df.shape}"
        )

    if df.isna().any().any():
        raise ValueError("Missing values detected.")

    if df.duplicated().any():
        raise ValueError("Duplicate rows detected.")

    print("Dataset validation completed.")

    return df


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Validate the research dataset."
    )

    parser.add_argument("dataset")
    args = parser.parse_args()

    prepare_data(args.dataset)
