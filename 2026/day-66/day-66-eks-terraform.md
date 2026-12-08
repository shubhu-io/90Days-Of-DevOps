# Day 66 - Provision an EKS Cluster with Terraform Modules

## Task
- Scaffold a `providers.tf`, `vpc.tf`, `eks.tf`, `variables.tf`, `outputs.tf`, `terraform.tfvars` project plus `k8s/nginx-deployment.yaml`.
- Build a 2-AZ VPC with public/private subnets, single NAT, and EKS subnet tags via the registry VPC module.
- Provision EKS `~> 20.0` with a managed node group (`t3.medium`, desired 2) and public endpoint access.
- Connect `kubectl`, deploy 3-replica Nginx with LoadBalancer Service, then delete workloads and `destroy` everything.

## Environment

| Item | Details |
|------|---------|
| OS | Ubuntu 22.04 VM or WSL2 |
| Tools | Terraform >= 1.0 (`terraform --version`), AWS CLI v2 (`aws --version`), `kubectl` compatible with cluster version `1.31` |
| Region | `ap-south-1` |
| Account | AWS account with EKS/EC2/VPC permissions [TODO - run on your machine] |
| Cost warning | NAT Gateway ~$0.045/hour plus EKS control plane + 2x `t3.medium`; destroy the same day |
| Files | `providers.tf`, `variables.tf`, `vpc.tf`, `eks.tf`, `outputs.tf`, `terraform.tfvars`, `k8s/nginx-deployment.yaml` (full contents as separate files) |

```bash
terraform --version
# Example output (your values will differ):
# Terraform v1.9.0 on linux_amd64
aws --version
# Example output (your values will differ):
# aws-cli/2.15.0 Python/3.11 Linux/5.15 exe/x86_64
kubectl version --client
# Example output (your values will differ):
# Client Version: v1.31.0
```

## Solution

### Task 1: Project Setup
Why: pinning providers and centralizing inputs makes the EKS stack repeatable across regions.

```hcl
# providers.tf (see file)
terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }

    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.30"
    }
  }
}

provider "aws" {
  region = var.region
}
```

```hcl
# variables.tf (see file)
variable "region" {
  description = "AWS region for VPC and EKS"
  type        = string
  default     = "ap-south-1"
}

variable "cluster_name" {
  description = "EKS cluster name"
  type        = string
  default     = "terraweek-eks"
}

variable "cluster_version" {
  description = "Kubernetes version for EKS"
  type        = string
  default     = "1.31"
}

variable "node_instance_type" {
  description = "EC2 type for managed node group"
  type        = string
  default     = "t3.medium"
}

variable "node_desired_count" {
  description = "Desired node count"
  type        = number
  default     = 2
}

variable "vpc_cidr" {
  description = "CIDR for the EKS VPC"
  type        = string
  default     = "10.0.0.0/16"
}
```

```hcl
# terraform.tfvars (see file)
region             = "ap-south-1"
cluster_name       = "terraweek-eks"
cluster_version    = "1.31"
node_instance_type = "t3.medium"
node_desired_count = 2
vpc_cidr           = "10.0.0.0/16"
```

### Task 2: Create the VPC with Registry Module
Why: EKS needs load-balancer-ready public subnets and pod/scheduling private subnets across 2 AZs; the module builds IGW, NAT, and route tables correctly. See `vpc.tf` in this folder.

```hcl
# vpc.tf (see file)
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "~> 5.0"

  name = "terraweek-eks-vpc"
  cidr = var.vpc_cidr

  azs             = ["ap-south-1a", "ap-south-1b"]
  public_subnets  = ["10.0.1.0/24", "10.0.2.0/24"]
  private_subnets = ["10.0.3.0/24", "10.0.4.0/24"]

  enable_nat_gateway   = true
  single_nat_gateway   = true
  enable_dns_hostnames = true

  public_subnet_tags = {
    "kubernetes.io/role/elb" = 1
  }

  private_subnet_tags = {
    "kubernetes.io/role/internal-elb" = 1
  }

  tags = {
    Environment = "dev"
    Project     = "TerraWeek"
    ManagedBy   = "Terraform"
  }
}
```

```bash
terraform init
terraform plan
# Expect VPC-only plan first if eks.tf is temporarily empty; then add Step 3.
```

EKS needs both: public subnets host internet-facing LBs and the NAT path; private subnets host nodes so they are not directly exposed. The `kubernetes.io/role/elb` and `internal-elb` tags tell the AWS cloud controller which subnets may receive external vs internal load balancers.

### Task 3: Create the EKS Cluster with Registry Module
Why: the EKS module creates control plane, IAM roles, SGs, and managed node groups as one versioned unit. See `eks.tf` in this folder.

```hcl
# eks.tf (see file)
module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "~> 20.0"

  cluster_name    = var.cluster_name
  cluster_version = var.cluster_version

  vpc_id     = module.vpc.vpc_id
  subnet_ids = module.vpc.private_subnets

  cluster_endpoint_public_access = true

  eks_managed_node_groups = {
    terraweek_nodes = {
      ami_type       = "AL2_x86_64"
      instance_types = [var.node_instance_type]

      min_size     = 1
      max_size     = 3
      desired_size = var.node_desired_count
    }
  }

  tags = {
    Environment = "dev"
    Project     = "TerraWeek"
    ManagedBy   = "Terraform"
  }
}
```

```bash
terraform init
terraform plan
# Expect 30+ resources: cluster, IAM roles, policies, node group, SGs, VPC pieces.
```

### Task 4: Apply and Connect kubectl
Why: `apply` takes 10-15 minutes; outputs plus `update-kubeconfig` bridge Terraform outputs to `kubectl`. See `outputs.tf` in this folder.

```hcl
# outputs.tf (see file)
output "cluster_name" {
  description = "EKS cluster name"
  value       = module.eks.cluster_name
}

output "cluster_endpoint" {
  description = "EKS API endpoint"
  value       = module.eks.cluster_endpoint
}

output "cluster_region" {
  description = "AWS region of the cluster"
  value       = var.region
}
```

```bash
terraform apply  # 10-15 min [TODO - needs your AWS account]

aws eks update-kubeconfig --name terraweek-eks --region ap-south-1  # [TODO - needs your AWS account]

kubectl get nodes
kubectl get pods -A
kubectl cluster-info
# Expected: 2 nodes Ready, kube-system pods Running.
```

If `Unauthorized`, re-run `update-kubeconfig` in the same AWS profile that ran `apply`; the creator identity owns `aws-auth` initially.

![terminal showing `terraform apply` completing with EKS + node-group resources (note the 30+ count)](images/terraform-apply-complete.png)

![terminal showing `kubectl get nodes` with 2 Ready nodes and `kubectl get pods -A` with kube-system Running](images/kubectl-get-nodes.png)

### Task 5: Deploy a Workload on the Cluster
Why: proves the Terraform-built data plane schedules pods and provisions an AWS LB. See `k8s/nginx-deployment.yaml` in this folder.

```yaml
# k8s/nginx-deployment.yaml (see file)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx-terraweek
  labels:
    app: nginx
spec:
  replicas: 3
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx:latest
        ports:
        - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: nginx-service
spec:
  type: LoadBalancer
  selector:
    app: nginx
  ports:
  - port: 80
    targetPort: 80
```

```bash
kubectl apply -f k8s/nginx-deployment.yaml
kubectl get svc nginx-service -w
# Wait for EXTERNAL-IP to appear, then open http://<external-ip> [TODO - needs your AWS account]

kubectl get nodes
kubectl get deployments
kubectl get pods
kubectl get svc
```

![terminal showing `kubectl get svc nginx-service` with EXTERNAL-IP plus browser showing the Nginx welcome page](images/nginx-loadbalancer.png)

### Task 6: Destroy Everything
Why: EKS + NAT + EIPs bill hourly; LoadBalancers block VPC deletion if left behind.

```bash
kubectl delete -f k8s/nginx-deployment.yaml
# Wait until EC2 > Load Balancers shows the LB gone [TODO - needs your AWS account]

terraform destroy  # 10-15 min [TODO - needs your AWS account]
```

Verify clean in console: EKS clusters empty, no node EC2 instances, terraweek VPC gone, NAT gateways and Elastic IPs released [TODO - run on your machine].

| Comparison | kind/minikube (Day 50) | Terraform EKS (this day) |
|------------|------------------------|--------------------------|
| Scope | Single laptop cluster, no cloud bill | Full VPC + IAM + control plane + node group (30+ resources) |
| Reproducibility | Manual flags, snowflake per laptop | One codebase recreates dev/staging/prod identically |
| Cost/speed | Free, minutes to start | Billed hourly (EKS + NAT + nodes), 10-15 min apply/destroy |
| Networking | Docker bridge, no LB integration | Public/private subnets, NAT, ELB via subnet tags |

WHY it matters: EKS-via-Terraform is how teams turn a demo cluster into a repeatable platform — same modules, same tags, same node policy in every environment, with one-command teardown to control cost.

## Commands Used

```bash
terraform init
terraform fmt -check
terraform validate
terraform plan
terraform apply
terraform output
aws eks update-kubeconfig --name terraweek-eks --region ap-south-1
kubectl get nodes
kubectl get pods -A
kubectl cluster-info
kubectl apply -f k8s/nginx-deployment.yaml
kubectl get svc nginx-service -w
kubectl get deployments
kubectl get pods
kubectl get svc
kubectl delete -f k8s/nginx-deployment.yaml
terraform destroy
```

## Verification
- `terraform validate` and `terraform fmt -check` pass; `terraform plan` before apply lists 30+ resources including `module.eks` and `module.vpc`.
- After apply, `kubectl get nodes` shows 2 `Ready` nodes and `kubectl get pods -A` shows `kube-system` Running [TODO - run on your machine].
- `kubectl get svc nginx-service` gains an external hostname/IP and the Nginx welcome page loads [TODO - run on your machine].
- `kubectl get deployments/pods/svc` show `nginx-terraweek` with 3 replicas.
- After `kubectl delete -f` plus `terraform destroy`, AWS console shows no EKS cluster, nodes, VPC, NAT, or EIPs [TODO - run on your machine].
- Total created resource count recorded from your `apply` output (compare with plan count).

## Key Learnings
- EKS Terraform stacks compose two registry modules: VPC (network) feeding `vpc_id`/`private_subnets` into EKS (control plane + nodes).
- Nodes go in private subnets with a single NAT for cost; control-plane endpoint stays public for lab access (`cluster_endpoint_public_access = true`).
- Subnet tags `kubernetes.io/role/elb` and `internal-elb` control where the cloud controller places LoadBalancers.
- Managed node groups (`ami_type`, `instance_types`, min/max/desired) replace manual launch templates and ASGs; `t3.medium` is the practical minimum for system pods.
- `aws eks update-kubeconfig` writes the cluster CA/endpoint/token path; IAM creator must match or `aws-auth` denies access.
- Always delete `type: LoadBalancer` Services before `destroy`; otherwise the ELB/ENI pins the VPC and destroy hangs.
- One-command provisioning plus one-command destruction is the production value over kind/minikube: same code creates dev/staging/prod, but cloud resources cost money while local clusters do not.

## Troubleshooting / Gotchas
- `EKS create takes >15 min / timeout`: normal; do not Ctrl-C mid-apply. Fix: wait, then `terraform plan` to resume; check CloudTrail only if it errors [TODO - needs your AWS account].
- `kubectl Unauthorized / cluster-info fails`: wrong AWS profile or stale kubeconfig. Fix: `aws sts get-caller-identity`, then re-run `aws eks update-kubeconfig --name terraweek-eks --region ap-south-1`.
- `terraform destroy stuck on VPC`: LoadBalancer Service or ENI still exists. Fix: `kubectl delete -f k8s/nginx-deployment.yaml`, wait for ELB deletion in console, re-run `destroy`; check VPC ENIs/SGs manually if still pinned.
- `Unsupported cluster version 1.31`: EKS module/AWS region does not offer that version yet. Fix: set `cluster_version = "1.30"` (or latest in console) in `terraform.tfvars` and re-`plan`.
- `InsufficientInstanceCapacity / t3.medium unavailable in AZ`: capacity constrained. Fix: change `node_instance_type` to `t3.small` for lab or add a second AZ/instance family.
- `NAT Gateway charges surprise`: single NAT still bills hourly plus data. Fix: destroy immediately after screenshots; verify EIPs released since unattached EIPs also bill.

> Cluster names, pod hashes, image tags, and timestamps in these images are illustrative. Values from your own run will differ.
