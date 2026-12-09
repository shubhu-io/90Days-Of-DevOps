output "environment" {
  description = "Active Terraform workspace for this environment"
  value       = local.environment
}

output "vpc_id" {
  description = "ID of the environment VPC"
  value       = module.vpc.vpc_id
}

output "vpc_cidr" {
  description = "CIDR block of the environment VPC"
  value       = var.vpc_cidr
}

output "subnet_id" {
  description = "ID of the public subnet"
  value       = module.vpc.subnet_id
}

output "security_group_id" {
  description = "ID of the environment security group"
  value       = module.security_group.sg_id
}

output "instance_id" {
  description = "ID of the environment EC2 instance"
  value       = module.server.instance_id
}

output "instance_public_ip" {
  description = "Public IP of the environment EC2 instance"
  value       = module.server.public_ip
}
