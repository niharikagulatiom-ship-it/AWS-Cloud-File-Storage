
# Secure Cloud File Storage System using AWS S3

## Project Overview

A secure cloud-based file storage system developed using AWS S3, IAM, Python and Boto3. The application allows authorized users to upload, download and list files stored in a private S3 bucket.

## Technologies Used

- Amazon S3
- AWS IAM
- AWS CLI
- AWS CloudShell
- Python
- Boto3
- GitHub

## Project Architecture

```mermaid
flowchart TD
    A[User] --> B[Python Application]
    B --> C[Boto3 SDK]
    D[AWS CLI Credentials] --> C
    C --> E[Private S3 Bucket]
    F[IAM User and Custom Policy] -. Authorization .-> E
    E --> G[Documents]
    E --> H[Images]
    E --> I[Videos]
    E --> J[Object Versioning]
```

## Key Features

- Secure private S3 bucket
- File upload and download
- File listing using Python
- S3 object versioning
- Block public access
- Least-privilege IAM permissions
- Menu-driven Python application

## AWS Configuration

- Region: US East (N. Virginia)
- Region Code: us-east-1
- Bucket Access: Private
- Versioning: Enabled
- IAM User: cloud-storage-user
- IAM Policy: CloudFileStoragePolicy

## Implementation Steps

1. Created a private S3 bucket.
2. Enabled bucket versioning.
3. Created documents, images and videos folders.
4. Uploaded sample files.
5. Tested private access and object versioning.
6. Created an IAM user and custom policy.
7. Attached IAM policy using AWS CloudShell.
8. Installed and configured AWS CLI.
9. Installed Python Boto3.
10. Developed a Python file storage application.
11. Connected the application to Amazon S3.

## IAM Permissions

- s3:ListBucket
- s3:GetObject
- s3:PutObject

The custom IAM policy restricts access to the project bucket, following the Principle of Least Privilege.

## Application Menu

```
===== CLOUD FILE STORAGE =====

1. Upload File
2. Download File
3. List Files
4. Exit
```

## How to Run

Install dependencies:

```bash
pip install boto3
```

Configure AWS credentials:

```bash
aws configure
```

Update the bucket name in app.py with your own bucket name.

Run the application:

```bash
python app.py
```

## Project Screenshots

### Private S3 Bucket
![Private Bucket](screenshots/01-private-s3-bucket.png)

### Bucket Versioning
![Versioning](screenshots/02-bucket-versioning.png)

### Folder Structure
![Folders](screenshots/03-s3-folder-structure.png)

### File Upload
![Upload](screenshots/04-file-upload-success.png)

### Uploaded Files
![Files](screenshots/05-uploaded-files.png)

### File Download
![Download](screenshots/06-file-download.png)

### Private Access Test
![Security](screenshots/07-private-access-test.png)

### Object Versioning
![Versions](screenshots/08-object-versioning.png)

### IAM User
![IAM](screenshots/09-iam-user-created.png)

### IAM Policy Attachment
![Policy](screenshots/10-iam-policy-attachment-cli.png)

### AWS CLI Connectivity
![CLI](screenshots/11-aws-cli-s3-connectivity.png)

### Python File Listing
![Listing](screenshots/12-python-list-files.png)

### Python File Download
![Download](screenshots/13-python-file-download.png)

### Python File Upload
![Upload](screenshots/14-python-file-upload.png)

## Challenges and Troubleshooting

- Resolved IAM policy attachment issues using AWS CloudShell.
- Fixed AWS CLI PATH configuration on Windows.
- Resolved AWS credential configuration errors.
- Established Python connectivity with Amazon S3.

## Security Practices

- Blocked public access to the S3 bucket.
- Implemented least-privilege IAM permissions.
- Configured AWS credentials locally.
- Avoided hardcoding credentials in Python code.

## Skills Demonstrated

- AWS Cloud Computing
- Cloud Storage Management
- IAM and Cloud Security
- Python Automation
- AWS CLI
- Boto3 Integration
- Technical Troubleshooting

## Future Enhancements

- Web-based user interface
- Presigned URLs
- Temporary credential-based authentication
- CloudWatch monitoring
- Terraform automation

## Conclusion

This project demonstrates hands-on experience in AWS cloud storage, security, IAM and Python-based cloud automation.

## Author

Niharika Gulati

Cloud Computing | AWS | DevOps
