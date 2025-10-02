from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.utils.dates import days_ago

default_args = {
    'owner': 'admin',
    'depends_on_past': False,
    'retries': 1,
}

with DAG(
    'pipeline_completa',
    default_args=default_args,
    description='Pipeline completa: dbt + Superset',
    schedule_interval=None,  
    start_date=days_ago(1),
    catchup=False,
) as dag:

    run_dbt = BashOperator(
        task_id='run_dbt',
        bash_command='docker exec dbt dbt run --profiles-dir /root/.dbt',
    )

    refresh_superset = BashOperator(
        task_id='refresh_superset',
        bash_command='docker exec superset superset refresh-datasources',
    )

    run_dbt >> refresh_superset
