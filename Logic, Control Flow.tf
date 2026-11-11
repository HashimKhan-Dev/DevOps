# Pillar 1 Example: Deploying Custom Subnets Using a Pro 'for_each' Map Loop

resource "aws_subnet" "department_subnets" {
  # Pass a key-value map. Terraform runs a loop iteration for each entry:
  for_each = {
    frontend  = "10.0.10.0/24"
    backend   = "10.0.20.0/24"
    analytics = "10.0.30.0/24"
  }

  # Implicitly maps back to your network container inside main.tf
  vpc_id            = aws_vpc.dev_network.id
  availability_zone = "us-east-1a"

  # 📍 DYNAMIC VALUE ITERATOR:
  # Automatically grabs the IP string mapping for the current loop cycle
  cidr_block        = each.value 

  tags = {
    # 📍 DYNAMIC KEY ITERATOR:
    # Evaluates to "subnet-frontend", "subnet-backend", and "subnet-analytics"
    Name        = "subnet-${each.key}"
    Environment = var.enviornment_name
  }
}

# Pillar 2 Example: Conditional EC2 Deployment with Dynamic Monitoring
resource "aws_instance" "conditional_app_server" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = var.server_size
  subnet_id     = aws_subnet.dev_subnet_1.id

  # 🧠 THE IF/ELSE DECISION ENGINE:
  # IF environment name is "Production", set monitoring to true. ELSE, set it to false.
  monitoring = var.enviornment_name == "Production" ? true : false

  tags = {
    Name        = "conditional-server"
    Environment = var.enviornment_name
  }
}


# Variable dictionary containing different AMIs for different regions
variable "region_ami_map" {
  type = map(string)
  default = {
    us-east-1 = "ami-0c55b159cbfafe1f0"
    us-west-2 = "ami-036ffe2f5863a18cd"
  }
}

# Pillar 3 Example: Server deploying with dynamic function lookups
resource "aws_instance" "functional_server" {
  # 🧠 FUNCTION 1: lookup()
  # Searches our map for "us-east-1". If not found, defaults to the Ubuntu AMI.
  ami           = lookup(var.region_ami_map, "us-east-1", "ami-0c55b159cbfafe1f0")
  instance_type = var.server_size
  subnet_id     = aws_subnet.dev_subnet_1.id

  tags = {
    # 🧠 FUNCTION 2: upper()
    # Forces our environment string to be uppercase (e.g., "Dev" becomes "DEV")
    Name        = "functional-server-${upper(var.enviornment_name)}"
    Environment = var.enviornment_name
  }
}


# An input list of raw environment tag names
variable "raw_tags" {
  type    = list(string)
  default = ["frontend", "RESTRICTED", "backend", "database", "restricted_internal"]
}

# An output block to print the cleaned list straight to our terminal screen
output "cleaned_tags_list" {
  # 🧠 THE FOR COMPREHENSION ENGINE:
  # Loop through every tag, transform it to lowercase, and ignore it if it contains "restricted"
  value = [
    for tag in var.raw_tags : lower(tag) 
    if !contains(split("_", lower(tag)), "restricted") && lower(tag) != "restricted"
  ]
  description = "A sanitized, lowercase list of non-restricted tags"
}
