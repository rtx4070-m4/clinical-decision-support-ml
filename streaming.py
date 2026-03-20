
from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder.appName("Pipeline").getOrCreate()

schema = "patient_id INT, heart_rate INT, spo2 INT, temperature DOUBLE, timestamp STRING"

df = spark.readStream.format("kafka")    .option("kafka.bootstrap.servers","kafka:9092")    .option("subscribe","vitals")    .load()

df = df.selectExpr("CAST(value AS STRING)")

parsed = df.select(from_json(col("value"), schema).alias("data")).select("data.*")

# Bronze
bronze = parsed.writeStream.format("parquet")    .option("path","/app/storage/bronze")    .option("checkpointLocation","/app/storage/chk1")    .start()

# Silver (cleaning)
clean = parsed.filter("heart_rate > 0 AND spo2 > 0")

silver = clean.writeStream.format("parquet")    .option("path","/app/storage/silver")    .option("checkpointLocation","/app/storage/chk2")    .start()

# Gold (aggregations)
gold_df = clean.groupBy("patient_id").agg(avg("heart_rate").alias("avg_hr"))

gold = gold_df.writeStream.format("parquet")    .option("path","/app/storage/gold")    .option("checkpointLocation","/app/storage/chk3")    .start()

spark.streams.awaitAnyTermination()
