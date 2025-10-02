import sys
import boto3

def create_vpc(cidr_block, vpc_name):
    """
    Creates a VPC with the specified CIDR block and tags it with a name.

    Args:
        cidr_block (str): The CIDR block for the VPC (e.g., '10.0.0.0/16').
        vpc_name (str): The name tag for the VPC.

    Returns:
        str: The ID of the created VPC.
    """
    ec2 = boto3.client('ec2')

    # Create the VPC
    response = ec2.create_vpc(
        CidrBlock=cidr_block,
        TagSpecifications=[
            {
                'ResourceType': 'vpc',
                'Tags': [
                    {'Key': 'Name', 'Value': vpc_name},
                    {'Key': 'author', 'Value': 'Alex'}
                ]
            }
        ]
    )
    vpc_id = response['Vpc']['VpcId']

    print(f"{'vpc_id'}: '{vpc_id}'")
    return vpc_id

if __name__ == "__main__":
    cidr_block = sys.argv[1]
    vpc_name = sys.argv[2]
    create_vpc(cidr_block, vpc_name)