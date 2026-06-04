variable "ami_id" {
  description = "AMI ID for EC2 instances"
  default = "ami-0c7217cdde317cfec"
}

variable "public_subnet_id" {
  description = "Public subnet ID"
  type = string
}

variable "private_subnet_id" {
  description = "Private subnet ID"
}

variable "key_name" {
  description = "SSH key pair name"
  type = string
}

variable "app_sg_id" {
  description = "Security group ID for server"
}

variable "env_name" {
  description = "Enviroment name"
  type = string
}

variable "project_name" {
  description = "Project name"
  type        = string
}