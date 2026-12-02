# ADST_Gaurav — Data Science & Analytics Coursework

This repository contains data-science mini projects, case studies, notebooks, datasets and accompanying PDF reports.

## Mini Project 04 — Salary Prediction

**Notebook:** [Salary.ipynb](Mini%20Project%2004/Salary.ipynb)  
**Dataset:** [Salary_Data.csv](Mini%20Project%2004/Salary_Data.csv)

The notebook loads a 30-row dataset containing years of experience and salary, explores it with pandas, splits the records into training and test sets, fits a scikit-learn `LinearRegression` model and evaluates the test predictions with the R² score.

The committed notebook output reports an R² score of approximately **0.9429**, using `train_test_split(test_size=0.2, random_state=12)`. This is notebook/model output, not a browser application screenshot.

## Other coursework

- Mini Project 01 — trends dataset notebook and report
- Mini Project 02 — online food delivery analysis notebook and report
- Mini Project 03 — case study/report and dataset
- Mini Project 05 — house price analysis notebook and report
- Mini Project 06 — claimants analysis notebook and report
- Case Studies 01–03

Each project folder contains the relevant notebook or script, dataset and/or PDF report.

## Reproducing the Salary analysis

Install the notebook dependencies:

```bash
python -m pip install pandas numpy matplotlib scikit-learn jupyter
```

Open the notebook:

```bash
jupyter notebook "Mini Project 04/Salary.ipynb"
```

Keep `Salary_Data.csv` in the same directory as the notebook so its existing relative path resolves.

## Screenshot scope

This repository is primarily notebook-based analytics rather than a web application. The image below is a browser capture of the saved output from `Mini Project 04/Salary.ipynb`; it is notebook evidence, not a web-app screenshot.

![Salary regression notebook output](docs/screenshots/01-salary-regression-notebook.png)

[Open the exported notebook HTML](docs/screenshots/salary-regression.html).
