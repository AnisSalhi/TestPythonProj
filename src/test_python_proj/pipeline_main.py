from task import ExtractTask
from task import CleanTask
from task import GraphTask
from functools import wraps
from datetime import datetime
import logging

logging.basicConfig(
    level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)




def log_task(func):
    """Decorator to log start, end, and duration of a task."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        task_name = func.__self__.__class__.__name__
        start_time = datetime.now()
        logger.info("-----------------------------------------------------------------" )
        logger.info(f"--------- {task_name} started at {start_time} --------------------")
        result = func(*args, **kwargs)
        end_time = datetime.now()
        duration = end_time - start_time
        logger.info(f"--------- {task_name} finished at {end_time} --------------------")
        logger.info(f"--------- {task_name} duration {duration} --------------------")
        logger.info("-----------------------------------------------------------------" )
        return result
    return wrapper

if __name__ == "__main__" :

    extract_job = ExtractTask()
    clean_job = CleanTask()
    graph_job = GraphTask()

    # execute pipeline
    df_drugs, df_clinical_trials, df_pubmed = log_task(extract_job.run)()
    df_pubmed_cleaned, df_clinical_trials_cleaned = log_task(clean_job.run)(df_pubmed, df_clinical_trials)
    log_task(graph_job.run)(df_drugs, df_pubmed_cleaned, df_clinical_trials_cleaned)