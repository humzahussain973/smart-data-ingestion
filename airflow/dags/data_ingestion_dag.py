# airflow/dags/data_ingestion_dag.py
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.dummy import DummyOperator
from datetime import datetime, timedelta
import logging

# Default arguments for the DAG
default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
with DAG(
    'smart_data_ingestion',
    default_args=default_args,
    description='A DAG to ingest, validate, and process uploaded data files',
    schedule_interval=None,  # This DAG is only triggered manually or by an API call
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=['data_ingestion'],
) as dag:

    # Define tasks
    start = DummyOperator(task_id='start')
    
    # This is a placeholder task. You will replace this with real logic.
    log_message_task = PythonOperator(
        task_id='log_start_message',
        python_callable=lambda: logging.info("Data Ingestion DAG has been triggered!")
    )
    
    end = DummyOperator(task_id='end')

    # Set the order of tasks
    start >> log_message_task >> end