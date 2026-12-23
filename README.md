# Student Performance Analysis Using Python

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Data](https://img.shields.io/badge/data-synthetic-orange)](#dataset-description)

A beginner-friendly but professionally structured portfolio project based on **Data Science Fundamentals — Solutions to the Given Objectives**. It addresses both assessment objectives: setting up a Python/Jupyter data-science environment and applying Pandas, statistics, Matplotlib, and Seaborn to a realistic student-performance dataset.

> **Synthetic data notice:** all 1,200 student records are artificial. No real student information is used. The dataset's patterns are partly built into its generator, so findings are for learning the workflow—not evidence about actual learners or institutions.

## Project objectives

### Objective 1 — Set up the data-science environment

Install Python 3, create and activate an isolated virtual environment, install Jupyter Notebook/JupyterLab and the required libraries, verify versions/imports, and run a notebook from beginning to end.

### Objective 2 — Complete practical exercises

Create and inspect a dataset; select, filter, sort, group, derive and categorize values with Pandas; identify and handle missing values, duplicates and invalid data; calculate descriptive statistics and correlations; visualize patterns; and explain findings without claiming causation from correlation.

## Problem statement

Demonstrate how a data analyst can explore a student-level dataset, prepare it for analysis, summarize results by department and assessment, and communicate patterns with clear visualizations. This is a learning example—not an operational student-monitoring system or a basis for educational decisions.

## Technologies

Python 3.10+, Pandas, NumPy, Matplotlib, Seaborn, IPython, Jupyter Notebook/JupyterLab, Git, and GitHub. Tests use pytest.

## Dataset description

The fixed-seed generator (`2025`) creates 1,200 synthetic student records and adds three exact duplicate rows to the raw CSV. A small selection of values are intentionally missing, inconsistent, or out of range to support cleaning exercises. Columns include synthetic student ID/name, department, age, gender, attendance, weekly study hours, assignment marks, exam marks, and final score.

- `data/raw/student_data.csv`: 1,203 raw rows (including 3 duplicates and intentionally injected quality issues); never overwritten by cleaning.
- `data/processed/cleaned_student_data.csv`: cleaned 1,200-row dataset. Exact duplicates are removed, category text normalized, invalid numeric ranges treated as missing, numeric gaps imputed with department medians then global medians, and categorical gaps filled with the mode.

Imputation is a transparent teaching choice, not a universal recommendation. A real analysis should examine missingness assumptions and compare strategies.

## Workflow and practical Pandas exercises

1. **Load and explore:** display head/tail, shape, column names, data types, numerical/categorical fields, and descriptive statistics.
2. **Manipulate:** choose a subset of fields; filter high scores; sort student marks; derive performance bands; group by department and calculate assessment averages.
3. **Clean:** profile missing values and duplicates, retain the raw input unchanged, normalize category labels, handle invalid measurements and validate the clean result.
4. **Analyze:** compute mean, median, mode, minimum, maximum, range, sample variance, sample standard deviation, and Pearson correlations.
5. **Visualize:** create student marks comparison bars, a score histogram, attendance-vs-score and study-hours-vs-score scatter plots, department mean bars, gender comparison, department box plots, and a correlation heatmap.
6. **Report:** export computed summaries, figures, quality information, and a written interpretation with synthetic-data and correlation caveats.

### Key findings from the reproducible run

The cleaned sample has **1,200 records**. Its average final score is **55.12** (median **54.65**; standard deviation **13.85**). Business has the highest department average final score (**57.06**, n=234). Attendance and final score have Pearson r=**0.34**; weekly study hours and final score r=**0.49**. These are synthetic sample associations deliberately supported by the data generator—not causal effects or real-world estimates. See [`reports/analysis_report.md`](reports/analysis_report.md) for the full computed results.

## Visualizations

Charts are exported to `outputs/visualizations/` as high-resolution PNGs.

![Student mark comparison](outputs/visualizations/student_marks_comparison.png)

![Final score distribution](outputs/visualizations/score_distribution.png)

![Department average scores](outputs/visualizations/department_average_scores.png)

![Attendance and final score](outputs/visualizations/attendance_vs_final_score.png)

![Study hours and performance](outputs/visualizations/study_hours_vs_performance.png)

![Correlation heatmap](outputs/visualizations/correlation_heatmap.png)

## Project structure

```text
student-performance-analysis/
├── data/
│   ├── raw/student_data.csv
│   └── processed/cleaned_student_data.csv
├── notebooks/student_performance_analysis.ipynb
├── src/
│   ├── data_generation.py
│   ├── data_exploration.py
│   ├── data_manipulation.py
│   ├── data_cleaning.py
│   ├── statistical_analysis.py
│   ├── visualization.py
│   └── run_analysis.py
├── outputs/visualizations/
├── reports/
│   ├── analysis_report.md
│   ├── data_quality_summary.json
│   ├── descriptive_statistics.csv
│   └── department_summary.csv
├── tests/test_pipeline.py
├── README.md
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Installation and environment setup

1. Install a current stable Python 3 release from [python.org](https://www.python.org/downloads/). On Windows, select **Add Python to PATH** during installation. Verify in a terminal:

   ```bash
   # Windows: python --version (or py --version)
   # macOS/Linux:
   python3 --version
   ```

2. Clone this repository and enter the project directory:

   ```bash
   git clone https://github.com/prathamsalunke828/Data-Science-Fundamentals-End-to-End-Exploratory-Data-Analysis-and-Statistical-Insights.git
   cd Data-Science-Fundamentals-End-to-End-Exploratory-Data-Analysis-and-Statistical-Insights
   ```

3. Create and activate a virtual environment:

   ```bash
   # Windows PowerShell
   py -m venv .venv
   .venv\Scripts\Activate.ps1

   # Windows Command Prompt instead
   .venv\Scripts\activate.bat

   # macOS/Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. Install Jupyter and project libraries:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

   Dependencies include JupyterLab, classic Notebook, IPython, ipykernel, Pandas, NumPy, Matplotlib, Seaborn, and pytest.

5. Verify Python and library imports/versions:

   ```bash
   python -c "import sys,pandas,numpy,matplotlib,seaborn,IPython; print('Python:',sys.version.split()[0]); print('Pandas:',pandas.__version__); print('NumPy:',numpy.__version__); print('Matplotlib:',matplotlib.__version__); print('Seaborn:',seaborn.__version__); print('IPython:',IPython.__version__); print('Imports successful')"
   ```

6. Start an interface and open the notebook:

   ```bash
   jupyter lab
   # or
   jupyter notebook
   ```

   In the browser, open `notebooks/student_performance_analysis.ipynb`, select the project `.venv` Python kernel if prompted, and run all cells from top to bottom. The notebook includes saved example outputs; rerunning it recreates the deterministic data and charts.

## Run the pipeline and tests

From the repository root (with the environment activated):

```bash
python -m src.run_analysis
pytest -q
```

The pipeline recreates raw/cleaned CSVs, analysis tables, report, and exported charts. All processing writes to a separate clean file; source data remains unchanged.

## Interpretation, limitations, and future improvements

The generated data are synthetic, cross-sectional, and based on assumed relationships. Their correlations are expected by construction. They cannot establish that attendance or study time causes higher achievement, nor can departmental sample means be generalized. The project does not model uncertainty or conduct hypothesis tests. Future work could use a suitable licensed dataset, document a representative sampling design and privacy protections, compare imputation approaches, add uncertainty intervals and robust statistics, investigate outliers with domain context, and validate any predictive models with leakage and fairness checks.

## Version control and license

The repository is organized for Git and GitHub; use focused commits and review generated artifacts before publishing. Distributed under the MIT License; see [`LICENSE`](LICENSE).
