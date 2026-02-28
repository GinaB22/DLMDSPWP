from DLMDSPWP.exceptions.custom_exceptions import DbHelperException, MappingException
from DLMDSPWP.db.db_helper import DbHelper
from DLMDSPWP.loader.data_loader import DataLoader
from DLMDSPWP.model.model import Model
from DLMDSPWP.visualizer.visualizer import Visualizer
import DLMDSPWP.exceptions.custom_exceptions as exc
import os

if __name__ == "__main__":
    try:
        database = DbHelper()
        dbEngine = database.create_engine()
        dbMetaData = database.connect(dbEngine)
        database.create_tables(dbMetaData, dbEngine)

        base_path = os.path.dirname(os.path.abspath(__file__))
        loader = DataLoader(
            os.path.join(base_path, "dataset", "train.csv"), 
            os.path.join(base_path, "dataset", "ideal.csv"), 
            os.path.join(base_path, "dataset", "test.csv")
        )
        df_training_data = loader.load_training_data(dbEngine)
        df_ideal_functions = loader.load_ideal_functions(dbEngine)
        df_test_data = loader.load_test_data(dbEngine)

        model = Model(df_training_data, df_ideal_functions)
        model.find_best_ideal_functions()
        model.calculate_max_deviations()
        df_mapped_test = model.map_test_to_ideal(df_test_data)
        loader.load_mapped_data(dbEngine, df_mapped_test)

        visualizer = Visualizer()
        visualizer.visualize(df_training_data, df_ideal_functions, model.best_matches, df_mapped_test)

        print("\nMapped test data:")
        print(df_mapped_test)

    except DbHelperException as e:
        print(f"Database operation failed: {e}")
    except FileNotFoundError as e:
        print(f"Data file not found: {e}")
    except MappingException as e:
        print(f"Mapping test data failed: {e}")
    except Exception as e:
        exception_info = exc.get_exception_info()
        print(f"An unexpected error occurred: {e}")
        print(f"Detailed exception info: {exception_info}")

