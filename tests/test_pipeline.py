"""Tests for deterministic generation, cleaning, and analytical helpers."""
import pandas as pd
import pytest
from src.data_generation import generate_student_data
from src.data_cleaning import clean_student_data
from src.data_exploration import explore_dataset
from src.data_manipulation import (add_performance_band, department_average_scores,
                                   filter_high_performers, select_student_fields,
                                   sort_by_final_score)
from src.statistical_analysis import describe_numeric, department_summary


def test_generator_is_reproducible_and_includes_intended_duplicates():
    first = generate_student_data(500, seed=12)
    second = generate_student_data(500, seed=12)
    pd.testing.assert_frame_equal(first, second)
    assert len(first) == 503
    assert first.duplicated().sum() == 3


def test_cleaning_does_not_mutate_raw_and_removes_issues():
    raw = generate_student_data(500, seed=42)
    original = raw.copy(deep=True)
    cleaned, summary = clean_student_data(raw)
    pd.testing.assert_frame_equal(raw, original)
    assert len(cleaned) == 500
    assert summary["duplicate_rows_removed"] == 3
    assert cleaned.isna().sum().sum() == 0
    assert cleaned["attendance_pct"].between(0, 100).all()
    assert cleaned["final_score"].between(0, 100).all()


def test_cleaner_rejects_missing_required_fields():
    with pytest.raises(ValueError, match="Missing required columns"):
        clean_student_data(pd.DataFrame({"student_id": ["A"]}))


def test_small_generation_is_rejected():
    with pytest.raises(ValueError, match="at least 20"):
        generate_student_data(10)


def test_statistics_and_department_summary_are_well_formed():
    clean, _ = clean_student_data(generate_student_data(120, seed=99))
    stats = describe_numeric(clean)
    groups = department_summary(clean)
    assert {"mean", "median", "mode", "minimum", "maximum", "range", "variance_sample", "std_dev_sample"} <= set(stats.columns)
    assert "final_score" in stats.index
    assert len(groups) == 5
    assert groups["students"].sum() == len(clean)


def test_exploration_and_pandas_manipulations():
    clean, _ = clean_student_data(generate_student_data(150, seed=88))
    profile = explore_dataset(clean)
    assert profile["shape"] == clean.shape
    assert "final_score" in profile["numerical_columns"]
    assert profile["duplicate_rows"] == 0
    selected = select_student_fields(clean)
    assert list(selected.columns) == ["student_id", "student_name", "department", "final_score"]
    high = filter_high_performers(clean, 85)
    assert (high["final_score"] >= 85).all()
    ordered = sort_by_final_score(clean)
    assert ordered["final_score"].is_monotonic_decreasing
    bands = add_performance_band(clean)
    assert "performance_band" in bands.columns
    grouped = department_average_scores(clean)
    assert len(grouped) == 5
    assert "assignment_score" in grouped.columns and "exam_score" in grouped.columns
