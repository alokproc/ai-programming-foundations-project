"""Combine the two original UCI Wine Quality files into one CSV file.

The UCI repository distributes the data as winequality-red.csv and
winequality-white.csv (semicolon separated, identical columns). This script
stacks them, records the origin of each row in a ``wine_type`` column, and
writes winequality.csv, the single file that data_workflow.ipynb loads.
No values are changed.

Run from the repository root:  python source_data/make_dataset.py
"""
from pathlib import Path

import pandas as pd

SOURCE_DIR = Path(__file__).resolve().parent
OUTPUT_PATH = SOURCE_DIR.parent / "winequality.csv"


def combine_wine_files(source_dir):
    """Return one DataFrame holding the red and white wines with a ``wine_type`` column."""
    tables = []
    for wine_type in ("red", "white"):
        table = pd.read_csv(source_dir / f"winequality-{wine_type}.csv", sep=";")
        table["wine_type"] = wine_type
        tables.append(table)
    return pd.concat(tables, ignore_index=True)


if __name__ == "__main__":
    combined = combine_wine_files(SOURCE_DIR)
    combined.to_csv(OUTPUT_PATH, index=False)
    print(f"Wrote {OUTPUT_PATH.name}: {combined.shape[0]} rows, {combined.shape[1]} columns")
