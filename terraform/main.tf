terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region                      = "us-east-1"
  access_key                  = "test"
  secret_key                  = "test"
  skip_credentials_validation = true
  skip_metadata_api_check     = true
  skip_requesting_account_id  = true
  s3_use_path_style           = true

  endpoints {
    s3 = "http://localhost:4566"
  }
}

# Create S3 Bucket
resource "aws_s3_bucket" "devops_backup" {
  bucket = "kishore-terraform-backup"

  tags = {
    Name        = "Kishore DevOps Backup"
    Project     = "AWS DevOps"
    Environment = "Development"
    ManagedBy   = "Terraform"
  }
}

# Enable S3 Bucket Versioning
resource "aws_s3_bucket_versioning" "devops_backup_versioning" {
  bucket = aws_s3_bucket.devops_backup.id

  versioning_configuration {
    status = "Enabled"
  }
}

# Configure S3 Lifecycle
resource "aws_s3_bucket_lifecycle_configuration" "devops_backup_lifecycle" {
  bucket = aws_s3_bucket.devops_backup.id

  depends_on = [
    aws_s3_bucket_versioning.devops_backup_versioning
  ]

  rule {
    id     = "expire-old-backup-versions"
    status = "Enabled"

    filter {}

    noncurrent_version_expiration {
      noncurrent_days = 30
    }
  }
}
