locals {
  project     = "cloud-app"
  name_prefix = "${local.project}-${var.environment_name}"
}

resource "aws_vpc" "main" {
  cidr_block           = var.vpc_cidr
  enable_dns_support   = true
  enable_dns_hostnames = true

  tags = {
    Name        = "${local.name_prefix}-vpc"
    Environment = var.environment_name
  }
}

resource "aws_subnet" "tiers" {
  for_each = var.subnets

  vpc_id     = aws_vpc.main.id
  cidr_block = each.value

  tags = {
    Name        = "${local.name_prefix}-${each.key}"
    Tier        = each.key
    CIDR        = each.value
    Environment = var.environment_name
  }
}
