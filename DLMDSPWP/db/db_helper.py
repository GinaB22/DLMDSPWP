"""
Database management module using SQLAlchemy.
"""

from DLMDSPWP.exceptions.custom_exceptions import DbHelperException
import DLMDSPWP.exceptions.custom_exceptions as exc
import sqlalchemy as db


class DbHelper:
    """
    Class manages the creation and connection of the MySQL database and the creation of tables
    """
    def __init__(self):
        """
        Initializes the DbHelper instance
        """
        pass

    def create_engine(self):
        """
        Gets engine object using pymysql driver for mysql
        """
        try:
            engine = db.create_engine("mysql+pymysql://pwp:password@localhost/DLMDSPWP01")
            return engine
        except Exception:
            exception_info = exc.get_exception_info()
            raise DbHelperException(f"Failed to create database engine: {exception_info}")

    def connect(self, engine):
        """
        Connects to the database and creates it if it does not exist yet
        
        :param engine: sqlalchemy.Engine
            Active database Engine
        """
        try:
            with engine.connect() as conn:
                conn.execute(db.text("CREATE DATABASE IF NOT EXISTS dlmdspwp01"))
            meta_data = db.MetaData()
            print("Connection to database successfull!")
            return meta_data
        except:
            exception_info = exc.get_exception_info()
            raise DbHelperException(f"Failed to connect to database: {exception_info}")

    def create_tables(self, meta_data, engine):
        """
        Creates the database tables for the training data, test data, ideal_functions
        and mapped test data.
        
        :param meta_data: db.MetaData
            MetaData of the database
        :param engine: sqlalchemy.Engine
            Active database Engine
        """
        try:
            db.Table(
                "training_data", 
                meta_data,                  
                db.Column("X", db.Float, primary_key=True, nullable=False),
                db.Column("Y1 (training func)", db.Float, nullable=False),
                db.Column("Y2 (training func)", db.Float, nullable=False),
                db.Column("Y3 (training func)", db.Float, nullable=False),
                db.Column("Y4 (training func)", db.Float, nullable=False)
            )

            db.Table(
                "ideal_functions",
                meta_data,
                db.Column("x", db.Float, primary_key=True),
                *[db.Column(f"y{i}", db.Float, nullable=False) for i in range(1, 51)]
            )

            db.Table(
                "test_data", 
                meta_data,
                db.Column("X", db.Float, primary_key=True, autoincrement=True, nullable=False),
                db.Column("Y", db.Float, nullable=False)
            )

            db.Table(
                "mapped_data", 
                meta_data,                  
                db.Column("X (test func)", db.Float, primary_key=True, nullable=False),
                db.Column("Y (test func)", db.Float, nullable=False),
                db.Column("Delta Y (test func)", db.Float, nullable=False),
                db.Column("No. of ideal func", db.Float, nullable=False)
            )
            
            # create tables and store the information in metadata
            meta_data.create_all(engine)
            print("Tables in database were created successfully!\n")
        
        except:
            exception_info = exc.get_exception_info()
            raise DbHelperException(f"Failed to create database tables: {exception_info}")