"""Fit a decreasing four-parameter logistic (4PL) dose-response curve."""
import numpy as np
from scipy.optimize import curve_fit
from scipy.stats import t
from generate_data import dose_response


def fit_curve(data):
    # Each row represents one observation at a known concentration.
    x = data["concentration_uM"].to_numpy(dtype=float)
    y = data["response_pct"].to_numpy(dtype=float)
    if len(x) <= 4 or len(np.unique(x)) < 4:
        raise ValueError("At least four distinct concentrations and five observations are needed.")
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)) or np.any(x <= 0):
        raise ValueError("Concentrations must be positive and all values must be finite.")

    # Fit log10(midpoint) instead of midpoint directly to improve numerical scaling.
    # Top is expressed as bottom + positive span so the curve must decrease.
    def model(x, bottom, span, log_midpoint, slope):
        return dose_response(x, bottom, bottom + span, 10 ** log_midpoint, slope)

    initial = [min(y), max(max(y) - min(y), 1), np.median(np.log10(x)), 1]
    # Broad numerical bounds, not universal biological constraints.
    lower = [-200, 0.001, np.log10(min(x)) - 3, 0.05]
    upper = [200, 500, np.log10(max(x)) + 3, 10]
    params, covariance = curve_fit(model, x, y, p0=initial,
                                   bounds=(lower, upper), maxfev=20000)
    bottom, span, log_midpoint, slope = params
    midpoint = 10 ** log_midpoint
    top = bottom + span

    # Approximate 95% confidence interval from the local covariance estimate.
    # It assumes independent, approximately Gaussian residuals and can be
    # misleading when the curve is poorly identified or hits a parameter bound.
    se = np.sqrt(covariance[2, 2])
    critical = t.ppf(0.975, df=len(x) - 4)
    with np.errstate(over="ignore", invalid="ignore"):
        ci_low, ci_high = np.power(10.0, [log_midpoint - critical * se,
                                           log_midpoint + critical * se])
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
    # Relative midpoint and absolute 50% response are different unless
    # the fitted top and bottom are symmetric around 50%.
    absolute_50 = np.nan
    if bottom < 50 < top:
        absolute_50 = midpoint * ((top - bottom) / (50 - bottom) - 1) ** (1 / slope)
        if absolute_50 < min(x) or absolute_50 > max(x):
            warnings.append("Absolute 50% crossing is outside tested range.")
    else:
        warnings.append("Fitted curve does not cross absolute 50% response.")
    residuals = y - model(x, *params)
    return {
        "bottom": bottom, "top": top, "midpoint_uM": midpoint,
        "slope": slope, "ci_low_uM": ci_low, "ci_high_uM": ci_high,
        "absolute_50_uM": absolute_50,
        "rmse": np.sqrt(np.mean(residuals ** 2)),
        "warnings": "; ".join(warnings),
    }
