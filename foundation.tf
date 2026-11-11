variable "enviornment_name"{
    type        = string
    description = "The deployment envionment prefix"
    default     = "Dev"
}

variable "server_size"{
    type        = string
    description = "The size of the EC2 instance horsepower"
    default     = "t2.micro"
}

output "server_public_ip" {
    value       = aws_instance.dev_server.public_ip
    description = "The public IP address of our deployed server"
}
#________________________________________________________#


# foundation.tf 
# Step 1: Build the network Container

# 1. Define your internal constants
locals {
  company    = "mycorp"
  department = "devops"
  
  # Combining variables and strings together (String Interpolation)
  name_prefix = "${local.company}-${local.department}-${var.enviornment_name}"
}

# 2. Use them cleanly across your resources
resource "aws_vpc" "dev_network" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true

  tags = {
    # This evaluates cleanly to "mycorp-devops-Dev-vpc"
    Name        = "${local.name_prefix}-vpc"
    Environment = var.enviornment_name
  }
}


#Step 2: Create a subnet inside our VPC
resource "aws_subnet" "dev_subnet_1" { 
    vpc_id                  = aws_vpc.dev_network.id 
    cidr_block              = "10.0.1.0/24"
    map_public_ip_on_launch = true
    availability_zone = "us-east-1a" # Physical Data Centre A

    tags = {
        Name = "development_subnet_public"
        Environment = var.enviornment_name
    }
  
}

#Step 2b: Make a 2nd Subnet
resource "aws_subnet" "dev_subnet_2"{
  vpc_id = aws_vpc.dev_network.id
  cidr_block = "10.0.2.0/24" 
  availability_zone = "us-east-1b" # Physical Data Centre B 

  tags = {
    Name = "development-subnet-public-2" 
    Environnment = var.enviornment_name
  }

}

# Step 3: Deploy an EC2 Instance inside our Subnet
resource "aws_instance" "dev_server" {
  ami                    = "ami-0c55b159cbfafe1f0" # Ubuntu Linux image ID
  instance_type          = var.server_size            # Free-tier server size (1 CPU, 1GB RAM)
  subnet_id              = aws_subnet.dev_subnet_1.id
  vpc_security_group_ids = [aws_security_group.web_firewall.id]

  tags = {
    Name        = "dev-app-server"
    Environment = var.enviornment_name 
  }
}

# Deploying multiple identical servers with one block
resource "aws_instance" "web_cluster" {
  count                  = 3  # Tells Terraform: "Run a loop and build 3 of these!"
  ami                    = "ami-0c55b159cbfafe1f0"
  instance_type          = "t2.micro"
  subnet_id              = aws_subnet.dev_subnet_1.id
  vpc_security_group_ids = [aws_security_group.web_firewall.id]

  tags = {
    # This uses a loop index variable to name them: dev-web-0, dev-web-1, dev-web-2
    Name = "dev-web-${count.index}" 
  }
}

# This block queries AWS to find an existing VPC that has a specific tag
data "aws_vpc" "corporate_network"{
  filter{
    name = "tag:Name"
    values = ["production_core_vpc"] # The real tag name sitting in the AWS console 
  }
}

# Step 5: Build a Firewall (Security Group) for our Server
resource "aws_security_group" "web_firewall" {
  name        = "allow-web-traffic"
  description = "Allow inbound HTTP and secure SSH traffic"
  
  # 📍 LINK THIS TO YOUR VPC DYNAMICALLY:
  vpc_id      = aws_vpc.dev_network.id

  # Rule 1: Allow web traffic (Port 80) from anywhere
  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"] # "0.0.0.0/0" means the entire public internet
  }

  # Rule 2: Allow secure terminal access (SSH - Port 22) from anywhere
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name        = "dev-web-firewall"
    Environment = var.enviornment_name
  }
}
