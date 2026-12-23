## Day 81 — Introduction to Amazon EKS with Terraform

**Task**

- Explain managed Kubernetes (control plane vs data plane), EKS node group types, VPC networking, and IAM/IRSA integration.
- Study the AI-BankApp `terraform/` files (`provider.tf`, `variables.tf`, `terraform.tfvars`, `vpc.tf`, `eks.tf`, `argocd.tf`, `outputs.tf`) and draw the VPC-to-pods architecture.
- Provision the `bankapp-eks` cluster (Kubernetes 1.35, 3x `t3.medium`, 6 add-ons, ArgoCD) with Terraform and connect `kubectl`.
- Deploy the AI-BankApp raw `k8s/` manifests manually to validate gp3 EBS storage, startup order, and HPA; access the app with port-forward.
- Document the EKS cost breakdown, the NAT Gateway cost driver, and the keep-cluster vs destroy strategy for Days 82-83.

### Solution

#### Task 1: Understand EKS Architecture

Why: Kind runs the control plane and nodes as containers on your laptop; EKS splits ownership so AWS operates the control plane while you own the data plane and workloads.

- Managed Kubernetes: AWS runs the multi-AZ control plane (API server, etcd, scheduler, controller manager) with patching and upgrades; you run the data plane (worker nodes), add-ons, storage, and workloads.
- Node group types: Managed Node Groups (AWS provisions/updates EC2 nodes; used here as `bankapp-ng` with AL2023), self-managed nodes (you own ASG/AMI), and Fargate profiles (serverless pods, no nodes).
- VPC layout: 3 AZs with public subnets (10.0.1-3.0/24, tagged `kubernetes.io/role/elb`), private subnets (10.0.4-6.0/24, worker nodes, tagged `internal-elb`), and intra subnets (10.0.7-9.0/24, control-plane ENIs, no internet route). NAT provides private-subnet egress; control plane has public + private endpoint access.
- IAM integration: cluster role for the control plane, node role for kubelet, and IRSA / EKS Pod Identity for per-pod AWS permissions. EBS CSI uses an IRSA role bound to `kube-system:ebs-csi-controller-sa` through the cluster OIDC provider.
- Add-ons in `eks.tf` (`most_recent = true`): `coredns` (DNS), `kube-proxy` (Service routing), `vpc-cni` (VPC IPs per pod; `before_compute = true`), `eks-pod-identity-agent` (Pod Identity; `before_compute = true`), `aws-ebs-csi-driver` (EBS volumes with IRSA role ARN), `metrics-server` (`kubectl top` and HPA).
- `t3.medium` (2 vCPU, 4 GiB) fits roughly 17 pods; Ollama alone requests 2 GiB and limits to 2.5 GiB.

#### Task 2: Study the AI-BankApp Terraform Configuration

Why: each file maps to one infrastructure layer; reading before `apply` catches version pins and cost traps (like 3 NAT gateways) before spending money.

| File | What it provisions |
|------|--------------------|
| `provider.tf` | Terraform `>= 1.5.7`; AWS provider `~> 6.0`; Helm provider `~> 2.17` wired to EKS endpoint/CA with `aws eks get-token` exec auth; locals for region, name, `10.0.0.0/16`, subnet CIDRs, tags; availability-zone data source sliced to 3 AZs |
| `variables.tf` / `terraform.tfvars` | Defaults: `us-west-2`, cluster `bankapp-eks`, K8s `1.35`, `t3.medium`, desired/min `3`, max `5` |
| `vpc.tf` | `terraform-aws-modules/vpc/aws ~> 6.0`: 3 AZs, public/private/intra subnets (9 total), `enable_nat_gateway = true`, ELB and internal-ELB subnet tags |
| `eks.tf` | `terraform-aws-modules/eks/aws ~> 21.0`: cluster `bankapp-eks`, K8s from var, public+private endpoint, creator admin via access entries, 6 add-ons, node group `bankapp-ng` (3x `t3.medium`, min 3 max 5, AL2023), plus `ebs_csi_irsa` IAM role module (`~> 5.0`) |
| `argocd.tf` | `helm_release.argocd`: `argo-cd` chart, namespace `argocd`, `create_namespace = true`, Service `LoadBalancer`, `server.insecure = true`, `depends_on = [module.eks]` |
| `outputs.tf` | Cluster/network outputs (certificate authority marked sensitive) plus helper commands `configure_kubectl` and `argocd_initial_password` |

- VPC module default creates one NAT Gateway per AZ because `single_nat_gateway` is unset — 3 NAT Gateways for this 3-AZ VPC.
- EKS module v21 uses `name` (not `cluster_name`) and `access_entries` for cluster-admin access; EBS CSI gets `module.ebs_csi_irsa.iam_role_arn`.
- `argocd` is installed after `module.eks`; `server.insecure = true` means the login URL is `http://<NLB-hostname>`.
- `outputs.tf` prints `aws eks update-kubeconfig --name bankapp-eks --region us-west-2` and the ArgoCD initial-password `kubectl` command.

#### Task 3: Provision the EKS Cluster

Why: `terraform plan` is the last cheap review before creating roughly $7/day of hourly-billed infrastructure.

```bash
cd terraform
terraform init
terraform plan
terraform apply      # ~15-20 minutes
terraform output
```

The plan covers the VPC with 9 subnets/IGW/NAT gateways, EKS cluster, node group `bankapp-ng`, 6 add-ons, IAM roles/policies including EBS CSI IRSA, and the ArgoCD Helm release. If apply is interrupted, re-run `terraform apply` rather than deleting partial resources by hand.

#### Task 4: Connect to Your Cluster

Why: kubeconfig proves API access; node/add-on checks prove the data plane is healthy before deploying applications.

```bash
aws eks update-kubeconfig --name bankapp-eks --region us-west-2
kubectl config current-context
kubectl cluster-info
kubectl get nodes -L topology.kubernetes.io/zone -L node.kubernetes.io/instance-type
kubectl top nodes
```

![`kubectl get nodes` showing 3 Ready `t3.medium` nodes across `us-west-2a/b/c`.](images/eks-nodes.png)

*Figure 81.1 — `kubectl get nodes` showing 3 Ready `t3.medium` nodes across `us-west-2a/b/c`.*

```bash
kubectl get pods -n kube-system
kubectl get daemonsets,deployments -n kube-system
kubectl get pods -n kube-system -l app.kubernetes.io/name=aws-ebs-csi-driver
```

![`kubectl get pods -n kube-system` showing all six EKS add-ons Running.](images/kubesystem-pods.png)

*Figure 81.2 — `kubectl get pods -n kube-system` showing all six EKS add-ons Running.*

```bash
kubectl get pods -n argocd
kubectl get svc -n argocd
kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}" | base64 -d; echo
kubectl get svc -n argocd argocd-server -o jsonpath='{.status.loadBalancer.ingress[0].hostname}'; echo
```

Open `http://<argocd-server-hostname>` and log in with `admin` and the password above; the Application manifest is not applied until Day 84. If the hostname is empty, wait for the NLB to finish provisioning.

![ArgoCD login page at the `us-west-2` LoadBalancer hostname.](images/argocd-login.png)

*Figure 81.3 — ArgoCD login page at the `us-west-2` LoadBalancer hostname.*

#### Task 5: Deploy the AI-BankApp Manually (Before ArgoCD)

Why: manual `k8s/` deployment validates EBS dynamic provisioning, startup order, and HPA before GitOps automates it.

```bash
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

- `pv.yml` is actually the `gp3` StorageClass (`ebs.csi.aws.com`, `WaitForFirstConsumer`, expansion enabled, not default); `pvc.yml` requests 5Gi `mysql-pvc` and 10Gi `ollama-pvc`.
- `mysql-deployment.yml`: `mysql:8.0`, Recreate, `mysqladmin ping` probes, requests 256Mi/250m, limits 512Mi/500m.
- `ollama-deployment.yml`: `ollama/ollama:latest`, Recreate, `postStart` pulls `tinyllama`, readiness requires it in `ollama list`, requests 2Gi/900m, limits 2.5Gi/1500m.
- `bankapp-deployment.yml`: image `trainwithshubham/ai-bankapp-eks:1c7cb0e`, raw `replicas: 4`, init containers wait for `mysql-service:3306` and `ollama-service:11434`, `/actuator/health` probes, env from ConfigMap and Secret (placeholder `Test@123` credentials — lab only).
- `hpa.yml`: `autoscaling/v2`, min 2 / max 4 replicas, 70% CPU target, 30s scale-up window, 300s scale-down window.
- Startup order: MySQL healthy in 15-30s; Ollama pulls TinyLlama in 2-5 min; BankApp starts 30-60s after dependency ports open.

```bash
kubectl get pvc -n bankapp
kubectl get pv
kubectl get storageclass
```

![`kubectl get pvc -n bankapp` showing `mysql-pvc` 5Gi and `ollama-pvc` 10Gi Bound to gp3 EBS volumes.](images/eks-pvc-bound.png)

*Figure 81.4 — `kubectl get pvc -n bankapp` showing `mysql-pvc` 5Gi and `ollama-pvc` 10Gi Bound to gp3 EBS volumes.*

```bash
kubectl port-forward svc/bankapp-service -n bankapp 8080:8080
kubectl get hpa -n bankapp
kubectl get pods -n bankapp
```

![AI-BankApp dashboard via `kubectl port-forward` on EKS showing Ollama assistant online.](images/bankapp-eks-app.png)

*Figure 81.5 — AI-BankApp dashboard via `kubectl port-forward` on EKS showing Ollama assistant online.*

#### Task 6: Understand EKS Costs and Clean Up Strategy

Why: EKS bills hourly even idle; deleting workloads while keeping the cluster bridges Days 82-83 without paying for idle app capacity.

| Component | Approximate cost |
|-----------|------------------|
| EKS control plane | $0.10/hr (~$73/month) |
| 3x `t3.medium` nodes | ~$0.0416/hr each (~$91/month) |
| NAT Gateway | Task estimate: ~$0.045/hr + data transfer (~$33/month) |
| EBS volumes (15Gi total) | ~$1.20-1.50/month |
| ArgoCD LoadBalancer (NLB) | ~$0.0225/hr + LCU (~$16-18/month) |
| **Total (task estimate)** | **~$220/month (~$7/day)** |

NAT Gateway is billed per hour **and** per GB processed; all private-subnet egress (image pulls, TinyLlama download, patches) flows through it. Because `vpc.tf` does not set `single_nat_gateway = true`, the module creates 3 NAT Gateways (~$98/month before data transfer), bringing the realistic total closer to ~$280/month (~$9/day). Add `single_nat_gateway = true` only if single-AZ egress is acceptable.

Keep the cluster for Days 82-83 and delete only the workload:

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

Full teardown after Day 83:

```bash
cd terraform
terraform destroy
```

Cleanup order matters for later days: Helm-installed components can create load balancers outside Terraform state. Delete the ArgoCD Application and uninstall extra Helm releases (Envoy Gateway, cert-manager, Prometheus) before destroy; if VPC deletion hangs with `DependencyViolation`, remove orphaned LBs/security groups and re-run destroy.

### Verification

- `terraform init` and `terraform plan` succeed; the plan lists 1 VPC with 9 subnets, EKS cluster, node group `bankapp-ng`, 6 add-ons, IAM roles including EBS CSI IRSA, and the ArgoCD Helm release.
- `kubectl get nodes -L topology.kubernetes.io/zone -L node.kubernetes.io/instance-type` shows 3 Ready `t3.medium` nodes across 3 AZs.
- `kubectl get pods -n kube-system` shows coredns, vpc-cni (`aws-node`), kube-proxy, ebs-csi, pod-identity-agent, and metrics-server Running; `kubectl top nodes` returns metrics.
- `kubectl get pvc -n bankapp` shows `mysql-pvc` 5Gi and `ollama-pvc` 10Gi Bound to `gp3`; `kubectl get pv` shows EBS-backed PVs.
- `kubectl get hpa -n bankapp` shows `bankapp-hpa` min 2 / max 4 at 70% CPU; port-forward `http://localhost:8080` serves login/dashboard and the chatbot responds.
- ArgoCD `argocd-server` LoadBalancer hostname loads the login page over HTTP; `admin` plus the initial-admin-secret password logs in.
- After cleanup, the workload namespace/PVCs are gone, or full teardown leaves no EKS/VPC/NAT/EIP resources.

### Key Learnings

- Managed Kubernetes splits control plane (AWS) from data plane (you); EKS handles multi-AZ control-plane availability and patching.
- EKS module v21 uses `name`, `addons`, and `access_entries`; read the pinned module version before copying older examples.
- VPC subnet tiers, ELB tags, and AZ spread decide where nodes and load balancers land.
- VPC CNI assigns real VPC IPs to pods; pod density is limited by ENI/IP slots per instance.
- EBS CSI requires both the add-on and an IRSA role mapped to `kube-system:ebs-csi-controller-sa`; missing IRSA leaves PVCs Pending.
- `metrics-server` powers both `kubectl top` and HPA.
- Startup order is code: init containers wait for MySQL/Ollama ports, and probes gate readiness; first Ollama boot pulls TinyLlama for 2-5 minutes.
- NAT Gateway costs per hour and per GB; leaving `single_nat_gateway` unset creates three NAT Gateways in this 3-AZ VPC.
- `pv.yml` is a StorageClass, not a static PV; EBS volumes are dynamically provisioned by the CSI driver.
- Delete workloads between lab days and keep the cluster; `terraform destroy` is the only full stop. Clean up Helm-created LBs before destroying the VPC.

### Troubleshooting / Gotchas

- `terraform init` rejects Terraform version: `provider.tf` requires `>= 1.5.7`, stricter than the task's `>= 1.0`. Upgrade Terraform and re-run init.
- `terraform apply` takes 15-20 minutes: normal for EKS; do not Ctrl-C. Re-run apply if it fails midway instead of deleting partial resources.
- `kubectl` says `Unauthorized` or connection refused: kubeconfig stale or wrong AWS identity. Run `aws sts get-caller-identity`, then re-run `terraform output -raw configure_kubectl`.
- PVC stays Pending: check EBS CSI pods, the `ebs_csi_irsa` OIDC/service-account mapping, `gp3` StorageClass, and whether the pod has been scheduled (WaitForFirstConsumer).
- Ollama not Ready / BankApp init containers stuck: model pull still running or node memory pressure. Check `kubectl describe pod -n bankapp -l app=ollama` and `kubectl logs -n bankapp deploy/ollama`.
- BankApp CrashLoop: check `kubectl logs -n bankapp deploy/bankapp`, MySQL readiness, and `bankapp-config` service names.
- ArgoCD hostname empty or TLS error: NLB still provisioning, or `https://` used despite `server.insecure = true`. Use `http://`; check `kubectl get svc -n argocd`.
- `terraform destroy` stuck on VPC: orphaned Helm-created LB/ENI/SG. Delete ArgoCD Application and extra Helm releases, wait for NLB termination, remove orphaned LBs/SGs, re-run destroy.
- Surprise bill: 3 NAT Gateways (check `terraform state list | grep nat_gateway`), idle ArgoCD NLB, and EBS volumes left behind; destroy workloads/cluster when done.

**Code for this day:** [`k8s/bankapp-deployment.yml`](code/k8s/bankapp-deployment.yml), [`k8s/configmap.yml`](code/k8s/configmap.yml), [`k8s/hpa.yml`](code/k8s/hpa.yml), [`k8s/mysql-deployment.yml`](code/k8s/mysql-deployment.yml), [`k8s/namespace.yml`](code/k8s/namespace.yml), [`k8s/ollama-deployment.yml`](code/k8s/ollama-deployment.yml), [`k8s/pv.yml`](code/k8s/pv.yml), [`k8s/pvc.yml`](code/k8s/pvc.yml), [`k8s/secrets.yml`](code/k8s/secrets.yml), [`k8s/service.yml`](code/k8s/service.yml), [`terraform/argocd.tf`](code/terraform/argocd.tf), [`terraform/eks.tf`](code/terraform/eks.tf), [`terraform/outputs.tf`](code/terraform/outputs.tf), [`terraform/provider.tf`](code/terraform/provider.tf), [`terraform/terraform.tfvars`](code/terraform/terraform.tfvars), [`terraform/variables.tf`](code/terraform/variables.tf), [`terraform/vpc.tf`](code/terraform/vpc.tf)


---


<a id="day-82-eks-networking-with-gateway-api-and-persistent-storage"></a>
