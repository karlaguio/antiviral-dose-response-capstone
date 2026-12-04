"""To generate artificial dose-response measurements (no laboratory data are used)"""
import numpy as np
import pandas as pd
from pathlib import Path

# Start with known values so we can compare the fitted curve with the true curve.
# These numbers are made up for the simulation.
TRUE_MIDPOINT = 5.0  # micromolar
# These are assumed parameters for a simulation (not the experimental findings)
TRUE_MIDPOINT = 5.0  # micromolar is the unit
TRUE_TOP = 100.0
TRUE_BOTTOM = 0.0
TRUE_SLOPE = 1.2

# The response decreases as the concentration increases
# At concentration = midpoint, the response is halfway between top and bottom
def dose_response(concentration, bottom, top, midpoint, slope):
    return bottom + (top - bottom) / (1 + (concentration / midpoint) ** slope)


def generate_data(concentrations, noise_sd=2.0, replicates=3, seed=42):
    # Keep the seed fixed so we get the same data each time we run this.
    # A fixed random seed means the same example can be reproduced later
    rng = np.random.default_rng(seed)
    # Store one row for each replicate at each concentration.
    rows = []
    for concentration in concentrations:
        expected = dose_response(concentration, TRUE_BOTTOM, TRUE_TOP,
                                 TRUE_MIDPOINT, TRUE_SLOPE)
        for replicate in range(1, replicates + 1):
            # Add a different random error to each measurement.
            response = expected + rng.normal(0, noise_sd)
            # Leave values outside 0-100 as they are so we do not change the noise.
            # Add independent measurement noise to each simulated observation
            response = expected + rng.normal(0, noise_sd)
            # Do not clip to 0-100: clipping could distort the simulated noise
            rows.append([concentration, replicate, response])
    return pd.DataFrame(rows, columns=["concentration_uM", "replicate", "response_pct"])


def make_examples():
    # Compare a normal dose range with noisier, incomplete and sparse data.
    # The incomplete example also uses a different set of concentrations.
    # change one experimental-design feature at a time relative to baseline
    full_range = [0.01, 0.1, 0.5, 1, 5, 10, 50, 100]
    scenarios = {
        "baseline": (full_range, 2),
        "noisy": (full_range, 12),
        "incomplete": ([0.01, 0.05, 0.1, 0.2, 0.5, 1], 2),
        "sparse": ([0.1, 1, 10, 100], 2),
    }
    folder = Path("data")
    folder.mkdir(exist_ok=True)
    for name, (concentrations, noise) in scenarios.items():
        data = generate_data(concentrations, noise_sd=noise)
        data.to_csv(folder / f"synthetic_{name}.csv", index=False)


if __name__ == "__main__":
    make_examples()
