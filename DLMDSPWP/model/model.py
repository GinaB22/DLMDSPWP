"""
Core model logic for selecting ideal functions and mapping test data using numpy and pandas.
"""
from DLMDSPWP.exceptions.custom_exceptions import MappingException
import numpy as np
import pandas as pd

class Model:
    """
    Class contains the logic of selecting the best ideal functions based on the training data and 
    the mapping of the test data to those selected functions.
    """
    def __init__(self, df_training_data, df_ideal_functions):
        """
        Initializes the Model instance
        
        :param df_training_data: pandas.DataFrame
            DataFrame containing training data
        :param df_ideal_functions: pandas.DataFrame
            DataFrame containing ideal functions
        """
        self.df_training_data = df_training_data
        self.df_ideal_functions = df_ideal_functions
        self.best_matches = {}
        self.max_deviations = {}
        
    def find_best_ideal_functions(self):
        """
        Finds the best ideal functions for each training data column by 
        minimizing the sum of all y-deviations squared (Least-Squares)
        
        """
        # criterion: how the functions minimize the sum of all y-deviations squared (Least-Squares)
        for train_col in self.df_training_data.columns[1:]:
            train_y = self.df_training_data[train_col]

            best_error = np.inf
            best_ideal_col = None

            for ideal_col in self.df_ideal_functions.columns[1:]:
                ideal_y = self.df_ideal_functions[ideal_col]
                error = np.sum((train_y - ideal_y) ** 2)

                if error < best_error:
                    best_error = error
                    best_ideal_col = ideal_col

            self.best_matches[train_col] = best_ideal_col
        print(f"Best 4 ideal functions: {self.best_matches.values()}")
        print("")
        
    def calculate_max_deviations(self):
        """
        Calculates the maximum deviations for the training data in each column from the selected ideal function.
        
        """
        for train_col, ideal_col in self.best_matches.items():
            train_y = self.df_training_data[train_col]
            ideal_y = self.df_ideal_functions[ideal_col]
            self.max_deviations[train_col] = np.max(np.abs(train_y - ideal_y))
            print(f"Maximum deviation {train_col, ideal_col}: {self.max_deviations[train_col]}")
        print("")
    
    def map_test_to_ideal(self, df_test_data):
        """
        Maps the individual test data points to the selected ideal function under the criterion that the
        exisiting maximum deviation of the calculated regression does not exceed the largest deviation between 
        training dataset and chosen ideals function by more then factor the sqrt(2)
        
        :param df_test_data: pandas.DataFrame
            DataFrame containing test data
        """
        results = []

        for _, row in df_test_data.iterrows():
            if "x" not in row or "y" not in row:
                raise MappingException("Missing 'x' or 'y' in test row", row=row)

            x_val = row["x"]
            y_test = row["y"]

            for train_col, ideal_col in self.best_matches.items():
                if ideal_col not in self.df_ideal_functions.columns:
                    raise MappingException(f"Ideal function column '{ideal_col}' missing", row=row)

                ideal_y = self.df_ideal_functions.loc[self.df_ideal_functions["x"] == x_val, ideal_col].values[0]
                deviation = abs(y_test - ideal_y)

                if deviation <= self.max_deviations[train_col] * np.sqrt(2):
                    results.append({
                        "x": x_val,
                        "y": y_test,
                        "ideal_function": ideal_col,
                        "deviation": deviation
                    })
                    break  # assign to first matching function

        return pd.DataFrame(results)