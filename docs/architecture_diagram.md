# Architecture Diagram of AWS EMR Learning Project

This document provides a visual representation of the architecture for the AWS EMR Learning Project. The architecture illustrates how different components interact with each other, specifically focusing on AWS EMR, Lambda, and EC2.

## Components

1. **AWS EMR (Elastic MapReduce)**: 
   - The core component for processing large datasets using Hadoop, Spark, or other big data frameworks.
   - Configured through the `emr_cluster_setup.py` script.

2. **AWS Lambda**: 
   - A serverless compute service that runs code in response to events.
   - Interacts with the EMR cluster to submit jobs and process data.
   - Defined in the `lambda_function.py` script.

3. **AWS EC2 (Elastic Compute Cloud)**: 
   - Provides resizable compute capacity in the cloud.
   - Used to run additional services or applications that may support the EMR processing.
   - Set up through the `ec2_instance_setup.py` script.

## Interaction Flow

- **Data Ingestion**: Data is ingested into the system, which can trigger the Lambda function.
- **Lambda Function Execution**: The Lambda function processes the incoming data and submits jobs to the EMR cluster.
- **EMR Cluster Processing**: The EMR cluster processes the data using the specified frameworks and configurations.
- **Results Storage**: Processed results can be stored in S3 or other storage solutions, which can be accessed by the EC2 instances or other services.

## Diagram

[Insert architecture diagram here]

This diagram should visually represent the flow of data and interactions between the components mentioned above. Use tools like Lucidchart, Draw.io, or any diagramming software to create the visual representation.