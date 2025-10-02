# AWS EMR Learning Project

This project is designed to help you learn about AWS Elastic MapReduce (EMR) and its integration with AWS Lambda and EC2 instances. It provides a hands-on approach to understanding how to set up and manage an EMR cluster, create Lambda functions, and configure EC2 instances.

## Project Structure

```
aws-emr-learning-project
├── infra
│   ├── api_gateway/
│   │   └── create_api_gateway.py      # Create and configure API Gateway
│   ├── ec2/
│   │   └── ec2_instance_setup.py      # Set up EC2 instance
│   ├── emr/
│   │   └── emr_cluster_setup.py       # Set up and manage EMR cluster
│   ├── iam/
│   │   └── create_iam_role.py         # Create IAM roles and policies
│   ├── s3/
│   │   ├── create_s3_bucket.py        # Create S3 bucket
│   │   ├── set_s3_permissions.py      # Set S3 bucket/object permissions
│   ├── subnet/
│   │   └── create_subnet.py           # Create subnet in VPC
│   ├── vpc/
│   │   └── create_vpc.py              # Create VPC
│   └── config.py                      # Centralized AWS config (region, AMI, AZ, etc.)
├── src
│   ├── lambda/
│   │   └── lambda_function.py         # AWS Lambda function to submit jobs and stop EMR clusters
│   ├── s3/
│   │   └── wordcount.py               # Spark word count script (to upload to S3)
│   └── html/
│       ├── emr_controls.html          # HTML page to control EMR via Lambda/API Gateway
│       └── styles.css                 # CSS for the HTML page
├── sample_data/
│   └── input.txt                      # Sample input file for word count job (to upload to S3)
├── lambda_package/                    # Directory for Lambda code and dependencies before zipping
├── docs/
│   ├── emr_overview.md                # Overview of AWS EMR
│   ├── lambda_explanation.md          # Explanation of AWS Lambda
│   ├── ec2_explanation.md             # Description of AWS EC2
│   └── architecture_diagram.md        # Visual representation of the project architecture
├── requirements.txt                   # Python dependencies for the project
├── setup_project.sh                   # Shell script to automate infrastructure setup
├── destroy_project.sh                 # Shell script to teardown all resources
├── README.md                          # Documentation for the project
```

## Setup and Usage

### Automated Setup

Run the setup script to provision all AWS resources and upload necessary files:

```bash
bash setup_project.sh my-emr-learning-bucket
```

This script will:
- Create IAM roles and policies
- Create an S3 bucket and set permissions
- Create a VPC and subnet
- Create API Gateway and integrate with Lambda
- Set up an EC2 instance
- Create an EMR cluster
- Package and upload the Lambda function
- Upload the Spark script, HTML, CSS, and sample data to S3

### Manual Usage

- **EMR Cluster Setup**: Use `infra/emr/emr_cluster_setup.py` to customize and launch your EMR cluster.
- **Lambda Function**: Edit `src/lambda/lambda_function.py` as needed, then package and deploy using the setup script.
- **EC2 Instance**: Use `infra/ec2/ec2_instance_setup.py` to launch and configure EC2 instances.
- **Spark Job**: Upload `infra/s3/wordcount.py` to S3 and reference its S3 path in your Lambda job submission.
- **Web Interface**: Access `src/html/emr_controls.html` to interact with your EMR cluster via API Gateway and Lambda.

## Documentation

Refer to the `docs` directory for detailed documentation on each component of the project, including overviews and explanations of AWS EMR, Lambda, and EC2.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.

---

**Author:** Alejandro Mercado  
**Medium article:** [https://medium.com/dummy-link](https://medium.com/dummy-link)