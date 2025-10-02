#!/bin/bash

set -e

BUCKET_NAME="${1:-my-emr-learning-bucket}"
EC2_INSTANCE_NAME="emr-control-ec2"
VPC_NAME="emr-control-vpc"
SUBNET_NAME="emr-control-subnet"

echo "Starting teardown of AWS EMR Learning Project resources..."

# Step 1: Terminate EMR clusters
echo "Terminating EMR clusters..."
python3 infra/emr/emr_cluster_teardown.py
echo "EMR clusters terminated."

# Step 2: Terminate EC2 instances
echo "Terminating EC2 instances..."
python3 infra/ec2/ec2_instance_teardown.py "$EC2_INSTANCE_NAME"
echo "EC2 instances terminated."

# Step 3: Delete Lambda function
echo "Deleting Lambda function..."
aws lambda delete-function --function-name emr-control-lambda
echo "Lambda function deleted."

# Step 4: Delete API Gateway
echo "Deleting API Gateway..."
python3 infra/api_gateway/delete_api_gateway.py
echo "API Gateway deleted."

# Step 5: Delete S3 bucket and contents
echo "Deleting S3 bucket and all contents..."
aws s3 rm s3://$BUCKET_NAME --recursive
aws s3api delete-bucket --bucket $BUCKET_NAME
echo "S3 bucket deleted."

# Step 6: Delete IAM roles
echo "Deleting IAM roles..."
python3 infra/iam/delete_iam_role.py
echo "IAM roles deleted."

# Step 7: Delete Subnet
echo "Deleting Subnet..."
python3 infra/subnet/delete_subnet.py "$SUBNET_NAME"
echo "Subnet deleted."

# Step 8: Delete VPC
echo "Deleting VPC..."
python3 infra/vpc/delete_vpc.py "$VPC_NAME"
echo "VPC deleted."

echo "Teardown complete!"
echo "...que chingue su madre el America!!!!"