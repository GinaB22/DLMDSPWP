"""
Visualization module using Matplotlib.
"""

import os
from bokeh.plotting import figure, output_file, save
from bokeh.models import ColumnDataSource
from bokeh.io import export_svg
import os
import pandas as pd
import numpy as np

class Visualizer:
    """
    Class visualizes the computed input and output data
    """
    base_path = os.path.dirname(os.path.abspath(__file__))
    output_directory = os.path.join(base_path,"..", "visualizations")
    os.makedirs(output_directory, exist_ok=True)
    
    def __init__(self):
        """
        Initiates the Visualizer instance
        """
        pass

    def visualize(self, df_training_data, df_ideal_functions, matches, df_mapped_test):
         """
        Visualizes the regression of training data, the chosen ideal functions as well as the assigned
        datasets in scatterplots
        
        :param df_training_data: pandas.DataFrame
            DataFrame containing training data
        :param df_ideal_functions: pandas.DataFrame
            DataFrame containing ideal functions
        :param matches: dict
            Dictionary containing key-value-pairs of training data and chosen ideal function
        :param df_mapped_test: pandas.DataFrame
            DataFrame containing mapped test data
        """
         for train_col, ideal_col in matches.items():

            p = figure(
                title=f"{train_col} vs {ideal_col}",
                x_axis_label="x",
                y_axis_label="y",
                width=800,
                height=500,
                tools="pan,wheel_zoom,box_zoom,reset,save"
            )


            train_source = ColumnDataSource(df_training_data)
            ideal_source = ColumnDataSource(df_ideal_functions)

            subset = df_mapped_test[df_mapped_test["ideal_function"] == ideal_col].copy()

            subset["color"] = "blue"

            test_source = ColumnDataSource(subset)


            p.line("x", train_col,
                source=train_source,
                line_width=2,
                legend_label=f"Training {train_col}",
                color="orange")

            p.line("x", ideal_col,
                source=ideal_source,
                line_width=2,
                line_dash="dashed",
                legend_label=f"Ideal {ideal_col}")


            p.scatter(
                "x",
                "y",
                source=test_source,
                size=6,
                color="color",
                legend_label="Mapped Test Data"
            )

            p.legend.location = "top_left"
            p.legend.click_policy = "hide"
            p.grid.visible = True
            output_path = os.path.join(self.output_directory, f"{ideal_col}.html")
            output_file(output_path)

            save(p)

            print(f"The visualization of {train_col} vs. {ideal_col} can be found here: {output_path}")