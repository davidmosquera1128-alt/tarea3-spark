from pyspark.sql import SparkSession

# Iniciar la sesión de Spark con un nombre personalizado
spark = SparkSession.builder.appName("AnalisisTecnologiaDeyner").getOrCreate()

# Leer el archivo de ventas tecnológicas
df = spark.read.csv("ventas.csv", header=True, inferSchema=True)

# Título del reporte
print("\n" + "="*45)
print("   REPORTE DE VENTAS TECNOLÓGICAS - DEYNER   ")
print("="*45)

# Mostrar la suma de cantidades vendidas por ciudad
df.groupBy("ciudad").sum("cantidad").show()

# Finalizar sesión
spark.stop()
