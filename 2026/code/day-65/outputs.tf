output "web_server_ip" {
  description = "Public IP of the web server"
  value       = module.web_server.public_ip
}

output "api_server_ip" {
  description = "Public IP of the api server"
  value       = module.api_server.public_ip
}

output "web_sg_id" {
  description = "ID of the shared web security group"
  value       = module.web_sg.sg_id
}

output "vpc_id" {
  description = "ID of the registry VPC"
  value       = module.vpc.vpc_id
}
