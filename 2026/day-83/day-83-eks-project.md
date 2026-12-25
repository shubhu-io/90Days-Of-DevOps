# Day 83 - EKS Project: Production Deployment of AI-BankApp

## Task
- Deploy the full AI-BankApp stack in order (namespace/storage -> config -> MySQL/Ollama -> BankApp/HPA) and wait for readiness.
- Expose the app via Envoy Gateway/Gateway API and validate health, registration, banking flows, and AI chatbot.
- Install kube-prometheus-stack and scrape Spring Boot Actuator via ServiceMonitor.
- Run the full app/data/infra/security validation checklist.
- Tear down workloads, Helm releases, and Terraform infra cleanly and record costs.

## Environment
| Tool | Version / value |
|------|-----------------|
| EKS cluster | `bankapp-eks`, region `us-west-2` [TODO - needs your AWS account] |
| kubectl / helm | as Day 81-82 |
| Envoy Gateway | `oci://docker.io/envoyproxy/gateway-helm v1.4.0` |
| Monitoring chart | `prometheus-community/kube-prometheus-stack`, Grafana `admin/admin123` (lab only) |
| App source | `AI-BankApp-DevOps` branch `feat/gitops`, `k8s/` + `terraform/` |
| Auxiliary file | `code/bankapp-servicemonitor.yaml` in this day folder |

## Solution

### Task 1: Deploy the Complete AI-BankApp Stack
Why: production means every layer is explicit — VPC isolates, EKS schedules, Gateway routes, EBS persists, Prometheus observes.

```text
Internet
  |
AWS NLB (Envoy Gateway)
  |
Gateway bankapp-gateway (80/443) -> HTTPRoute bankapp-route -> Service bankapp-service:8080
  |
EKS cluster bankapp-eks (us-west-2, 3 AZs)
  VPC 10.0.0.0/16: public 10.0.1-3 (LB) / private 10.0.4-6 (nodes) / intra 10.0.7-9 (control ENIs)
  Managed node group 3x t3.medium (min 3 max 5, AL2023)
    ns bankapp: bankapp 2-4 pods (HPA) + mysql 1 pod (EBS 5Gi) + ollama 1 pod (EBS 10Gi) + 3 ClusterIP svcs
    ns monitoring: prometheus + grafana + node-exporter + kube-state-metrics + ServiceMonitor bankapp-monitor
    ns envoy-gateway-system / cert-manager / kube-system (ebs-csi, metrics-server, coredns, vpc-cni)
```

#### Deploy the stack in dependency order
Why: MySQL and Ollama must be Ready before BankApp init containers let the app start.

```bash
kubectl get nodes
# expected: 3 Ready t3.medium [TODO - needs your AWS account]
```

```bash
# if cluster was destroyed, re-provision [TODO - needs your AWS account]
cd AI-BankApp-DevOps/terraform
terraform apply
aws eks update-kubeconfig --name bankapp-eks --region us-west-2
```

```bash
cd AI-BankApp-DevOps

# 1. Namespace and storage
kubectl apply -f k8s/namespace.yml
kubectl apply -f k8s/pv.yml
kubectl apply -f k8s/pvc.yml

# 2. Configuration
kubectl apply -f k8s/configmap.yml
kubectl apply -f k8s/secrets.yml

# 3. Database and AI service
kubectl apply -f k8s/mysql-deployment.yml
kubectl apply -f k8s/service.yml
kubectl apply -f k8s/ollama-deployment.yml

# 4. Wait for dependencies
echo "Waiting for MySQL..."
kubectl wait --for=condition=ready pod -l app=mysql -n bankapp --timeout=120s

echo "Waiting for Ollama (2-5 min model pull)..."
kubectl wait --for=condition=ready pod -l app=ollama -n bankapp --timeout=600s

# 5. Application
kubectl apply -f k8s/bankapp-deployment.yml
kubectl apply -f k8s/hpa.yml

# 6. Wait for BankApp
echo "Waiting for BankApp..."
kubectl wait --for=condition=ready pod -l app=bankapp -n bankapp --timeout=300s
```

```bash
kubectl get all -n bankapp
kubectl get pvc -n bankapp
# expected: mysql 1 pod + 5Gi Bound, ollama 1 pod + 10Gi Bound,
# bankapp 2-4 pods, 3 ClusterIP services [TODO - needs your AWS account]
```

![kubectl get all -n bankapp and kubectl get pvc -n bankapp showing MySQL, Ollama, BankApp pods, services, deployments, HPA 2-4 at 70% CPU, and both PVCs Bound](images/bankapp-fullstack.png)

### Task 2: Set Up Gateway API and Access the App
Why: Gateway is the only production entrypoint; Actuator proves Spring is truly up, not just pods Running.

```bash
helm install envoy-gateway oci://docker.io/envoyproxy/gateway-helm \
  --version v1.4.0 \
  -n envoy-gateway-system --create-namespace \
  --wait 2>/dev/null || echo "Already installed"
kubectl apply -f k8s/gateway.yml
kubectl get gateway -n bankapp -w
# wait for address [TODO - needs your AWS account]
```

```bash
export GATEWAY_IP=$(kubectl get gateway bankapp-gateway -n bankapp -o jsonpath='{.status.addresses[0].value}')
export APP_URL="http://${GATEWAY_IP}.nip.io"
echo "AI-BankApp URL: $APP_URL"
# k8s/gateway.yml matches HTTPRoute hostname <NLB-IP>.nip.io (this lab uses 52.43.73.130.nip.io)

# Health check (Spring Boot Actuator)
curl -s "$APP_URL/actuator/health" | python3 -m json.tool

# Home page status
curl -s -o /dev/null -w "%{http_code}\n" "$APP_URL"
```

Browser flow [TODO - needs your AWS account]: open `$APP_URL`, Register, Login, deposit/withdraw/transfer, ask the AI chatbot a financial question, toggle dark/light mode. Stack used: Spring Boot serves UI, MySQL stores accounts/transactions, Ollama TinyLlama answers chat — all on EKS with EBS + HPA.

![AI-BankApp dashboard in the browser via the Gateway URL with TinyLlama assistant online](images/bankapp-dashboard.png)

![AI chatbot using Ollama TinyLlama on ollama-service answering a financial question grounded in the logged-in user's transactions](images/bankapp-chatbot.png)

### Task 3: Deploy the Monitoring Stack
Why: Actuator already emits JVM/HTTP metrics; ServiceMonitor is the one-line bridge into Prometheus.

```bash
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update

helm install monitoring prometheus-community/kube-prometheus-stack \
  -n monitoring --create-namespace \
  --set grafana.adminPassword=admin123 \
  --set prometheus.prometheusSpec.retention=3d \
  --set prometheus.prometheusSpec.resources.requests.memory=256Mi \
  --set prometheus.prometheusSpec.resources.requests.cpu=100m \
  --wait --timeout 600s
```

```bash
kubectl get pods -n monitoring
kubectl port-forward svc/monitoring-grafana -n monitoring 3000:80
# open http://localhost:3000, login admin / admin123
```

The repo's `bankapp-service` has no metadata labels and its port is unnamed, so the ServiceMonitor selects all Services in `bankapp` and scrapes the BankApp pods directly via `targetPort: 8080` (the only pods exposing that containerPort are BankApp's).

```yaml
# code/bankapp-servicemonitor.yaml (saved in code/ for this day)
apiVersion: monitoring.coreos.com/v1
kind: ServiceMonitor
metadata:
  name: bankapp-monitor
  namespace: monitoring
  labels:
    release: monitoring
spec:
  namespaceSelector:
    matchNames:
      - bankapp
  selector: {}
  endpoints:
    - targetPort: 8080
      path: /actuator/prometheus
      interval: 15s
```

```bash
kubectl apply -f bankapp-servicemonitor.yaml
kubectl port-forward svc/monitoring-kube-prometheus-prometheus -n monitoring 9090:9090
# open http://localhost:9090
```

PromQL for the report:

```promql
# JVM memory usage
jvm_memory_used_bytes{namespace="bankapp"}
```

```promql
# HTTP request rate (5m)
rate(http_server_requests_seconds_count{namespace="bankapp"}[5m])
```

```promql
# HTTP latency p95
histogram_quantile(0.95, rate(http_server_requests_seconds_bucket{namespace="bankapp"}[5m]))
```

Grafana: open **Kubernetes / Compute Resources / Namespace (Pods)** filtered to `bankapp`, then **Pod** view for per-pod CPU/memory, plus **Node Exporter / Nodes** for worker health.

![Grafana dashboard for namespace bankapp showing 4/4 pods running, CPU and memory by pod, request rate, and HTTP p95 latency](images/grafana-bankapp.png)

![Prometheus graph of jvm_memory_used_bytes for namespace bankapp across both BankApp pods, scraped via the ServiceMonitor from /actuator/prometheus](images/promql-jvm.png)

### Task 4: End-to-End Validation Checklist
Why: one script proves app, data, infra, and security instead of claiming "it works".

```bash
# Application layer
kubectl get pods -n bankapp
echo "---"
curl -s "$APP_URL/actuator/health"
echo "---"
kubectl get hpa -n bankapp
echo "---"
curl -s "$APP_URL/actuator/prometheus" | head -10
# [TODO - needs your AWS account]
```

```bash
# Data layer
kubectl exec -n bankapp deploy/mysql -- mysqladmin ping -h localhost -uroot -pTest@123
echo "---"
kubectl get pvc -n bankapp
echo "---"
kubectl exec -n bankapp deploy/ollama -- ollama list
# expected: ping alive, PVCs Bound, tinyllama model listed [TODO - needs your AWS account]
```

```bash
# Infrastructure layer
kubectl get nodes
kubectl top nodes
echo "---"
kubectl get gateway -n bankapp
echo "---"
kubectl get pods -n monitoring | head -5
# [TODO - needs your AWS account]
```

```bash
# Security layer
kubectl exec -n bankapp deploy/bankapp -- whoami
# expected: non-root devsecops/app user, not root

kubectl get secret bankapp-secret -n bankapp -o yaml | grep -c "MYSQL_ROOT_PASSWORD"
# expected: 1 — key stored only in Secret data, not plaintext env in Deployment
```

![Terminal running the four-layer validation: /actuator/health UP, MySQL ping alive, ollama list showing tinyllama, kubectl top nodes, and HPA 2-4 at 70% CPU](images/validation-checklist.png)

### Task 5: Reflect on the Full EKS Journey

Day mapping: Day 81 provisioned VPC/EKS/kubectl + manual deploy; Day 82 added Gateway/Envoy/TLS/EBS/session persistence; Day 83 assembled app+DB+AI+networking+observability into one validated production deploy. Production extras still missing: Route 53 + ExternalDNS, NetworkPolicies, PodDisruptionBudgets, External Secrets Operator, MySQL dumps to S3, Loki logs (Day 75), dev+prod clusters.

### Task 6: Complete Teardown
Why: EKS + NAT + NLB + EBS bill hourly; Kubernetes LBs/volumes must go before Terraform or they orphan.

```bash
# Delete monitoring
helm uninstall monitoring -n monitoring

# Delete Gateway resources (releases the NLB)
kubectl delete -f k8s/gateway.yml 2>/dev/null

# Delete the BankApp stack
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

# Delete Envoy Gateway
helm uninstall envoy-gateway -n envoy-gateway-system 2>/dev/null

# Delete cert-manager
helm uninstall cert-manager -n cert-manager 2>/dev/null

# Delete namespaces
kubectl delete namespace monitoring envoy-gateway-system cert-manager 2>/dev/null
```

```bash
# Check for lingering load balancers
kubectl get svc -A | grep LoadBalancer

# Check for lingering PVCs
kubectl get pvc -A
# both must be empty before terraform destroy [TODO - needs your AWS account]
```

```bash
cd terraform
terraform destroy
# 10-15 min: deletes EKS, nodes, ArgoCD release, VPC/subnets/NAT/IGW, IAM [TODO - needs your AWS account]
```

Console check [TODO - needs your AWS account]: in `us-west-2`, EKS has 0 clusters, EC2 has 0 instances/load balancers/EBS volumes, VPC `bankapp-eks` (plus its 9 subnets, IGW, and 3 NAT Gateways) is gone, and CloudFormation has 0 lingering stacks. Check Billing Dashboard; charges stop within the hour.

![AWS Console in us-west-2 after terraform destroy showing 0 EKS clusters, 0 VPCs, 0 EC2 instances, 0 load balancers, 0 EBS volumes, and 0 CloudFormation stacks](images/teardown-clean.png)

Cost report (3-day lab, 3x t3.medium, approximate): ~$30-35 total for 72h depending on uptime and data transfer — control plane ~$0.10/hr, 3x nodes ~$0.042/hr each, 3 NAT Gateways ~$0.045/hr each + transfer, EBS 15Gi ~$1.50/mo, NLB(s) (Envoy Gateway + ArgoCD) ~$0.025/hr each. Tearing down overnight is the biggest saver.

Illustrative healthy output (run on your machine):

```text
# kubectl get all -n bankapp (example)
NAME                             READY   STATUS    RESTARTS
pod/mysql-xxx                    1/1     Running   0
pod/ollama-xxx                   1/1     Running   0
pod/bankapp-xxx / bankapp-yyy    1/1     Running   0
svc/mysql-service    ClusterIP   3306/TCP
svc/ollama-service   ClusterIP   11434/TCP
svc/bankapp-service  ClusterIP   8080/TCP
hpa/bankapp-hpa      2-4 replicas, 70% CPU target
```

WHY it matters: this is the "production snapshot" interviewers ask for — ordered deploy, Gateway front door, EBS durability, HPA headroom, Actuator metrics, and a clean bill. Days 84-86 hand this exact stack to ArgoCD instead of `kubectl apply`.

## Commands Used
```bash
kubectl get nodes
terraform apply; aws eks update-kubeconfig --name bankapp-eks --region us-west-2
kubectl apply -f k8s/namespace.yml; kubectl apply -f k8s/pv.yml; kubectl apply -f k8s/pvc.yml
kubectl apply -f k8s/configmap.yml; kubectl apply -f k8s/secrets.yml
kubectl apply -f k8s/mysql-deployment.yml; kubectl apply -f k8s/service.yml; kubectl apply -f k8s/ollama-deployment.yml
kubectl wait --for=condition=ready pod -l app=mysql -n bankapp --timeout=120s
kubectl wait --for=condition=ready pod -l app=ollama -n bankapp --timeout=600s
kubectl apply -f k8s/bankapp-deployment.yml; kubectl apply -f k8s/hpa.yml
kubectl wait --for=condition=ready pod -l app=bankapp -n bankapp --timeout=300s
kubectl get all -n bankapp; kubectl get pvc -n bankapp
helm install envoy-gateway oci://docker.io/envoyproxy/gateway-helm --version v1.4.0 -n envoy-gateway-system --create-namespace --wait
kubectl apply -f k8s/gateway.yml; kubectl get gateway -n bankapp -w
export GATEWAY_IP=$(kubectl get gateway bankapp-gateway -n bankapp -o jsonpath='{.status.addresses[0].value}'); export APP_URL="http://${GATEWAY_IP}.nip.io"
curl -s "$APP_URL/actuator/health" | python3 -m json.tool
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts; helm repo update
helm install monitoring prometheus-community/kube-prometheus-stack -n monitoring --create-namespace --set grafana.adminPassword=admin123 --wait --timeout 600s
kubectl apply -f bankapp-servicemonitor.yaml
kubectl port-forward svc/monitoring-grafana -n monitoring 3000:80
kubectl port-forward svc/monitoring-kube-prometheus-prometheus -n monitoring 9090:9090
kubectl exec -n bankapp deploy/mysql -- mysqladmin ping -h localhost -uroot -pTest@123
kubectl exec -n bankapp deploy/ollama -- ollama list
kubectl get hpa -n bankapp; kubectl top nodes
kubectl exec -n bankapp deploy/bankapp -- whoami
helm uninstall monitoring -n monitoring
kubectl delete -f k8s/gateway.yml; kubectl delete -f k8s/hpa.yml; kubectl delete -f k8s/bankapp-deployment.yml
terraform destroy
```

## Verification
- `kubectl get all -n bankapp` shows MySQL 1/1, Ollama 1/1, BankApp 2/2 currently (HPA range 2-4 at 70% CPU), 3 services, HPA active [TODO - needs your AWS account].
- `curl $APP_URL/actuator/health` returns `{"status":"UP"}` and home page returns 200 [TODO - needs your AWS account].
- `kubectl exec deploy/ollama -- ollama list` shows `tinyllama:latest`; MySQL ping succeeds; both PVCs Bound [TODO - needs your AWS account].
- `kubectl get gateway -n bankapp` has an address; Grafana `http://localhost:3000` and Prometheus `:9090` answer with `jvm_memory_used_bytes{namespace="bankapp"}` series [TODO - needs your AWS account].
- Security: `whoami` in bankapp pod is non-root; secret key present only in Secret object [TODO - needs your AWS account].
- Post-teardown: no EKS clusters, EC2 instances, LBs, EBS volumes, or `bankapp-eks` VPC remain [TODO - needs your AWS account].

## Key Learnings
- Order matters: namespace/storage -> config -> stateful deps -> app; `kubectl wait` makes it scriptable.
- Gateway + NLB is the production front door; port-forward is only for dev/debug.
- Spring Actuator + Micrometer is free observability — expose `/actuator/prometheus` and Prometheus does the rest.
- ServiceMonitor decouples scraping from app code via namespace/label selectors; when the repo Service has no metadata labels or named ports, `selector: {}` + `targetPort: 8080` still targets the BankApp pods.
- HPA (2-4, CPU) plus `kubectl top` closes the loop between load and capacity; Ollama sizes the nodes.
- Validation must cover four layers: app response, data durability, infra health, security posture.
- Teardown order (workloads -> LBs/PVCs -> `terraform destroy`) prevents orphaned AWS bills.
- Three-day takeaway: Terraform builds it, Gateway routes it, EBS keeps it, ArgoCD (next) will own it.

## Troubleshooting / Gotchas
- Ollama never Ready: TinyLlama pull takes 2-5 min or node OOMs (needs 2Gi). Check `kubectl logs -n bankapp -l app=ollama` and `kubectl top nodes`.
- `kubectl wait` times out on BankApp: MySQL/Ollama not Ready blocks init containers. Describe init status before restarting the app.
- ServiceMonitor finds no targets: `release: monitoring` label missing (Prometheus ignores the ServiceMonitor), selector doesn't match a labelled Service, or endpoint uses a port name for an unnamed Service port. The repo Service has no metadata labels or port names, so `code/bankapp-servicemonitor.yaml` uses `selector: {}` + `targetPort: 8080`. Check Prometheus Targets page.
- Grafana/Prometheus port-forward dies: service names differ by chart version (`monitoring-grafana` vs other). List with `kubectl get svc -n monitoring` first.
- `terraform destroy` hangs/fails: NLB or EBS still owned by Kubernetes. Delete gateway/PVCs first, remove orphans in console, retry destroy.
- Bill still rising after destroy: NAT GW, EBS, or LB orphaned. Verify EC2/VPC consoles and Billing Dashboard explicitly.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
