
import boto3
import os

s3 = boto3.client("s3", region_name="us-east-1")
BUCKET = "cloud-file-storage-niharika-2026"

def upload_file():
    path = input("Enter local file path: ").strip('"')
    key = "documents/" + os.path.basename(path)
    s3.upload_file(path, BUCKET, key)
    print("File uploaded successfully!")

def download_file():
    key = input("Enter S3 file path: ")
    filename = os.path.basename(key)
    s3.download_file(BUCKET, key, filename)
    print("File downloaded successfully!")

def list_files():
    paginator = s3.get_paginator("list_objects_v2")
    for page in paginator.paginate(Bucket=BUCKET):
        for obj in page.get("Contents", []):
            print(obj["Key"])

while True:
    print("\n===== CLOUD FILE STORAGE =====")
    print("1. Upload File")
    print("2. Download File")
    print("3. List Files")
    print("4. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            upload_file()
        elif choice == "2":
            download_file()
        elif choice == "3":
            list_files()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")
    except Exception as e:
        print("Error:", e)
