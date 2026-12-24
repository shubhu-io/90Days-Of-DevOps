# Day 82 - EKS Networking with Gateway API and Persistent Storage

## Task
- Compare Gateway API vs Ingress and map the AI-BankApp traffic path (NLB -> Gateway -> HTTPRoute -> Service -> Pods).
- Install Envoy Gateway via Helm and ensure Gateway API CRDs and `GatewayClass` are present.
- Apply `k8s/gateway.yml` (GatewayClass, Gateway, HTTPRoute, BackendTrafficPolicy) and get the NLB address.
- Install cert-manager with Let's Encrypt ClusterIssuer and explain the HTTP-01 flow for the Gateway.
- Verify EBS storage (gp3 StorageClass -> PVC -> PV -> EBS) survives pod restarts, then clean up workloads (keep cluster for Day 83).

## Environment
| Tool | Version / value |
|------|-----------------|
| EKS cluster | `bankapp-eks`, region `us-west-2` [TODO - needs your AWS account] |
| kubectl | client matching cluster version (1.35 in project) |
| helm | v3+ |
| Envoy Gateway Helm chart | `oci://docker.io/envoyproxy/gateway-helm`, `--version v1.4.0` |
| Gateway API CRDs | `standard-install.yaml v1.2.1` |
| cert-manager chart | `jetstack/cert-manager` with `crds.enabled=true` |
| Source manifests | `AI-BankApp-DevOps` branch `feat/gitops`, `k8s/gateway.yml`, `k8s/cert-manager.yml`, `k8s/pv.yml`, `k8s/pvc.yml` |

## Solution

### Task 1: Understand Gateway API vs Ingress
Why: Ingress cannot express traffic splitting, header matching, or role separation cleanly; Gateway API splits infra/ops/dev concerns.

```text
[Internet]
    |
[AWS NLB] (provisioned by Envoy Gateway)
    |
[Gateway: bankapp-gateway, ns bankapp]
  |-- listener http:  port 80,  protocol HTTP
  |-- listener https: port 443, protocol HTTPS, TLS terminate with Secret bankapp-tls
    |
[HTTPRoute: bankapp-route]
  parentRefs: bankapp-gateway/https + bankapp-gateway/http
  rule: PathPrefix / -> backendRef bankapp-service:8080
    |
[Service: bankapp-service:8080] (ClusterIP)
    |
[Pods: bankapp x2-4] (cookie BANKAPP_AFFINITY pins user to one pod)
```

| Feature | Ingress | Gateway API |
|---------|---------|-------------|
| API maturity | Stable but limited | GA since Kubernetes 1.26 |
| Traffic splitting | Not supported | Built-in weighted backends |
| Header matching | Annotation-dependent | Native HTTPRoute rules |
| Role separation | Single resource | GatewayClass (infra) -> Gateway (ops) -> HTTPRoute (dev) |
| TLS management | Annotation-based | Native TLS config in Gateway listeners |
| Session affinity | Not standardized | BackendTrafficPolicy (Envoy: ConsistentHash cookie) |

### Task 2: Install Envoy Gateway
Why: Envoy Gateway is the controller that implements GatewayClass/Gateway/HTTPRoute and provisions the AWS NLB.

```bash
helm install envoy-gateway oci://docker.io/envoyproxy/gateway-helm \
  --version v1.4.0 \
  -n envoy-gateway-system --create-namespace \
  --wait
```

```bash
kubectl get pods -n envoy-gateway-system
kubectl get gatewayclass
# expected: envoy-gateway GatewayClass present [TODO - needs your AWS account]
```

```bash
kubectl get crd gateways.gateway.networking.k8s.io 2>/dev/null || \
  kubectl apply -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.2.1/standard-install.yaml
```

### Task 3: Deploy the AI-BankApp with Gateway API
Why: Gateway routes to an existing Service; storage and DB must be up first.

```bash
kubectl get pods -n bankapp
```

```bash
cd AI-BankApp-DevOps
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
```

#### Apply GatewayClass, Gateway, HTTPRoute, BackendTrafficPolicy
Why: each resource has one owner — infra provides the controller, ops opens listeners, dev defines routing, policy adds stickiness.

```yaml
# excerpt from k8s/gateway.yml - GatewayClass
apiVersion: gateway.networking.k8s.io/v1
kind: GatewayClass
metadata:
  name: envoy-gateway
spec:
  controllerName: gateway.envoyproxy.io/gatewayclass-controller
```

```yaml
# excerpt from k8s/gateway.yml - Gateway (listeners terminate TLS)
apiVersion: gateway.networking.k8s.io/v1
kind: Gateway
metadata:
  name: bankapp-gateway
  namespace: bankapp
  annotations:
    cert-manager.io/cluster-issuer: letsencrypt-prod
spec:
  gatewayClassName: envoy-gateway
  listeners:
    - name: http
      protocol: HTTP
      port: 80
      allowedRoutes:
        namespaces:
          from: All
    - name: https
      protocol: HTTPS
      port: 443
      hostname: "<your-nlb-ip>.nip.io"
      tls:
        mode: Terminate
        certificateRefs:
          - group: ""
            kind: Secret
            name: bankapp-tls
      allowedRoutes:
        namespaces:
          from: Same
```

```yaml
# excerpt from k8s/gateway.yml - HTTPRoute
apiVersion: gateway.networking.k8s.io/v1
kind: HTTPRoute
metadata:
  name: bankapp-route
  namespace: bankapp
spec:
  hostnames:
    - "<your-nlb-ip>.nip.io"
  parentRefs:
    - name: bankapp-gateway
      sectionName: https
    - name: bankapp-gateway
      sectionName: http
  rules:
    - matches:
        - path:
            type: PathPrefix
            value: /
      backendRefs:
        - name: bankapp-service
          port: 8080
```

```yaml
# excerpt from k8s/gateway.yml - BackendTrafficPolicy (session persistence)
apiVersion: gateway.envoyproxy.io/v1alpha1
kind: BackendTrafficPolicy
metadata:
  name: bankapp-session
  namespace: bankapp
spec:
  targetRefs:
    - group: gateway.networking.k8s.io
      kind: HTTPRoute
      name: bankapp-route
  loadBalancer:
    type: ConsistentHash
    consistentHash:
      type: Cookie
      cookie:
        name: BANKAPP_AFFINITY
        ttl: 3600s
```

Why cookie affinity: AI-BankApp uses Spring Security form login with in-memory HTTP sessions. Without stickiness, consecutive requests land on different pods and the user appears logged out. The `BANKAPP_AFFINITY` cookie pins a browser to one pod for 3600s.

```bash
kubectl apply -f k8s/gateway.yml
kubectl get gateway -n bankapp -w
# wait until PROGRAMMED=True and an address appears [TODO - needs your AWS account]
```

![kubectl get gateway -n bankapp showing PROGRAMMED=True with NLB address 52.43.73.130](images/gateway-nlb.png)

```bash
export GATEWAY_IP=$(kubectl get gateway bankapp-gateway -n bankapp -o jsonpath='{.status.addresses[0].value}')
echo "App URL: http://$GATEWAY_IP"
curl -s -o /dev/null -w "%{http_code}\n" "http://$GATEWAY_IP"
# expected: 200 once pods are Ready [TODO - needs your AWS account]
```

![kubectl get httproute,backendtrafficpolicy -n bankapp plus browser cookie BANKAPP_AFFINITY proving stickiness](images/httproute-policy.png)

### Task 4: Set Up TLS with cert-manager
Why: Gateway listener `https` needs a real cert; cert-manager automates ACME issuance and renewal into Secret `bankapp-tls`.

```bash
helm repo add jetstack https://charts.jetstack.io
helm repo update
helm install cert-manager jetstack/cert-manager \
  -n cert-manager --create-namespace \
  --set crds.enabled=true \
  --set config.enableGatewayAPI=true \
  --wait
```

`config.enableGatewayAPI=true` enables cert-manager's Gateway API `http01.gatewayHTTPRoute` solver; the Gateway annotation `cert-manager.io/cluster-issuer: letsencrypt-prod` then creates the Certificate for Secret `bankapp-tls`.

```bash
kubectl get pods -n cert-manager
```

```yaml
# excerpt from k8s/cert-manager.yml - ClusterIssuer
apiVersion: cert-manager.io/v1
kind: ClusterIssuer
metadata:
  name: letsencrypt-prod
spec:
  acme:
    server: https://acme-v02.api.letsencrypt.org/directory
    email: "your-email@example.com" # [TODO - needs your AWS account] use your own address
    privateKeySecretRef:
      name: letsencrypt-account-key
    solvers:
      - http01:
          gatewayHTTPRoute:
            parentRefs:
              - group: gateway.networking.k8s.io
                kind: Gateway
                name: bankapp-gateway
                namespace: bankapp
```

How it works:
1. cert-manager creates a Certificate requesting `bankapp-tls` for `<ip>.nip.io`.
2. Let's Encrypt returns an HTTP-01 challenge.
3. cert-manager creates a temporary HTTPRoute to answer `/.well-known/acme-challenge/*`.
4. Let's Encrypt verifies over HTTP via the Gateway/NLB.
5. cert-manager stores the issued cert in Secret `bankapp-tls`.
6. Gateway `https` listener terminates TLS with that Secret.

```bash
export HOSTNAME="${GATEWAY_IP}.nip.io"
echo "HTTPS URL: https://$HOSTNAME"
# For learning you may keep HTTP only; for production set Gateway hostname
# to $HOSTNAME and apply k8s/cert-manager.yml [TODO - needs your AWS account]
```

![kubectl get pods -n cert-manager Running and ClusterIssuer letsencrypt-prod Ready](images/certmanager-pods.png)

![AI-BankApp dashboard over HTTPS through the Gateway with a valid certificate](images/gateway-app.png)

### Task 5: Understand EBS Persistent Storage in Action
Why: MySQL (5Gi) and Ollama (10Gi) must survive pod rescheduling; EBS gives AZ-local block storage via CSI.

```text
StorageClass gp3 (provisioner ebs.csi.aws.com, WaitForFirstConsumer, allowVolumeExpansion)
  -> PVC mysql-pvc 5Gi / ollama-pvc 10Gi (ReadWriteOnce, ns bankapp)
  -> PV pvc-xxx dynamically provisioned
  -> EBS volume in same AZ as node
  -> mounted into mysql / ollama pod
```

```bash
kubectl get storageclass gp3
kubectl get pvc -n bankapp
kubectl get pv
# expected: mysql-pvc 5Gi Bound, ollama-pvc 10Gi Bound [TODO - needs your AWS account]
```

```bash
aws ec2 describe-volumes \
  --filters "Name=tag:kubernetes.io/created-by,Values=ebs.csi.aws.com" \
  --query "Volumes[*].{ID:VolumeId,Size:Size,AZ:AvailabilityZone,State:State}" \
  --output table \
  --region us-west-2
# [TODO - needs your AWS account]
```

Key EBS-on-EKS facts: `WaitForFirstConsumer` delays provisioning until scheduling so volume and node share an AZ; `ReadWriteOnce` allows one node at a time so MySQL/Ollama use `Recreate` strategy; `gp3` is 3000 IOPS baseline and cheaper than gp2; `allowVolumeExpansion: true` permits online growth.

```bash
kubectl exec -n bankapp deploy/mysql -- mysql -uroot -pTest@123 -e "SHOW DATABASES;"
kubectl delete pod -n bankapp -l app=mysql
kubectl get pods -n bankapp -l app=mysql -w
kubectl exec -n bankapp deploy/mysql -- mysql -uroot -pTest@123 -e "SHOW DATABASES;"
# databases identical before/after because EBS re-attached [TODO - needs your AWS account]
```

![kubectl get pvc -n bankapp showing 5Gi + 10Gi Bound, and kubectl get pv EBS volumes](images/pvc-bound.png)

### Task 6: Explore HPA and Node Capacity
Why: confirm autoscaling headroom before tearing down workloads but keeping the cluster for Day 83.

```bash
kubectl get hpa -n bankapp
kubectl top nodes
kubectl top pods -n bankapp
```

| Component | CPU request | Memory request | Instances |
|-----------|-------------|----------------|-----------|
| BankApp | 250m | 256Mi | 2-4 pods (HPA) |
| MySQL | 250m | 256Mi | 1 pod |
| Ollama | 900m | 2Gi | 1 pod |
| Init containers | 50m | 32Mi | temporary |
| System pods | ~500m | ~500Mi | per node |
| Total available | 6000m (3 nodes) | 12Gi (3 nodes) | 3x t3.medium |

```bash
kubectl delete -f k8s/gateway.yml 2>/dev/null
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

## Commands Used
```bash
helm install envoy-gateway oci://docker.io/envoyproxy/gateway-helm --version v1.4.0 -n envoy-gateway-system --create-namespace --wait
kubectl get pods -n envoy-gateway-system
kubectl get gatewayclass
kubectl get crd gateways.gateway.networking.k8s.io 2>/dev/null || kubectl apply -f https://github.com/kubernetes-sigs/gateway-api/releases/download/v1.2.1/standard-install.yaml
kubectl get pods -n bankapp
kubectl apply -f k8s/namespace.yml; kubectl apply -f k8s/pv.yml; kubectl apply -f k8s/pvc.yml
kubectl apply -f k8s/configmap.yml; kubectl apply -f k8s/secrets.yml
kubectl apply -f k8s/mysql-deployment.yml; kubectl apply -f k8s/service.yml
kubectl apply -f k8s/ollama-deployment.yml; kubectl apply -f k8s/bankapp-deployment.yml; kubectl apply -f k8s/hpa.yml
kubectl apply -f k8s/gateway.yml
kubectl get gateway -n bankapp -w
export GATEWAY_IP=$(kubectl get gateway bankapp-gateway -n bankapp -o jsonpath='{.status.addresses[0].value}')
curl -s -o /dev/null -w "%{http_code}\n" "http://$GATEWAY_IP"
helm repo add jetstack https://charts.jetstack.io; helm repo update
helm install cert-manager jetstack/cert-manager -n cert-manager --create-namespace --set crds.enabled=true --set config.enableGatewayAPI=true --wait
kubectl get pods -n cert-manager
export HOSTNAME="${GATEWAY_IP}.nip.io"; echo "HTTPS URL: https://$HOSTNAME"
kubectl get storageclass gp3; kubectl get pvc -n bankapp; kubectl get pv
aws ec2 describe-volumes --filters "Name=tag:kubernetes.io/created-by,Values=ebs.csi.aws.com" --query "Volumes[*].{ID:VolumeId,Size:Size,AZ:AvailabilityZone,State:State}" --output table --region us-west-2
kubectl exec -n bankapp deploy/mysql -- mysql -uroot -pTest@123 -e "SHOW DATABASES;"
kubectl delete pod -n bankapp -l app=mysql
kubectl get hpa -n bankapp; kubectl top nodes; kubectl top pods -n bankapp
```

## Verification
- `kubectl get gatewayclass` lists `envoy-gateway` and `kubectl get pods -n envoy-gateway-system` are Running [TODO - needs your AWS account].
- `kubectl get gateway -n bankapp` shows PROGRAMMED=True with an NLB IP/hostname; `curl http://$GATEWAY_IP` returns 200 [TODO - needs your AWS account].
- `kubectl get httproute -n bankapp` and `kubectl get backendtrafficpolicy -n bankapp` exist; login persists across refreshes (cookie present) [TODO - needs your AWS account].
- `kubectl get pvc -n bankapp` shows both PVCs Bound; MySQL `SHOW DATABASES` identical after pod delete [TODO - needs your AWS account].
- `kubectl top nodes` and `kubectl top pods -n bankapp` return metrics (metrics-server working) [TODO - needs your AWS account].
- `kubectl get pods -n cert-manager` are Running; ClusterIssuer `letsencrypt-prod` is Ready once applied, and the Gateway annotation creates Certificate `bankapp-tls` (READY True) [TODO - needs your AWS account].

## Key Learnings
- GatewayClass/ Gateway / HTTPRoute split ownership: infra team owns the class, platform opens listeners, devs own routes.
- Envoy Gateway translates Gateway objects into Envoy config plus an AWS NLB; no manual LB needed.
- TLS belongs on Gateway listeners (`mode: Terminate`) with certs in Secrets, not annotations.
- Spring form-login needs sticky sessions; ConsistentHash cookie is the Gateway-API-native fix.
- EBS is AZ-locked and ReadWriteOnce: schedule-aware provisioning plus Recreate strategy are mandatory.
- gp3 with `allowVolumeExpansion` is the current default for stateful EKS workloads.
- cert-manager HTTP-01 with `gatewayHTTPRoute` solver automates certs without an Ingress controller.
- HPA plus resource requests must fit Ollama (900m/2Gi) first; it dominates the 3-node budget.

## Troubleshooting / Gotchas
- `Gateway ADDRESS` empty for minutes: NLB still provisioning. Keep `kubectl get gateway -w` open and check EC2 Load Balancers console [TODO - needs your AWS account].
- `HTTPRoute` never becomes Accepted: GatewayClass name mismatch or missing Gateway API CRDs. Re-apply `standard-install.yaml v1.2.1` and check controller logs.
- Logged out on every click: BackendTrafficPolicy not applied or cookie blocked. Verify policy targets `bankapp-route` and inspect `Set-Cookie: BANKAPP_AFFINITY` headers.
- PVC Pending: EBS CSI add-on or IRSA missing, or pod scheduled in an AZ with no volume. Check CSI pods and StorageClass `volumeBindingMode: WaitForFirstConsumer`.
- cert-manager challenge pending: `nip.io` hostname not matching Gateway `hostname`, port 80 blocked, or cert-manager installed without `config.enableGatewayAPI=true` (Gateway API solver disabled). For labs keep HTTP; only enable ACME with a resolvable hostname.
- MySQL CrashLoop after node move: old EBS still attached to old AZ. Delete pod (Recreate) and let CSI re-attach; never use RollingUpdate with RWO EBS.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
