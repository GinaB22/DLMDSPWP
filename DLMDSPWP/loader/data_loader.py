"""
Data loading module using pandas and SQLAlchemy.
"""

import pandas as pd
import sqlalchemy


class DataLoader:
    """
    Class converts contents from csv-files into pandas DataFrames.
    Loads contents of a pandas.DataFrame into the database.
    """

    def __init__(self, training_data_path, ideal_functions_path, test_data_path):
        """
        Initializes the DataLoader instance
        
        :param training_data_path: string
            Path of csv-file containing the training data 
        :param ideal_functions_path: string
            Path of csv-file containing the ideal functions
        :param test_data_path: string
            Path of csv-file containing the test data
        """
        self.training_data_path = training_data_path
        self.ideals_functions_path = ideal_functions_path
        self.test_data_path = test_data_path
        
    def load_training_data(self, engine):
        """
        Loads the training data into the database        
        
        :param engine: sqlalchemy.Engine
            Active database Engine
        """
        try:
            df_training_data = pd.read_csv(self.training_data_path)

            # insert into database
            df_training_data.to_sql("training_data", engine, if_exists="replace", index=False)    

            return df_training_data
        
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {self.training_data_path}")
        
        except sqlalchemy.exc.SQLAlchemyError as e:
            raise RuntimeError(f"Failed to insert training data into database: {e}")

    def load_ideal_functions(self, engine):
        """
        Loads the ideal functions into the database
        
        :param engine: sqlalchemy.Engine
            Active database Engine
        """
        try:
            df_ideal_functions = pd.read_csv(self.ideals_functions_path)
            # insert into database
            df_ideal_functions.to_sql("ideal_functions", engine, if_exists="replace", index=False)
            return df_ideal_functions
        
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {self.ideals_functions_path}")
        
        except sqlalchemy.exc.SQLAlchemyError as e:
            raise RuntimeError(f"Failed to insert ideal functions into database: {e}")

    def load_test_data(self, engine):
        """
        Loads the test data into the database
        
        :param engine: sqlalchemy.Engine
            Active database Engine
        """
        try:
            df_test_data = pd. read_csv(self.test_data_path)
            # insert into database
            df_test_data.to_sql("test_data", engine, if_exists="replace", index=False)
            return df_test_data
        
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {self.test_data_path}")
        
        except sqlalchemy.exc.SQLAlchemyError as e:
            raise RuntimeError(f"Failed to insert test data into database: {e}")

    def load_mapped_data(self, engine, df_mapped_test):
        """
        Loads the mapped test data into the database 

        :param engine: sqlalchemy.Engine
            Active database Engine 
        :param df_mapped_test: pandas.DataFrame
            DataFrame containing mapped test data
        """
        try:
            # insert into database
            df_mapped_test.to_sql("mapped_data", engine, if_exists="replace", index=False)

        except sqlalchemy.exc.SQLAlchemyError as e:
            raise RuntimeError(f"Failed to insert mapped data into database: {e}") 