from task import Task 
import pandas as pd
import logging
import sys


logging.basicConfig(
    level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)




class CleanTask (Task): 
    def __init__ (self) : 
        super().__init__('Clean data Task')
    

    #=--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-==--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
    ## Clean data methods =--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-==--=-=-=-=-=-=-=-=-=-=-=-=-=
    #=--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-==--=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
    def clean_date (self, df, date_column) : 
        #df[date_column] = df[date_column].astype(str).str.strip()
        df[date_column] = df [date_column].apply (
                                                lambda x : pd.to_datetime(x, format="%d/%m/%Y")
                                                if pd.to_datetime(x, errors="coerce", dayfirst=True)   == 'NaT'
                                                else pd.to_datetime(x, errors="coerce", dayfirst=True)   
        )
        return df[date_column]
    
    def detect_duplicated (self, df, subset) : 
        return df[df.duplicated(subset=subset, keep=False)]

    def clean_duplicate_df_clinical_trials (self, df) : 
        # Fillna 
        df_duplicated_rows = self.detect_duplicated(df, ['scientific_title', 'date'])
        df =  df.merge(df_duplicated_rows, on=['scientific_title', 'date'], how='left', suffixes=('_l', '_r'))
        df['id'] = df['id_l'].combine_first(df['id_l'])
        df['journal'] = df['journal_l'].combine_first(df['journal_r'])
        df = df[['id','scientific_title','date','journal']]
        # Supprimer les lignes NaN dans journal
        df = df.dropna(subset=['id', 'journal'])
        # Sauvgarder les doublons dans un ficher
        ## os.makedirs(REJECTED_DIR , exist_ok=True)
        ## df_duplicated_rows.to_csv('/rejects_clean_duplicate_df_clinical_trials.txt', index=False)
        return df
    
    def run(self, df_pubmed, df_clinical_trials) :
        try : 
            df_clinical_trials ["date"] = self.clean_date(df_clinical_trials, "date")    
            df_pubmed ["date"] = self.clean_date(df_pubmed, "date")
            df_clinical_trials =  self.clean_duplicate_df_clinical_trials (df_clinical_trials)
            return  df_pubmed, df_clinical_trials
        except Exception as e : 
            logger.error ('Clean data Task failed: ', e)
            sys.exit(1)