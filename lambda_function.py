# Simple AWS Lambda handler (Python 3.9+)
import json
import boto3
import os

s3 = boto3.client('s3')

def lambda_handler(event, context):
    # Example: read 'message' from query string or body
    message = event.get('queryStringParameters', {}).get('message') if event else None
    if not message:
        body = {'status': 'ok', 'message': 'Hello from Lambda'}
    else:
        body = {'status': 'ok', 'message': f'Received: {message}'}

    # Optional: write a small object to S3 (if environment variable BUCKET_NAME set)
    bucket = os.environ.get('BUCKET_NAME')
    if bucket:
        key = f'lambda_logs/{context.aws_request_id}.json' if context else 'lambda_logs/demo.json'
        s3.put_object(Bucket=bucket, Key=key, Body=json.dumps(body).encode('utf-8'))

    return {
        'statusCode': 200,
        'headers': {'Content-Type': 'application/json'},
        'body': json.dumps(body)
    }
