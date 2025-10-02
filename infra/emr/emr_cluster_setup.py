import boto3
from src.config import AWS_REGION  # Import the region from config.py

def create_emr_cluster(cluster_name, instance_type, instance_count):
    """
    Creates an EMR cluster with Spark and Hadoop installed.

    Args:
        cluster_name (str): Name for the EMR cluster.
        instance_type (str): EC2 instance type (e.g., 'm5.xlarge').
        instance_count (int): Number of core nodes.

    Returns:
        str: The JobFlowId (cluster ID) of the created EMR cluster.
    """
    emr_client = boto3.client('emr', region_name=AWS_REGION)

    response = emr_client.run_job_flow(
        Name=cluster_name,
        ReleaseLabel='emr-6.3.0',
        Instances={
            'InstanceGroups': [
                {
                    'Name': 'Master',
                    'Market': 'ON_DEMAND',
                    'InstanceRole': 'MASTER',
                    'InstanceType': instance_type,
                    'InstanceCount': 1,
                },
                {
                    'Name': 'Core',
                    'Market': 'ON_DEMAND',
                    'InstanceRole': 'CORE',
                    'InstanceType': instance_type,
                    'InstanceCount': instance_count,
                },
            ],
            'KeepJobFlowAliveWhenNoSteps': True,
            'TerminationProtected': False,
        },
        BootstrapActions=[],
        Steps=[],
        VisibleToAllUsers=True,
        JobFlowRole='EMR_EC2_DefaultRole',
        ServiceRole='EMR_DefaultRole',
        Tags=[
            {
                'Key': 'Name',
                'Value': cluster_name
            },
        ],
        Applications=[
            {'Name': 'Spark'},
            {'Name': 'Hadoop'}
        ]
    )

    return response['JobFlowId']

def submit_emr_job(cluster_id, step_name, script_location):
    """
    Submits a Spark job to an existing EMR cluster.

    Args:
        cluster_id (str): The EMR cluster ID.
        step_name (str): Name for the job step.
        script_location (str): S3 path to the Spark script.

    Returns:
        dict: Response from add_job_flow_steps.
    """
    emr_client = boto3.client('emr', region_name=AWS_REGION)

    response = emr_client.add_job_flow_steps(
        JobFlowId=cluster_id,
        Steps=[
            {
                'Name': step_name,
                'ActionOnFailure': 'CONTINUE',
                'HadoopJarStep': {
                    'Jar': 'command-runner.jar',
                    'Args': ['spark-submit', script_location],
                },
            },
        ],
    )

    return response

def terminate_emr_cluster(cluster_id):
    """
    Terminates (stops) the specified EMR cluster.

    Args:
        cluster_id (str): The EMR cluster ID.

    Returns:
        dict: Response from terminate_job_flows.
    """
    emr_client = boto3.client('emr', region_name=AWS_REGION)

    response = emr_client.terminate_job_flows(
        JobFlowIds=[cluster_id]
    )

    return response

# Example usage:
# cluster_id = create_emr_cluster('MyEMRCluster', 'm5.xlarge', 2)
# submit_emr_job(cluster_id, 'Spark WordCount', 's3://your-bucket/scripts/wordcount.py')
# terminate_emr_cluster(cluster_id)