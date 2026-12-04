"""Small checks that can be run with python -m unittest test_workflow."""
import unittest
import numpy as np
from generate_data import dose_response, generate_data
from fit_model import fit_curve


class TestWorkflow(unittest.TestCase):
    def setUp(self):
        self.concentrations = [0.01, 0.1, 0.5, 1, 5, 10, 50, 100]

    def test_midpoint(self):
        # Check that the midpoint gives the expected halfway response.
        self.assertAlmostEqual(dose_response(5, 0, 100, 5, 1.2), 50)
        self.assertAlmostEqual(dose_response(5, 20, 100, 5, 1.2), 60)

    def test_reproducibility(self):
        # Running the generator twice with the same seed should give identical data.
        first = generate_data(self.concentrations, seed=42)
        second = generate_data(self.concentrations, seed=42)
        self.assertTrue(first.equals(second))

    def test_noiseless_recovery(self):
        # Without noise, the model should recover the original midpoint.
        data = generate_data(self.concentrations, noise_sd=0)
        result = fit_curve(data)
        self.assertAlmostEqual(result["midpoint_uM"], 5, places=4)

    def test_incomplete_range_warning(self):
        # Check that the code warns us when the data never reach 50% response.
        data = generate_data([0.01, 0.05, 0.1, 0.2, 0.5, 1])
        result = fit_curve(data)
        self.assertIn("do not bracket 50%", result["warnings"])

    def test_invalid_concentration(self):
        # Zero is not allowed in this version because we use log concentrations.
        data = generate_data(self.concentrations)
        data.loc[0, "concentration_uM"] = 0
        with self.assertRaises(ValueError):
            fit_curve(data)


if __name__ == "__main__":
    unittest.main()
