import sys
from src.config import AWS_REGION
import boto3

def create_s3_bucket(bucket_name):
    """
    Creates an S3 bucket in the specified region.

    Args:
        bucket_name (str): Name for the S3 bucket.

    Returns:
        dict: Information about the created bucket.
    """
    s3 = boto3.client('s3', region_name=AWS_REGION)

    # Create the bucket
    if AWS_REGION == 'us-east-1':
        response = s3.create_bucket(Bucket=bucket_name)
    else:
        response = s3.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={'LocationConstraint': AWS_REGION}
        )

    return {
        'bucket_name': bucket_name,
        'location': response['Location']
    }

if __name__ == "__main__":
    bucket_name = sys.argv[1]
    create_s3_bucket(bucket_name)