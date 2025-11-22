from pyspark.sql import SparkSession

# 1. 创建一个Spark会话
spark = SparkSession.builder \
    .appName("Day1 Hello World") \
    .getOrCreate()

# 2. 创建一个简单的数据集
data = [("Alice", 1), ("Bob", 2), ("Catherine", 3)]
columns = ["Name", "Id"]

# 3. 创建一个Spark DataFrame
df = spark.createDataFrame(data, columns)

# 4. 展示DataFrame的内容
print("=== Spark is working! Here is my DataFrame ===")
df.show()

# 5. 执行一个简单的过滤操作
print("=== Filtering result ===")
df.filter(df.Id > 1).show()

# 6. 停止Spark会话
spark.stop()
print("=== Today's mission accomplished! ===")