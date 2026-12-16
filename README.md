# The Impact of Remote Work Formats on Employee Emotional Burnout: Focusing on Boundary Blurring and Psychosocial Stressors

**Research Project — Statistics and Data Science**

## 1. Research Overview

This research examines the relationship between remote work formats, work-life boundary blurring, psychosocial stressors, and employee emotional burnout.

The study focuses on workplace telepressure, job autonomy, social availability norms, and work-related activities outside regular working hours.

The research applies quantitative statistical methods to investigate how these workplace factors are associated with employee burnout.

## 2. Research Objectives

The main objectives of this research are:

- To examine the relationship between psychosocial factors and employee burnout.
- To compare burnout outcomes across different remote work formats.
- To evaluate the internal consistency of questionnaire scales.
- To investigate relationships between telepressure, autonomy, social norms, and burnout.
- To explore the potential moderating role of work format.

## 3. Dataset

The study uses secondary quantitative survey data obtained from the DANS Data Station repository.

**Dataset:** Data social norm, telepressure, autonomy, burnout

**Source:** DANS Data Station

**Dataset DOI:** https://doi.org/10.17026/DANS-Z9B-7FEJ

**Original dataset:** https://ssh.datastations.nl/dataset.xhtml?persistentId=doi:10.17026/DANS-Z9B-7FEJ

**Final analytical sample:** 229 observations

**Data type:** Secondary quantitative survey data.

The original dataset is not redistributed in this repository unless permitted by the original data license.

## 4. Research Variables

The study examines the following variables:

- Remote work format
- Emotional exhaustion
- Mental distance
- Emotional impairment
- Cognitive impairment
- Workplace telepressure
- Job autonomy
- Social availability norms
- Work outside regular working hours

Employee burnout is the main outcome of the research.

## 5. Statistical Methods

The research uses the following statistical techniques:

- Descriptive statistics
- Cronbach's alpha reliability analysis
- Spearman rank correlation
- Kruskal–Wallis test
- Pairwise Mann–Whitney U tests with Holm correction
- Multiple linear regression
- HC3 heteroscedasticity-robust standard errors
- Moderation analysis
- Variance Inflation Factor (VIF)
- Five-fold cross-validation

## 6. Repository Structure

```text
Remote_Work_Task3/
│
├── data/
│
├── docs/
│   ├── research_proposal.md
│   ├── literature_review.md
│   ├── methodology.md
│   └── domain_model.md
│
├── figures/
│
├── logs/
│
├── notebooks/
│   └── remote_work_burnout_final_analysis (1).ipynb
│
├── results/
│
├── src/
│   ├── main.py
│   └── prepare_data.py
│
├── config.yaml
├── environment.yml
├── requirements.txt
├── .gitignore
├── Dockerfile
├── LICENSE
└── README.md
```

## 7. Installation

Clone the repository:

```bash
git clone https://github.com/Kabdygali/Remote_Work_Task3.git
cd Remote_Work_Task3
```

Create and activate the Conda environment:

```bash
conda env create -f environment.yml
conda activate burnout-study
```

Alternatively, install dependencies using pip:

```bash
pip install -r requirements.txt
```

## 8. Dataset Preparation

Download the original dataset from the official DANS Data Station repository.

Place the dataset in the following directory:

```text
data/burnout_remote_work.csv
```

The original dataset is not included in this repository unless redistribution is permitted.

## 9. Running the Analysis

The main analysis is available in the Jupyter Notebook:

```text
notebooks/remote_work_burnout_final_analysis (1).ipynb
```

Open the notebook using Jupyter Notebook or JupyterLab and execute the cells sequentially after providing the required dataset.

The repository also includes Python scripts in the `src/` directory for data preparation and reproducible execution.

## 10. Research Outputs

The analysis generates statistical results and visualizations.

The `results/` directory contains:

- Descriptive statistics
- Cronbach's alpha reliability results
- Spearman correlation coefficients and p-values
- Kruskal–Wallis test results
- Pairwise Mann–Whitney U test results
- Primary and secondary regression coefficients
- VIF results
- Breusch–Pagan test results
- Moderation analysis results
- Cross-validation results

The `figures/` directory contains:

- Correlation heatmaps
- Burnout comparisons across work formats
- Telepressure and exhaustion visualizations
- Regression diagnostic plots
- Cross-validation performance plots

## 11. Authors

**Zhansaya Nurdaulet and Nazerke Kabygali**

School of Digital Technologies  
Statistics and Data Science  
Narxoz University  
Almaty, Kazakhstan

**Academic Year:** 2026

## 12. License

This project is distributed under the MIT License.

The original dataset remains subject to its own access and redistribution conditions.
