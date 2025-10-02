import sys
import boto3

def create_subnet(vpc_id, cidr_block, subnet_name, availability_zone):
    """
    Creates a subnet inside the specified VPC.

    Args:
        vpc_id (str): The ID of the VPC.
        cidr_block (str): The CIDR block for the subnet (e.g., '10.0.1.0/24').
        subnet_name (str): The name tag for the subnet.
        availability_zone (str): The AZ for the subnet (e.g., 'us-west-2a').

    Returns:
        str: The ID of the created subnet.
    """
    ec2 = boto3.client('ec2')
    response = ec2.create_subnet(
        VpcId=vpc_id,
        CidrBlock=cidr_block,
        AvailabilityZone=availability_zone,
        TagSpecifications=[
            {
                'ResourceType': 'subnet',
                'Tags': [
                    {'Key': 'Name', 'Value': subnet_name},
                    {'Key': 'author', 'Value': 'Alex'}
                ]
            }
        ]
    )
    subnet_id = response['Subnet']['SubnetId']
    print(f"subnet_id: '{subnet_id}'")
    return subnet_id

if __name__ == "__main__":
    vpc_id = sys.argv[1]
    cidr_block = sys.argv[2]
    subnet_name = sys.argv[3]
    availability_zone = sys.argv[4]
    create_subnet(vpc_id, cidr_block, subnet_name, availability_zone)