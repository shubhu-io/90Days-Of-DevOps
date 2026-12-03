# Day 61 - Introduction to Terraform and Your First AWS Infrastructure

## Task
- Research IaC concepts: what IaC is, problems it solves vs console clicks, Terraform vs CloudFormation/Ansible/Pulumi, declarative and cloud-agnostic meaning.
- Install Terraform and AWS CLI, configure credentials, verify with `terraform -version` and `aws sts get-caller-identity`.
- Create first config (`main.tf`) with AWS provider + S3 bucket; run init/plan/apply and inspect `.terraform/`.
- Add EC2 instance (`t2.micro`, Amazon Linux 2), observe state tracking, then modify tag, plan/apply, and destroy everything.

## Environment

| Item | Details |
|------|---------|
| OS | Ubuntu 22.04 VM (or WSL2) with shell access |
| Tools | Terraform >= 1.0 (`terraform --version`), AWS CLI v2 (`aws --version`), VS Code / nano |
| Region | `ap-south-1` (Mumbai); replace AMI if you use another region |
| Account | AWS free tier with IAM access key [TODO - run on your machine] |

```bash
terraform --version
# Example output (your values will differ):
# Terraform v1.9.0 on linux_amd64
aws --version
# Example output (your values will differ):
# aws-cli/2.15.0 Python/3.11 Linux/5.15 exe/x86_64
```

## Solution

### Task 1: Understand Infrastructure as Code
IaC means defining servers, networks, storage, and policies in version-controlled code instead of clicking in a console. It matters in DevOps because it makes infrastructure repeatable, reviewable, testable, and fast to recreate — the same way app code made deployments repeatable.

Problems IaC solves vs manual console work:
- Drift and snowflakes: two engineers clicking differently produce two different environments; code produces one definition.
- No audit trail: console clicks leave no diff; `git log` + `terraform plan` show exactly what changed and who approved it.
- Slow/error-prone disaster recovery: rebuilding from screenshots takes hours; `terraform apply` rebuilds in minutes.

Terraform vs others:
- Terraform vs CloudFormation: CloudFormation is AWS-only with JSON/YAML; Terraform is cloud-agnostic (AWS, Azure, GCP, Kubernetes, Cloudflare via providers) and uses HCL. Terraform state + plan workflow is also usable outside AWS.
- Terraform vs Ansible: Terraform is for provisioning (create VPC/EC2/DNS — desired end state); Ansible is primarily for configuration management (install packages, template files on an existing host — procedural steps). They complement each other.
- Terraform vs Pulumi: both are cloud-agnostic IaC; Terraform uses declarative HCL, Pulumi lets you use Python/TypeScript/Go. Terraform has the larger provider/module ecosystem.

Declarative means you declare the desired end state (`one t2.micro with tag X`), and Terraform figures out create/update/delete ordering. Cloud-agnostic means the same workflow (init/plan/apply/state) works across clouds by swapping providers; only resource types change.

### Task 2: Install Terraform and Configure AWS
Why: you need the `terraform` binary and authenticated AWS API access before any `.tf` file can do anything.

```bash
# Linux (amd64) - official HashiCorp repo
wget -O - https://apt.releases.hashicorp.com/gpg | sudo gpg --dearmor -o /usr/share/keyrings/hashicorp-archive-keyring.gpg
echo "deb [signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/hashicorp.list
sudo apt update && sudo apt install -y terraform

# Verify
terraform -version
# Expected: Terraform v1.x.x on linux_amd64

# macOS alternative
brew tap hashicorp/tap
brew install hashicorp/tap/terraform

# Windows alternative (elevated prompt)
choco install terraform
```

```bash
# Install AWS CLI v2 (Linux) if missing
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
aws --version
```

```bash
# Configure credentials [TODO - needs your AWS account]
aws configure
# AWS Access Key ID [None]: <your-key>
# AWS Secret Access Key [None]: <your-secret>
# Default region name [None]: ap-south-1
# Default output format [None]: json

# Verify identity [TODO - needs your AWS account]
aws sts get-caller-identity
# Expected: JSON with Account, UserId, Arn
```

### Task 3: Your First Terraform Config -- Create an S3 Bucket
Why: the `terraform` + `provider` blocks tell Terraform which API to talk to; the `resource` block declares one real object. Full file is saved alongside these notes as `main.tf`.

```bash
mkdir -p terraform-basics
cd terraform-basics
```

See `main.tf` in this folder for the complete file. Key parts:

```hcl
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
  region = "ap-south-1"
}

resource "aws_s3_bucket" "terraweek" {
  # Bucket names are globally unique [TODO - needs your AWS account]:
  # replace YOURNAME with something unique, e.g. terraweek-shubham-2026
  bucket = "terraweek-YOURNAME-2026"

  tags = {
    Name      = "TerraWeek-Day1"
    ManagedBy = "Terraform"
  }
}
```

```bash
terraform fmt
terraform validate
terraform init
terraform plan
terraform apply
# type 'yes' when prompted [TODO - needs your AWS account]
```

What `terraform init` downloaded: the AWS provider plugin binary matching `~> 5.0` plus dependency lock data. The `.terraform/` directory contains `providers/` (provider executables) and `modules/` (empty here). It also creates `.terraform.lock.hcl` pinning exact provider versions/hashes. Never hand-edit `.terraform/`; re-run `init` after changing provider constraints.

### Task 4: Add an EC2 Instance
Why: proves Terraform manages multiple resources in one state and only adds the delta.

```hcl
resource "aws_instance" "main" {
  ami           = "ami-0f5ee92e2d63afc18" # Amazon Linux 2, ap-south-1; change per region [TODO - needs your AWS account]
  instance_type = "t2.micro"

  tags = {
    Name = "TerraWeek-Day1"
  }
}
```

```bash
terraform fmt
terraform validate
terraform plan
# Expected: Plan: 1 to add, 0 to change, 0 to destroy (bucket already in state)
terraform apply
```

How Terraform knows the bucket already exists: it compares desired config against `terraform.tfstate` (not by re-listing AWS each time from scratch). The state file already has `aws_s3_bucket.terraweek` with its ID, so the plan shows only `aws_instance.main` as new. On apply it calls EC2 RunInstances once and records the new instance ID in state.

### Task 5: Understand the State File
Why: state is Terraform's source of truth mapping config -> real IDs. Understanding it prevents dangerous manual edits.

```bash
terraform show
terraform state list
# Expected:
# aws_instance.main
# aws_s3_bucket.terraweek

terraform state show aws_s3_bucket.terraweek
terraform state show aws_instance.main
```

What the state stores per resource: resource type/name, provider, real cloud ID (bucket name, instance `i-xxx`), all attributes returned by AWS (AMI, IPs, ARNs, tags), dependencies, and serial/lineage metadata. It is JSON (`terraform.tfstate` + `terraform.tfstate.backup`).

- Never manually edit the state file because a typo corrupts the mapping and the next apply may delete/recreate or orphan real infrastructure. Use `terraform import`, `terraform state mv/rm`, or `terraform refresh` instead.
- Do not commit state to Git because it contains secrets (can embed user data, IPs) and causes team conflicts/corruption. Use remote backends (S3 + DynamoDB / Terraform Cloud) for sharing/locking. Add to `.gitignore`:

```bash
cat >> .gitignore <<'EOF'
.terraform/
*.tfstate
*.tfstate.backup
.terraform.lock.hcl
EOF
```

### Task 6: Modify, Plan, and Destroy
Why: shows the day-to-day loop (edit -> plan -> apply) and safe cleanup to avoid charges.

```bash
# In main.tf change:
#   Name = "TerraWeek-Day1"  ->  Name = "TerraWeek-Modified"
# (for the aws_instance; the committed main.tf in this folder already shows the modified value)

terraform plan
# Symbols: + create, - destroy, ~ update in-place, -/+ destroy then recreate (replacement), <= read data
# Tag-only change shows: ~ update in-place (Update: aws_instance tags, no replacement)

terraform apply
# Example output (your values will differ):
# aws_instance.main: Modifications complete (id=i-0abc123def456) [TODO - run on your machine]
# Verify in EC2 console: instance Name tag is now TerraWeek-Modified [TODO - needs your AWS account]

terraform destroy
# type 'yes'; verify S3 + EC2 are gone in the console [TODO - needs your AWS account]
```

| Plan symbol | Meaning | Example in this day |
|-------------|---------|---------------------|
| `+` | Create a new resource | First apply: `+ aws_s3_bucket`, `+ aws_instance` |
| `-` | Destroy an existing resource | `terraform destroy` shows `-` for both |
| `~` | Update in place, no replacement | Tag edit `TerraWeek-Day1` -> `TerraWeek-Modified` |
| `-/+` | Destroy then recreate (replacement) | Changing AMI forces a new instance |
| `<=` | Read a data source | N/A on Day 61 (data sources arrive Day 63) |

WHY it matters: reading plan symbols before typing `yes` is the production safety habit. `~` is safe; `-/+` means brief downtime; unexpected `-` means you are about to delete something you wanted to keep.

## Commands Used

```bash
terraform -version
aws --version
aws configure
aws sts get-caller-identity
mkdir -p terraform-basics && cd terraform-basics
terraform fmt
terraform validate
terraform init
terraform plan
terraform apply
terraform show
terraform state list
terraform state show aws_s3_bucket.terraweek
terraform state show aws_instance.main
terraform destroy
```

## Verification
- `terraform -version` prints v1.x.x and `aws sts get-caller-identity` returns your Account/Arn [TODO - run on your machine].
- `terraform validate` returns `Success! The configuration is valid.` and `terraform plan` counts match expectations (1 bucket first, then +1 instance).
- AWS S3 console shows `terraweek-YOURNAME-2026` after apply and no longer shows it after destroy [TODO - run on your machine].
- AWS EC2 console shows one `t2.micro` with `Name=TerraWeek-Day1`, then `TerraWeek-Modified` after the tag edit [TODO - run on your machine].
- `terraform state list` shows exactly `aws_s3_bucket.terraweek` and `aws_instance.main`; `terraform show` renders both in human-readable form.
- After `terraform destroy`, `terraform state list` is empty (or state file shows `"resources": []`) and consoles show zero leftover resources.

## Key Learnings
- IaC turns infrastructure into versioned, reviewable, repeatable code; console clicks do not scale or audit.
- Terraform workflow is always init -> plan -> apply -> destroy; plan is the safety net, never skip reading it.
- `terraform` block pins Terraform + provider versions; `provider` block selects region/credentials; `resource` blocks declare desired objects.
- State (`terraform.tfstate`) maps config names to real cloud IDs; that mapping is why Terraform adds only the delta.
- Plan symbols: `+` create, `-` destroy, `~` in-place update, `-/+` replacement — replacement happens when an immutable argument (e.g. AMI) changes.
- Provider plugins live in `.terraform/`; lock file pins exact hashes for reproducible installs.
- Tag-only edits are in-place; AMI/subnet changes usually force replacement — check plan before approving.
- State holds sensitive data and must live in a remote backend with locking for teams, never in Git.

## Troubleshooting / Gotchas
- `BucketAlreadyExists / BucketAlreadyOwnedByYou`: S3 names are global. Fix: pick a more unique suffix (`terraweek-<name>-<date>`), never reuse someone else's name [TODO - needs your AWS account].
- `InvalidAMIID.NotFound`: AMI IDs are region-specific. Fix: open EC2 launch wizard in your region and copy the Amazon Linux 2 AMI for that region, or use a `data "aws_ami"` lookup (Day 63).
- `NoCredentialProviders / InvalidClientTokenId`: AWS keys missing or wrong. Fix: re-run `aws configure`, check `~/.aws/credentials`, verify `aws sts get-caller-identity`, check clock skew and key activation.
- `Error acquiring state lock`: a previous apply crashed. Fix: ensure no other apply is running, then `terraform force-unlock <LOCK_ID>` only if you are sure; prefer remote backend with DynamoDB locking.
- S3 destroy fails with `BucketNotEmpty`: versioned/leftover objects block deletion. Fix: empty the bucket in console/CLI first, or set `force_destroy = true` on the bucket resource for lab use (never for prod data).
- `terraform plan` asks for variables or shows provider errors after editing constraints: run `terraform init -upgrade`, then `terraform fmt && terraform validate` before planning again.

## Screenshots

All 4 screenshots are embedded below; the files live in `screenshots/`.

![terminal showing terraform apply creating S3 bucket + EC2 instance (showing + lines and Apply complete!)](screenshots/terraform-apply.png)
![AWS S3 console listing the bucket and EC2 console showing TerraWeek-Modified instance running](screenshots/aws-console-s3-ec2.png)
![terminal showing terraform plan with ~ in-place tag update](screenshots/terraform-plan-tag-change.png)
![terminal showing terraform state list with both resources](screenshots/terraform-state-list.png)

What each image shows:

- `terraform-apply.png` — terminal showing `terraform apply` creating S3 bucket + EC2 instance (showing `+` lines and `Apply complete!`)
- `aws-console-s3-ec2.png` — AWS S3 console listing the bucket and EC2 console showing `TerraWeek-Modified` instance running
- `terraform-plan-tag-change.png` — terminal showing `terraform plan` with `~` in-place tag update
- `terraform-state-list.png` — terminal showing `terraform state list` with both resources

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
