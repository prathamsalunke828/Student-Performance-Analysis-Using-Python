"""Data validation and cleaning for student performance records."""
from __future__ import annotations

from pathlib import Path
import pandas as pd

NUMERIC_RANGES = {
    "age": (16, 100), "attendance_pct": (0, 100),
    "assignment_score": (0, 100), "exam_score": (0, 100),
    "final_score": (0, 100), "study_hours_per_week": (0, 80),
}
REQUIRED_COLUMNS = ["student_id", "student_name", "age", "gender", "department",
                    "attendance_pct", "assignment_score", "exam_score", "final_score",
                    "study_hours_per_week"]


def clean_student_data(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Return cleaned copy and an auditable quality summary; raw is not mutated.

    Rules: normalize known category casing/whitespace; discard exact duplicate
    rows; mark out-of-range measurements missing; impute numeric nulls with
    department medians then global medians; impute categories with mode.
    """
    missing_columns = set(REQUIRED_COLUMNS) - set(raw.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")
    data = raw.loc[:, REQUIRED_COLUMNS].copy(deep=True)
    report = {"raw_rows": int(len(data)), "raw_duplicates": int(data.duplicated().sum()),
              "raw_missing_cells": int(data.isna().sum().sum()), "invalid_values": {}}
    data = data.drop_duplicates().reset_index(drop=True)
    data["department"] = data["department"].astype("string").str.strip().str.title()
    data["gender"] = data["gender"].astype("string").str.strip().str.title()
    # Canonicalize category labels where known.
    data["department"] = data["department"].replace({"Computerscience": "Computer Science"})
    data["gender"] = data["gender"].replace({"Non-Binary": "Non-Binary"})
    for column, (low, high) in NUMERIC_RANGES.items():
        data[column] = pd.to_numeric(data[column], errors="coerce")
        invalid = data[column].notna() & ~data[column].between(low, high)
        report["invalid_values"][column] = int(invalid.sum())
        data.loc[invalid, column] = pd.NA
    report["missing_before_imputation"] = {k: int(v) for k, v in data.isna().sum().items() if v}
    for column in NUMERIC_RANGES:
        data[column] = data[column].fillna(data.groupby("department", dropna=False)[column].transform("median"))
        data[column] = data[column].fillna(data[column].median())
    for column in ["department", "gender"]:
        mode = data[column].mode(dropna=True)
        fill = mode.iloc[0] if not mode.empty else "Unknown"
        data[column] = data[column].fillna(fill)
    for column in ["student_id", "student_name"]:
        data[column] = data[column].astype("string").str.strip()
        data[column] = data[column].fillna("Unknown")
    data["age"] = data["age"].round().astype("int64")
    data["gender"] = data["gender"].astype("category")
    data["department"] = data["department"].astype("category")
    report["clean_rows"] = int(len(data))
    report["remaining_missing_cells"] = int(data.isna().sum().sum())
    report["duplicate_rows_removed"] = report["raw_duplicates"]
    if report["remaining_missing_cells"]:
        raise RuntimeError("Cleaning left missing values unexpectedly")
    return data, report


def clean_csv(input_path: str | Path, output_path: str | Path) -> tuple[pd.DataFrame, dict]:
    """Clean a CSV into a separate output file; never overwrite the input."""
    source, destination = Path(input_path), Path(output_path)
    if source.resolve() == destination.resolve():
        raise ValueError("Input and output paths must be different; raw data is immutable")
    raw = pd.read_csv(source)
    cleaned, report = clean_student_data(raw)
    destination.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(destination, index=False)
    return cleaned, report
