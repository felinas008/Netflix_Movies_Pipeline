
import boto3
from getpass import getpass

access_key = input("Enter AWS Access Key ID: ").strip()
secret_key = getpass("Enter AWS Secret Access Key: ").strip()

print("Access key entered:", bool(access_key))
print("Secret key entered:", bool(secret_key))

s3 = boto3.client(
    "s3",
    aws_access_key_id=access_key,
    aws_secret_access_key=secret_key,
    region_name="ap-south-1"
)

try:
    response = s3.list_buckets()
    print("AWS S3 connected successfully!")

    for bucket in response["Buckets"]:
        print(bucket["Name"])

except Exception as e:
    print("Connection failed:", e)