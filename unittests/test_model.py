"""
Unit tests for the Model class.
"""

import unittest
import pandas as pd
import numpy as np
from DLMDSPWP.model.model import Model


class TestIdealFunctionModel(unittest.TestCase):
    """
    Unit tests for least-squares fitting and test data mapping
    """

    def setUp(self):
        """
        Create small synthetic datasets for testing
        """
        self.training_df = pd.DataFrame({
            "x": [0, 1, 2],
            "y1": [0, 1, 2],
            "y2": [0, 2, 4],
            "y3": [1, 1, 1],
            "y4": [2, 2, 2]
        })

        self.ideal_df = pd.DataFrame({
            "x": [0, 1, 2],
            "y1": [0, 1, 2],
            "y2": [0, 2, 4],
            "y3": [1, 1, 1],
            "y4": [2, 2, 2],
            "y5": [3, 3, 3]
        })

        self.test_df = pd.DataFrame({
            "x": [0, 1, 2],
            "y": [0, 1, 2]
        })

    def test_find_best_ideal_functions(self):
        """
        test ideal functions selection
        """
        model = Model(self.training_df, self.ideal_df)
        model.find_best_ideal_functions()
        self.assertEqual(model.best_matches["y1"], "y1")

    def test_calculate_max_deviations(self):
        """
        test calculation of maximum deviation between training data and corresponding ideal function
        """
        model = Model(self.training_df, self.ideal_df)
        model.find_best_ideal_functions()
        model.calculate_max_deviations()
        self.assertAlmostEqual(model.max_deviations["y1"], 0.0)

    def test_map_test_to_ideal(self):
        """
        test mapping of test data points to the ideal functions
        """
        model = Model(self.training_df, self.ideal_df)
        model.find_best_ideal_functions()
        model.calculate_max_deviations()
        mapped = model.map_test_to_ideal(self.test_df)
        self.assertEqual(len(mapped), 3)


if __name__ == "__main__":
    unittest.main()