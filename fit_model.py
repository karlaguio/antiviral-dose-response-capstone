"""Fit a decreasing four-parameter logistic (4PL) dose-response curve"""
import numpy as np
from scipy.optimize import curve_fit
from scipy.stats import t
from generate_data import dose_response


def fit_curve(data):
    # x is the concentration and y is the measured response.
    # Keep the individual replicates instead of averaging them before fitting.
    x = data["concentration_uM"].to_numpy(dtype=float)
    y = data["response_pct"].to_numpy(dtype=float)
    # Check that there are enough data points to fit four parameters.
    if len(x) <= 4 or len(np.unique(x)) < 4:
        raise ValueError("At least four distinct concentrations and five observations are needed.")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)) or np.any(x <= 0):
        raise ValueError("Concentrations must be positive and all values must be finite.")

    # Concentrations can vary by several orders of magnitude.
    # Fit the midpoint on a log scale to help the optimizer.
    # The span is positive, so top stays above bottom.
    # Fit log10(midpoint) to improve numerical scaling.
    # Top is expressed as bottom + positive span so the curve must decrease.
    def model(x, bottom, span, log_midpoint, slope):
        return dose_response(x, bottom, bottom + span, 10 ** log_midpoint, slope)

    # Give the optimizer a starting guess based on the observed data.
    initial = [min(y), max(max(y) - min(y), 1), np.median(np.log10(x)), 1]
    # These limits help the numerical fit. They are not biological cutoffs.
    lower = [-200, 0.001, np.log10(min(x)) - 3, 0.05]
    upper = [200, 500, np.log10(max(x)) + 3, 10]
    params, covariance = curve_fit(model, x, y, p0=initial,
                                   bounds=(lower, upper), maxfev=20000)
    # Convert the fitted parameters back to the original concentration scale.
    bottom, span, log_midpoint, slope = params
    midpoint = 10 ** log_midpoint
    top = bottom + span

    # Estimate a 95% confidence interval for the log midpoint, then convert it back.
    # This is only an approximation and assumes independent, roughly normal errors.
    # Be careful with this interval if the data do not define the curve well.
    se = np.sqrt(covariance[2, 2])
    critical = t.ppf(0.975, df=len(x) - 4)
    with np.errstate(over="ignore", invalid="ignore"):
        ci_low, ci_high = np.power(10.0, [log_midpoint - critical * se,
                                           log_midpoint + critical * se])
    # A successful fit does not always mean the estimate is reliable.
    # Check whether the data actually support the fitted value.
    warnings = []
    if midpoint < min(x) or midpoint > max(x):
        warnings.append("Fitted midpoint is outside tested concentration range.")
    means = data.groupby("concentration_uM")["response_pct"].mean()
    if not (means.min() <= 50 <= means.max()):
        warnings.append("Observed mean responses do not bracket 50%.")
    if len(means) <= 4:
        warnings.append("Few distinct concentrations for a four-parameter model.")
    if np.any(np.isclose(params, lower, atol=1e-4)) or np.any(np.isclose(params, upper, atol=1e-4)):
        warnings.append("At least one fitted parameter is near a numerical bound.")
    if not np.isfinite(ci_high) or ci_low < min(x) or ci_high > max(x):
        warnings.append("Approximate confidence interval extends outside tested range.")
    # Halfway between the two plateaus is not always 50% response.
    # Calculate the absolute 50% crossing separately if the curve reaches it.
    absolute_50 = np.nan
    if bottom < 50 < top:
        absolute_50 = midpoint * ((top - bottom) / (50 - bottom) - 1) ** (1 / slope)
        if absolute_50 < min(x) or absolute_50 > max(x):
            warnings.append("Absolute 50% crossing is outside tested range.")
    else:
        warnings.append("Fitted curve does not cross absolute 50% response.")
    # Residuals are the differences between observed and fitted responses.
    residuals = y - model(x, *params)
    return {
        "bottom": bottom, "top": top, "midpoint_uM": midpoint,
        "slope": slope, "ci_low_uM": ci_low, "ci_high_uM": ci_high,
        "absolute_50_uM": absolute_50,
        "rmse": np.sqrt(np.mean(residuals ** 2)),
        "warnings": "; ".join(warnings),
    }
