import pandas as pd
from airflow.providers.postgres.hooks.postgres import PostgresHook

hook = PostgresHook(postgres_conn_id="postgres_default")
engine = hook.get_sqlalchemy_engine()

def load_to_staging(csv_path, staging_table):
    df = pd.read_csv(csv_path)
    df.to_sql(staging_table, engine, if_exists="append", index=False)
