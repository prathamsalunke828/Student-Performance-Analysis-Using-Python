"""Practical Pandas manipulations demonstrated on the student dataset."""
from __future__ import annotations
import pandas as pd


def add_performance_band(data: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with a derived performance band from final score."""
    if "final_score" not in data.columns:
        raise ValueError("final_score column is required")
    result = data.copy(deep=True)
    result["performance_band"] = pd.cut(
        result["final_score"], bins=[-0.01, 49.99, 69.99, 84.99, 100],
        labels=["Needs support", "Developing", "Proficient", "Advanced"],
        include_lowest=True,
    )
    return result


def select_student_fields(data: pd.DataFrame) -> pd.DataFrame:
    """Select a concise set of useful identity and outcome columns."""
    columns = ["student_id", "student_name", "department", "final_score"]
    missing = set(columns) - set(data.columns)
    if missing:
        raise ValueError(f"Required columns are missing: {sorted(missing)}")
    return data.loc[:, columns].copy()


def filter_high_performers(data: pd.DataFrame, score_threshold: float = 85) -> pd.DataFrame:
    """Select students whose final score meets or exceeds the threshold."""
    return data.loc[data["final_score"] >= score_threshold].copy()


def sort_by_final_score(data: pd.DataFrame, ascending: bool = False) -> pd.DataFrame:
    """Return rows sorted by final score, highest first by default."""
    return data.sort_values("final_score", ascending=ascending).reset_index(drop=True)


def department_average_scores(data: pd.DataFrame) -> pd.DataFrame:
    """Group records by department and compute average assessment scores."""
    score_columns = ["assignment_score", "exam_score", "final_score"]
    missing = set(["department", *score_columns]) - set(data.columns)
    if missing:
        raise ValueError(f"Required columns are missing: {sorted(missing)}")
    return data.groupby("department", observed=True)[score_columns].mean().sort_values("final_score", ascending=False)
