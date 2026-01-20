from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime


# Default arguments for DAG
default_args = {
    "owner": "data-engineer",
    "retries": 1
}

# Define the DAG
with DAG(
    dag_id="website_content_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 1, 1),
    schedule_interval=None,   # manual trigger
    catchup=False
) as dag:

    crawl_task = BashOperator(
        task_id="crawl_website",
        bash_command="python Crawler/crawl.py"
    )

    extract_task = BashOperator(
        task_id="extract_content",
        bash_command="python Extractor/extract.py"
    )

    transform_task = BashOperator(
        task_id="transform_data",
        bash_command="python Transformer/transform.py"
    )

    aggregate_task = BashOperator(
        task_id="aggregate_metrics",
        bash_command="python Aggregator/aggregate.py"
    )

    # Task order
    crawl_task >> extract_task >> transform_task >> aggregate_task
