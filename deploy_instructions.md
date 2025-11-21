# Deploying the Lambda Demo
1. Zip `lambda_function.py` into a deployment package or create a function in the AWS Console and paste the code.
2. Attach an IAM role allowing `s3:PutObject` if you want S3 writes.
3. Set an environment variable BUCKET_NAME to your test S3 bucket.
4. Test via the Console or API Gateway integration.
