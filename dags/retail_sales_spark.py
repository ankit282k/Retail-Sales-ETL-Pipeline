from datetime import datetime
from airflow.sdk import dag
from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator

@dag(start_date=datetime(2025, 1, 1), schedule=None, catchup=False)
def retail_sales_spark():
    SparkSubmitOperator(
        task_id="spark_job",
        application="/usr/local/airflow/include/jobs/sales_job.py",
        conn_id="spark_default",
        packages="org.postgresql:postgresql:42.7.3",
        executor_memory="1g",
        driver_memory="1g",
        verbose=True,
    )

retail_sales_spark()