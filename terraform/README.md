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
