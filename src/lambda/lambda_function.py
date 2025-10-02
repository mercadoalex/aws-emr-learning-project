import json
import boto3
from src.config import AWS_REGION  # Import the region from config.py

def lambda_handler(event, context):
    cluster_id = event.get('cluster_id')
    action = event.get('action')
    script_location = event.get('script_location')  # S3 path to your Spark script
    step_name = event.get('step_name', 'Spark WordCount')  # Defaults to 'Spark WordCount'

    if action == 'submit_job':
        response = submit_wordcount_job(cluster_id, script_location)
        response['status'] = 'completed'
        response['action'] = 'submit_job'
    elif action == 'stop':
        response = stop_emr_cluster(cluster_id)
        response['status'] = 'completed'
        response['action'] = 'stop'
    else:
        response = {
            'status': 'failed',
            'message': 'Invalid action specified.',
            'action': action
        }

    # Log the response for debugging (optional)
    print("Lambda response:", response)

    return {
        'statusCode': 200,
        'body': json.dumps(response)
    }

def submit_wordcount_job(cluster_id, script_location):
    emr_client = boto3.client('emr', region_name=AWS_REGION)
    try:
        step = {
            'Name': 'Spark WordCount',
            'ActionOnFailure': 'CONTINUE',
            'HadoopJarStep': {
                'Jar': 'command-runner.jar',
                'Args': [
                    'spark-submit',
                    '--deploy-mode', 'cluster',
                    script_location
                ]
            }
        }
        response = emr_client.add_job_flow_steps(
            JobFlowId=cluster_id,
            Steps=[step]
        )
        return {
            'message': 'Spark word count job submitted successfully.',
            'step_ids': response['StepIds']
        }
    except Exception as e:
        return {
            'message': 'Error submitting Spark word count job.',
            'error': str(e)
        }

def stop_emr_cluster(cluster_id):
    emr_client = boto3.client('emr', region_name=AWS_REGION)
    try:
        response = emr_client.terminate_job_flows(JobFlowIds=[cluster_id])
        return {
            'message': 'EMR cluster stopped successfully.',
            'cluster_id': cluster_id
        }
    except Exception as e:
        return {
            'message': 'Error stopping EMR cluster.',
            'error': str(e)
        }