# End-to-End Cloud Deployment Using AWS and DevOps

## Project Overview

This project demonstrates an end-to-end DevOps workflow involving Docker containerization, CI/CD automation, infrastructure provisioning, configuration management, and infrastructure monitoring through a web dashboard.

The frontend application is containerized using Docker and served through Nginx. GitHub Actions automates Docker image building and publishing to Docker Hub. Ansible is used to pull and deploy the published image locally using Docker Compose.

Terraform is used to provision simulated cloud infrastructure through Floci, a local AWS emulator. A FastAPI backend retrieves infrastructure information using AWS CLI and displays it through an interactive web dashboard.

**Environment:** Ubuntu Linux + Floci Local AWS Emulator

## Technologies Used

- Cloud concepts: AWS EC2, VPC, S3, IAM
- Infrastructure as Code: Terraform
- Local AWS simulation: Floci.
- Operating System: Ubuntu Linux
- Version Control: Git and GitHub
- Containerization: Docker
- Web Server: Nginx
- CI/CD: GitHub Actions
- Container Registry: Docker Hub
- Configuration Management: Ansible
- Backend: Python, FastAPI
- Frontend: HTML, CSS, JavaScript
- Container Orchestration: Docker Compose
- Cloud CLI: AWS CLI

## Project Architecture

### Application CI/CD and Deployment

GitHub Repository
↓
GitHub Actions
↓
Build Docker Image
↓
Push Image to Docker Hub
↓
Ansible Deployment Automation
↓
Docker Compose
↓
Nginx Web Application
↓
Browser (localhost:8080)

### Infrastructure Monitoring

Terraform Configuration
↓
Floci Local AWS Emulator
↓
Simulated VPC, Subnets, Security Groups, EC2 and S3
↓
AWS CLI
↓
FastAPI Backend (localhost:8000)
↓
Web Dashboard (localhost:8080)

## Project Implementation

### 1. Source Code Management

- Created and maintained the project repository using GitHub.
- Used Git for version control and source code management.
- Organized application, Terraform, Ansible and workflow files.

### 2. Docker Containerization

- Created a Dockerfile using Nginx Alpine as the base image.
- Packaged the frontend application into a Docker image.
- Used Docker Compose to manage the application container.
- Exposed the application through port 8080.

### 3. CI/CD Automation Using GitHub Actions

- Configured a GitHub Actions workflow.
- Automated Docker image building when code is pushed to the main branch.
- Configured Docker Hub authentication using GitHub repository secrets.
- Published Docker images using latest and commit-based tags.

**Note:** The current workflow automates image building and publishing. It does not automatically deploy to EC2.

### 4. Docker Hub Integration

Docker Hub Repository:

https://hub.docker.com/r/lobiya/aws-devops-web

Docker Image:

`lobiya/aws-devops-web:latest`

- Published Docker images to Docker Hub.
- Pulled the published image for deployment.
- Used the image with Docker Compose.

### 5. Ansible Deployment Automation

Created an Ansible playbook at:

`ansible/main.yml`

The playbook performs the following tasks:

- Checks Docker installation and service availability.
- Checks Floci health.
- Verifies Docker Compose.
- Pulls the latest application image from Docker Hub.
- Deploys the application using Docker Compose.
- Verifies application availability.

Run the playbook:

```bash
ansible-playbook ansible/main.yml
```

This is a manually triggered local deployment workflow.

### 6. FastAPI Infrastructure Dashboard

Created a FastAPI backend using:

`dashboard_api.py`

The backend uses AWS CLI to retrieve infrastructure information from Floci.

Dashboard API endpoint:

`http://localhost:8000/api/dashboard`

Health endpoint:

`http://localhost:8000/api/health`

The dashboard displays:

- EC2 instances
- VPCs
- Subnets
- Internet Gateways
- Route Tables
- Security Groups
- S3 Buckets
- S3 Versioning
- IAM Users

The frontend retrieves information from the FastAPI backend and displays the infrastructure status.

### 7. Terraform Infrastructure Provisioning

Terraform configuration is maintained in:

`terraform/modules/network/main.tf`

The configuration defines:

- VPC
- Two public subnets
- Internet Gateway
- Public route table and associations
- ALB security group
- EC2 security group
- EC2 instance

**EC2 configuration:**

- Instance type: t2.micro
- AMI: ami-rhel9
- Instance name: devops-lab-web-server

Terraform state verification:

- Instance ID: i-0a15a60340b4f4858
- Private IP: 10.0.0.10
- Reported instance state: running

**Note:** An ALB security group is configured, but an actual Application Load Balancer resource is not provisioned.

### 8. S3 Backup and Recovery

Terraform was also used to practice S3 infrastructure configuration through Floci.

- Created S3 backup buckets.
- Enabled bucket versioning.
- Tested uploading multiple object versions.
- Downloaded the latest version.
- Recovered an older version using its version ID.
- Configured lifecycle management for noncurrent versions.

Terraform backup bucket:

`kishore-terraform-backup`

### 9. IAM Configuration

Created an IAM user:

`devops-backup-user`

Created a custom policy:

`DevOpsS3BackupPolicy`

Configured permissions for:

- s3:ListBucket
- s3:GetObject
- s3:PutObject
- s3:DeleteObject

Configured an AWS CLI profile and tested S3 operations.

**Limitation:** Floci accepted an unauthorized access test, so IAM policy enforcement was not confirmed.

## How to Run the Application

### Step 1: Pull the Docker Image

```bash
docker pull lobiya/aws-devops-web:latest
```

### Step 2: Start the Application

From the project directory:

```bash
docker compose up -d
```

### Step 3: Verify the Container

```bash
docker ps
```

### Step 4: Access the Dashboard

Open:

`http://localhost:8080`

### Step 5: Start the FastAPI Backend

In a separate terminal:

```bash
python -m uvicorn dashboard_api:app --host 0.0.0.0 --port 8000
```

Check the backend:

`http://localhost:8000/api/health`

The Floci emulator must also be running for infrastructure data retrieval.

## Terraform Validation

Terraform commands used for infrastructure validation:

```bash
terraform init
terraform validate
terraform plan
terraform state list
terraform fmt -check
```

Final verification:

`No changes. Your infrastructure matches the configuration.`

## GitHub Repository

https://github.com/Kishoreselva22/aws-devops-project

## Key Learning Outcomes

- Docker containerization and image management.
- CI/CD automation using GitHub Actions.
- Docker Hub integration.
- Local application deployment using Ansible.
- Infrastructure as Code using Terraform.
- AWS infrastructure concepts and AWS CLI.
- S3 versioning and backup recovery.
- IAM users and policy configuration.
- FastAPI backend development.
- Infrastructure monitoring through a web dashboard.
- Local cloud infrastructure simulation using Floci.

## Environment Limitations

- Terraform infrastructure was provisioned using Floci, not a real AWS account.
- EC2 running status and infrastructure identifiers are simulated.
- Real AWS EC2 deployment and SSH access have not been verified.
- GitHub Actions currently builds and pushes Docker images; it does not automatically deploy the application.
- Ansible deployment is manually triggered.
- FastAPI runs separately on the local machine.
- IAM policy enforcement was not fully verified in Floci.
