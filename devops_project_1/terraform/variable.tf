variable "region" {
  description = "AWS region for infrastructure deployment"
  type        = string
  default     = "eu-west-2"
}

variable "environment_name" {
  description = "Deployment environment (e.g., dev, staging, prod)"
  type        = string
  default     = "dev"
}

variable "vpc_cidr" {
  description = "CIDR block for the primary VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "subnets" {
  description = "Map of subnet tier names to their CIDR blocks"
  type        = map(string)
  default = {
    public_web  = "10.0.1.0/24"
    private_app = "10.0.2.0/24"
  }
}

variable "ami_map" {
  description = "Map of AWS regions to Ubuntu AMI IDs"
  type        = map(string)
  default = {
    "eu-west-2" = "ami-0eb260c4d5475b901"
    "us-east-1" = "ami-0c55b159cbfafe1f0"
  }
}

variable "instance_type" {
  description = "EC2 instance type for the application server"
  type        = string
  default     = "t3.micro"
}
