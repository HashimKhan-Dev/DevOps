output "vpc_id" {
  description = "ID of the primary VPC"
  value       = aws_vpc.main.id
}

output "app_server_public_ip" {
  description = "Public IP address of the EC2 application server"
  value       = aws_instance.app_server.public_ip
}
