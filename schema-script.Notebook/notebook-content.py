# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "513b78ac-047e-40c3-bce9-ea499e792c40",
# META       "default_lakehouse_name": "sampledata_br",
# META       "default_lakehouse_workspace_id": "48efe0b3-b89c-41da-b038-0c2e6f9877ef",
# META       "known_lakehouses": [
# META         {
# META           "id": "513b78ac-047e-40c3-bce9-ea499e792c40"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# MAGIC %%sql
# MAGIC 
# MAGIC create table if not exists abc
# MAGIC ( id int,
# MAGIC name varchar(100)
# MAGIC )

# METADATA ********************

# META {
# META   "language": "sparksql",
# META   "language_group": "synapse_pyspark"
# META }

# MARKDOWN ********************

# hello<mark></mark>

# MARKDOWN ********************


# MARKDOWN ********************

