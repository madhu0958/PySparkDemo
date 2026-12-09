from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("TestApp") \
    .master("local[*]") \
    .config("spark.eventLog.enabled", "true") \
    .config("spark.eventLog.dir", "file:///C:/spark-logs") \
    .getOrCreate()

data = [("Asha", 25), ("Ravi", 30), ("Meena", 28)]
df = spark.createDataFrame(data, ["name", "age"])
df.show()

spark.stop()