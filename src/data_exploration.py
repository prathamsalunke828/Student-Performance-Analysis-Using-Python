"""Reusable data inspection helpers for the exploratory workflow."""
from __future__ import annotations
import pandas as pd


def explore_dataset(data: pd.DataFrame) -> dict:
    """Return a compact, structured inventory of a DataFrame."""
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame")
    return {
        "shape": data.shape,
        "columns": data.columns.tolist(),
        "dtypes": data.dtypes.astype(str).to_dict(),
        "numerical_columns": data.select_dtypes(include="number").columns.tolist(),
        "categorical_columns": data.select_dtypes(exclude="number").columns.tolist(),
        "missing_by_column": data.isna().sum().astype(int).to_dict(),
        "duplicate_rows": int(data.duplicated().sum()),
        "descriptive_statistics": data.describe(include="all").transpose(),
    }


def load_and_explore(csv_path: str) -> tuple[pd.DataFrame, dict]:
    """Load a CSV with Pandas and return both data and its inspection profile."""
    frame = pd.read_csv(csv_path)
    return frame, explore_dataset(frame)
