"""Descriptive statistics and association summaries for the project."""
from __future__ import annotations
import statistics
import pandas as pd

SCORE_COLUMNS = ["assignment_score", "exam_score", "final_score"]
NUMERIC_COLUMNS = ["age", "attendance_pct", "assignment_score", "exam_score",
                   "final_score", "study_hours_per_week"]


def describe_numeric(data: pd.DataFrame) -> pd.DataFrame:
    """Compute requested sample statistics for numeric columns."""
    rows = []
    for column in NUMERIC_COLUMNS:
        values = data[column].dropna().astype(float).tolist()
        mode_values = statistics.multimode(values)
        rows.append({"variable": column, "count": len(values), "mean": statistics.mean(values),
                     "median": statistics.median(values),
                     "mode": ", ".join(f"{x:g}" for x in mode_values[:3]),
                     "minimum": min(values), "maximum": max(values),
                     "range": max(values) - min(values),
                     "variance_sample": statistics.variance(values) if len(values) > 1 else 0.0,
                     "std_dev_sample": statistics.stdev(values) if len(values) > 1 else 0.0})
    return pd.DataFrame(rows).set_index("variable")


def correlation_with_final(data: pd.DataFrame) -> pd.Series:
    """Pearson correlations with final score; associations are not causal."""
    return data[NUMERIC_COLUMNS].corr(numeric_only=True)["final_score"].sort_values(ascending=False)


def department_summary(data: pd.DataFrame) -> pd.DataFrame:
    """Summarize sample size and score averages by department."""
    return data.groupby("department", observed=True).agg(
        students=("student_id", "count"), mean_final_score=("final_score", "mean"),
        median_final_score=("final_score", "median"), mean_attendance_pct=("attendance_pct", "mean")
    ).sort_values("mean_final_score", ascending=False)


def identify_score_extremes(data: pd.DataFrame, n: int = 5) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return top and bottom n records, identified only by synthetic ID."""
    columns = ["student_id", "department", "final_score"]
    return (data.nlargest(n, "final_score")[columns].reset_index(drop=True),
            data.nsmallest(n, "final_score")[columns].reset_index(drop=True))
