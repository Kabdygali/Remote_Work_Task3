# The Impact of Remote Work Formats on Employee Emotional Burnout: Focusing on Boundary Blurring and Psychosocial Stressors

## Authors

- Zhansaya Nurdaulet
- Kabdygali Nazerke

Narxoz University
School of Digital Technologies
Statistics and Data Science
2026

## 1. Project Overview

This research investigates the relationship between remote work
formats, boundary-related behaviors, psychosocial stressors,
and employee burnout.

The study examines whether telepressure, autonomy, availability
norms, and after-hours work provide additional explanatory and
predictive value beyond remote work arrangements.

## 2. Research Questions

- RQ1: How are psychosocial stressors and after-hours work
  associated with employee burnout?
- RQ2: Does burnout differ across remote work arrangements?
- RQ3: Do psychosocial variables improve burnout prediction
  compared with a work-format-only baseline?

## 3. Dataset

The study uses secondary survey data from the DANS Data Station.

- Observations: 229
- Original variables: 54
- Missing values: 0
- Duplicate observations: 0
- Data type: Cross-sectional survey

Dataset DOI: 10.17026/DANS-Z9B-7FEJ

Original source:
https://doi.org/10.17026/DANS-Z9B-7FEJ

### Main Variables

| Variable | Description |
|---|---|
| Thuiswerk | Remote work arrangement |
| Werk_buitenwerktijd | After-hours work |
| TP | Workplace telepressure |
| AUT | Work autonomy |
| Socnorm | Availability norms |
| BK | Overall burnout |
| Uitputting | Exhaustion |
| Mentdist | Mental distance |
| Emotie | Emotional impairment |
| Cognitie | Cognitive impairment |

After-hours work is treated as a limited behavioral proxy
for boundary blurring rather than a direct measurement.

## 4. Methodology

The analytical pipeline includes:

- Data validation and preprocessing
- Descriptive statistics
- Cronbach's alpha reliability analysis
- Spearman correlation analysis
- Kruskal-Wallis tests
- Pairwise Mann-Whitney U tests
- Holm multiple-testing correction
- Multiple linear regression with HC3 robust standard errors
- Variance Inflation Factor analysis
- Regression diagnostics
- Exploratory moderation analysis
- Five-fold cross-validation
- Baseline model comparison

## 5. Main Results

| Metric | Result |
|---|---:|
| Sample size | 229 |
| Burnout reliability | 0.947 |
| Telepressure reliability | 0.898 |
| Autonomy reliability | 0.853 |
| Availability norms reliability | 0.915 |
| Telepressure-burnout correlation | 0.336 |
| Autonomy-burnout correlation | -0.319 |
| Primary regression R-squared | 0.203 |
| Adjusted R-squared | 0.181 |
| Telepressure coefficient | 0.472 |
| Autonomy coefficient | -1.149 |

Telepressure was positively associated with burnout,
while autonomy was negatively associated with burnout.

After-hours work and availability norms were not statistically
significant in the primary adjusted regression model.

## 6. Baseline and Model Comparison

| Model | RMSE | MAE | R2 |
|---|---:|---:|---:|
| M0: Mean baseline | 12.7134 | 10.0293 | -0.0065 |
| M1: Work format | 12.7029 | 9.8905 | -0.0049 |
| M2: After-hours work added | 12.7660 | 9.9553 | -0.0149 |
| M3: Telepressure and norms added | 12.0311 | 9.3320 | 0.0986 |
| M4: Autonomy added | 11.8006 | 9.2476 | 0.1328 |

The final model achieved the lowest cross-validated RMSE
and MAE among the evaluated models.

Compared with the mean baseline, M4 achieved:

- RMSE reduction: 7.18%
- MAE reduction: 7.80%
- Out-of-fold R-squared: 0.1328

These improvements are descriptive and have not been
established through formal statistical comparison.

## 7. Repository Structure

```text
Remote_Work_Burnout_Final/
|
|-- data/
|   |-- README.md
|   |-- burnout_remote_work.csv
|
|-- notebooks/
|   |-- Final_Analysis.ipynb
|
|-- src/
|   |-- prepare_data.py
|   |-- main.py
|
|-- results/
|-- figures/
|-- logs/
|
|-- config.yaml
|-- requirements.txt
|-- .python-version
|-- .gitignore
|-- LICENSE
|-- README.md
```

## 8. Reproducibility

### Environment

Python 3.14.6

Required package versions are specified in requirements.txt.

### Installation and Execution

Clone the repository:

```bash
git clone https://github.com/zhansayanurdaulet00/Remote_Work_Burnout_Final.git
cd Remote_Work_Burnout_Final
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the complete analytical pipeline:

```bash
python src/main.py
```

The pipeline validates the dataset, executes the analytical
notebook, generates statistical results, and records execution logs.

The executed notebook is saved in the results directory.
Statistical CSV exports are generated in notebooks/results/.
Execution logs are saved in logs/run.txt.

## 9. Evaluation Metrics

Primary predictive metric:

- Root Mean Squared Error (RMSE)

Secondary predictive metrics:

- Mean Absolute Error (MAE)
- Out-of-fold R-squared

Statistical evaluation:

- Regression coefficients
- Robust standard errors
- Confidence intervals
- P-values
- Cronbach's alpha
- Variance Inflation Factor

## 10. Limitations

- Cross-sectional design does not establish causality.
- Self-reported measurements may introduce response bias.
- Remote work groups have unequal sample sizes.
- After-hours work is an indirect proxy for boundary blurring.
- Predictive performance remains modest.
- External validation is required.

## 11. Future Research

- Longitudinal data collection
- Direct measurement of work-life boundary blurring
- Larger and more balanced samples
- External model validation
- Additional organizational and individual predictors

## 12. License

Project source code is distributed under the MIT License.

The original dataset remains subject to its own licensing
and usage conditions.

## 13. Acknowledgments

Narxoz University
School of Digital Technologies
Statistics and Data Science

Final Research Project, 2026.
