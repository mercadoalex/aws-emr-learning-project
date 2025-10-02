import boto3
import json
from src.config import AWS_REGION  # Import the region from config.py

def create_iam_role(role_name):
    """
    Creates an IAM role with permissions for API Gateway, Lambda, and IAM actions.
    Attaches AWS managed policies for these services.

    Args:
        role_name (str): Name for the IAM role.

    Returns:
        dict: Information about the created role.
    """
    iam = boto3.client('iam', region_name=AWS_REGION)

    # 1. Create the role with a trust policy for Lambda and API Gateway
    trust_policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Principal": {
                    "Service": [
                        "lambda.amazonaws.com",
                        "apigateway.amazonaws.com"
                    ]
                },
                "Action": "sts:AssumeRole"
            }
        ]
    }

    role = iam.create_role(
        RoleName=role_name,
        AssumeRolePolicyDocument=json.dumps(trust_policy),
        Description="Role for API Gateway, Lambda, and IAM actions"
    )

    # 2. Attach AWS managed policies for Lambda, API Gateway, and IAM full access
    policies = [
        'arn:aws:iam::aws:policy/AWSLambda_FullAccess',
        'arn:aws:iam::aws:policy/AmazonAPIGatewayAdministrator',
        'arn:aws:iam::aws:policy/IAMFullAccess'
    ]

    for policy_arn in policies:
        iam.attach_role_policy(
            RoleName=role_name,
            PolicyArn=policy_arn
        )

    return {
        'role_name': role_name,
        'role_arn': role['Role']['Arn'],
        'attached_policies': policies
    }

# Example usage:
# result = create_iam_role('EMRApiLambdaRole')
# print(result)