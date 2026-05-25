from pyspark.sql import SparkSession
from pyspark.sql.functions import count

# Create Spark session
spark = SparkSession.builder \
    .appName("Ticket Analytics") \
    .getOrCreate()

# Load CSV
df = spark.read.csv(
    "datasets/exported_tickets.csv",
    header=True,
    inferSchema=True
)

print("\n=== DATA ===")
df.show()

# Total tickets
print("\n=== TOTAL TICKETS ===")
print(df.count())

# Category distribution
print("\n=== CATEGORY DISTRIBUTION ===")

category_df = df.groupBy(
    "predicted_category"
).agg(
    count("*").alias("count")
)

category_df.show()

# Priority distribution
print("\n=== PRIORITY DISTRIBUTION ===")

priority_df = df.groupBy(
    "priority"
).agg(
    count("*").alias("count")
)

priority_df.show()

# Open tickets
print("\n=== OPEN TICKETS ===")

open_tickets = df.filter(
    df.status == "OPEN"
)

open_tickets.show()

# Stop Spark
spark.stop()