import mysql.connector
import boto3
import csv
import io
from getpass import getpass

# MySQL connection
mydb = mysql.connector.connect(
    host="my-mysql-server.chcsiwom83g1.ap-south-1.rds.amazonaws.com",
    port=3306,
    user="admin",
    password=getpass("Enter MySQL password: "),
    database="netflix_db"
)

print("MySQL connected successfully!")

# Fetch Netflix data
cursor = mydb.cursor()
cursor.execute("SELECT * FROM netflix_data")

rows = cursor.fetchall()
columns = [column[0] for column in cursor.description]

print("Total records fetched:", len(rows))

# Convert data into CSV format
csv_buffer = io.StringIO()
writer = csv.writer(csv_buffer)

writer.writerow(columns)
writer.writerows(rows)

# AWS credentials
access_key = input("Enter AWS Access Key ID: ").strip()
secret_key = getpass("Enter AWS Secret Access Key: ").strip()

# Connect to S3
s3 = boto3.client(
    "s3",
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    region_name="ap-south-1"
)

# Upload CSV to S3
s3.put_object(
    Bucket="netflix-movies-analysis26",
    Key="netflix_data.csv",
    Body=csv_buffer.getvalue().encode("utf-8"),
    ContentType="text/csv"
)

print("Netflix data uploaded to S3 successfully!")

cursor.close()
mydb.close()
