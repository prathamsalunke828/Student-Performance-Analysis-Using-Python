"""Generate a reproducible synthetic dataset for the portfolio project.

All records are artificial and do not describe real students. The raw file
intentionally includes a small number of quality issues for cleaning practice.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

DEFAULT_SEED = 2025
DEPARTMENTS = ["Computer Science", "Business", "Biology", "Engineering", "Psychology"]


def generate_student_data(n_students: int = 1_200, seed: int = DEFAULT_SEED,
                          include_quality_issues: bool = True) -> pd.DataFrame:
    """Return a synthetic, reproducible student-level dataset.

    Final score is constructed from assignment, exam, attendance and study-hour
    signals plus noise. This supports association analysis, not causal claims.
    """
    if n_students < 20:
        raise ValueError("n_students must be at least 20 to generate useful data")
    rng = np.random.default_rng(seed)
    departments = rng.choice(DEPARTMENTS, n_students, p=[.27, .19, .16, .22, .16])
    gender = rng.choice(["Female", "Male", "Non-binary"], n_students, p=[.49, .47, .04])
    ages = np.clip(np.rint(rng.normal(20.8, 2.1, n_students)), 17, 30).astype(int)
    study = np.clip(rng.gamma(2.4, 3.0, n_students), .2, 24)
    attendance = np.clip(rng.normal(82 + (study - 7) * .55, 11, n_students), 35, 100)
    dept_effects = {d: v for d, v in zip(DEPARTMENTS, [-1.0, 1.2, .3, 1.0, -.4])}
    dept = np.array([dept_effects[d] for d in departments])
    assignment = np.clip(47 + 1.0 * study + .16 * (attendance - 75) + dept + rng.normal(0, 11, n_students), 0, 100)
    exam = np.clip(39 + 1.28 * study + .19 * (attendance - 75) + dept + rng.normal(0, 14, n_students), 0, 100)
    final = np.clip(.38 * assignment + .62 * exam + .10 * (attendance - 75) + .34 * study + rng.normal(0, 6, n_students), 0, 100)
    frame = pd.DataFrame({
        "student_id": [f"STU{i:05d}" for i in range(1, n_students + 1)],
        "student_name": [f"Student {i:04d}" for i in range(1, n_students + 1)],
        "age": ages,
        "gender": gender,
        "department": departments,
        "attendance_pct": np.round(attendance, 1),
        "assignment_score": np.round(assignment, 1),
        "exam_score": np.round(exam, 1),
        "final_score": np.round(final, 1),
        "study_hours_per_week": np.round(study, 1),
    })
    if include_quality_issues:
        # Inject a modest, reproducible set of realistic issues into raw data.
        def inject(positions, column, values):
            valid = [position for position in positions if position < n_students]
            if valid:
                frame.loc[valid, column] = values if len(values) == len(valid) else values[:len(valid)]

        inject([13, 51, 87, 143, 291, 408, 617, 933], "attendance_pct", [np.nan] * 8)
        inject([38, 206, 772], "assignment_score", [np.nan] * 3)
        inject([74, 533], "department", [np.nan] * 2)
        inject([102, 654], "gender", [np.nan] * 2)
        inject([90, 590], "department", ["computer science", " BIOLOGY "])
        inject([118], "gender", ["female"])
        inject([311], "age", [16])
        inject([887], "attendance_pct", [108])
        inject([1040], "exam_score", [-4])
        inject([1111], "study_hours_per_week", [31])
        duplicate_indices = [i for i in [5, 69, 444] if i < n_students]
        frame = pd.concat([frame, frame.iloc[duplicate_indices]], ignore_index=True)
    return frame


def save_raw_data(output_path: str | Path, n_students: int = 1_200,
                  seed: int = DEFAULT_SEED) -> pd.DataFrame:
    """Generate data and save it as CSV, creating parent directories."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = generate_student_data(n_students=n_students, seed=seed)
    data.to_csv(path, index=False)
    return data


if __name__ == "__main__":
    destination = Path(__file__).resolve().parents[1] / "data" / "raw" / "student_performance_raw.csv"
    result = save_raw_data(destination)
    print(f"Wrote {len(result):,} synthetic raw rows to {destination}")
