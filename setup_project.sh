#!/bin/bash

set -e

BUCKET_NAME="${1:-my-emr-learning-bucket}"
EC2_INSTANCE_NAME="emr-control-ec2"
VPC_NAME="emr-control-vpc"
SUBNET_NAME="emr-control-subnet"
VPC_CIDR="10.0.0.0/16"
SUBNET_CIDR="10.0.1.0/24"
AVAILABILITY_ZONE=$(python3 -c "from src.config import AVAILABILITY_ZONE; print(AVAILABILITY_ZONE)")

echo "Using S3 bucket: $BUCKET_NAME"
echo "Using EC2 instance name: $EC2_INSTANCE_NAME"
echo "Using VPC name: $VPC_NAME"
echo "Using Subnet name: $SUBNET_NAME"

# Step 1: Create IAM Role for API Gateway, Lambda, and EMR
echo "Step 1: Creating IAM Role..."
python3 infra/iam/create_iam_role.py
echo "IAM Role created."

# Step 2: Create VPC
echo "Step 2: Creating VPC..."
VPC_ID=$(python3 infra/vpc/create_vpc.py "$VPC_CIDR" "$VPC_NAME" | grep vpc_id | awk -F"'" '{print $4}')
echo "VPC created with ID: $VPC_ID"

# Step 3: Create Subnet in VPC
echo "Step 3: Creating Subnet..."
SUBNET_ID=$(python3 infra/subnet/create_subnet.py "$VPC_ID" "$SUBNET_CIDR" "$SUBNET_NAME" "$AVAILABILITY_ZONE" | grep subnet_id | awk -F"'" '{print $4}')
echo "Subnet created with ID: $SUBNET_ID"

# Step 4: Create S3 Bucket to store project files
echo "Step 4: Creating S3 Bucket..."
python3 infra/s3/create_s3_bucket.py "$BUCKET_NAME"
echo "S3 Bucket created."

# Step 5: Set S3 Bucket Permissions for public access and EMR/Lambda access
echo "Step 5: Setting S3 Bucket Permissions..."
python3 infra/s3/set_s3_permissions.py "$BUCKET_NAME"
echo "S3 Bucket permissions set."

# Step 6: Create API Gateway and integrate with Lambda
echo "Step 6: Creating API Gateway..."
python3 infra/api_gateway/create_api_gateway.py
echo "API Gateway created."

# Step 7: Set up EC2 Instance for EMR/SSH access
echo "Step 7: Setting up EC2 Instance..."
python3 infra/ec2/ec2_instance_setup.py "$EC2_INSTANCE_NAME"
echo "EC2 Instance setup complete."

# Step 8: Create EMR Cluster
echo "Step 8: Creating EMR Cluster..."
python3 infra/emr/emr_cluster_setup.py
echo "EMR Cluster created."

# Step 9: Package Lambda function code and dependencies into a zip file
echo "Step 9: Packaging Lambda function with dependencies..."
cd lambda_package
zip -r ../lambda_function.zip .
echo "Lambda function with dependencies zipped."

# Step 10: Upload Lambda function zip to AWS Lambda
echo "Step 10: Uploading Lambda function to AWS..."
cd ..
aws lambda update-function-code --function-name emr-control-lambda --zip-file fileb://lambda_function.zip
echo "Lambda function uploaded."

# Step 11: Upload relevant files to S3 bucket
echo "Step 11: Uploading relevant files to S3 bucket: $BUCKET_NAME"
aws s3 cp sample_data/input.txt s3://$BUCKET_NAME/input.txt
aws s3 cp infra/s3/wordcount.py s3://$BUCKET_NAME/scripts/wordcount.py
aws s3 cp src/html/emr_controls.html s3://$BUCKET_NAME/emr_controls.html
aws s3 cp src/html/styles.css s3://$BUCKET_NAME/styles.css
echo "Files uploaded to S3."

echo "Setup complete!"
echo "By Alex"
echo "Medium article: https://medium.com/dummy-link"