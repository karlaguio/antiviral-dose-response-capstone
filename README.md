# Antiviral Dose-Response Capstone

## Integrating Experimental and Computational Methods for Antiviral Dose-Response Analysis

## About the project

This project builds on summer research in molecular virology involving HSV-1, cell viability assays, viral growth assays and antiviral dose-response analysis.

The main idea is to explore what happens between collecting experimental measurements and reporting a value such as IC50 or CC50. Getting a number from a fitted curve is one thing, but knowing how reliable that number is can be more difficult.

The goal is to develop a Python workflow that makes this process easier to reproduce, understand and evaluate.

## Research question

How can a reproducible computational workflow improve the analysis, interpretation, and accessibility of antiviral dose-response data in academic research settings?

## What the workflow does

- Generates synthetic dose-response data with known parameters.
- Fits a four-parameter logistic (4PL) curve.
- Estimates the midpoint of the curve and the absolute 50% response crossing when it exists.
- Calculates an approximate confidence interval for the midpoint.
- Checks for situations where the fitted estimate may not be reliable.
- Compares the results across different simulated experimental conditions.

IC50 describes the concentration associated with 50% inhibition, while CC50 describes the concentration associated with a 50% reduction in cell viability. The midpoint of a fitted 4PL curve does not necessarily equal either of these absolute 50% values.

All data in this workflow are synthetic. No unpublished laboratory measurements are included.

## Files

| File | Purpose |
| --- | --- |
| generate_data.py | Creates the synthetic datasets and defines the 4PL equation. |
| fit_model.py | Fits the model and calculates estimates, uncertainty and warnings. |
| run_validation.py | Runs four example scenarios and saves the results and plots. |
| test_workflow.py | Contains small checks for the main parts of the workflow. |
| requirements.txt | Lists the Python libraries needed. |
| docs/computational-workflow.md | Explains the methods, simulation settings and limitations. |

## How to run it

From the repository folder:

```bash
python -m pip install -r requirements.txt
python run_validation.py
python -m unittest test_workflow
```

The generated datasets will be in data/ and the summary table and plots will be in results/.

## Next steps

The four synthetic examples are an initial demonstration. More work is needed to evaluate how well the workflow performs across repeated simulations and different types of data. A researcher-facing interface is also a possible extension.

The technical capstone report will connect the experimental motivation with the computational methods, results and limitations.
