from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("AirflowSSHTest").getOrCreate()

data = [(1, "Ali"), (2, "Ayse"), (3, "Mehmet")]
df = spark.createDataFrame(data, ["id", "name"])

df.show()

spark.stop()
