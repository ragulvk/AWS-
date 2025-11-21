# AWS Hands-on Combined Prototype
This repository contains a set of small, focused AWS hands-on demos implemented in Python.
Each demo is minimal and designed to be easy to run locally or deploy to AWS.

## Contents
- lambda_demo/
  - lambda_function.py        # Example AWS Lambda handler (Python)
  - deploy_instructions.md    # How to deploy to AWS Lambda via AWS Console
- s3_demo/
  - s3_upload.py              # boto3 script to upload/download to S3
  - requirements.txt
- dynamodb_demo/
  - dynamodb_crud.py         # boto3 CRUD operations for DynamoDB
- api_gateway_demo/
  - app.py                   # Small Flask app that can be deployed as Lambda (via Zappa/SAM)
  - requirements.txt
- infra/
  - sam_template.yaml        # Example AWS SAM template skeleton (commented)
- docs/
  - prototype_documentation.pdf  # (Provided) user-uploaded certificate used as documentation placeholder

## How to use
1. Install dependencies: `pip install -r <folder>/requirements.txt`
2. Update AWS credentials (use IAM user with limited permissions).
3. Run the scripts locally to test functionality or follow the deploy instructions to push to AWS.

## Notes
- This repo is a compact demo for interview / submission purposes.
- Replace placeholder bucket/table names with your own when deploying.
