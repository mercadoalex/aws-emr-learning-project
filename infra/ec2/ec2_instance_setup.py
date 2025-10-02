from src.config import AWS_REGION, EC2_IMAGE_ID  # Import the region and AMI ID from config.py
import sys

def setup_ec2_instance(instance_type, key_name, security_group_id, instance_name):
    import boto3

    ec2 = boto3.resource('ec2', region_name=AWS_REGION)

    instance = ec2.create_instances(
        ImageId=EC2_IMAGE_ID,  # Use the AMI ID from config.py
        InstanceType=instance_type,
        KeyName=key_name,
        SecurityGroupIds=[security_group_id],
        MinCount=1,
        MaxCount=1,
        TagSpecifications=[
            {
                'ResourceType': 'instance',
                'Tags': [
                    {'Key': 'Name', 'Value': instance_name},
                    {'Key': 'author', 'Value': 'Alex'} 
                ]
            }
        ]
    )

    return instance[0].id


def configure_security_group(group_name):
    import boto3

    ec2 = boto3.client('ec2', region_name=AWS_REGION)

    response = ec2.create_security_group(GroupName=group_name, Description='Security group for EMR EC2 instances')
    security_group_id = response['GroupId']

    ec2.authorize_security_group_ingress(
        GroupId=security_group_id,
        IpPermissions=[
            {
                'IpProtocol': 'tcp',
                'FromPort': 22,
                'ToPort': 22,
                'IpRanges': [{'CidrIp': '0.0.0.0/0'}]  # Allow SSH access from anywhere
            },
            {
                'IpProtocol': 'tcp',
                'FromPort': 8080,
                'ToPort': 8080,
                'IpRanges': [{'CidrIp': '0.0.0.0/0'}]  # Allow access to application port
            }
        ]
    )

    return security_group_id


def main():
    instance_type = 't2.micro'  # Example instance type
    key_name = 'my-key-pair'  # Replace with your key pair name
    security_group_name = 'emr-security-group'
    instance_name = sys.argv[1] if len(sys.argv) > 1 else "emr-control-ec2"

    security_group_id = configure_security_group(security_group_name)
    instance_id = setup_ec2_instance(instance_type, key_name, security_group_id, instance_name)

    print(f'EC2 instance {instance_id} launched with security group {security_group_id} and name {instance_name}')


if __name__ == '__main__':
    main()