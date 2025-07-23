from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from airflow.operators.bash import BashOperator
import subprocess

default_args = {
    "start_date": datetime(2025, 6, 18),
}

def run_extract():
    subprocess.run(["python", "/opt/airflow/dags/extract.py"], check=True)

def run_transformload():
    subprocess.run(["python", "/opt/airflow/dags/transformload.py"], check=True)

with DAG(
    dag_id="daraz_etl_pipeline",
    default_args=default_args,
    schedule="@daily",
    tags=["daraz"]
) as dag:

    extract = PythonOperator(
        task_id="extract",
        python_callable=run_extract,
    )

    transload = PythonOperator(
        task_id="transformload",
        python_callable=run_transformload,
    )
    run_dbt=BashOperator(
        task_id="run_dbt",
        bash_command='cd /opt/airflow/daraz-dbt && dbt run --profiles-dir /home/airflow/.dbt',

        dag=dag
    )

    extract >> transload >> run_dbt
