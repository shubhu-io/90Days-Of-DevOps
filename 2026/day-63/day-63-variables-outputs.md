# Day 63 - Variables, Outputs, Data Sources and Expressions

## Task
- Refactor Day 62 hardcoded config into `variables.tf` (8 variables: region, CIDRs, instance type, project, environment, ports, tags) and wire `var.*` through `main.tf`.
- Practice variable precedence: defaults, `terraform.tfvars`, `prod.tfvars`, `-var`, `TF_VAR_*`.
- Add `outputs.tf` (VPC, subnet, instance ID/IP/DNS, SG) and query via `terraform output`.
- Replace hardcoded AMI/AZ with `data "aws_ami"` + `data "aws_availability_zones"`, add `locals` for naming/tags, practice functions/conditionals in `terraform console`.

## Environment

| Item | Details |
|------|---------|
| OS | Ubuntu 22.04 VM (or WSL2) |
| Tools | Terraform >= 1.0 (`terraform --version`), AWS CLI v2 (`aws --version`) with valid credentials [TODO - run on your machine] |
| Region | `ap-south-1`; after Task 4 the config works in any region without AMI edits |
| Files | `main.tf`, `variables.tf`, `outputs.tf`, `terraform.tfvars`, `prod.tfvars` (full contents below and as separate files) |

```bash
terraform --version
# Example output (your values will differ):
# Terraform v1.9.0 on linux_amd64
aws --version
# Example output (your values will differ):
# aws-cli/2.15.0 Python/3.11 Linux/5.15 exe/x86_64
```

## Solution

### Task 1: Extract Variables
Why: variables turn a one-off config into a reusable module; changing region/env no longer means editing every resource.

```hcl
# See variables.tf in this folder (full file)
variable "region" {
  description = "AWS region for all resources"
  type        = string
  default     = "ap-south-1"
}

variable "vpc_cidr" {
  description = "CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "subnet_cidr" {
  description = "CIDR block for the public subnet"
  type        = string
  default     = "10.0.1.0/24"
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t2.micro"
}

variable "project_name" {
  description = "Project prefix for naming (no default: user must provide it)"
  type        = string
}

variable "environment" {
  description = "Environment name (dev/staging/prod)"
  type        = string
  default     = "dev"
}

variable "allowed_ports" {
  description = "TCP ports to allow inbound"
  type        = list(number)
  default     = [22, 80, 443]
}

variable "extra_tags" {
  description = "Additional tags merged into every resource"
  type        = map(string)
  default     = {}
}
```

Then replace hardcodes in `main.tf`: `region = var.region`, `cidr_block = var.vpc_cidr`, `instance_type = var.environment == "prod" ? "t3.small" : var.instance_type`, tags via `local.name_prefix` (Step 5).

```bash
terraform fmt
terraform validate
terraform plan
# Expected: prompts for var.project_name (no default) [TODO - needs your AWS account to apply]
# Enter: terraweek
```

Five Terraform variable types: `string` (text), `number` (numeric, no quotes), `bool` (`true`/`false`), `list(type)` (ordered sequence, e.g. `list(number)`), `map(type)` (key-value, e.g. `map(string)`). There are also `set(...)`, `object({...})`, and `tuple([...])` for stricter shapes, plus `any` to skip checking — but the five above cover this day.

### Task 2: Variable Files and Precedence
Why: `.tfvars` files give per-environment values without editing code; flags/env vars give one-off overrides.

```hcl
# terraform.tfvars (dev — auto-loaded) — see file in this folder
project_name  = "terraweek"
environment   = "dev"
instance_type = "t2.micro"
```

```hcl
# prod.tfvars (must pass explicitly) — see file in this folder
project_name  = "terraweek"
environment   = "prod"
instance_type = "t3.small"
vpc_cidr      = "10.1.0.0/16"
subnet_cidr   = "10.1.1.0/24"
```

```bash
terraform plan
# Uses terraform.tfvars automatically (dev values)

terraform plan -var-file="prod.tfvars"
# Uses prod values: 10.1.0.0/16, t3.small

terraform plan -var="instance_type=t2.nano"
# CLI -var overrides everything from files for that key

export TF_VAR_environment="staging"
terraform plan
# TF_VAR_* overrides defaults (and is overridden by tfvars/-var depending on chain below)
unset TF_VAR_environment
```

Precedence from lowest to highest (later wins):
1. Variable `default` in `variables.tf`
2. `TF_VAR_*` environment variables
3. `terraform.tfvars` (auto-loaded if present)
4. `terraform.tfvars.json` (auto-loaded if present)
5. `*.auto.tfvars` / `*.auto.tfvars.json` files, alphabetical (auto-loaded)
6. `-var-file` and `-var` CLI flags, in the order given (last wins)

Note: the Day 63 README hint lists `TF_VAR_*` above the CLI/file layers, but Terraform's documented load order puts environment variables *below* every file and flag source. Mnemonic: defaults < env < auto-loaded files < CLI. Verify with `TF_VAR_environment=staging terraform plan` while `terraform.tfvars` says `environment = "dev"` — plan shows `dev`; then add `-var="environment=prod"` and plan shows `prod`.

![side-by-side terraform plan (dev 10.0.x) vs terraform plan -var-file="prod.tfvars" (10.1.x, t3.small)](images/dev-vs-prod-plan.png)

### Task 3: Add Outputs
Why: outputs print IDs/IPs after apply so humans and scripts (CI, Ansible) can consume them without digging in state or console.

```hcl
# See outputs.tf in this folder (full file)
output "vpc_id" {
  description = "ID of the TerraWeek VPC"
  value       = aws_vpc.main.id
}

output "subnet_id" {
  description = "ID of the public subnet"
  value       = aws_subnet.public.id
}

output "instance_id" {
  description = "ID of the EC2 instance"
  value       = aws_instance.main.id
}

output "instance_public_ip" {
  description = "Public IP of the EC2 instance"
  value       = aws_instance.main.public_ip
}

output "instance_public_dns" {
  description = "Public DNS name of the EC2 instance"
  value       = aws_instance.main.public_dns
}

output "security_group_id" {
  description = "ID of the web security group"
  value       = aws_security_group.web.id
}
```

```bash
terraform apply
# Tail of output prints all six values [TODO - needs your AWS account]

terraform output
terraform output instance_public_ip
terraform output -json
# -json is for scripting: terraform output -json | jq -r .instance_public_ip.value
```

Verify `terraform output instance_public_ip` matches the EC2 console public IPv4 for `terraweek-dev-server` [TODO - needs your AWS account].

![terminal showing terraform apply tail with outputs plus terraform output -json](images/terraform-outputs.png)

### Task 4: Use Data Sources
Why: `resource` creates/managers; `data` only reads existing information at plan time. AMI IDs differ per region/account, so a data lookup makes the config portable.

```hcl
# In main.tf (see full file in this folder)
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

  filter {
    name   = "root-device-type"
    values = ["ebs"]
  }
}

data "aws_availability_zones" "available" {
  state = "available"
}
```

Wire into resources:

```hcl
resource "aws_subnet" "public" {
  vpc_id                  = aws_vpc.main.id
  cidr_block              = var.subnet_cidr
  availability_zone       = data.aws_availability_zones.available.names[0]
  map_public_ip_on_launch = true
  # ... tags via locals
}

resource "aws_instance" "main" {
  ami           = data.aws_ami.amazon_linux.id
  instance_type = var.environment == "prod" ? "t3.small" : var.instance_type
  # ...
}
```

```bash
terraform plan
# Plan now shows AMI resolved for your region; same config works in eu-west-1/us-east-1 [TODO - needs your AWS account]
terraform apply
```

Difference: `resource "aws_instance"` tells AWS to create and then tracks/updates it; `data "aws_ami"` / `data "aws_availability_zones"` only query and expose read-only attributes during plan. Data sources never appear as `+ create` for infrastructure — they appear as `<= read`.

### Task 5: Use Locals for Dynamic Values
Why: `locals` compute derived values once (prefixes, common tags) so every resource is named/tagged consistently without repeating interpolation.

```hcl
# In main.tf
locals {
  name_prefix = "${var.project_name}-${var.environment}"

  common_tags = {
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
  }
}
```

Apply pattern per resource:

```hcl
tags = merge(local.common_tags, var.extra_tags, {
  Name = "${local.name_prefix}-server"
})
```

Result: VPC `terraweek-dev-vpc`, subnet `terraweek-dev-subnet`, SG `terraweek-dev-sg`, instance `terraweek-dev-server`, each also carrying `Project/Environment/ManagedBy` plus anything in `var.extra_tags`. Check Tags tab in VPC/EC2 consoles [TODO - needs your AWS account].

### Task 6: Built-in Functions and Conditional Expressions
Why: functions transform values without external scripts; conditionals pick sizes/images per environment in one line.

```bash
terraform console
```

```hcl
upper("terraweek")                        # "TERRAWEEK"
join("-", ["terra", "week", "2026"])      # "terra-week-2026"
format("arn:aws:s3:::%s", "my-bucket")    # "arn:aws:s3:::my-bucket"
length(["a", "b", "c"])                   # 3
lookup({ dev = "t2.micro", prod = "t3.small" }, "dev")  # "t2.micro"
cidrsubnet("10.0.0.0/16", 8, 1)           # "10.0.1.0/24"
toset(["a", "b", "a"])                    # toset(["a", "b"]) — dedupes
merge({ a = "1" }, { b = "2" })           # { a = "1", b = "2" }
```

Conditional in config (already in this folder's `main.tf`):

```hcl
instance_type = var.environment == "prod" ? "t3.small" : var.instance_type
```

```bash
# exit console with exit or Ctrl-D, then:
terraform plan -var-file="prod.tfvars"
# Observe instance_type t3.small even though prod.tfvars also says t3.small —
# change prod.tfvars to t2.micro temporarily to prove the conditional wins
terraform apply -var-file="prod.tfvars"
# Verify instance type in EC2 console [TODO - needs your AWS account]
terraform destroy -var-file="prod.tfvars"
```

Five most useful functions here: `merge()` (tag maps), `lookup()` (env->size maps with default), `cidrsubnet()` (derive subnets from one CIDR), `join()`/`format()` (build names/ARNs), `length()`/`toset()` (validate/count collections like `allowed_ports`).

![terraform console evaluating upper, join, cidrsubnet, and the prod conditional](images/terraform-console.png)

Difference recap:

| Block | Direction | Settable from CLI | Purpose |
|-------|-----------|-------------------|---------|
| `variable` | Input into config | Yes (`-var`, `TF_VAR_*`, tfvars) | Caller-supplied contract with type/default |
| `local` | Derived inside config | No | Computed prefix/tags reused across resources |
| `output` | Exposed after apply | No (read via `terraform output`) | Public return for humans/scripts |
| `data` | Read-only query | No | Fetch existing objects (AMI, AZs) at plan time |

WHY it matters: this four-way split is what makes configs reusable — variables parameterize, locals deduplicate, data sources de-hardcode, outputs integrate with the next tool (Ansible/CI).

## Commands Used

```bash
terraform fmt
terraform validate
terraform plan
terraform plan -var-file="prod.tfvars"
terraform plan -var="instance_type=t2.nano"
terraform apply
terraform apply -var-file="prod.tfvars"
terraform output
terraform output instance_public_ip
terraform output -json
terraform console
terraform destroy -var-file="prod.tfvars"
export TF_VAR_environment="staging"
unset TF_VAR_environment
```

## Verification
- `terraform validate` passes; `terraform plan` without tfvars prompts for `project_name` (proves no-default works).
- `terraform plan` (dev) vs `terraform plan -var-file="prod.tfvars"` show different CIDRs (`10.0.x` vs `10.1.x`) and types (`t2.micro` vs `t3.small`).
- `-var="instance_type=t2.nano"` and `TF_VAR_environment="staging"` demonstrably override lower layers in plan diff.
- After apply, `terraform output` prints all six outputs; `terraform output instance_public_ip` matches EC2 console IP [TODO - run on your machine].
- Plan shows `<= read` for `data.aws_ami`/`data.aws_availability_zones` and `ami = data.aws_ami...` resolves per region — no hardcoded AMI left.
- Every resource carries `Project/Environment/ManagedBy` + correct `Name` (`<project>-<env>-<role>`); prod apply yields `t3.small` via conditional.
- `terraform console` expressions return documented values; `terraform destroy` cleans all resources.

## Key Learnings
- Parameterize everything callers might change: region, CIDRs, sizes, names, ports, tags — zero hardcodes is the goal.
- `variable` = input contract (type/default/description/validation); `local` = internal derivation; `output` = public return; `data` = read-only lookup.
- `terraform.tfvars` auto-loads; other env files need `-var-file`; keep one file per environment in Git (no secrets in them — use `TF_VAR_*`/vault for secrets).
- Precedence (low->high): default -> `TF_VAR_*` -> `terraform.tfvars` -> `*.auto.tfvars` -> `-var-file` -> `-var`.
- `terraform output [-json]` is the automation interface; pipe JSON into Ansible/CI instead of scraping consoles.
- Data sources make configs region-portable; `most_recent + owners = ["amazon"]` is the standard AMI pattern.
- `merge()` + `locals` = consistent tagging in one place; `dynamic "ingress"` + `for_each = var.allowed_ports` removes copy-pasted SG rules.
- Conditionals (`cond ? a : b`) plus functions (`lookup`, `cidrsubnet`, `format`) replace whole env-specific files for small differences.

## Troubleshooting / Gotchas
- `No value for required variable project_name`: expected — it has no default. Fix: add it to tfvars or pass `-var="project_name=terraweek"`; do not add a fake default to silence it.
- `.tfvars` ignored: only `terraform.tfvars` and `*.auto.tfvars` auto-load. Fix: any other name needs `-var-file="prod.tfvars"` on every plan/apply/destroy, including destroy.
- `TF_VAR_*` not working: name must exactly match `TF_VAR_<var_name>` (case-sensitive), exported in the same shell (`export TF_VAR_environment=staging`); unset after testing to avoid surprising later plans.
- `data.aws_ami` returns no results: filters too strict for your region (gp2 vs gp3 naming). Fix: in console check AMI names, relax `values` (e.g. `amzn2-ami-hvm-*-x86_64-*`), confirm `owners = ["amazon"]`.
- `Invalid index: names[0] is empty`: AZ data empty (wrong region/credentials). Fix: verify `provider.aws.region`, `aws sts get-caller-identity`, and that the region has AZs [TODO - needs your AWS account].
- Type errors (`list(number)` vs strings): tfvars `allowed_ports = ["22"]` fails — must be numbers `[22, 80, 443]` without quotes. Run `terraform validate` after every variables edit.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
