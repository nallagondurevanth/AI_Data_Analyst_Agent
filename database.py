
import sqlite3
import pandas as pd

def create_database():
    connection = sqlite3.connect("sales.db")

    df = pd.read_csv("sales.csv")

    df.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()


if __name__ == "__main__":
    create_database()