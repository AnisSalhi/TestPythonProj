from task import Task
from utils import Utils
import pandas as pd
from pathlib import Path
import logging
import sys


logging.basicConfig(
    level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# project directory
CURRENT_FILE = Path(__file__).resolve()
PROJECT_DIR = CURRENT_FILE.parents[3]
DATA_DIR = PROJECT_DIR / "data"





class ExtractTask (Task): 
    def __init__ (self) : 
        super().__init__('Extract data Task')

    #=--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-==--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
    ## Extract data methods =--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-==--=-=-=-=-=-=-=-=-=-=-=-=-=
    #=--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-==--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

    def extract_drugs (self): 
        drugs_file = Utils.get_file_path(DATA_DIR, "drugs.csv")
        
        if not drugs_file.exists():
            raise FileNotFoundError(f"The file '{str(drugs_file)}' does not exist")
        df_drugs =  pd.read_csv(drugs_file,sep=',')
        return df_drugs

    def extract_clinical_trials (self): 
        clinical_trials_file = Utils.get_file_path(DATA_DIR,"clinical_trials.csv")
        if not clinical_trials_file.exists():
            raise FileNotFoundError(f"The file '{str(clinical_trials_file)}' does not exist")
        df_clinical_trials =  pd.read_csv(clinical_trials_file,sep=',')
        return df_clinical_trials

    def extract_pubmed_file (self): 
        pubmed_file = Utils.get_file_path(DATA_DIR,"pubmed.csv") 
        pubmed_file_json = Utils.get_file_path(DATA_DIR,"pubmed.json")

        if not pubmed_file.exists():
            raise FileNotFoundError(f"The file '{str(pubmed_file)}' does not exist")
        if not pubmed_file_json.exists():
            raise FileNotFoundError(f"The file '{str(pubmed_file_json)}' does not exist")
        try :
            pubmed_file_csv = pd.read_csv(pubmed_file,sep=',')
            pubmed_file_json = pd.read_json(pubmed_file_json)
            pubmed_file_json["date"] =  pubmed_file_json["date"].astype(str).str.strip()
            df_pubmed = pd.concat([pubmed_file_csv,pubmed_file_json], ignore_index=True)
            return df_pubmed
        except Exception as e : 
            logger.error('Error while charging File', e)
            sys.exit(1)
    
    def run (self) :
        try : 
            df_drugs = self.extract_drugs()
            df_clinical_trials = self.extract_clinical_trials ()
            df_pubmed = self.extract_pubmed_file()
            return df_drugs,df_clinical_trials,df_pubmed
        except FileNotFoundError as e : 
            logger.error(' Extract task failed : ', e)
            sys.exit(1)