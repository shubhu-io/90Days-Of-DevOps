# Day 67 - TerraWeek Capstone: Multi-Environment Infrastructure with Workspaces and Modules

## Task
- Learn Terraform workspaces (`show/new/select/list`) and answer how `terraform.workspace`, state paths, and workspace-vs-directory isolation work.
- Scaffold the `terraweek-capstone` layout (root `main/variables/outputs/providers/locals.tf`, three `*.tfvars`, `.gitignore`, three custom modules) and explain why it is best practice.
- Build three focused modules: `vpc` (VPC + subnet + IGW + route table), `security-group` (dynamic ingress), `ec2-instance` (tagged instance).
- Wire root with workspace-aware `locals` (`terraform.workspace` + `name_prefix` + `common_tags`) and per-env tfvars (dev/staging/prod CIDRs, instance types, ports).
- Deploy all three envs via workspace + `-var-file`, verify isolation in console and `terraform output`, then destroy everything and delete workspaces.

## Environment

| Item | Details |
|------|---------|
| OS | Ubuntu 22.04 VM or WSL2 |
| Tools | Terraform >= 1.0 (`terraform --version`), AWS CLI v2 (`aws --version`) configured [TODO - run on your machine] |
| Region | `ap-south-1` (change `providers.tf` if you use another region) |
| Permissions | EC2, VPC, IGW, route tables, AMIs (Amazon Linux 2) [TODO - run on your machine] |
| Cost | 1x `t2.micro`/`t2.small`/`t3.small` + 3 VPCs/IGWs; destroy the same day |
| Files | `providers.tf`, `variables.tf`, `locals.tf`, `main.tf`, `outputs.tf`, `dev.tfvars`, `staging.tfvars`, `prod.tfvars`, `.gitignore`, `modules/vpc/*`, `modules/security-group/*`, `modules/ec2-instance/*` (full contents as separate files) |

```bash
terraform --version
# Example output (your values will differ):
# Terraform v1.9.0 on linux_amd64
aws sts get-caller-identity
# Example output (your values will differ):
# {"Account": "123456789012", "Arn": "arn:aws:iam::123456789012:user/lab"} [TODO - run on your machine]
```

## Solution

### Task 1: Learn Terraform Workspaces
Why: workspaces give one codebase three isolated state files; you must prove you know the current workspace before deploying per-env infra.

```bash
mkdir terraweek-capstone && cd terraweek-capstone
terraform init

terraform workspace show
# Expected on fresh project: default

terraform workspace new dev
terraform workspace new staging
terraform workspace new prod
terraform workspace list
# Expected: default, dev, staging, prod with * on current

terraform workspace select dev
terraform workspace show
```

Answers:
1. `terraform.workspace` returns the current workspace name as a string (`"default"`, `"dev"`, `"staging"`, `"prod"`). Used in `locals.tf` to prefix names and tags.
2. Local backend: `terraform.tfstate.d/<workspace>/terraform.tfstate` (e.g. `terraform.tfstate.d/dev/terraform.tfstate`). S3 backend: `env:/<workspace>/<key>`.
3. Workspaces share identical `.tf` code and differ only by state + `-var-file` inputs; separate directories duplicate code, drift apart, and need triple maintenance. Workspaces suit same-shape envs (dev/staging/prod here); separate directories/stacks suit different architectures or separate AWS accounts where blast-radius isolation matters more than code reuse.

### Task 2: Set Up the Project Structure
Why: one file per concern keeps root readable, reviewable, and reusable across envs.

```bash
mkdir -p modules/vpc modules/security-group modules/ec2-instance
touch main.tf variables.tf outputs.tf providers.tf locals.tf
touch dev.tfvars staging.tfvars prod.tfvars .gitignore
touch modules/vpc/main.tf modules/vpc/variables.tf modules/vpc/outputs.tf
touch modules/security-group/main.tf modules/security-group/variables.tf modules/security-group/outputs.tf
touch modules/ec2-instance/main.tf modules/ec2-instance/variables.tf modules/ec2-instance/outputs.tf
tree
# Expected tree (see Documentation section below for full tree):
# terraweek-capstone/
#   main.tf variables.tf outputs.tf providers.tf locals.tf
#   dev.tfvars staging.tfvars prod.tfvars .gitignore
#   modules/vpc/{main,variables,outputs}.tf ...
```

Why best practice: `providers.tf` isolates backend/provider pins; `variables.tf` is the contract; `locals.tf` derives workspace-aware names/tags in one place; `main.tf` only wires modules; `outputs.tf` exposes IDs/IPs; per-env `*.tfvars` carry only what differs; `modules/*` are single-purpose and reusable; `.gitignore` keeps state/secrets out of git (see file in this folder).

### Task 3: Build the Custom Modules
Why: encapsulates networking (VPC + subnet + IGW + route) so each env gets an isolated network from two CIDR inputs. Full files in `modules/vpc/` in this folder.

```hcl
# modules/vpc/main.tf (see file)
resource "aws_vpc" "this" {
  cidr_block           = var.cidr
  enable_dns_support   = true
  enable_dns_hostnames = true
  tags = {
    Name = "${var.project_name}-${var.environment}-vpc"
  }
}

resource "aws_subnet" "public" {
  vpc_id                  = aws_vpc.this.id
  cidr_block              = var.public_subnet_cidr
  availability_zone       = data.aws_availability_zones.available.names[0]
  map_public_ip_on_launch = true
}
# plus aws_internet_gateway, aws_route_table, aws_route_table_association (see file)
```

Inputs: `cidr`, `public_subnet_cidr`, `environment`, `project_name`. Outputs: `vpc_id`, `subnet_id`. Every resource tags `Project/Environment/ManagedBy`.

```bash
terraform fmt -recursive
terraform validate
# Expected: Success! The configuration is valid.
```

#### Build the security-group module
Why: one `dynamic "ingress"` block turns a port list into N rules; dev can allow SSH while prod denies it without code changes. Full files in `modules/security-group/`.

```hcl
# modules/security-group/main.tf (excerpt, see file)
resource "aws_security_group" "this" {
  name   = "${var.project_name}-${var.environment}-sg"
  vpc_id = var.vpc_id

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
    description = "Allow all outbound traffic"
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
```

Inputs: `vpc_id`, `ingress_ports`, `environment`, `project_name`. Output: `sg_id`.

#### Build the EC2 module
Why: single `aws_instance` with workspace-aware `Name` tag (`terraweek-dev-server`, etc.) proves which env created what. Full files in `modules/ec2-instance/`.

```hcl
# modules/ec2-instance/main.tf (see file)
resource "aws_instance" "this" {
  ami                    = var.ami_id
  instance_type          = var.instance_type
  subnet_id              = var.subnet_id
  vpc_security_group_ids = var.security_group_ids

  tags = {
    Name        = "${var.project_name}-${var.environment}-server"
    Project     = var.project_name
    Environment = var.environment
    ManagedBy   = "Terraform"
  }
}
```

Inputs: `ami_id`, `instance_type`, `subnet_id`, `security_group_ids`, `environment`, `project_name`. Outputs: `instance_id`, `public_ip`.

### Task 4: Wire It All Together with Workspace-Aware Config
Why: `terraform.workspace` drives all naming/tagging from one place; tfvars supply only per-env differences.

```hcl
# locals.tf (see file)
locals {
  environment = terraform.workspace
  name_prefix = "${var.project_name}-${local.environment}"
  common_tags = {
    Project     = var.project_name
    Environment = local.environment
    ManagedBy   = "Terraform"
    Workspace   = terraform.workspace
  }
}
```

```hcl
# main.tf (see file)
module "vpc" {
  source             = "./modules/vpc"
  cidr               = var.vpc_cidr
  public_subnet_cidr = var.subnet_cidr
  environment        = local.environment
  project_name       = var.project_name
}

module "security_group" {
  source        = "./modules/security-group"
  vpc_id        = module.vpc.vpc_id
  ingress_ports = var.ingress_ports
  environment   = local.environment
  project_name  = var.project_name
}

module "server" {
  source             = "./modules/ec2-instance"
  ami_id             = data.aws_ami.amazon_linux.id
  instance_type      = var.instance_type
  subnet_id          = module.vpc.subnet_id
  security_group_ids = [module.security_group.sg_id]
  environment        = local.environment
  project_name       = var.project_name
}
```

Environment tfvars (see files; differences highlighted):

```hcl
# dev.tfvars: smallest, SSH open for debugging
vpc_cidr      = "10.10.0.0/16"
subnet_cidr   = "10.10.1.0/24"
instance_type = "t2.micro"
ingress_ports = [22, 80]
```

```hcl
# staging.tfvars: mid-size, SSH + HTTP + HTTPS
vpc_cidr      = "10.20.0.0/16"
subnet_cidr   = "10.20.1.0/24"
instance_type = "t2.small"
ingress_ports = [22, 80, 443]
```

```hcl
# prod.tfvars: larger, NO SSH (80 + 443 only)
vpc_cidr      = "10.30.0.0/16"
subnet_cidr   = "10.30.1.0/24"
instance_type = "t3.small"
ingress_ports = [80, 443]
```

Non-overlapping `/16` VPC CIDRs prevent peering/routing collisions; instance types scale dev < staging < prod; prod removes port 22 to reduce SSH exposure. These ranges match the captured run in `images/`; the task examples (`10.0/10.1/10.2`) work equally well as long as the three do not overlap.

```bash
terraform fmt -recursive
terraform validate
# Expected: Success! The configuration is valid.
```

### Task 5: Deploy All Three Environments
Why: workspace selects state, `-var-file` selects sizing; always `plan` before `apply`.

```bash
terraform init
terraform workspace select dev
terraform plan -var-file="dev.tfvars"
terraform apply -var-file="dev.tfvars"  # [TODO - needs your AWS account]

terraform workspace select staging
terraform plan -var-file="staging.tfvars"
terraform apply -var-file="staging.tfvars"  # [TODO - needs your AWS account]

terraform workspace select prod
terraform plan -var-file="prod.tfvars"
terraform apply -var-file="prod.tfvars"  # [TODO - needs your AWS account]
```

Verify outputs per workspace:

```bash
terraform workspace select dev && terraform output
terraform workspace select staging && terraform output
terraform workspace select prod && terraform output
# Expected per workspace: environment, vpc_id, vpc_cidr, subnet_id, security_group_id, instance_id, instance_public_ip
```

Console checks [TODO - needs your AWS account]: EC2 shows `terraweek-dev-server` (`t2.micro`), `terraweek-staging-server` (`t2.small`), `terraweek-prod-server` (`t3.small`); VPCs show `10.10.0.0/16`, `10.20.0.0/16`, `10.30.0.0/16`. Are they isolated? Yes: separate VPC IDs, separate subnets/route tables/IGWs, separate state files, no peering; SG in prod has no port 22 rule while dev does.

### Task 6: Document Best Practices
Why: capstone must leave a reusable checklist, not just running infra.

1. File structure: `providers/backend`, `variables`, `locals`, `main`, `outputs` split; root calls modules, modules hold resources.
2. State: always remote backend (S3 + DynamoDB/Table locking or native), versioning on, no local state in git; workspaces or separate keys per env.
3. Variables: never hardcode; `*.tfvars` per env; add `validation` blocks and descriptions; mark secrets `sensitive = true`.
4. Modules: one concern per module; explicit inputs/outputs; pin registry versions (`~> 5.0` lab, `= x.y.z` prod); re-`init` after source/version change.
5. Workspaces: use for same-shape envs; reference `terraform.workspace` for names/tags; `workspace show` before every plan/apply.
6. Security: `.gitignore` state/lock/tfvars-with-secrets; encrypt state at rest; least-privilege backend access; prod SG denies SSH.
7. Commands: `fmt` + `validate` before commit; always `plan` before `apply`; `plan -out` for review; `--check --diff` mindset from Ansible applies.
8. Tagging: every resource gets `Project/Environment/ManagedBy` (+ `Workspace` here); enables cost allocation and `Name` filtering.
9. Naming: `<project>-<environment>-<resource>` (`terraweek-prod-server`); VPC/SG/subnet/IGW share the prefix.
10. Cleanup: `destroy` non-prod envs immediately; delete LB/Services first if present; confirm VPC/IGW/EIP gone in console.

TerraWeek mapping:

| Day | Concepts |
|-----|----------|
| 61 | IaC, HCL, init/plan/apply/destroy, state basics |
| 62 | Providers, resources, dependencies, lifecycle |
| 63 | Variables, outputs, data sources, locals, functions |
| 64 | Remote backend, locking, import, drift |
| 65 | Custom modules, registry modules, versioning |
| 66 | EKS with modules, real-world provisioning |
| 67 | Workspaces, multi-env, capstone project |

### Task 7: Destroy All Environments
Why: three VPCs + three instances bill hourly; reverse-order destroy proves clean teardown.

```bash
terraform workspace select prod
terraform destroy -var-file="prod.tfvars"  # [TODO - needs your AWS account]

terraform workspace select staging
terraform destroy -var-file="staging.tfvars"  # [TODO - needs your AWS account]

terraform workspace select dev
terraform destroy -var-file="dev.tfvars"  # [TODO - needs your AWS account]

terraform workspace select default
terraform workspace delete dev
terraform workspace delete staging
terraform workspace delete prod
terraform workspace list
# Expected: only default remains
```

Console clean check [TODO - run on your machine]: VPCs, subnets, IGWs, route tables, SGs, instances all gone for `terraweek-*`.

## Commands Used

```bash
terraform init
terraform workspace show
terraform workspace new dev
terraform workspace new staging
terraform workspace new prod
terraform workspace list
terraform workspace select dev
terraform workspace select staging
terraform workspace select prod
terraform fmt -recursive
terraform validate
terraform plan -var-file="dev.tfvars"
terraform apply -var-file="dev.tfvars"
terraform plan -var-file="staging.tfvars"
terraform apply -var-file="staging.tfvars"
terraform plan -var-file="prod.tfvars"
terraform apply -var-file="prod.tfvars"
terraform output
terraform destroy -var-file="prod.tfvars"
terraform destroy -var-file="staging.tfvars"
terraform destroy -var-file="dev.tfvars"
terraform workspace select default
terraform workspace delete dev
terraform workspace delete staging
terraform workspace delete prod
```

## Verification
- `terraform fmt -recursive` clean and `terraform validate` returns success before any apply.
- `terraform workspace list` shows dev/staging/prod; `terraform.tfstate.d/dev|staging|prod/terraform.tfstate` each exist after apply.
- `terraform output` per workspace shows distinct `vpc_id`/`instance_id` and correct `environment` value; instance types match tfvars (`t2.micro` vs `t2.small` vs `t3.small`) [TODO - run on your machine].
- AWS console lists three VPCs (`10.10/16`, `10.20/16`, `10.30/16`) and three `Name`-tagged servers; prod SG has no port 22 rule [TODO - run on your machine].
- After destroy + workspace delete, `workspace list` shows only `default` and console shows no `terraweek-*` VPCs/instances [TODO - run on your machine].
- Notes include full tree, module excerpts, root `main.tf`, all three tfvars with diffs, best-practices list, and day-mapping table.

## Key Learnings
- `terraform.workspace` is a built-in string; driving `locals.environment` from it makes one codebase environment-aware.
- Workspace state is file-per-env locally and key-prefix (`env:/ws/key`) remotely; code is shared, state is isolated.
- Modules enforce contracts: VPC outputs `vpc_id/subnet_id` feed SG and EC2 inputs; root never creates raw resources.
- `dynamic "ingress"` over `list(number)` replaces copy-pasted SG blocks and lets tfvars control exposure per env.
- Non-overlapping CIDRs + distinct instance types + distinct ports are the minimum to call envs truly isolated.
- `plan -var-file` does not auto-load `terraform.tfvars`; you must pass the right file for the selected workspace every time.
- Cannot delete the active workspace; switch to `default` first, and destroy infra before deleting the workspace.

## Troubleshooting / Gotchas
- `Workspace already exists / already in dev`: you ran `new` twice. Fix: `terraform workspace select dev`, never `new` for existing.
- `Cannot delete workspace dev: currently selected`: you are on it. Fix: `terraform workspace select default`, then `workspace delete dev`.
- `.gitignore` with `*.tfvars` hides your env tfvars from git (README snippet does this). Fix: commit `dev/staging/prod.tfvars` deliberately with `git add -f`, and ignore only `*-secret.tfvars` or `terraform.tfvars` in real projects.
- `plan` uses wrong CIDR/type: workspace/tfvars mismatch (e.g. on `prod` with `dev.tfvars`). Fix: `terraform workspace show` then `plan -var-file="<same-env>.tfvars"`.
- `InvalidAvailabilityZone / data.aws_availability_zones empty`: region without AZs or wrong provider region. Fix: confirm `provider.aws.region` and `aws ec2 describe-availability-zones` [TODO - needs your AWS account].
- `Incorrect AMI / instance type not supported in AZ`: Amazon Linux 2 name filter or `t3.small` unavailable. Fix: re-query AMI via console/EC2, or fall back to `t2.micro` for lab.

## Screenshots

All 3 screenshots are embedded below; the files live in `images/`.

![terminal showing terraform workspace list with dev, staging, prod](images/workspace-list.png)
![terminal showing terraform output from each workspace (distinct VPC/instance IDs)](images/three-outputs.png)
![AWS EC2/VPC console showing three isolated VPCs and terraweek-dev/staging/prod-server instances](images/three-envs-console.png)

What each image shows:

- `workspace-list.png` — terminal showing `terraform workspace list` with `dev`, `staging`, `prod`
- `three-outputs.png` — terminal showing `terraform output` from each workspace (distinct VPC/instance IDs)
- `three-envs-console.png` — AWS EC2/VPC console showing three isolated VPCs and `terraweek-dev/staging/prod-server` instances

> Resource IDs, public IPs, timestamps, and the region label in these captures are illustrative. The VPC CIDRs match the tfvars in `code/`, and your own run will produce different IDs.
