"""
DAG: monthly_movie_analytics

Runs daily analytics on the MovieLens dataset.
Supports:
- Monthly rotating windows
- Manual backfills
- CSV exports
- Email delivery
"""

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.email import EmailOperator
from datetime import datetime
from dateutil.relativedelta import relativedelta
from pathlib import Path

from src.analytics.monthly_reports import run_all_analytics
from src.utils.logging import get_logger

logger = get_logger(__name__)


def resolve_reporting_window(**context):
    """
    Resolves analytics window using Airflow context or manual parameters.
    """
    dag_run = context["dag_run"]

    if dag_run.conf and "start_month" in dag_run.conf:
        start = f"{dag_run.conf['start_month']}-01"
        end = f"{dag_run.conf['end_month']}-01"
    else:
        logical_date = context["data_interval_start"]
        start = logical_date.strftime("%Y-%m-01")
        end = (logical_date + relativedelta(months=1)).strftime("%Y-%m-01")

    logger.info("Analytics window: %s → %s", start, end)
    return {"start": start, "end": end}


def run_analytics(**context):
    """
    Executes analytics SQL and exports CSV files.
    """
    window = context["ti"].xcom_pull(task_ids="resolve_window")

    output_dir = Path("/opt/airflow/data/reports")
    output_dir.mkdir(parents=True, exist_ok=True)

    files = run_all_analytics(
        start_date=window["start"],
        end_date=window["end"],
        output_dir=output_dir
    )

    logger.info("Generated files: %s", files)
    return [str(f) for f in files]


def get_email(**context):
    """
    Returns email from dag_run.conf or fallback.
    """
    dag_run = context["dag_run"]
    return dag_run.conf.get("email", "default@example.com")


with DAG(
    dag_id="monthly_movie_analytics",
    start_date=datetime(2025, 1, 1),
    schedule="0 12 * * *",
    catchup=True,
    max_active_runs=1,
    default_args={
        "retries": 2
    },
    tags=["movielens", "analytics"],
) as dag:

    resolve_window = PythonOperator(
        task_id="resolve_window",
        python_callable=resolve_reporting_window
    )

    run_analytics_task = PythonOperator(
        task_id="run_analytics",
        python_callable=run_analytics
    )

    get_email_task = PythonOperator(
        task_id="get_email",
        python_callable=get_email
    )

    email_results = EmailOperator(
        task_id="email_results",
        to="{{ ti.xcom_pull(task_ids='get_email') }}",
        subject="MovieLens Analytics Report",
        html_content="""
            <p>Please find attached the MovieLens analytics reports.</p>
        """,
        files="{{ ti.xcom_pull(task_ids='run_analytics') }}"
    )

    resolve_window >> run_analytics_task >> get_email_task >> email_results
