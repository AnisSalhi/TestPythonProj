import pandas as pd
from pathlib import Path
import os
import json
from utils import Utils
from task import Task
import logging
import sys


logging.basicConfig(
    level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


# project directory
CURRENT_FILE = Path(__file__).resolve()
PROJECT_DIR = CURRENT_FILE.parents[3]
RESULT_DIR = PROJECT_DIR / "graph_drugs_mentions_result"



class GraphTask (Task): 
    def __init__ (self) : 
        super().__init__('Generate graph Task')

    #=--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-==--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
    ## Generate graph methods =--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-==--=-=-=-=-=-=-=-=-=-=-=-=-=
    #=--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-==--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
    def merge_df_drugs (self, df, df_drugs) : 
        df_drugs['key'] = 1
        df['key'] = 1

        df_with_drugs = df.merge(df_drugs, on='key')
        return df_with_drugs

    def drug_in_df(self,df, df_drug, column) : 
        df_with_drugs = self.merge_df_drugs(df, df_drug)

        df_with_drugs ['relation'] = df_with_drugs.apply(lambda row : row['drug'].upper() in row[column].upper(), axis=1)
        df_with_drugs = df_with_drugs[df_with_drugs ['relation'] == True]
        return df_with_drugs
    
    def drug_in_pubmed_mentions(self,df_pubmed, df_drugs) :
        df_pubmed_drugs_mentions = self.drug_in_df(df_pubmed, df_drugs[['drug']], "title")

        # column is_pubmed : 1 if the mention is from pubmed 0 if the mention is from clinical_trials
        df_pubmed_drugs_mentions['is_pubmed'] = 1
        return df_pubmed_drugs_mentions[[ 'drug', 'id','title', 'journal', 'date', 'is_pubmed']]

    def drug_in_clinical_trials_mentions(self,df_clinical_trials,df_drugs) : 
        df_clinical_trials_drugs_mentions = self.drug_in_df(df_clinical_trials, df_drugs[['drug']], 'scientific_title')

        # column is_pubmed : 1 if the mention is from pubmed 0 if the mention is from clinical_trials
        df_clinical_trials_drugs_mentions['is_pubmed'] = 0
        df_clinical_trials_drugs_mentions = df_clinical_trials_drugs_mentions.rename(columns={"scientific_title":"title"})
        return df_clinical_trials_drugs_mentions [[ 'drug', 'id','title', 'journal', 'date' , 'is_pubmed']]
    
    def generate_json(self, drugs_relations,df_drugs) : 
        output = []
        drugs_relations['date'] = drugs_relations['date'].dt.strftime("%Y-%m-%d")
        for drug in df_drugs["drug"]:
            pubmed_list = drugs_relations[(drugs_relations["drug"] == drug) & (drugs_relations["is_pubmed"]==1)]\
                                        [["id", "title", "journal", "date"]].to_dict(orient="records")
            
            clinical_trials_list = drugs_relations[(drugs_relations["drug"] == drug) & (drugs_relations["is_pubmed"]==0)]\
                                        [["id", "title", "journal", "date"]].to_dict(orient="records")
            journal_list =  drugs_relations[drugs_relations["drug"] == drug]\
                                        [["journal", "date"]].drop_duplicates().to_dict(orient="records") 
            
            output.append({
                "drug": drug,
                "pubmed_mentions": pubmed_list,
                "clinical_trials_mentions": clinical_trials_list,
                "journals": journal_list
            })

        with open(f"{str(RESULT_DIR)}/drugs_mentions.json", "w") as f:
            json.dump(output, f, indent=2)
    

    def run (self,df_drugs, df_pubmed, df_clinical_trials) :

        try : 
            df_drug_in_pubmed_mentions = self.drug_in_pubmed_mentions(df_pubmed, df_drugs)
            
            df_drug_in_clinical_trials_mentions = self.drug_in_clinical_trials_mentions(df_clinical_trials, df_drugs)
            ## concat relations pubmed and clinical trials
            drugs_relations = pd.concat([df_drug_in_pubmed_mentions,df_drug_in_clinical_trials_mentions])
            
            self.generate_json(drugs_relations, df_drugs)
            logger.info(f'====================================================================================== ')
            logger.info(f'Json File graph mentions generated: {str(RESULT_DIR)}/drugs_mentions.json ====== ')
            logger.info(f'====================================================================================== ')
        except Exception as e : 
            logger.error('Generate Graph Task failed: ', e)
            sys.exit(1)