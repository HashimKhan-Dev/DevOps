resource "aws_security_group" "app_sg" {
  name        = "${local.name_prefix}-app-sg"
  description = "Allow HTTP (8080) and SSH (22) inbound traffic"
  vpc_id      = aws_vpc.main.id

  ingress {
    description = "Flask application port"
    from_port   = 8080
    to_port     = 8080
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  ingress {
    description = "SSH access"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    description = "Allow all outbound traffic"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name        = "${local.name_prefix}-app-sg"
    Environment = var.environment_name
  }
}

resource "aws_instance" "app_server" {
  ami                    = lookup(var.ami_map, var.region, "ami-0eb260c4d5475b901")
  instance_type          = var.instance_type
  subnet_id              = aws_subnet.tiers["public_web"].id
  vpc_security_group_ids = [aws_security_group.app_sg.id]
  monitoring             = var.environment_name == "prod" ? true : false

  tags = {
    Name        = "${local.name_prefix}-app-server"
    Environment = var.environment_name
  }
}
