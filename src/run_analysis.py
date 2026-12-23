"""Run the complete project pipeline from repository root."""
from __future__ import annotations
import json
from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.data_generation import save_raw_data
from src.data_cleaning import clean_student_data
from src.statistical_analysis import describe_numeric, department_summary, correlation_with_final, identify_score_extremes
from src.visualization import create_figures


def main() -> None:
    raw_path = ROOT / "data/raw/student_data.csv"
    clean_path = ROOT / "data/processed/cleaned_student_data.csv"
    report_dir = ROOT / "reports"
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    clean_path.parent.mkdir(parents=True, exist_ok=True)
    report_dir.mkdir(parents=True, exist_ok=True)
    raw = save_raw_data(raw_path)
    clean, quality = clean_student_data(raw)
    clean.to_csv(clean_path, index=False)
    stats = describe_numeric(clean)
    dept = department_summary(clean)
    corr = correlation_with_final(clean)
    high, low = identify_score_extremes(clean)
    figures = create_figures(clean, ROOT / "outputs/visualizations")
    stats.to_csv(report_dir / "descriptive_statistics.csv")
    dept.to_csv(report_dir / "department_summary.csv")
    clean["final_score"].describe().to_csv(report_dir / "final_score_summary.csv", header=["value"])
    (report_dir / "data_quality_summary.json").write_text(json.dumps(quality, indent=2), encoding="utf-8")
    winning = str(dept.index[0])
    attendance_corr = float(corr["attendance_pct"])
    study_corr = float(corr["study_hours_per_week"])
    q1, q3 = clean["final_score"].quantile([0.25, 0.75])
    iqr = q3 - q1
    outlier_count = int(((clean["final_score"] < q1 - 1.5 * iqr) | (clean["final_score"] > q3 + 1.5 * iqr)).sum())
    report = f'''# Student Performance Analysis — Results\n\n> **Data notice:** All records are synthetic, generated with a fixed seed for demonstration. Findings describe this simulated sample only and should not be generalized to real students. Correlation is not evidence of causation.\n\n## Dataset and data quality\n\nThe raw dataset has **{quality['raw_rows']:,} rows**. Cleaning removed **{quality['duplicate_rows_removed']} exact duplicate rows**, treated out-of-range measurements as missing, standardized categories, and imputed missing values. The cleaned dataset contains **{len(clean):,} rows and {clean.shape[1]} columns**, with {quality['remaining_missing_cells']} missing cells remaining. The raw CSV is retained unchanged.\n\n## Key descriptive results\n\n- Mean final score: **{clean.final_score.mean():.2f}**; median: **{clean.final_score.median():.2f}**; standard deviation: **{clean.final_score.std():.2f}**.\n- Department with the highest observed mean final score: **{winning}** (**{dept.iloc[0]['mean_final_score']:.2f}**, n={int(dept.iloc[0]['students'])}).\n- Pearson correlation of attendance with final score: **r = {attendance_corr:.2f}**.\n- Pearson correlation of weekly study hours with final score: **r = {study_corr:.2f}**. These are sample associations, not causal effects.\n- Synthetic top score: **{high.iloc[0]['final_score']:.1f}** ({high.iloc[0]['student_id']}); lowest: **{low.iloc[0]['final_score']:.1f}** ({low.iloc[0]['student_id']}).\n- Tukey IQR rule flags **{outlier_count}** final-score values as potential outliers; this statistical flag is not a reason to remove a record automatically.\n\n## Department summary\n\n{dept.to_markdown(floatfmt='.2f')}\n\n## Interpretation and limitations\n\nThe data-generating process intentionally builds relationships among study hours, attendance, assessment scores, and the final score; therefore, observed correlations are expected by construction. It is not empirical evidence about learning outcomes. The data are cross-sectional, synthetic, and omit socioeconomic context, course difficulty, prior achievement, and uncertainty from any sampling frame. Department differences should be treated as descriptive only.\n\n## Figures\n\n''' + '\n'.join(f'![{p.stem.replace("_", " ")}](figures/{p.name})' for p in figures) + '\n'
    (report_dir / "analysis_report.md").write_text(report.replace("](figures/", "](../outputs/visualizations/"), encoding="utf-8")
    print(f"Pipeline complete: {len(raw):,} raw rows → {len(clean):,} cleaned rows")
    print(f"Top department by mean final score: {winning} ({dept.iloc[0]['mean_final_score']:.2f})")
    print(f"Correlations with final score: attendance={attendance_corr:.3f}; study hours={study_corr:.3f}")
    print(f"Saved {len(figures)} figures under outputs/visualizations/ and reports under reports/")

if __name__ == "__main__":
    main()
