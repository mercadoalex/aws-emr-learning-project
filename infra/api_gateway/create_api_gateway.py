import boto3
from src.config import AWS_REGION  # Import the region from config.py

def create_api_gateway(api_name, lambda_arn):
    """
    Creates a REST API Gateway and integrates it with the specified Lambda function.

    Args:
        api_name (str): Name for the API Gateway.
        lambda_arn (str): ARN of the Lambda function to integrate.

    Returns:
        dict: Information about the created API.
    """
    apigateway = boto3.client('apigateway', region_name=AWS_REGION)
    lambda_client = boto3.client('lambda', region_name=AWS_REGION)

    # 1. Create the REST API
    api = apigateway.create_rest_api(
        name=api_name,
        description='API Gateway for EMR Lambda control',
        endpointConfiguration={'types': ['REGIONAL']}
    )
    api_id = api['id']

    # 2. Get the root resource ID
    resources = apigateway.get_resources(restApiId=api_id)
    root_id = resources['items'][0]['id']

    # 3. Create a resource (e.g., /emr)
    resource = apigateway.create_resource(
        restApiId=api_id,
        parentId=root_id,
        pathPart='emr'
    )
    resource_id = resource['id']

    # 4. Create a POST method on the resource
    apigateway.put_method(
        restApiId=api_id,
        resourceId=resource_id,
        httpMethod='POST',
        authorizationType='NONE'
    )

    # 5. Integrate POST method with Lambda
    apigateway.put_integration(
        restApiId=api_id,
        resourceId=resource_id,
        httpMethod='POST',
        type='AWS_PROXY',
        integrationHttpMethod='POST',
        uri=f'arn:aws:apigateway:{AWS_REGION}:lambda:path/2015-03-31/functions/{lambda_arn}/invocations'
    )

    # 6. Grant API Gateway permission to invoke the Lambda
    lambda_client.add_permission(
        FunctionName=lambda_arn,
        StatementId='apigateway-invoke-permissions',
        Action='lambda:InvokeFunction',
        Principal='apigateway.amazonaws.com',
        SourceArn=f'arn:aws:execute-api:{AWS_REGION}:*:{api_id}/*/POST/emr'
    )

    # 7. Deploy the API
    deployment = apigateway.create_deployment(
        restApiId=api_id,
        stageName='prod'
    )

    # 8. Return the invoke URL
    invoke_url = f'https://{api_id}.execute-api.{AWS_REGION}.amazonaws.com/prod/emr'
    return {
        'api_id': api_id,
        'invoke_url': invoke_url,
        'deployment_id': deployment['id']
    }

# Example usage:
# result = create_api_gateway('EMRControlAPI', 'arn:aws:lambda:us-west-2:123456789012:function:your-lambda-function')
# print(result)