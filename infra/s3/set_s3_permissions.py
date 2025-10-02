import boto3
import json
from src.config import AWS_REGION  # Import the region from config.py

def set_bucket_policy(bucket_name, allow_public=False, allow_emr_lambda=True):
    """
    Sets a bucket policy to allow public access or EMR/Lambda access.

    Args:
        bucket_name (str): Name of the S3 bucket.
        allow_public (bool): If True, allows public read access.
        allow_emr_lambda (bool): If True, allows EMR and Lambda to read objects.

    Returns:
        dict: Response from put_bucket_policy.
    """
    s3 = boto3.client('s3', region_name=AWS_REGION)

    # Basic public read policy
    public_policy = {
        "Version": "2012-10-17",
        "Statement": [{
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": f"arn:aws:s3:::{bucket_name}/*"
        }]
    }

    # Policy for EMR and Lambda (using AWS services as Principal)
    emr_lambda_policy = {
        "Version": "2012-10-17",
        "Statement": [{
            "Sid": "AllowEMRandLambdaRead",
            "Effect": "Allow",
            "Principal": {
                "Service": [
                    "elasticmapreduce.amazonaws.com",
                    "lambda.amazonaws.com"
                ]
            },
            "Action": "s3:GetObject",
            "Resource": f"arn:aws:s3:::{bucket_name}/*"
        }]
    }

    # Combine policies if needed
    statements = []
    if allow_public:
        statements.append(public_policy['Statement'][0])
    if allow_emr_lambda:
        statements.append(emr_lambda_policy['Statement'][0])

    policy = {
        "Version": "2012-10-17",
        "Statement": statements
    }

    response = s3.put_bucket_policy(
        Bucket=bucket_name,
        Policy=json.dumps(policy)
    )
    return response

# Example usage:
# set_bucket_policy('my-emr-learning-bucket', allow_public=True, allow_emr_lambda=True)