from os import environ,path
import pandas as pd
from pathlib import Path



class Utils:

    @staticmethod
    def get_file_path (root_dir,file_name) :
        return root_dir/ file_name