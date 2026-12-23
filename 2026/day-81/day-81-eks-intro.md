# Day 81 - Introduction to Amazon EKS with Terraform

## Task

- Explain managed Kubernetes (control plane vs data plane), EKS node group types, VPC networking, and IAM/IRSA integration.
- Study the AI-BankApp `terraform/` files (`provider.tf`, `variables.tf`, `terraform.tfvars`, `vpc.tf`, `eks.tf`, `argocd.tf`, `outputs.tf`) and draw the VPC-to-pods architecture.
- Provision the `bankapp-eks` cluster (Kubernetes 1.35, 3x `t3.medium`, 6 add-ons, ArgoCD) with Terraform and connect `kubectl`.
- Deploy the AI-BankApp raw `k8s/` manifests manually to validate gp3 EBS storage, startup order, and HPA; access the app with port-forward.
- Document the EKS cost breakdown, the NAT Gateway cost driver, and the keep-cluster vs destroy strategy for Days 82-83.

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu 22.04 / WSL2 (or AWS CloudShell) with AWS credentials |
| terraform | `>= 1.5.7` per `provider.tf` (`terraform --version`) [TODO - run on your machine] |
| AWS CLI | v2 configured for `us-west-2` (`aws --version`, `aws sts get-caller-identity`) [TODO - run on your machine] |
| kubectl | client compatible with EKS `1.35` (`kubectl version --client`) [TODO - run on your machine] |
| Helm | v3 CLI for verification; ArgoCD itself is installed by the Terraform Helm provider (`helm version`) [TODO - run on your machine] |
| AWS account | IAM permissions for VPC, EC2, EKS, IAM and EBS in `us-west-2` [TODO - needs your AWS account] |
| Source | `https://github.com/TrainWithShubham/AI-BankApp-DevOps`, branch `feat/gitops`, dirs `terraform/` and `k8s/` |
| Defaults | region `us-west-2`, cluster `bankapp-eks`, K8s `1.35`, node group `bankapp-ng` = 3x `t3.medium` (min 3, max 5) across 3 AZs |
| Files in this folder | `day-81-eks-intro.md` (this file), `terraform/{provider.tf,variables.tf,terraform.tfvars,vpc.tf,eks.tf,argocd.tf,outputs.tf}`, `k8s/{namespace,pv,pvc,configmap,secrets,mysql-deployment,service,ollama-deployment,bankapp-deployment,hpa}.yml` (reference copies of the upstream files) |

## Solution

### Task 1: Understand EKS Architecture

Why: Kind runs the entire control plane and nodes as containers on your laptop. EKS splits ownership so AWS operates the control plane while you own the data plane and workloads.

```text
AWS account (us-west-2)
│
├── AWS-managed EKS control plane (multi-AZ, AWS-owned VPC)
│     API server (public + private endpoint) · etcd · scheduler · controller-manager
│     ENIs attached into your intra subnets 10.0.7-9.0/24
│
└── Your VPC 10.0.0.0/16 (terraform-aws-modules/vpc/aws ~> 6.0, 3 AZs)
      ├── Public subnets   10.0.1-3.0/24 -> IGW / ELB-NLB   tag: kubernetes.io/role/elb
      ├── Private subnets  10.0.4-6.0/24 -> NAT -> IGW      tag: kubernetes.io/role/internal-elb
      └── Intra subnets    10.0.7-9.0/24 -> control-plane ENIs only (no NAT/IGW route)
            │
            └── Managed node group bankapp-ng (3x t3.medium, AL2023, min 3 max 5)
                  kubelet + kube-proxy + aws-node (vpc-cni) + ebs-csi-node + pod-identity-agent
                  │
                  ├── kube-system: coredns, kube-proxy, aws-node, eks-pod-identity-agent,
                  │                ebs-csi-controller + ebs-csi-node, metrics-server
                  ├── bankapp ns: BankApp Deployment (HPA 2-4) + MySQL (5Gi EBS) + Ollama (10Gi EBS)
                  └── argocd ns: argocd-server exposed as AWS NLB (HTTP; server.insecure=true)
```

- **What "managed Kubernetes" means:** AWS manages the **control plane** — API server, etcd, scheduler, controller manager — including multi-AZ availability, patching, scaling, and version upgrades. You manage the **data plane** — the worker nodes where pods run — plus workloads, add-on configuration, storage, and networking inside your VPC.
- **Control plane access:** The EKS API endpoint is reachable through the public endpoint and the private VPC endpoint (`endpoint_public_access = true`, `endpoint_private_access = true` in `eks.tf`). `aws eks update-kubeconfig` writes the endpoint, cluster CA, and an `aws eks get-token` exec credential into kubeconfig.
- **Node group options:**
  - **Managed Node Groups** — AWS provisions, scales, and updates EC2 nodes via an Auto Scaling Group; used here as `bankapp-ng` with 3x `t3.medium` and AL2023 AMI.
  - **Self-managed nodes** — you create and patch the EC2 instances/ASG/AMI yourself and join them to the cluster.
  - **Fargate profiles** — serverless pods with no nodes to manage; billed per pod, used only for supported workloads.
  - Node capacity is limited by both CPU/RAM and the number of ENIs/IPs VPC CNI can assign; a `t3.medium` (2 vCPU, 4 GiB) fits roughly 17 pods, and Ollama alone requests 2 GiB.
- **VPC and networking:** EKS runs inside your VPC. Worker nodes sit in private subnets (outbound through NAT), internet-facing load balancers use public subnets tagged `kubernetes.io/role/elb`, internal load balancers use private subnets tagged `kubernetes.io/role/internal-elb`, and control-plane ENIs use intra subnets (isolated, no internet route).
- **IAM integration:**
  - Cluster IAM role lets the EKS control plane create/manage AWS resources (ENIs, etc.).
  - Node IAM role lets kubelet register with the cluster, pull ECR images, and configure networking.
  - **IRSA / EKS Pod Identity** gives individual pods scoped AWS permissions. The EBS CSI driver uses IRSA: a role with the AWS-managed EBS CSI policy is bound to `kube-system:ebs-csi-controller-sa` through the cluster's OIDC provider. The `eks-pod-identity-agent` add-on enables the newer Pod Identity path for other workloads.

| Add-on | What it does | Why AI-BankApp needs it |
|--------|--------------|--------------------------|
| `coredns` | Cluster DNS server | Resolves Services such as `mysql-service`, `ollama-service`, `bankapp-service` |
| `kube-proxy` | Programs Service/iptables/IPVS routing on each node | Routes ClusterIP traffic to the right pods |
| `vpc-cni` (`aws-node`) | Assigns VPC IPs to pods and applies VPC networking | Gives every pod a routable VPC address |
| `eks-pod-identity-agent` | DaemonSet for EKS Pod Identity credentials | Enables pod-level IAM without long-lived keys |
| `aws-ebs-csi-driver` | Controller + node plugin for EBS volumes | Dynamically provisions gp3 PVCs for MySQL and Ollama |
| `metrics-server` | Aggregates pod/node resource metrics | Powers `kubectl top` and the BankApp HPA |

Upstream `eks.tf` installs all six through the EKS module's `addons` map with `most_recent = true`; `vpc-cni` and `eks-pod-identity-agent` also set `before_compute = true` so networking and pod identity are ready before the managed nodes join.

---

### Task 2: Study the AI-BankApp Terraform Configuration

Why: every file maps to one infrastructure layer; reading before `apply` reveals version pins and cost traps (such as the NAT Gateway count) before money is spent.

```bash
git clone -b feat/gitops https://github.com/TrainWithShubham/AI-BankApp-DevOps.git
cd AI-BankApp-DevOps/terraform
ls
# argocd.tf  eks.tf  outputs.tf  provider.tf  terraform.tfvars  variables.tf  vpc.tf
```

The same files are copied in `code/terraform/` in this folder for reference.

**`provider.tf` — providers, locals and AZ discovery**

```hcl
terraform {
  required_version = ">= 1.5.7"
  required_providers {
    aws  = { source = "hashicorp/aws",  version = "~> 6.0" }
    helm = { source = "hashicorp/helm", version = "~> 2.17" }
  }
}

locals {
  region          = var.aws_region
  name            = var.cluster_name
  vpc_cidr        = "10.0.0.0/16"
  azs             = slice(data.aws_availability_zones.available.names, 0, 3)
  public_subnets  = ["10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24"]
  private_subnets = ["10.0.4.0/24", "10.0.5.0/24", "10.0.6.0/24"]
  intra_subnets   = ["10.0.7.0/24", "10.0.8.0/24", "10.0.9.0/24"]
  tags = {
    Project     = "AI-BankApp"
    ManagedBy   = "terraform"
    Environment = "production"
  }
}
```

- `required_version = ">= 1.5.7"` (stricter than the task's `>= 1.0`). Providers: AWS `~> 6.0` and Helm `~> 2.17`.
- `data.aws_availability_zones.available` filters `opt-in-status = opt-in-not-required`; `slice(..., 0, 3)` takes the first 3 AZs of the region.
- `provider "aws"` sets the region from `local.region`.
- `provider "helm"` points at `module.eks.cluster_endpoint` with `base64decode(module.eks.cluster_certificate_authority_data)` and uses an `exec` plugin (`aws eks get-token --cluster-name ...`) for auth. That lets `helm_release.argocd` install into EKS using the caller's AWS credentials.

**`variables.tf` + `terraform.tfvars` — input variables and defaults**

| Variable | Default / tfvars | Meaning |
|----------|------------------|---------|
| `aws_region` | `us-west-2` | AWS region for VPC and EKS |
| `cluster_name` | `bankapp-eks` | EKS cluster name and VPC name |
| `cluster_version` | `1.35` | Kubernetes control plane version |
| `node_instance_type` | `t3.medium` | EC2 type for worker nodes |
| `node_desired_count` | `3` | Desired size and **min_size** of node group |
| `node_max_count` | `5` | Maximum node group size |

`terraform.tfvars` sets the same values as defaults; changing it is the intended override point. `node_desired_count` is used for both `desired_size` and `min_size` in `eks.tf`.

**`vpc.tf` — networking foundation**

```hcl
module "vpc" {
  source  = "terraform-aws-modules/vpc/aws"
  version = "~> 6.0"

  name            = local.name
  cidr            = local.vpc_cidr
  azs             = local.azs
  public_subnets  = local.public_subnets
  private_subnets = local.private_subnets
  intra_subnets   = local.intra_subnets

  enable_nat_gateway = true

  public_subnet_tags = {
    "kubernetes.io/role/elb" = 1
  }

  private_subnet_tags = {
    "kubernetes.io/role/internal-elb" = 1
  }

  tags = local.tags
}
```

- Builds a `10.0.0.0/16` VPC across 3 AZs with 3 subnet tiers: **public** (10.0.1-3.0/24), **private** (10.0.4-6.0/24), and **intra** (10.0.7-9.0/24) — 9 subnets total, plus IGW and NAT gateways.
- ELB subnet tags let Kubernetes/AWS know which subnets can host internet-facing vs internal load balancers.
- **Cost gotcha:** `single_nat_gateway` is not set. The VPC module default creates one NAT Gateway per AZ, so this config creates **3 NAT Gateways**, not 1. Add `single_nat_gateway = true` only if you accept single-AZ egress; keep per-AZ NAT for production HA.

**`eks.tf` — cluster, managed node group, add-ons and EBS IRSA**

```hcl
module "eks" {
  source  = "terraform-aws-modules/eks/aws"
  version = "~> 21.0"

  name               = local.name
  kubernetes_version = var.cluster_version
  endpoint_public_access  = true
  endpoint_private_access = true
  enable_cluster_creator_admin_permissions = true

  addons = {
    coredns = { most_recent = true }
    kube-proxy = { most_recent = true }
    vpc-cni = { most_recent = true, before_compute = true }
    eks-pod-identity-agent = { most_recent = true, before_compute = true }
    aws-ebs-csi-driver = {
      most_recent              = true
      service_account_role_arn = module.ebs_csi_irsa.iam_role_arn
    }
    metrics-server = { most_recent = true }
  }

  vpc_id                   = module.vpc.vpc_id
  subnet_ids               = module.vpc.private_subnets
  control_plane_subnet_ids = module.vpc.intra_subnets

  eks_managed_node_groups = {
    bankapp-ng = {
      instance_types = [var.node_instance_type]
      desired_size   = var.node_desired_count
      min_size       = var.node_desired_count
      max_size       = var.node_max_count
      tags = { NodeGroup = "bankapp" }
    }
  }

  tags = local.tags
}
```

```hcl
module "ebs_csi_irsa" {
  source  = "terraform-aws-modules/iam/aws//modules/iam-role-for-service-accounts-eks"
  version = "~> 5.0"

  role_name             = "${local.name}-ebs-csi"
  attach_ebs_csi_policy = true

  oidc_providers = {
    main = {
      provider_arn               = module.eks.oidc_provider_arn
      namespace_service_accounts = ["kube-system:ebs-csi-controller-sa"]
    }
  }

  tags = local.tags
}
```

- Uses EKS module **v21** (`~> 21.0`): cluster name argument is `name`, creator admin via `access_entries` (`enable_cluster_creator_admin_permissions = true`).
- Managed node group `bankapp-ng`: `t3.medium`, desired/min 3 and max 5, AL2023 AMI (module default), placed in the private subnets across the 3 AZs.
- Control-plane ENIs use `module.vpc.intra_subnets`; pods/nodes use `module.vpc.private_subnets`.
- Six add-ons are managed by the module; EBS CSI receives the IRSA role ARN. The separate `ebs_csi_irsa` module creates an IAM role trusting the cluster OIDC provider and mapped to `kube-system:ebs-csi-controller-sa` with the EBS CSI policy attached.
- HPA in `k8s/hpa.yml` scales **pods** (2-4). Nothing here installs Cluster Autoscaler, so max 5 nodes is a ceiling for manual/ASG scaling unless you add it later.

**`argocd.tf` — ArgoCD installed after the cluster**

```hcl
resource "helm_release" "argocd" {
  name             = "argocd"
  repository       = "https://argoproj.github.io/argo-helm"
  chart            = "argo-cd"
  namespace        = "argocd"
  create_namespace = true

  values = [
    yamlencode({
      server = { service = { type = "LoadBalancer" } }
      configs = { params = { "server.insecure" = true } }
    })
  ]

  depends_on = [module.eks]
}
```

- Releases the `argo-cd` Helm chart into namespace `argocd` as an AWS Network LoadBalancer Service.
- `server.insecure = true` disables ArgoCD's built-in TLS; the lab login URL is `http://<NLB-hostname>` (not HTTPS).
- `depends_on = [module.eks]` ensures cluster and nodes exist first. The ArgoCD `Application` manifest is not created until Day 84.

**`outputs.tf` — useful values and helper commands**

- Cluster/network outputs: `cluster_name`, `cluster_endpoint`, `cluster_version`, `cluster_certificate_authority_data` (marked `sensitive = true`), `oidc_provider_arn`, `vpc_id`, `private_subnets`, `public_subnets`.
- Convenience outputs:
  - `configure_kubectl` = `aws eks update-kubeconfig --name bankapp-eks --region us-west-2`
  - `argocd_initial_password` = `kubectl get secret argocd-initial-admin-secret -n argocd -o jsonpath='{.data.password}' | base64 -d`

---

### Task 3: Provision the EKS Cluster

Why: `terraform plan` is the last cheap review before creating roughly $7/day of hourly-billed infrastructure.

```bash
terraform --version    # >= 1.5.7 required by provider.tf
aws --version          # AWS CLI v2
kubectl version --client
helm version

aws configure
# Access Key ID, Secret Access Key, Region: us-west-2, Output: json [TODO - needs your AWS account]
aws sts get-caller-identity [TODO - needs your AWS account]
```

```bash
cd terraform      # or use code/terraform in this folder
terraform init
terraform plan
```

The plan should list:

- 1 VPC with 9 subnets across 3 AZs, IGW and NAT gateways (3 by default because `single_nat_gateway` is unset)
- 1 EKS cluster (`bankapp-eks`, Kubernetes `1.35`) with public and private API endpoints
- 1 managed node group `bankapp-ng` with 3x `t3.medium`
- 6 EKS add-ons (coredns, kube-proxy, vpc-cni, pod-identity-agent, ebs-csi-driver, metrics-server)
- IAM roles and policies for cluster, nodes, and EBS CSI IRSA
- 1 ArgoCD Helm release (namespace, Service type LoadBalancer, Server, repo-server, application-controller, Redis, CRDs)

```bash
terraform apply      # takes ~15-20 minutes; control plane is the long pole [TODO - needs your AWS account]
terraform output
terraform output -raw configure_kubectl
```

If `apply` fails midway, re-run `terraform apply`; it is idempotent and resumes from the last completed resource. Avoid clicking around in the AWS console for resources Terraform owns — it creates drift that the next plan will try to undo.

---

### Task 4: Connect to Your Cluster

Why: kubeconfig proves API access, and node/add-on checks prove the data plane is healthy before workloads are deployed.

```bash
aws eks update-kubeconfig --name bankapp-eks --region us-west-2 [TODO - needs your AWS account]

kubectl config current-context
kubectl cluster-info
kubectl get nodes -o wide
kubectl get nodes -L topology.kubernetes.io/zone -L node.kubernetes.io/instance-type
```

Expected: 3 nodes `Ready`, type `t3.medium`, spread across `us-west-2a`, `us-west-2b`, `us-west-2c` (one per managed node group AZ).

![kubectl get nodes showing 3 Ready t3.medium nodes across us-west-2a/b/c](images/eks-nodes.png)

```bash
kubectl get pods -n kube-system
kubectl get daemonsets,deployments -n kube-system
kubectl get pods -n kube-system -l app.kubernetes.io/name=aws-ebs-csi-driver
kubectl top nodes
```

Expected: `aws-node`, `kube-proxy`, `ebs-csi-node`, and `eks-pod-identity-agent` DaemonSets have one pod per node; `coredns`, `ebs-csi-controller`, and `metrics-server` Deployments are Ready; `kubectl top nodes` returns CPU/memory once metrics-server is ready.

![kubectl get pods -n kube-system showing all six EKS add-ons Running](images/kubesystem-pods.png)

Check ArgoCD is running and fetch its URL and initial password:

```bash
kubectl get pods -n argocd
kubectl get svc -n argocd
kubectl -n argocd get secret argocd-initial-admin-secret \
  -o jsonpath="{.data.password}" | base64 -d; echo
kubectl get svc -n argocd argocd-server \
  -o jsonpath='{.status.loadBalancer.ingress[0].hostname}'; echo
```

Open `http://<argocd-server-hostname>` (HTTP because `server.insecure = true`) and log in with `admin` plus the password above. You will use ArgoCD on Days 84-86. If the hostname is empty, the AWS NLB is still provisioning — wait a minute and re-run the command.

![ArgoCD login page at the us-west-2 LoadBalancer hostname](images/argocd-login.png)

`t3.medium` has 2 vCPU and 4 GiB RAM; VPC CNI limits it to roughly 17 pods. Three nodes comfortably hold the BankApp, MySQL, and Ollama stack, where Ollama alone requests 2 GiB and limits to 2.5 GiB. If `kubectl` reports connection refused or `Unauthorized`, re-run the exact `aws eks update-kubeconfig` command from `terraform output configure_kubectl`.

---

### Task 5: Deploy the AI-BankApp Manually (Before ArgoCD)

Why: deploying raw manifests validates EBS dynamic provisioning, pod startup dependencies, and HPA behavior before GitOps automates the same resources.

```bash
cd ..    # back to AI-BankApp-DevOps repo root (or use code/ in this folder)
kubectl apply -f k8s/namespace.yml
kubectl apply -f k8s/pv.yml
kubectl apply -f k8s/pvc.yml
kubectl apply -f k8s/configmap.yml
kubectl apply -f k8s/secrets.yml
kubectl apply -f k8s/mysql-deployment.yml
kubectl apply -f k8s/service.yml
kubectl apply -f k8s/ollama-deployment.yml
kubectl apply -f k8s/bankapp-deployment.yml
kubectl apply -f k8s/hpa.yml

kubectl get pods -n bankapp -w
```

What the manifests actually contain (copies are in `code/k8s/`):

| Manifest | Contents |
|----------|----------|
| `namespace.yml` | Namespace `bankapp` |
| `pv.yml` | Not a static PV — defines the `gp3` **StorageClass** (`ebs.csi.aws.com`, `WaitForFirstConsumer`, `allowVolumeExpansion: true`, not marked default to avoid clashing with EKS's built-in `gp2`) |
| `pvc.yml` | `mysql-pvc` 5Gi and `ollama-pvc` 10Gi, both `ReadWriteOnce`, `storageClassName: gp3` |
| `configmap.yml` | `MYSQL_HOST=mysql-service`, `MYSQL_PORT=3306`, `MYSQL_DATABASE=bankappdb`, `OLLAMA_URL=http://ollama-service:11434`, forwarded headers strategy |
| `secrets.yml` | Placeholder lab credentials (`Test@123`, base64-encoded) — never use in production; replace with External Secrets/Sealed Secrets |
| `mysql-deployment.yml` | `mysql:8.0`, `Recreate` strategy, `mysqladmin ping` probes, requests 256Mi/250m, limits 512Mi/500m, mounts `mysql-pvc` |
| `service.yml` | ClusterIP services `mysql-service:3306`, `ollama-service:11434`, `bankapp-service:8080` (ClientIP session affinity) |
| `ollama-deployment.yml` | `ollama/ollama:latest`, `Recreate`, `postStart` runs `ollama pull tinyllama`, readiness requires `ollama list \| grep -q tinyllama`, requests 2Gi/900m, limits 2.5Gi/1500m, mounts `ollama-pvc` |
| `bankapp-deployment.yml` | `trainwithshubham/ai-bankapp-eks:1c7cb0e` (CI updates this tag), `replicas: 4` in the raw file, init containers `wait-for-mysql` (`nc -z mysql-service 3306`) and `wait-for-ollama` (`nc -z ollama-service 11434`), `/actuator/health` readiness/liveness probes, resources 256Mi/250m to 512Mi/500m |
| `hpa.yml` | `autoscaling/v2` targeting `Deployment/bankapp`, min 2 / max 4 replicas, 70% CPU target, scale-up +2 pods/60s after 30s, scale-down -1 pod/60s after 300s |

Startup order is enforced in layers:

1. MySQL starts and becomes healthy in about 15-30 seconds (`mysqladmin ping` readiness, initial delay 15s).
2. Ollama starts and its `postStart` hook downloads TinyLlama (2-5 minutes); its readiness probe waits until the model appears in `ollama list`.
3. BankApp init containers wait until both service ports are reachable, then the Spring Boot app starts (30-60 seconds) and `/actuator/health` turns Ready.

Check that PVCs are bound to EBS-backed volumes:

```bash
kubectl get pvc -n bankapp
kubectl get pv
kubectl get storageclass
```

Expected: `mysql-pvc` 5Gi and `ollama-pvc` 10Gi `Bound` via `gp3`; PVs provisioned by the `ebs.csi.aws.com` provisioner and placed in the node AZ (`WaitForFirstConsumer` keeps volume topology aligned with scheduling).

![kubectl get pvc -n bankapp showing mysql-pvc 5Gi and ollama-pvc 10Gi Bound to gp3 EBS volumes](images/eks-pvc-bound.png)

Once all pods are Running, access the app with port-forward:

```bash
kubectl port-forward svc/bankapp-service -n bankapp 8080:8080
# open http://localhost:8080, register an account, log in, try the AI chatbot
```

Verify the HPA while the app is running:

```bash
kubectl get hpa -n bankapp
kubectl get pods -n bankapp
kubectl top pods -n bankapp
```

![AI-BankApp dashboard via kubectl port-forward on EKS showing Ollama assistant online](images/bankapp-eks-app.png)

---

### Task 6: Understand EKS Costs and Clean Up Strategy

Why: EKS bills hourly even when idle; deleting workloads but keeping the cluster balances Days 82-83 velocity against spend.

| Component | Approximate calculation | Cost |
|-----------|-------------------------|------|
| EKS control plane | $0.10/hr x ~730 hr | ~$73/month |
| 3x `t3.medium` nodes | ~$0.0416/hr each x 3 x 730 hr | ~$91/month |
| NAT Gateway | Task estimate: 1 x ~$0.045/hr + data transfer | ~$33/month |
| EBS volumes (15Gi total) | 15Gi gp3 x ~$0.08/GB-month | ~$1.20-1.50/month |
| ArgoCD LoadBalancer (NLB) | ~$0.0225/hr + LCU charges | ~$16-18/month |
| **Total for this lab (task estimate)** | | **~$220/month (~$7/day)** |

**NAT Gateway note:** `vpc.tf` sets `enable_nat_gateway = true` but leaves `single_nat_gateway` unset, so the module creates **one NAT Gateway per AZ (3 total)**. At ~$0.045/hr each, NAT becomes roughly **$98/month** before data processing, pushing the real total closer to ~$280/month (~$9/day). If cost matters for the lab, add `single_nat_gateway = true` to `vpc.tf` (single AZ egress, less HA); keep per-AZ NAT for production.

Why NAT Gateway is surprisingly expensive: it bills an hourly charge per gateway **plus** per-GB data processing. All egress from private-subnet nodes — Docker image pulls, the TinyLlama model download, OS/package updates, AWS API calls outside the VPC — flows through NAT and is metered. EBS and the control plane are mostly fixed costs; nodes and load balancers scale with size/count, and NAT scales with both gateways and traffic.

Keep the cluster for Days 82-83, but delete the BankApp workload:

```bash
kubectl delete -f k8s/hpa.yml
kubectl delete -f k8s/bankapp-deployment.yml
kubectl delete -f k8s/ollama-deployment.yml
kubectl delete -f k8s/mysql-deployment.yml
kubectl delete -f k8s/service.yml
kubectl delete -f k8s/secrets.yml
kubectl delete -f k8s/configmap.yml
kubectl delete -f k8s/pvc.yml
kubectl delete -f k8s/pv.yml
kubectl delete -f k8s/namespace.yml
```

Full teardown at the end of Day 83 (or before taking a break):

```bash
cd terraform
terraform destroy    # ~10-20 minutes [TODO - needs your AWS account]
```

Upstream cleanup gotcha: Helm releases create AWS LoadBalancers outside Terraform state. For Day 81, `terraform destroy` uninstalls the Terraform-managed ArgoCD release; if you add Gateway API/Envoy Gateway/cert-manager/Prometheus on Days 82-83, delete the ArgoCD `Application` and uninstall those Helm releases, wait for their NLBs to terminate, then run `terraform destroy`. If VPC deletion hangs with `DependencyViolation`, delete orphaned load balancers/security groups and re-run destroy. Confirm in the AWS console that the EKS cluster, EC2 nodes, NAT gateways, elastic IPs, and VPC are gone.

---

## Commands Used

```bash
git clone -b feat/gitops https://github.com/TrainWithShubham/AI-BankApp-DevOps.git
cd AI-BankApp-DevOps/terraform
ls
terraform --version
aws --version
kubectl version --client
helm version
aws configure
aws sts get-caller-identity
terraform init
terraform plan
terraform apply
terraform output
terraform output -raw configure_kubectl
aws eks update-kubeconfig --name bankapp-eks --region us-west-2
kubectl config current-context
kubectl cluster-info
kubectl get nodes -o wide
kubectl get nodes -L topology.kubernetes.io/zone -L node.kubernetes.io/instance-type
kubectl get pods -n kube-system
kubectl get daemonsets,deployments -n kube-system
kubectl get pods -n kube-system -l app.kubernetes.io/name=aws-ebs-csi-driver
kubectl top nodes
kubectl get pods -n argocd
kubectl get svc -n argocd
kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}" | base64 -d; echo
kubectl get svc -n argocd argocd-server -o jsonpath='{.status.loadBalancer.ingress[0].hostname}'; echo
cd ..
kubectl apply -f k8s/namespace.yml
kubectl apply -f k8s/pv.yml
kubectl apply -f k8s/pvc.yml
kubectl apply -f k8s/configmap.yml
kubectl apply -f k8s/secrets.yml
kubectl apply -f k8s/mysql-deployment.yml
kubectl apply -f k8s/service.yml
kubectl apply -f k8s/ollama-deployment.yml
kubectl apply -f k8s/bankapp-deployment.yml
kubectl apply -f k8s/hpa.yml
kubectl get pods -n bankapp -w
kubectl get pvc -n bankapp
kubectl get pv
kubectl get storageclass
kubectl port-forward svc/bankapp-service -n bankapp 8080:8080
kubectl get hpa -n bankapp
kubectl get pods -n bankapp
kubectl top pods -n bankapp
kubectl delete -f k8s/hpa.yml
kubectl delete -f k8s/bankapp-deployment.yml
kubectl delete -f k8s/ollama-deployment.yml
kubectl delete -f k8s/mysql-deployment.yml
kubectl delete -f k8s/service.yml
kubectl delete -f k8s/secrets.yml
kubectl delete -f k8s/configmap.yml
kubectl delete -f k8s/pvc.yml
kubectl delete -f k8s/pv.yml
kubectl delete -f k8s/namespace.yml
cd terraform
terraform destroy
```

## Verification

- `terraform init` and `terraform plan` succeed; the plan lists 1 VPC with 9 subnets, 1 EKS cluster, managed node group `bankapp-ng`, 6 add-ons, IAM roles including EBS CSI IRSA, and the ArgoCD Helm release [TODO - needs your AWS account].
- `kubectl get nodes -L topology.kubernetes.io/zone -L node.kubernetes.io/instance-type` shows 3 `Ready` `t3.medium` nodes across `us-west-2a`, `us-west-2b`, `us-west-2c` [TODO - needs your AWS account].
- `kubectl get pods -n kube-system` shows coredns, aws-node (vpc-cni), kube-proxy, ebs-csi, eks-pod-identity-agent, and metrics-server Running; `kubectl top nodes` returns metrics [TODO - needs your AWS account].
- `kubectl get pvc -n bankapp` shows `mysql-pvc` 5Gi and `ollama-pvc` 10Gi `Bound` with StorageClass `gp3`; `kubectl get pv` shows EBS-backed PVs [TODO - needs your AWS account].
- `kubectl get hpa -n bankapp` shows `bankapp-hpa` with min 2, max 4, CPU target 70%; port-forward to `http://localhost:8080` serves the login/dashboard and the chatbot responds after the model pull [TODO - needs your AWS account].
- ArgoCD `argocd-server` LoadBalancer hostname loads the login page over HTTP, and `admin` with the initial password from `argocd-initial-admin-secret` logs in [TODO - needs your AWS account].
- After cleanup, the `bankapp` namespace and PVCs are gone (or the full stack is destroyed and no EKS/VPC/NAT/EIP remains) [TODO - needs your AWS account].

## Key Learnings

- Managed Kubernetes splits responsibility: AWS owns the multi-AZ control plane and its patching, while you own node groups, add-ons, and workloads.
- EKS module v21 changed argument names (`name`, `addons`, `access_entries`); always read the module version pinned in the config instead of assuming older examples.
- The VPC layout (public/private/intra across 3 AZs) and ELB subnet tags decide where nodes and load balancers live; private nodes still need NAT for egress.
- VPC CNI gives pods real VPC IPs; pod density is limited by ENI/IP slots per instance, not only CPU and memory.
- EBS CSI needs both the add-on and an IRSA role mapped to `kube-system:ebs-csi-controller-sa`; without the IAM wiring, PVCs stay Pending.
- `metrics-server` is a prerequisite for HPA and `kubectl top`, not just an observability nice-to-have.
- Startup dependencies are enforced twice: init containers wait for MySQL/Ollama ports, and probes gate readiness; Ollama's first boot is slow because it pulls TinyLlama.
- The NAT Gateway is billed per hour and per GB; leaving `single_nat_gateway` unset in a 3-AZ VPC silently creates three NAT gateways.
- `pv.yml` in this repo is actually a `gp3` StorageClass, not a static PersistentVolume — dynamic provisioning happens through the EBS CSI driver.
- Between lab days, delete workloads and keep the cluster; `terraform destroy` is the only full stop. Clean up Helm-created load balancers before destroying a VPC.

## Troubleshooting / Gotchas

- `terraform init` rejects the required Terraform version: upstream `provider.tf` needs `>= 1.5.7` (task text says `>= 1.0`). Upgrade Terraform and re-run init [TODO - run on your machine].
- `terraform apply` sits for 15-20 minutes with no output: normal for EKS control-plane creation; do not Ctrl-C. If it fails midway, re-run `terraform apply` instead of deleting partial resources by hand [TODO - needs your AWS account].
- `kubectl` returns `Unauthorized` or connection refused after apply: kubeconfig not updated or wrong AWS identity. Run `aws sts get-caller-identity`, then run the exact command from `terraform output -raw configure_kubectl` [TODO - needs your AWS account].
- PVC stays `Pending`: check that the EBS CSI add-on is Running, the `ebs_csi_irsa` role/OIDC/service-account mapping is correct, `gp3` StorageClass exists, and the pod has been scheduled (WaitForFirstConsumer binds only after scheduling). Use `kubectl describe pvc mysql-pvc -n bankapp` [TODO - needs your AWS account].
- Ollama pod never becomes Ready or BankApp init containers hang: Ollama is still pulling TinyLlama (2-5 min) or a node is low on memory. Check `kubectl describe pod -n bankapp -l app=ollama` and `kubectl logs -n bankapp deploy/ollama` [TODO - needs your AWS account].
- BankApp pod CrashLoops or restarts: check `kubectl logs -n bankapp deploy/bankapp`, confirm MySQL is Ready, and verify `MYSQL_HOST=mysql-service` / `OLLAMA_URL` from `bankapp-config` [TODO - needs your AWS account].
- ArgoCD LoadBalancer hostname stays empty or login URL fails TLS: the NLB is still provisioning or you used `https://`. Wait, check `kubectl get svc -n argocd`, and use `http://` because `server.insecure = true` [TODO - needs your AWS account].
- `terraform destroy` hangs on VPC deletion (`DependencyViolation`): a Helm-created load balancer, ENI, or security group is orphaned outside Terraform. Delete the ArgoCD Application and any extra Helm releases, wait for NLBs to terminate, remove orphaned LBs/SGs, then re-run destroy [TODO - needs your AWS account].
- Unexpected AWS bill: check for 3 NAT gateways (`terraform state list | grep nat_gateway`), idle ArgoCD NLB, and EBS volumes left after PVC deletion; destroy workloads/cluster when done [TODO - needs your AWS account].

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
