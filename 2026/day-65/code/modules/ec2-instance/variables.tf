variable "ami_id" {
  description = "AMI ID for the instance"
  type        = string
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t2.micro"
}

variable "subnet_id" {
  description = "Subnet ID to launch into"
  type        = string
}

variable "security_group_ids" {
  description = "Security group IDs to attach"
  type        = list(string)
}

variable "instance_name" {
  description = "Value for the Name tag"
  type        = string
}

variable "tags" {
  description = "Extra tags merged with Name"
  type        = map(string)
  default     = {}
}
