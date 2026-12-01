# Terraform AWS Infrastructure Automation

This folder contains the Terraform configuration used in the AWS infrastructure automation extension of the End-to-End Cloud Deployment Using AWS and DevOps project.

## Tools Used
- Terraform
- AWS CLI
- Floci (local AWS emulator)
- Docker Compose
- Amazon S3
- IAM

## Infrastructure Created
- S3 bucket: kishore-terraform-backup
- S3 bucket versioning enabled
- Lifecycle rule to expire noncurrent object versions after 30 days

## IAM Configuration
A custom IAM policy named DevOpsS3BackupPolicy was created and attached to the devops-backup-user.

The policy allows listing the configured bucket and uploading, downloading, and deleting objects in that bucket.

## Testing
- Created and verified the S3 bucket.
- Uploaded and downloaded backup files.
- Tested S3 object version recovery.
- Verified versioning and lifecycle configuration.
- Tested IAM user credentials for S3 operations.
- Terraform validation and plan completed successfully in the original Floci lab.

## Important Note
This implementation was tested using Floci, a local AWS emulator at http://localhost:4566. Terraform did not create real AWS resources in this exercise.

Floci did not return AccessDenied during the unauthorized bucket access test, so IAM permission enforcement was not fully verified.

The Terraform provider configuration uses local emulator settings and test credentials. It must be adapted before using real AWS.

## VPC and EC2 Infrastructure

Terraform provisions and manages:
- VPC: vpc-0cb6a93e (10.0.0.0/16)
- Two public subnets across us-east-1a and us-east-1b
- Internet Gateway and public route table
- ALB and EC2 security groups
- EC2 instance: i-0a15a60340b4f4858
- Instance type: t2.micro
- Private IP: 10.0.0.10
- Reported state: running

## Verification

- Verified VPC, subnets, Internet Gateway, route table, and security groups using AWS CLI.
- Imported the EC2 instance into Terraform state.
- Terraform validation passed.
- Terraform plan reported no changes after apply.

## Environment Limitation

All infrastructure in this exercise was tested using the local Floci AWS emulator at http://localhost:4566. These are simulated resources, not deployed on real AWS. The reported EC2 running state does not confirm a real server, SSH access, or application deployment.
