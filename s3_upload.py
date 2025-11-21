# Simple S3 upload/download using boto3
import boto3
import sys
import os

s3 = boto3.client('s3')

def upload_file(local_path, bucket, key):
    s3.upload_file(local_path, bucket, key)
    print(f'Uploaded {local_path} to s3://{bucket}/{key}')

def download_file(bucket, key, local_path):
    s3.download_file(bucket, key, local_path)
    print(f'Downloaded s3://{bucket}/{key} to {local_path}')

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print('Usage: python s3_upload.py <upload/download> <bucket> <local_path> [key]')
        sys.exit(1)
    action = sys.argv[1]
    bucket = sys.argv[2]
    local = sys.argv[3]
    key = sys.argv[4] if len(sys.argv) > 4 else os.path.basename(local)
    if action == 'upload':
        upload_file(local, bucket, key)
    elif action == 'download':
        download_file(bucket, key, local)
    else:
        print('Unknown action')
