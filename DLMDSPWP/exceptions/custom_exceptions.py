"""
Module for user-defined exceptions and detailed information about occuring exceptions
"""

import sys
import traceback
import time

class MappingException(Exception):
    """Raised when mapping test data to ideal functions fails."""
    def __init__(self, message, row=None):
        """
        initializes the MappingException instance
        
        :param message: string
            String describing the error or what is missing
        :param row: pandas.Series
            pandas Series containing all columns of the observed row
        """
        self.row = row
        super().__init__(message, row)

class DbHelperException(Exception):
    """
    Raised for errors in DbHelper operations (engine creation, connection, or table creation)
    """

def get_exception_info():
    """
    Returns detailed infos about the occuring exception 
    """
    try:
        exception_type, exception_value, exception_traceback = sys.exc_info()
        file_name, line_number, procedure_name, line_code = traceback.extract_tb(exception_traceback)[-1]
        exception_info = ''.join('[Time Stamp]: '
                                 + str(time.strftime('%d-%m-%Y %I:%M:%S %p'))
                                 + '' + '[File Name]: ' + str(file_name) + ' '
                                 + '[Procedure Name]: ' + str(procedure_name) + ' '
                                 + '[Error Message]: ' + str(exception_value) + ' '
                                 + '[Error Type]: ' + str(exception_type) + ' '
                                 + '[Line Number]: ' + str(line_number) + ' '
                                 + '[Line Code]: ' + str(line_code))
    except:
        pass
    return exception_info