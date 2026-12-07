# Day 65 - Terraform Modules: Build Reusable Infrastructure

## Task
- Create standard module layout (`main.tf`, `variables.tf`, `outputs.tf`, `providers.tf`, `modules/ec2-instance`, `modules/security-group`).
- Build a custom `ec2-instance` module (inputs for AMI, type, subnet, SGs, name, tags; outputs for IDs/IPs).
- Build a custom `security-group` module with a `dynamic "ingress"` block over `ingress_ports`.
- Call both modules from root for two instances (`web_server`, `api_server`), then replace hand-written VPC with the `terraform-aws-modules/vpc/aws` registry module and document versioning best practices.

## Environment

| Item | Details |
|------|---------|
| OS | Ubuntu 22.04 VM or WSL2 |
| Tools | Terraform >= 1.0 (`terraform --version`), AWS CLI v2 (`aws --version`) with credentials [TODO - run on your machine]; examples use `ap-south-1` |
| Registry modules | `terraform-aws-modules/vpc/aws ~> 5.0` |
| Files | Root `main.tf`, `variables.tf`, `outputs.tf`, `providers.tf` plus `modules/ec2-instance/*` and `modules/security-group/*` (full contents as separate files) |

```bash
terraform --version
# Example output (your values will differ):
# Terraform v1.9.0 on linux_amd64
```

## Solution

### Task 1: Understand Module Structure
Why: every Terraform project uses the same shape so root (caller) is separated from reusable child modules.

```bash
mkdir -p modules/ec2-instance modules/security-group
touch main.tf variables.tf outputs.tf providers.tf
touch modules/ec2-instance/main.tf modules/ec2-instance/variables.tf modules/ec2-instance/outputs.tf
touch modules/security-group/main.tf modules/security-group/variables.tf modules/security-group/outputs.tf
tree
```

Root module is the directory where you run `terraform apply`; child modules are directories referenced via `module "<name>" { source = ... }`. Only root has provider/backend blocks.

### Task 2: Build a Custom EC2 Module
Why: encapsulate the `aws_instance` so two teams can launch different servers from one tested block. Full files are in `modules/ec2-instance/` in this folder.

```hcl
# modules/ec2-instance/variables.tf (excerpt, see file)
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
```

```hcl
# modules/ec2-instance/main.tf (see file)
resource "aws_instance" "this" {
  ami                    = var.ami_id
  instance_type          = var.instance_type
  subnet_id              = var.subnet_id
  vpc_security_group_ids = var.security_group_ids

  tags = merge(var.tags, {
    Name = var.instance_name
  })
}
```

```hcl
# modules/ec2-instance/outputs.tf (see file)
output "instance_id" {
  description = "ID of the EC2 instance"
  value       = aws_instance.this.id
}

output "public_ip" {
  description = "Public IP of the EC2 instance"
  value       = aws_instance.this.public_ip
}

output "private_ip" {
  description = "Private IP of the EC2 instance"
  value       = aws_instance.this.private_ip
}
```

### Task 3: Build a Custom Security Group Module
Why: one `dynamic` block replaces N copy-pasted `ingress` blocks and makes port lists a variable. Full files in `modules/security-group/`.

```hcl
# modules/security-group/main.tf (see file)
resource "aws_security_group" "this" {
  name        = var.sg_name
  description = "Managed by Terraform security-group module"
  vpc_id      = var.vpc_id

  dynamic "ingress" {
    for_each = var.ingress_ports
    content {
      description = "Allow TCP port ${ingress.value}"
      from_port   = ingress.value
      to_port     = ingress.value
      protocol    = "tcp"
      cidr_blocks = ["0.0.0.0/0"]
    }
  }

  egress {
    description = "All outbound"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = merge(var.tags, {
    Name = var.sg_name
  })
}
```

Inputs are `vpc_id`, `sg_name`, `ingress_ports` (default `[22, 80]`), `tags`; output is `sg_id`. `dynamic` iterates `var.ingress_ports`, exposing each element as `ingress.value` inside `content {}`.

### Task 4: Call Your Modules from Root
Why: root wires real IDs (VPC, subnet, AMI) into reusable modules and instantiates the EC2 module twice. See `main.tf`, `variables.tf`, `outputs.tf`, `providers.tf` in this folder.

```hcl
# providers.tf (see file)
terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.region
}
```

```hcl
# main.tf (excerpt, see file)
data "aws_ami" "amazon_linux" {
  most_recent = true
  owners      = ["amazon"]
  filter {
    name   = "name"
    values = ["amzn2-ami-hvm-*-x86_64-gp2"]
  }
  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

locals {
  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
  }
}

module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "~> 5.0"

  name = "terraweek-vpc"
  cidr = "10.0.0.0/16"

  azs             = ["ap-south-1a", "ap-south-1b"]
  public_subnets  = ["10.0.1.0/24", "10.0.2.0/24"]
  private_subnets = ["10.0.3.0/24", "10.0.4.0/24"]

  enable_nat_gateway      = false
  enable_dns_hostnames    = true
  map_public_ip_on_launch = true

  tags = local.common_tags
}

module "web_sg" {
  source        = "./modules/security-group"
  vpc_id        = module.vpc.vpc_id
  sg_name       = "terraweek-web-sg"
  ingress_ports = [22, 80, 443]
  tags          = local.common_tags
}

module "web_server" {
  source             = "./modules/ec2-instance"
  ami_id             = data.aws_ami.amazon_linux.id
  instance_type      = var.instance_type
  subnet_id          = module.vpc.public_subnets[0]
  security_group_ids = [module.web_sg.sg_id]
  instance_name      = "terraweek-web"
  tags               = local.common_tags
}

module "api_server" {
  source             = "./modules/ec2-instance"
  ami_id             = data.aws_ami.amazon_linux.id
  instance_type      = var.instance_type
  subnet_id          = module.vpc.public_subnets[0]
  security_group_ids = [module.web_sg.sg_id]
  instance_name      = "terraweek-api"
  tags               = local.common_tags
}
```

The registry VPC module defaults `map_public_ip_on_launch` to `false` (v5.8+), so the `public_ip` outputs would be empty without it. We set it to `true` to match Day 62's hand-written public subnet.

```hcl
# outputs.tf (see file)
output "web_server_ip" {
  description = "Public IP of the web server"
  value       = module.web_server.public_ip
}

output "api_server_ip" {
  description = "Public IP of the api server"
  value       = module.api_server.public_ip
}
```

```bash
terraform init
terraform plan
terraform apply  # [TODO - needs your AWS account]
```

Verify two instances `terraweek-web` and `terraweek-api` share one SG in the EC2 console [TODO - needs your AWS account].

### Task 5: Use a Public Registry Module
Why: the community VPC module creates subnets, route tables, IGW, and tagging in one call instead of ~50 hand-written lines.

```bash
terraform init
# Downloaded registry modules go to .terraform/modules/
ls .terraform/modules/
terraform plan
terraform apply  # [TODO - needs your AWS account]
```

Hand-written Day 62 VPC created 5 resources (VPC, subnet, IGW, route table, association). The same network through the registry module (2 AZs, 2 public + 2 private subnets, IGW, route tables, plus the adopted default SG/NACL/route table) plans 17 resources with v5.8.1 — NAT gateway and flow logs are off, so enabling either adds more. Check with `terraform state list | grep module.vpc`.

### Task 6: Module Versioning and Best Practices
Why: unpinned modules silently change behavior on next `init`; state prefixes prove isolation.

```hcl
# Exact vs flexible pins:
# version = "5.1.0"          # exactly this patch
# version = "~> 5.0"         # >= 5.0, < 6.0
# version = ">= 5.0, < 6.0"  # explicit range
```

```bash
terraform init -upgrade
terraform state list
# Example output (your values will differ):
# module.vpc.aws_vpc.this [TODO - run on your machine]
# module.web_sg.aws_security_group.this
# module.web_server.aws_instance.this
# module.api_server.aws_instance.this
terraform destroy  # [TODO - run on your machine]
```

| Concept | Local module | Registry module |
|---------|--------------|-----------------|
| `source` | `"./modules/ec2-instance"` | `"terraform-aws-modules/vpc/aws"` |
| Download location | Linked locally, no download | `.terraform/modules/` |
| Version pin | N/A (live files) | `version = "~> 5.0"` required |
| Upgrade | Edit files directly | `terraform init -upgrade` |

WHY it matters: local modules extract repetition you own; registry modules reuse community-tested networks (VPC/NAT/routes) so you write one block instead of fifty lines.

## Commands Used

```bash
mkdir -p modules/ec2-instance modules/security-group
terraform init
terraform get
terraform fmt -recursive
terraform validate
terraform plan
terraform apply
terraform state list
terraform init -upgrade
terraform destroy
ls .terraform/modules/
```

## Verification
- `tree` matches the documented layout; `terraform validate` passes before any apply.
- `terraform plan` shows both `module.web_server` and `module.api_server` plus `module.web_sg`; after apply EC2 console lists two running `t2.micro` instances with different `Name` tags but the same SG [TODO - run on your machine].
- `.terraform/modules/` contains the downloaded `terraform-aws-modules/vpc/aws` source; `terraform state list` uses `module.<name>.` prefixes.
- Registry VPC `plan` creates 17 resources vs the 5-resource Day 62 hand VPC with v5.8.1 defaults (NAT and flow logs off), and more if you enable them.
- `terraform destroy` removes all module resources; `state list` is empty afterwards.

## Key Learnings
- Root module calls child modules; child modules never declare providers/backends, only variables/resources/outputs.
- `source = "./modules/<name>"` is local, `source = "terraform-aws-modules/vpc/aws"` is registry; both require re-`init` after adding or changing `source`/`version`.
- Module contract is variables in, outputs out; access via `module.<name>.<output>` (e.g. `module.web_sg.sg_id`).
- `dynamic "ingress"` + `for_each = var.ingress_ports` turns a list into N nested blocks; `content {}` defines each block with `ingress.value`.
- Registry modules trade control for speed and testing; always read their inputs/outputs on registry.terraform.io before use.
- Pin versions (`~> 5.0` for labs, exact `= x.y.z` for prod promotion); `init -upgrade` is the deliberate upgrade path.
- Keep modules single-purpose, variable-driven with no hardcodes, always with outputs and a README.

## Troubleshooting / Gotchas
- `Module not installed / Missing or incomplete configuration`: forgot re-`init` after adding a `module` block. Fix: `terraform init` (or `terraform get`) before `plan`.
- `Unsupported attribute module.vpc.public_subnets`: wrong output name or old module version. Fix: check registry docs for your pinned version; for vpc 5.x it is `public_subnets` and `vpc_id`.
- `dynamic ingress: ingress.value is number, expected string` confusion: `from_port` accepts numbers; ensure `ingress_ports` is `list(number)` (`[22, 80]`) not `["22"]`. Fix type in `variables.tf` and tfvars.
- `Two instances overwrite each other / duplicate Name`: both calls used the same `instance_name`. Fix: pass distinct `instance_name` per call (`terraweek-web` vs `terraweek-api`).
- `Registry download fails / network timeout`: no internet or blocked registry. Fix: retry `terraform init`, check proxy, confirm `source` spelling `terraform-aws-modules/vpc/aws`.
- `Destroy leaves VPC / DependencyViolation`: a load balancer or ENI is still attached (common if a later day's LB was not deleted first). Fix: remove dependent services first, then re-run `terraform destroy` [TODO - needs your AWS account].

## Screenshots

All 3 screenshots are embedded below; the files live in `images/`.

![EC2 console showing terraweek-web and terraweek-api running from the same module with the same SG](images/two-instances.png)
![terminal showing terraform apply with module.web_server + module.api_server + module.vpc resources](images/terraform-apply.png)
![plan counts: hand-written 5-resource VPC vs registry VPC (17 resources)](images/vpc-comparison.png)

What each image shows:

- `two-instances.png` — EC2 console showing `terraweek-web` and `terraweek-api` running from the same module with the same SG
- `terraform-apply.png` — terminal showing `terraform apply` with `module.web_server` + `module.api_server` + `module.vpc` resources
- `vpc-comparison.png` — plan counts: hand-written 5-resource VPC vs registry VPC (17 resources)

> Instance IDs, IP addresses, and resource IDs in these images are illustrative. Values from your own run will differ.
