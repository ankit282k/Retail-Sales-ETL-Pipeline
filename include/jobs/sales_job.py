import socket
from pyspark.sql import SparkSession

# Executors must be able to connect back to the driver (which runs in the Airflow container)
driver_ip = socket.gethostbyname(socket.gethostname())

spark = (
    SparkSession.builder
    .appName("retail-sales")
    .config("spark.driver.host", driver_ip)
    .config("spark.driver.bindAddress", "0.0.0.0")
    .getOrCreate()
)

df = spark.read.csv("/usr/local/airflow/include/sales.csv", header=True, inferSchema=True)
out = df.groupBy("store_id").sum("amount")

out.write.format("jdbc").options(
    url="jdbc:postgresql://postgres:5432/retail_sales",
    dbtable="sales_summary",
    user="postgres",
    password="postgres",
    driver="org.postgresql.Driver",
).mode("overwrite").save()

spark.stop()