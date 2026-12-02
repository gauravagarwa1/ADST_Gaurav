# ADST_Gaurav — Data Science & Analytics Coursework

This repository contains data-science mini projects, case studies, notebooks, datasets, and accompanying PDF reports.

## Mini Project 04 — Salary Prediction

**Notebook:** [Salary.ipynb](Mini%20Project%2004/Salary.ipynb)  
**Dataset:** [Salary_Data.csv](Mini%20Project%2004/Salary_Data.csv)

The notebook reads a 30-row dataset with years of experience and salary, explores the data using pandas, splits the data into training and test sets, fits a scikit-learn `LinearRegression` model, and evaluates it with the R² score.

### Analysis output

![Salary vs years of experience linear regression analysis](docs/screenshots/01-salary-regression-analysis.jpg)

The chart was generated from the repository's `Salary_Data.csv` and follows the notebook's `train_test_split(test_size=0.2, random_state=12)` and `LinearRegression` workflow. The displayed test-set R² score is approximately **0.9429**. This is a static analytical output, not an application UI screenshot.

## Other coursework

The repository also contains:
- Mini Project 01 — trends dataset notebook and report
- Mini Project 02 — online food delivery analysis notebook and report
- Mini Project 03 — case study/report and dataset
- Mini Project 05 — house price analysis notebook and report
- Mini Project 06 — claimants analysis notebook and report
- Case Studies 01–03

Each project folder contains the relevant notebook/script, dataset, and/or PDF report.

## Reproducing the Salary analysis

Install the core notebook dependencies:

```bash
python -m pip install pandas numpy matplotlib scikit-learn jupyter
```

Open the notebook from the repository root:

```bash
jupyter notebook "Mini Project 04/Salary.ipynb"
```

Keep `Salary_Data.csv` in the same directory as the notebook when running its existing relative file path.

## Screenshot note

This repository primarily contains notebook-based analytics rather than a web application. The screenshot above is a chart output generated from the included dataset and model workflow. The remaining projects are notebooks, scripts, datasets, and PDF reports; no separate web UI screenshots are applicable to those files.
