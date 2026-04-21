from pyspark.sql import SparkSession

# =========================
# START SPARK
# =========================
spark = SparkSession.builder \
    .appName("Mobility Project") \
    .getOrCreate()

print("Spark started!")

# =========================
# DATA
# =========================
data = [
    (1, "John", "Station A", "Station B", 5.5),
    (2, "Maria", "Station B", "Station C", 6.0),
    (3, "Priti", "Station A", "Station C", 4.0)
]

columns = ["trip_id", "user", "start_station", "end_station", "cost"]

df = spark.createDataFrame(data, columns)

# =========================
# SHOW DATA
# =========================
print("\nAll Data:")
df.show()

# =========================
# SCHEMA  
# =========================
print("\nSchema:")
df.printSchema()

# =========================
# GROUP BY
# =========================
print("\nTrips per user:")
df.groupBy("user").count().show()

# =========================
# FILTER
# =========================
print("\nTrips ending at Station C:")
df.filter(df.end_station == "Station C").show()