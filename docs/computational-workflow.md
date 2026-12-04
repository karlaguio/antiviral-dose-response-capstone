# Preliminary computational workflow

## Running the analysis

From the repository root, run:

```bash
python -m pip install -r requirements.txt
python run_validation.py
python -m unittest test_workflow
```

Running the script creates the synthetic CSV files in data/ and saves a results table and plots in results/. These are simulated data, not measurements from the lab.

## Simulation design

The starting point is a curve with a known top (100%), bottom (0%), midpoint (5 micromolar) and slope (1.2). Knowing these values lets us check how close the fitted model gets to the original curve. Each concentration has three simulated replicates. Random Gaussian noise is added using seed 42, without clipping responses to 0–100%. The noise levels are chosen for the simulation, not measured in a real assay.

| Scenario | Concentrations (micromolar) | Noise SD (percentage points) |
| --- | --- | --- |
| Baseline | 0.01, 0.1, 0.5, 1, 5, 10, 50, 100 | 2 |
| Noisy | Same as baseline | 12 |
| Incomplete | 0.01, 0.05, 0.1, 0.2, 0.5, 1 | 2 |
| Sparse | 0.1, 1, 10, 100 | 2 |

## Fitting and interpretation

The workflow uses nonlinear least squares to fit a decreasing four-parameter logistic (4PL) curve. An important distinction here is that the midpoint is halfway between the fitted top and bottom, which is not always 50% response. The code therefore also calculates the absolute 50% crossing when it exists.

To get an idea of how uncertain the midpoint estimate is, the code calculates an approximate 95% confidence interval. It uses the fitted covariance and a Student t critical value on the log concentration scale, then converts the endpoints back to concentration units. This assumes independent, roughly normal residuals. The interval may not be reliable when the curve is poorly defined or a parameter is near its numerical limit. It is only an interval for the midpoint, not the absolute 50% crossing.

The workflow flags estimates outside the measured range, missing observed 50% crossings, sparse designs, parameters near numerical bounds, and intervals extending beyond the tested range.

## Checking the results

Run the validation script to generate the numerical results before using them in the report. Compare the estimated midpoint with the known value of 5 micromolar. Look at the relative error, confidence interval, RMSE and warning messages together. A small residual error by itself does not mean that a midpoint is reliable.

## Limitations

These four examples use a single random seed. They are a starting point, not comprehensive validation. Repeated simulations would help evaluate bias, failure rates and confidence interval coverage. Real assay data may also have correlated replicates, changing variance or a response that does not follow a logistic curve. The numerical parameter limits used here are not universal biological constraints.
