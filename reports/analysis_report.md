# Student Performance Analysis — Results

> **Data notice:** All records are synthetic, generated with a fixed seed for demonstration. Findings describe this simulated sample only and should not be generalized to real students. Correlation is not evidence of causation.

## Dataset and data quality

The raw dataset has **1,203 rows**. Cleaning removed **3 exact duplicate rows**, treated out-of-range measurements as missing, standardized categories, and imputed missing values. The cleaned dataset contains **1,200 rows and 10 columns**, with 0 missing cells remaining. The raw CSV is retained unchanged.

## Key descriptive results

- Mean final score: **55.12**; median: **54.65**; standard deviation: **13.85**.
- Department with the highest observed mean final score: **Business** (**57.06**, n=234).
- Pearson correlation of attendance with final score: **r = 0.34**.
- Pearson correlation of weekly study hours with final score: **r = 0.49**. These are sample associations, not causal effects.
- Synthetic top score: **100.0** (STU00652); lowest: **15.3** (STU00710).
- Tukey IQR rule flags **9** final-score values as potential outliers; this statistical flag is not a reason to remove a record automatically.

## Department summary

| department       |   students |   mean_final_score |   median_final_score |   mean_attendance_pct |
|:-----------------|-----------:|-------------------:|---------------------:|----------------------:|
| Business         |     234.00 |              57.06 |                57.15 |                 83.02 |
| Computer Science |     323.00 |              55.17 |                54.60 |                 81.46 |
| Biology          |     198.00 |              54.52 |                53.90 |                 82.75 |
| Engineering      |     272.00 |              54.33 |                53.90 |                 81.50 |
| Psychology       |     173.00 |              54.32 |                53.60 |                 83.24 |

## Interpretation and limitations

The data-generating process intentionally builds relationships among study hours, attendance, assessment scores, and the final score; therefore, observed correlations are expected by construction. It is not empirical evidence about learning outcomes. The data are cross-sectional, synthetic, and omit socioeconomic context, course difficulty, prior achievement, and uncertainty from any sampling frame. Department differences should be treated as descriptive only.

## Figures

![score distribution](../outputs/visualizations/score_distribution.png)
![department average scores](../outputs/visualizations/department_average_scores.png)
![attendance vs final score](../outputs/visualizations/attendance_vs_final_score.png)
![study hours vs performance](../outputs/visualizations/study_hours_vs_performance.png)
![gender performance comparison](../outputs/visualizations/gender_performance_comparison.png)
![correlation heatmap](../outputs/visualizations/correlation_heatmap.png)
![department score boxplots](../outputs/visualizations/department_score_boxplots.png)
![student marks comparison](../outputs/visualizations/student_marks_comparison.png)
