import sys
print("Python路径:", sys.executable)
print("Python版本:", sys.version)

# 检查pyspark的导入路径
try:
    import pyspark
    print("PySpark路径:", pyspark.__file__)
    print("PySpark版本:", pyspark.__version__)
    
    # 检查SparkSession类的详细信息
    from pyspark.sql import SparkSession
    print("SparkSession模块:", SparkSession.__module__)
    print("SparkSession所有方法:", [method for method in dir(SparkSession) if not method.startswith('_')])
    
except Exception as e:
    print(f"导入失败: {e}")
    import traceback
    traceback.print_exc()