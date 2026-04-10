from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# Crear sesión de Spark
spark = SparkSession.builder.appName("Tarea3").getOrCreate()

# Leer archivo CSV
df = spark.read.csv("ventas.csv", header=True, inferSchema=True)

# Mostrar datos
print("Datos del archivo:")
df.show()

# Agrupar por ciudad y sumar cantidades
print("Ventas por ciudad:")
df.groupBy("ciudad").sum("cantidad").show()

# Finalizar sesión
spark.stop()
