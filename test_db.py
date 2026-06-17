
import sqlite3
import pandas as pd

connection = sqlite3.connect("sales.db")

query = """
SELECT * FROM sales;
"""

df = pd.read_sql(query, connection)

print(df)