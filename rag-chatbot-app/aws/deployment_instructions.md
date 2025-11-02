# Deployment Instructions for RAG-based Chatbot on AWS

This document provides step-by-step instructions for deploying the RAG-based chatbot application on AWS. Follow these guidelines to ensure a successful deployment.

## Prerequisites

1. **AWS Account**: Ensure you have an active AWS account.
2. **AWS CLI**: Install and configure the AWS Command Line Interface (CLI) on your local machine.
3. **IAM Role**: Create an IAM role with the necessary permissions for deploying resources (e.g., EC2, S3, Lambda).
4. **GitHub Repository**: Ensure your project is pushed to a GitHub repository for CI/CD integration.

## Deployment Steps

### Step 1: Configure Environment Variables

1. Create a `.env` file in the root of your project based on the `.env.example` template.
2. Add your OpenAI API key and any other necessary environment variables.

### Step 2: Set Up AWS Infrastructure

1. Navigate to the `aws` directory in your project.
2. Deploy the CloudFormation template to set up the required infrastructure:
   ```bash
   aws cloudformation deploy --template-file infrastructure_template.yaml --stack-name rag-chatbot-stack --capabilities CAPABILITY_IAM
   ```

### Step 3: Build and Deploy the Application

1. Ensure your application is ready for deployment by testing it locally.
2. Push your changes to the GitHub repository.
3. The GitHub Actions workflow defined in `.github/workflows/deploy.yml` will automatically trigger the deployment process.

### Step 4: Access the Application

1. Once the deployment is complete, retrieve the URL of your application from the AWS Management Console or the output of the CloudFormation stack.
2. Open the URL in your web browser to access the RAG-based chatbot.

## Additional Notes

- Monitor the AWS resources through the AWS Management Console to ensure everything is running smoothly.
- Check the logs in CloudWatch for any errors or issues during deployment or runtime.

## Troubleshooting

- If you encounter issues, refer to the AWS documentation for troubleshooting common deployment problems.
- Ensure that your IAM role has the necessary permissions for the services you are using.

By following these instructions, you should be able to successfully deploy your RAG-based chatbot application on AWS.