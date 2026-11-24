terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  # Uncomment when ready to connect to a live S3 state bucket:
  # backend "s3" {
  #   bucket         = "my-company-terraform-state"
  #   key            = "networking/vpc/terraform.tfstate"
  #   region         = "eu-west-2"
  #   dynamodb_table = "terraform-state-locks"
  #   encrypt        = true
  # }
}

provider "aws" {
  region = "eu-west-2"
}
