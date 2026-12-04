"""Run the four preliminary simulations and export figures and a summary."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from generate_data import make_examples, dose_response, TRUE_MIDPOINT
from fit_model import fit_curve


def main():
    # Generate the same four datasets before fitting them.
    make_examples()
    output = Path("results")
    output.mkdir(exist_ok=True)
    rows = []
    for name in ["baseline", "noisy", "incomplete", "sparse"]:
        data = pd.read_csv(f"data/synthetic_{name}.csv")
        # Keep going if a particular dataset cannot be fitted.
        try:
            fit = fit_curve(data)
        except (ValueError, RuntimeError) as error:
            rows.append({"scenario": name, "warnings": str(error)})
            continue
        # Since we made the data, we know the true midpoint.
        # Compare the fitted midpoint with that value to measure the error.
        error_pct = 100 * abs(fit["midpoint_uM"] - TRUE_MIDPOINT) / TRUE_MIDPOINT
        rows.append({"scenario": name, "true_midpoint_uM": TRUE_MIDPOINT,
                     "relative_error_pct": error_pct, **fit})

        # Use a log-spaced grid to draw the curve within the tested range.
        x = np.geomspace(data.concentration_uM.min(), data.concentration_uM.max(), 200)
        fig, ax = plt.subplots(figsize=(6, 4))
        ax.scatter(data.concentration_uM, data.response_pct, alpha=0.65, label="Synthetic observations")
        ax.plot(x, dose_response(x, fit["bottom"], fit["top"],
                                 fit["midpoint_uM"], fit["slope"]), label="Fitted 4PL")
        ax.plot(x, dose_response(x, 0, 100, TRUE_MIDPOINT, 1.2),
                linestyle="--", label="True simulated curve")
        # Mark 50% response so it is easier to see if the data cross it.
        ax.axhline(50, linestyle=":", color="gray")
        ax.set(xscale="log", xlabel="Concentration (uM)", ylabel="Response (%)",
               title=f"Synthetic scenario: {name}")
        ax.legend()
        fig.tight_layout()
        fig.savefig(output / f"{name}.png", dpi=180)
        plt.close(fig)
    # Combine the results in one table for comparison.
    summary = pd.DataFrame(rows)
    summary.to_csv(output / "validation_results.csv", index=False)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
