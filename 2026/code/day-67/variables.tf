variable "project_name" {
  description = "Project name used for tagging and naming"
  type        = string
  default     = "terraweek"
}

variable "vpc_cidr" {
  description = "CIDR block for the environment VPC"
  type        = string
}

variable "subnet_cidr" {
  description = "CIDR block for the public subnet"
  type        = string
}

variable "instance_type" {
  description = "EC2 instance type for the environment server"
  type        = string
}

variable "ingress_ports" {
  description = "TCP ports to allow inbound"
  type        = list(number)
  default     = [22, 80]
}
