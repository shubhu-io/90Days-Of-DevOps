variable "vpc_id" {
  description = "VPC ID for the security group"
  type        = string
}

variable "ingress_ports" {
  description = "List of TCP ports to allow inbound"
  type        = list(number)
  default     = [22, 80]
}

variable "environment" {
  description = "Environment name (workspace name)"
  type        = string
}

variable "project_name" {
  description = "Project name for tagging"
  type        = string
}
