import mysql.connector
import os

from pathlib import Path
import sys

# Support running the helper directly from the scripts directory.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from settings import database_config

db = mysql.connector.connect(**database_config())
cursor = db.cursor()

with open("buspassdb_backup.sql", "r", encoding="utf-16") as f:
    sql_script = f.read()

# Split the statements (simple split, not perfect but usually works for mysqldump)
# mysqldump usually separates commands by ; at the end of the line
statements = sql_script.split(';')

for statement in statements:
    if statement.strip():
        try:
            cursor.execute(statement)
        except Exception as e:
            pass # Ignore drops and existing table errors

db.commit()
print("Import complete!")
