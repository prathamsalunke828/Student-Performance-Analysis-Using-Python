"""Create publication-ready exploratory charts for student performance."""
from __future__ import annotations
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

PALETTE = "#2864a5"


def create_figures(data: pd.DataFrame, output_dir: str | Path) -> list[Path]:
    """Save a set of labeled figures and return their paths."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", context="notebook", font_scale=1.0)
    paths: list[Path] = []

    def save(fig, filename):
        fig.tight_layout()
        path = out / filename
        fig.savefig(path, dpi=160, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        paths.append(path)

    fig, ax = plt.subplots(figsize=(9, 5.3))
    sns.histplot(data=data, x="final_score", bins=20, kde=True, color=PALETTE, ax=ax)
    ax.set(title="Distribution of final scores", xlabel="Final score (0–100)", ylabel="Number of students")
    save(fig, "score_distribution.png")

    summary = data.groupby("department", observed=True)["final_score"].mean().sort_values()
    fig, ax = plt.subplots(figsize=(9, 5.3))
    summary.plot.barh(ax=ax, color="#4d8fbd")
    ax.set(title="Average final score by department", xlabel="Mean final score (0–100)", ylabel="Department")
    save(fig, "department_average_scores.png")

    fig, ax = plt.subplots(figsize=(8.5, 5.4))
    sns.regplot(data=data, x="attendance_pct", y="final_score", scatter_kws={"alpha": .35, "s": 22},
                line_kws={"color": "#c44e52"}, ax=ax)
    ax.set(title="Attendance and final score", xlabel="Attendance (%)", ylabel="Final score (0–100)")
    save(fig, "attendance_vs_final_score.png")

    fig, ax = plt.subplots(figsize=(8.5, 5.4))
    sns.regplot(data=data, x="study_hours_per_week", y="final_score", scatter_kws={"alpha": .35, "s": 22},
                line_kws={"color": "#c44e52"}, ax=ax)
    ax.set(title="Study hours and final score", xlabel="Study hours per week", ylabel="Final score (0–100)")
    save(fig, "study_hours_vs_performance.png")

    fig, ax = plt.subplots(figsize=(8.5, 5.4))
    sns.boxplot(data=data, x="gender", y="final_score", hue="gender", legend=False, palette="Set2", ax=ax)
    ax.set(title="Final score distribution by gender", xlabel="Gender", ylabel="Final score (0–100)")
    save(fig, "gender_performance_comparison.png")

    numeric = data.select_dtypes(include="number")
    fig, ax = plt.subplots(figsize=(9, 7))
    sns.heatmap(numeric.corr(), annot=True, fmt=".2f", cmap="vlag", center=0, square=True,
                linewidths=.5, cbar_kws={"label": "Pearson correlation"}, ax=ax)
    ax.set(title="Correlation heatmap of numeric variables")
    save(fig, "correlation_heatmap.png")

    fig, ax = plt.subplots(figsize=(9, 5.4))
    sns.boxplot(data=data, x="department", y="final_score", hue="department", legend=False, palette="pastel", ax=ax)
    ax.tick_params(axis="x", rotation=18)
    ax.set(title="Final score spread and potential outliers by department", xlabel="Department", ylabel="Final score (0–100)")
    save(fig, "department_score_boxplots.png")

    top_students = data.nlargest(12, "final_score").sort_values("final_score")
    fig, ax = plt.subplots(figsize=(12, 6))
    top_students.set_index("student_id")[["assignment_score", "exam_score", "final_score"]].plot(
        kind="bar", ax=ax, width=.82, color=["#82b1d3", "#4d8fbd", "#1f5c85"]
    )
    ax.set(title="Assessment mark comparison for 12 highest-scoring students",
           xlabel="Synthetic student ID", ylabel="Marks (0–100)")
    ax.tick_params(axis="x", rotation=40)
    ax.legend(title="Assessment")
    save(fig, "student_marks_comparison.png")
    return paths
