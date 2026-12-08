## Day 66 — Provision an EKS Cluster with Terraform Modules

> **Draft.** 5 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Scaffold a `providers.tf`, `vpc.tf`, `eks.tf`, `variables.tf`, `outputs.tf`, `terraform.tfvars` project plus `k8s/nginx-deployment.yaml`.
- Build a 2-AZ VPC with public/private subnets, single NAT, and EKS subnet tags via the registry VPC module.
- Provision EKS `~> 20.0` with a managed node group (`t3.medium`, desired 2) and public endpoint access.
- Connect `kubectl`, deploy 3-replica Nginx with LoadBalancer Service, then delete workloads and `destroy` everything.

![terminal showing `terraform apply` completing with EKS + node-group resources (note the 30+ count)](images/terraform-apply-complete.png)

*Figure 66.1 — terminal showing `terraform apply` completing with EKS + node-group resources (note the 30+ count)*

### Solution

#### Task 1: Project Setup

Why: pinning providers and centralizing inputs makes the EKS stack repeatable across regions.

#### Task 2: Create the VPC with Registry Module

Why: EKS needs load-balancer-ready public subnets and pod/scheduling private subnets across 2 AZs; the module builds IGW, NAT, and route tables correctly. See `vpc.tf` in this folder.

EKS needs both: public subnets host internet-facing LBs and the NAT path; private subnets host nodes so they are not directly exposed. The `kubernetes.io/role/elb` and `internal-elb` tags tell the AWS cloud controller which subnets may receive external vs internal load balancers.

#### Task 3: Create the EKS Cluster with Registry Module

Why: the EKS module creates control plane, IAM roles, SGs, and managed node groups as one versioned unit. See `eks.tf` in this folder.

#### Task 4: Apply and Connect kubectl

Why: `apply` takes 10-15 minutes; outputs plus `update-kubeconfig` bridge Terraform outputs to `kubectl`. See `outputs.tf` in this folder.

If `Unauthorized`, re-run `update-kubeconfig` in the same AWS profile that ran `apply`; the creator identity owns `aws-auth` initially.

![terminal showing `kubectl get nodes` with 2 Ready nodes and `kubectl get pods -A` with kube-system Running](images/kubectl-get-nodes.png)

*Figure 66.2 — terminal showing `kubectl get nodes` with 2 Ready nodes and `kubectl get pods -A` with kube-system Running*

#### Task 5: Deploy a Workload on the Cluster

Why: proves the Terraform-built data plane schedules pods and provisions an AWS LB. See `k8s/nginx-deployment.yaml` in this folder.

#### Task 6: Destroy Everything

Why: EKS + NAT + EIPs bill hourly; LoadBalancers block VPC deletion if left behind.

Verify clean in console: EKS clusters empty, no node EC2 instances, terraweek VPC gone, NAT gateways and Elastic IPs released _pending_.

| Comparison | kind/minikube (Day 50) | Terraform EKS (this day) |
|------------|------------------------|--------------------------|
| Scope | Single laptop cluster, no cloud bill | Full VPC + IAM + control plane + node group (30+ resources) |
| Reproducibility | Manual flags, snowflake per laptop | One codebase recreates dev/staging/prod identically |
| Cost/speed | Free, minutes to start | Billed hourly (EKS + NAT + nodes), 10-15 min apply/destroy |
| Networking | Docker bridge, no LB integration | Public/private subnets, NAT, ELB via subnet tags |

![terminal showing `kubectl get svc nginx-service` with EXTERNAL-IP plus browser showing the Nginx welcome page](images/nginx-loadbalancer.png)

*Figure 66.3 — terminal showing `kubectl get svc nginx-service` with EXTERNAL-IP plus browser showing the Nginx welcome page*

WHY it matters: EKS-via-Terraform is how teams turn a demo cluster into a repeatable platform — same modules, same tags, same node policy in every environment, with one-command teardown to control cost.

### Verification

- `terraform validate` and `terraform fmt -check` pass; `terraform plan` before apply lists 30+ resources including `module.eks` and `module.vpc`.
- After apply, `kubectl get nodes` shows 2 `Ready` nodes and `kubectl get pods -A` shows `kube-system` Running _pending_.
- `kubectl get svc nginx-service` gains an external hostname/IP and the Nginx welcome page loads _pending_.
- `kubectl get deployments/pods/svc` show `nginx-terraweek` with 3 replicas.
- After `kubectl delete -f` plus `terraform destroy`, AWS console shows no EKS cluster, nodes, VPC, NAT, or EIPs _pending_.
- Total created resource count recorded from your `apply` output (compare with plan count).

### Key Learnings

- EKS Terraform stacks compose two registry modules: VPC (network) feeding `vpc_id`/`private_subnets` into EKS (control plane + nodes).
- Nodes go in private subnets with a single NAT for cost; control-plane endpoint stays public for lab access (`cluster_endpoint_public_access = true`).
- Subnet tags `kubernetes.io/role/elb` and `internal-elb` control where the cloud controller places LoadBalancers.
- Managed node groups (`ami_type`, `instance_types`, min/max/desired) replace manual launch templates and ASGs; `t3.medium` is the practical minimum for system pods.
- `aws eks update-kubeconfig` writes the cluster CA/endpoint/token path; IAM creator must match or `aws-auth` denies access.
- Always delete `type: LoadBalancer` Services before `destroy`; otherwise the ELB/ENI pins the VPC and destroy hangs.
- One-command provisioning plus one-command destruction is the production value over kind/minikube: same code creates dev/staging/prod, but cloud resources cost money while local clusters do not.

### Troubleshooting / Gotchas

- `EKS create takes >15 min / timeout`: normal; do not Ctrl-C mid-apply. Fix: wait, then `terraform plan` to resume; check CloudTrail only if it errors _pending_.
- `kubectl Unauthorized / cluster-info fails`: wrong AWS profile or stale kubeconfig. Fix: `aws sts get-caller-identity`, then re-run `aws eks update-kubeconfig --name terraweek-eks --region ap-south-1`.
- `terraform destroy stuck on VPC`: LoadBalancer Service or ENI still exists. Fix: `kubectl delete -f k8s/nginx-deployment.yaml`, wait for ELB deletion in console, re-run `destroy`; check VPC ENIs/SGs manually if still pinned.
- `Unsupported cluster version 1.31`: EKS module/AWS region does not offer that version yet. Fix: set `cluster_version = "1.30"` (or latest in console) in `terraform.tfvars` and re-`plan`.
- `InsufficientInstanceCapacity / t3.medium unavailable in AZ`: capacity constrained. Fix: change `node_instance_type` to `t3.small` for lab or add a second AZ/instance family.
- `NAT Gateway charges surprise`: single NAT still bills hourly plus data. Fix: destroy immediately after screenshots; verify EIPs released since unattached EIPs also bill.

**Code for this day:** [`eks.tf`](code/eks.tf), [`k8s/nginx-deployment.yaml`](code/k8s/nginx-deployment.yaml), [`outputs.tf`](code/outputs.tf), [`providers.tf`](code/providers.tf), [`terraform.tfvars`](code/terraform.tfvars), [`variables.tf`](code/variables.tf), [`vpc.tf`](code/vpc.tf)


---


<a id="day-67-terraweek-capstone-multi-environment-infrastructure-with-workspaces-and-modules"></a>
