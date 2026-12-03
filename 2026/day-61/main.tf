terraform {
  required_version = ">= 1.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "ap-south-1"
}

resource "aws_s3_bucket" "terraweek" {
  # S3 bucket names are globally unique.
  # TODO - needs your AWS account: replace YOURNAME with a unique value,
  # e.g. terraweek-shubham-2026, then run terraform init/plan/apply.
  bucket = "terraweek-YOURNAME-2026"

  tags = {
    Name      = "TerraWeek-Day1"
    ManagedBy = "Terraform"
  }
}

resource "aws_instance" "main" {
  # Amazon Linux 2 in ap-south-1. AMI IDs are region-specific.
  # TODO - needs your AWS account: if you use another region, look up the
  # Amazon Linux 2 AMI in that region's EC2 launch wizard and replace this ID.
  ami           = "ami-0f5ee92e2d63afc18"
  instance_type = "t2.micro"

  # Day 61 Task 6 modifies this tag from "TerraWeek-Day1" to "TerraWeek-Modified".
  # This file shows the final (modified) value.
  tags = {
    Name = "TerraWeek-Modified"
  }
}
