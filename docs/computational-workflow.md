# Preliminary computational workflow

## Running the analysis

From the repository root, run:

```bash
python -m pip install -r requirements.txt
python run_validation.py
python -m unittest test_workflow
```

The analysis generates synthetic CSV files in data/ and writes a summary table and plots in results/. All inputs are simulated; no laboratory measurements are included.

## Simulation design

The generating curve has top = 100%, bottom = 0%, midpoint = 5 micromolar and slope = 1.2. Each concentration has three independent simulated observations. Gaussian noise is added without clipping, using seed 42. The noise levels are illustrative rather than measured.

| Scenario | Concentrations (micromolar) | Noise SD (percentage points) |
| --- | --- | --- |
| Baseline | 0.01, 0.1, 0.5, 1, 5, 10, 50, 100 | 2 |
| Noisy | Same as baseline | 12 |
| Incomplete | 0.01, 0.05, 0.1, 0.2, 0.5, 1 | 2 |
| Sparse | 0.1, 1, 10, 100 | 2 |

## Fitting and interpretation

The decreasing four-parameter logistic model is fitted by nonlinear least squares. The fitted midpoint corresponds to half the fitted response range. It is not necessarily the concentration corresponding to an absolute response of 50%. The latter is reported separately when the fitted curve crosses 50%.

An approximate 95% confidence interval for the relative midpoint is obtained on the log concentration scale using the fitted covariance and a Student t critical value, then transformed back. The interval assumes independent, approximately Gaussian residuals and can be unreliable near parameter bounds or with poorly identified models. It does not quantify uncertainty in the absolute 50% crossing.

The workflow flags estimates outside the measured range, missing observed 50% crossings, sparse designs, parameters near numerical bounds, and intervals extending beyond the tested range.

## Preliminary numerical example

These values were reproduced locally using the simulation and fitting calculations (NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0).

| Scenario | Fitted midpoint (micromolar) | Relative absolute error (%) | Approximate 95% interval (micromolar) | RMSE (percentage points) |
| --- | ---: | ---: | --- | ---: |
| Baseline | 5.082 | 1.65 | 4.749–5.440 | 1.562 |
| Noisy | 5.671 | 13.43 | 4.416–7.283 | 9.145 |
| Incomplete | 6.029 | 20.58 | 5.13e-31–7.09e31 | 1.583 |
| Sparse | 4.745 | 5.10 | 4.065–5.539 | 1.667 |

The incomplete scenario illustrates that small residual error does not guarantee reliable parameter recovery. The fitted bottom reaches its numerical bound, and the interval is too wide to be useful. The sparse example is flagged even though its midpoint is close to the truth.

These are single-seed demonstrations, not comprehensive validation. Repeated simulations are needed to measure bias, failure rates and interval coverage. Real assay data may have correlated replicates, nonconstant variance or responses that do not follow a logistic curve. The numerical bounds are illustrative, not universal biological constraints.
