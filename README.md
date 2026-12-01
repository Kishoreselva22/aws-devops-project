# End-to-End Cloud Deployment Using AWS and DevOps

## Project Overview

This project demonstrates a Docker-based application deployment workflow using DevOps tools and cloud computing concepts.

The application is containerized using Docker, and GitHub Actions is used to automate Docker image building and pushing to Docker Hub. The published image is then pulled and deployed locally for testing.

AWS EC2 was also used for hands-on Linux server and deployment practice during college placement training.

## Technologies Used

- **Cloud Platform:** AWS EC2 (hands-on training)
- **Operating System:** Ubuntu Linux
- **Version Control:** Git, GitHub
- **Containerization:** Docker
- **Web Server:** Nginx
- **CI/CD:** GitHub Actions
- **Container Registry:** Docker Hub

## Project Architecture

GitHub Repository  
↓  
GitHub Actions  
↓  
Build Docker Image  
↓  
Push Image to Docker Hub  
↓  
Pull Docker Image  
↓  
Run Docker Container  
↓  
Access Web Application

## Project Implementation

### 1. Source Code Management
- Created and maintained the project repository using GitHub.
- Used Git for version control and source code management.

### 2. Docker Containerization
- Created a Dockerfile for the Nginx web application.
- Built a Docker image to package the application and its required environment.
- Ran the application inside a Docker container.

### 3. CI/CD Automation
- Configured a GitHub Actions workflow.
- Automated Docker image building whenever code is pushed to the main branch.
- Configured Docker Hub authentication using GitHub repository secrets.
- Automated pushing of Docker images to Docker Hub.

### 4. Docker Hub Integration
- Published the Docker image to Docker Hub.
- Pulled the published image for deployment testing.

### 5. Application Deployment and Testing
- Ran the Docker container locally using the pulled image.
- Mapped the container's port 80 to the local port 8081 for testing.
- Verified that the Nginx web application was accessible through a web browser.

### 6. AWS EC2 Hands-on Practice
- Gained practical exposure to AWS EC2 during college placement training.
- Practised Linux server access and application deployment concepts.

## GitHub Actions Workflow

The CI workflow performs the following tasks:

1. Checks out the source code.
2. Sets up Docker Buildx.
3. Authenticates with Docker Hub.
4. Builds the Docker image.
5. Pushes the image to Docker Hub with `latest` and commit-based tags.

## Docker Hub Image

**Docker Hub Repository:**  
https://hub.docker.com/r/lobiya/aws-devops-web

**Image Name:**
`lobiya/aws-devops-web:latest`

## How to Run the Project

### Step 1: Pull the Docker Image

```bash
docker pull lobiya/aws-devops-web:latest
```

### Step 2: Run the Container

```bash
docker run -d --name aws-devops-web-container -p 8081:80 lobiya/aws-devops-web:latest
```

### Step 3: Verify the Running Container

```bash
docker ps
```

### Step 4: Access the Application

Open the following URL in your browser:

`http://localhost:8081`

## GitHub Repository

https://github.com/Kishoreselva22/aws-devops-project

## Key Learning Outcomes

- Practical experience with Linux and Docker.
- Understanding Git and GitHub version control.
- Hands-on experience with Docker image creation and container management.
- Understanding CI/CD automation using GitHub Actions.
- Experience publishing and pulling Docker images using Docker Hub.
- Practical exposure to AWS EC2 during college placement training.
- Understanding application deployment and container testing.

## AWS Infrastructure Automation with Terraform

As an extension to this project, I practiced AWS infrastructure provisioning using Terraform and Floci, a local AWS emulator.

**Note:** This extension was tested locally using Floci. No real AWS infrastructure was created through Terraform in this lab.

### Tools

- Terraform
- AWS CLI
- Floci
- Docker Compose
- AWS S3
- AWS IAM
- Ubuntu Linux

### Infrastructure

Terraform manages:

- S3 backup bucket
- S3 bucket versioning
- Lifecycle configuration for noncurrent object versions (30 days)

Bucket: `kishore-terraform-backup`

### S3 Backup and Recovery

- Uploaded backup objects to S3.
- Enabled versioning to preserve object versions.
- Tested uploading multiple versions of the same file.
- Downloaded the latest version.
- Recovered an older version using its version ID.
- Configured a lifecycle rule for noncurrent versions.

### IAM Configuration

Created an IAM user: `devops-backup-user`

Created and attached a custom policy: `DevOpsS3BackupPolicy`

Permissions configured:

- `s3:ListBucket`
- `s3:GetObject`
- `s3:PutObject`
- `s3:DeleteObject`

Configured an AWS CLI profile and verified the IAM identity using STS.

Tested S3 listing, uploading, downloading, and deleting objects using the IAM profile.

**Limitation:** An unauthorized bucket access test was accepted by Floci instead of returning AccessDenied. IAM policy enforcement was not confirmed by this test.

### Terraform Validation

Verified using:

- `terraform init`
- `terraform validate`
- `terraform plan`
- `terraform state list`
- `terraform fmt -check`

Final plan result: No changes detected.

### Learning Outcomes

- Infrastructure as Code using Terraform
- AWS S3 object storage
- S3 versioning and recovery
- Lifecycle management
- IAM users and custom policies
- AWS CLI profiles and STS
- Infrastructure validation and state management
- Local AWS service simulation

## Terraform VPC and EC2 Infrastructure

Terraform configuration manages the following simulated infrastructure in Floci:

- VPC: vpc-0cb6a93e (10.0.0.0/16)
- Two public subnets
- Internet Gateway
- Public route table and associations
- ALB and EC2 security groups
- EC2 instance: i-0a15a60340b4f4858
- Instance type: t2.micro
- Private IP: 10.0.0.10
- Reported state: running

### Verification

- Terraform validation successful.
- Terraform state tracks all infrastructure resources.
- Final Terraform plan: No changes.
- AWS CLI used to verify simulated resources.

### Environment Limitation

These resources were created using the local Floci AWS emulator, not a real AWS account. The EC2 running state is simulated. Real AWS deployment, SSH access, and application deployment on EC2 have not been verified.

The GitHub Actions workflow currently builds and pushes Docker images to Docker Hub; automatic EC2 deployment is not configured.
