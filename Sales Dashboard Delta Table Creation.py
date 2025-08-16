# Databricks notebook source
# MAGIC %md
# MAGIC ## Uploading the Data into Databricks Tables

# COMMAND ----------

# MAGIC %md
# MAGIC ### Loading sales table

# COMMAND ----------

df_details=spark.read.format('csv').option('header','true')\
    .option('InferSchema','true').load('/Volumes/workspace/default/biprojects/POWER BI/Sales Dashboard/Details.csv')

# COMMAND ----------

df_details.withColumnRenamed('Order ID','OrderID').write.mode('overwrite').format('delta').saveAsTable('sales_details')

# COMMAND ----------

# MAGIC %md
# MAGIC ### Loading Order Table

# COMMAND ----------

df_orders=spark.read.format('csv').option('header','true')\
    .option('InferSchema','true').load('/Volumes/workspace/default/biprojects/POWER BI/Sales Dashboard/Orders.csv')

# COMMAND ----------

df_orders.withColumnRenamed('Order ID','OrderID').withColumnRenamed('Order Date','OrderDate').write.mode('overwrite').format('delta').saveAsTable('sales_orders')