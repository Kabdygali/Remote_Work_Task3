# Domain Model

## 1. Research Model Overview

This study examines the relationships between remote work arrangements, psychosocial workplace factors, and employee burnout.
The conceptual model focuses on how workplace communication pressure, job autonomy, availability norms, and work outside regular working hours are associated with employee burnout.

## 2. Main Components

**Input Variables**
- Remote work arrangement
- Workplace telepressure
- Job autonomy
- Availability norms
- Work outside regular working hours

**Outcome Variable**
- Overall employee burnout score

**Analytical Components**
- Descriptive statistical analysis
- Reliability analysis
- Correlation analysis
- Group comparison
- Multiple linear regression
- Predictive model evaluation

## 3. Conceptual Relationships

The research model proposes that psychosocial workplace factors may be associated with differences in employee burnout.
Higher telepressure is expected to be positively associated with burnout, while greater job autonomy is expected to be negatively associated with burnout.
The study also examines whether burnout differs across remote work arrangements and whether psychosocial predictors improve predictive performance.

## 4. Research Model Diagram

The conceptual structure can be represented as follows:

```mermaid
flowchart TD
    A[Remote Work Arrangement] --> E[Employee Burnout]
    B[Workplace Telepressure] --> E
    C[Job Autonomy] --> E
    D[Availability Norms] --> E
    F[Work Outside Regular Hours] --> E
    E --> G[Statistical Analysis and Model Evaluation]
```

## 5. Interpretation

The model represents the main variables and relationships investigated in this study. The arrows indicate relationships examined through statistical analysis and do not imply causation.
Because the study uses cross-sectional survey data, the findings are interpreted as associations rather than causal effects.

## 6. Analytical Workflow

The analytical workflow consists of the following stages:

1. **Data Input:** The survey dataset is loaded into the Python environment.
2. **Data Preparation:** The dataset is inspected, and the variables required for the analysis are selected and prepared.
3. **Descriptive Analysis:** Descriptive statistics are calculated to understand the main characteristics of the data.
4. **Reliability Assessment:** Cronbach's alpha is calculated to evaluate the internal consistency of the measurement scales.
5. **Statistical Analysis:** Spearman correlation, Kruskal–Wallis tests, pairwise Mann–Whitney U tests, and multiple linear regression are applied.
6. **Predictive Evaluation:** Predictive models are evaluated using five-fold cross-validation and compared using RMSE, MAE, and R².
7. **Results and Visualization:** Statistical findings are summarized in tables and visualized using Python.

## 7. Expected Outputs

The analytical workflow produces the following outputs:

- Descriptive statistics for the main research variables.
- Reliability coefficients for the measurement scales.
- Correlation results between psychosocial factors and burnout.
- Group comparison results across work arrangements.
- Multiple regression estimates and diagnostic results.
- Predictive model performance metrics.
- Scientific figures illustrating the main findings.

## 8. Model Scope and Limitations

The domain model describes the variables and statistical relationships investigated in the study. It does not establish causal relationships.
The analysis is based on cross-sectional survey data. Therefore, the results represent statistical associations within the observed sample and should not be interpreted as proof of causation.
