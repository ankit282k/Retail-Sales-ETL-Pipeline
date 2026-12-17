import pandas as pd
from airflow.providers.postgres.hooks.postgres import PostgresHook

hook = PostgresHook(postgres_conn_id="postgres_default")
engine = hook.get_sqlalchemy_engine()

def load_fact(csv_path):
    df = pd.read_csv(csv_path)
    df["revenue"] = df["quantity"] * df["price"]
    df.to_sql("fact_sales", engine, if_exists="replace", index=False)
