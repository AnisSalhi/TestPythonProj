import sys
import pydevd
import debugpy

from os import environ,path

from utils import Logger, Debug__
from typing import Any



class ConfigApp:

    class __ConfigApp:

        def __init__(self):
            self.logger = Logger.get_instance()

            Debug__.print('=--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=')
            Debug__.print('__ConfigApp')
            Debug__.print('--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-')
        
            self.data_path = "/test_python_proj/data"
            self.rejects_path = '/test_python_proj/reject'
            self.result_path = None

        def get_parent_path () : 
            script_dir = Path(DATA_DIR)
            return script_dir/ file_name
        
    conf_instance = None

    @staticmethod
    def get_instance():
        """
        :return: A ConfigApp instance
        """
        if not ConfigApp.conf_instance:
            ConfigApp.conf_instance = ConfigApp.__ConfigApp()

        return ConfigApp.conf_instance