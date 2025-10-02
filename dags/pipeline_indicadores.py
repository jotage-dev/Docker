from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.utils.dates import days_ago

default_args = {
    'owner': 'admin',
    'depends_on_past': False,
    'retries': 1,
}

with DAG(
    'pipeline_indicadores',
    default_args=default_args,
    description='Pipeline dbt para indicadores de países',
    schedule_interval=None,  # pode ser '@daily' se quiser rodar todo dia
    start_date=days_ago(1),
    catchup=False,
) as dag:

    run_dbt = BashOperator(
        task_id='run_dbt',
        bash_command='docker exec dbt dbt run --profiles-dir /root/.dbt',
    )

    # Você pode adicionar outras tasks depois, ex: refresh Superset

    run_dbt
