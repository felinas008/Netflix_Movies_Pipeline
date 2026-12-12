

import pandas as pd

# Read the Netflix dataset
df = pd.read_csv("project_movies.csv/netflix_titles.csv")

# Display first 5 records
print(df.head())

# Display dataset size
print("Dataset Shape:", df.shape)

# Display column names
print("Columns:", df.columns.tolist())



import mysql.connector

# Connect to MySQL
mydb = mysql.connector.connect(
    host="my-mysql-server.chcsiwom83g1.ap-south-1.rds.amazonaws.com",
    user="admin",
    password="MYSQL_PASSWORD",
    database="netflix_db"
)

if mydb.is_connected():
    print("MySQL connected successfully!")
print("Columns:", df.columns.tolist())
print("Total rows:", len(df))

import pandas as pd
import mysql.connector

df = pd.read_csv("project_movies.csv/netflix_titles.csv")

cursor = mydb.cursor()

sql = """
INSERT INTO netflix_data (
    show_id, type, title, director, cast, country,
    date_added, release_year, rating, duration,
    listed_in, description
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

df = df.where(pd.notnull(df), None)

data = [tuple(row) for row in df.itertuples(index=False, name=None)]

cursor.executemany(sql, data)
mydb.commit()

print("Data inserted successfully!")
print("Total records inserted:", cursor.rowcount)

cursor.close()
mydb.close()