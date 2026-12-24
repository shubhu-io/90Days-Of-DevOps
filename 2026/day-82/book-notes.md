## Day 82 — EKS Networking with Gateway API and Persistent Storage

**Task**

- Compare Gateway API vs Ingress and map the AI-BankApp traffic path (NLB -> Gateway -> HTTPRoute -> Service -> Pods).
- Install Envoy Gateway via Helm and ensure Gateway API CRDs and `GatewayClass` are present.
- Apply `k8s/gateway.yml` (GatewayClass, Gateway, HTTPRoute, BackendTrafficPolicy) and get the NLB address.
- Install cert-manager with Let's Encrypt ClusterIssuer and explain the HTTP-01 flow for the Gateway.
- Verify EBS storage (gp3 StorageClass -> PVC -> PV -> EBS) survives pod restarts, then clean up workloads (keep cluster for Day 83).

### Solution

#### Task 1: Understand Gateway API vs Ingress

Why: Ingress cannot express traffic splitting, header matching, or role separation cleanly; Gateway API splits infra/ops/dev concerns.

| Feature | Ingress | Gateway API |
|---------|---------|-------------|
| API maturity | Stable but limited | GA since Kubernetes 1.26 |
| Traffic splitting | Not supported | Built-in weighted backends |
| Header matching | Annotation-dependent | Native HTTPRoute rules |
| Role separation | Single resource | GatewayClass (infra) -> Gateway (ops) -> HTTPRoute (dev) |
| TLS management | Annotation-based | Native TLS config in Gateway listeners |
| Session affinity | Not standardized | BackendTrafficPolicy (Envoy: ConsistentHash cookie) |

#### Task 2: Install Envoy Gateway

Why: Envoy Gateway is the controller that implements GatewayClass/Gateway/HTTPRoute and provisions the AWS NLB.

#### Task 3: Deploy the AI-BankApp with Gateway API

Why: Gateway routes to an existing Service; storage and DB must be up first.

![`kubectl get gateway -n bankapp` showing PROGRAMMED=True with the NLB address `52.43.73.130`.](images/gateway-nlb.png)

*Figure 82.1 — `kubectl get gateway -n bankapp` showing PROGRAMMED=True with the NLB address `52.43.73.130`.*

##### Apply GatewayClass, Gateway, HTTPRoute, BackendTrafficPolicy

Why: each resource has one owner — infra provides the controller, ops opens listeners, dev defines routing, policy adds stickiness.

Why cookie affinity: AI-BankApp uses Spring Security form login with in-memory HTTP sessions. Without stickiness, consecutive requests land on different pods and the user appears logged out. The `BANKAPP_AFFINITY` cookie pins a browser to one pod for 3600s.

![`kubectl get httproute,backendtrafficpolicy -n bankapp` plus browser cookie `BANKAPP_AFFINITY` proving stickiness.](images/httproute-policy.png)

*Figure 82.2 — `kubectl get httproute,backendtrafficpolicy -n bankapp` plus browser cookie `BANKAPP_AFFINITY` proving stickiness.*

#### Task 4: Set Up TLS with cert-manager

Why: Gateway listener `https` needs a real cert; cert-manager automates ACME issuance and renewal into Secret `bankapp-tls`. Install it with `--set crds.enabled=true --set config.enableGatewayAPI=true` so the Gateway API HTTP-01 solver is enabled.

How it works:
1. cert-manager creates a Certificate requesting `bankapp-tls` for `<ip>.nip.io`.
2. Let's Encrypt returns an HTTP-01 challenge.
3. cert-manager creates a temporary HTTPRoute to answer `/.well-known/acme-challenge/*`.
4. Let's Encrypt verifies over HTTP via the Gateway/NLB.
5. cert-manager stores the issued cert in Secret `bankapp-tls`.
6. Gateway `https` listener terminates TLS with that Secret.

![`kubectl get pods -n cert-manager` Running and ClusterIssuer `letsencrypt-prod` Ready.](images/certmanager-pods.png)

*Figure 82.3 — `kubectl get pods -n cert-manager` Running and ClusterIssuer `letsencrypt-prod` Ready.*

![AI-BankApp dashboard over HTTPS through the Gateway with a valid certificate.](images/gateway-app.png)

*Figure 82.4 — AI-BankApp dashboard over HTTPS through the Gateway with a valid certificate.*

#### Task 5: Understand EBS Persistent Storage in Action

Why: MySQL (5Gi) and Ollama (10Gi) must survive pod rescheduling; EBS gives AZ-local block storage via CSI.

Key EBS-on-EKS facts: `WaitForFirstConsumer` delays provisioning until scheduling so volume and node share an AZ; `ReadWriteOnce` allows one node at a time so MySQL/Ollama use `Recreate` strategy; `gp3` is 3000 IOPS baseline and cheaper than gp2; `allowVolumeExpansion: true` permits online growth.

![`kubectl get pvc -n bankapp` showing 5Gi + 10Gi Bound, and `kubectl get pv` EBS volumes.](images/pvc-bound.png)

*Figure 82.5 — `kubectl get pvc -n bankapp` showing 5Gi + 10Gi Bound, and `kubectl get pv` EBS volumes.*

#### Task 6: Explore HPA and Node Capacity

Why: confirm autoscaling headroom before tearing down workloads but keeping the cluster for Day 83.

| Component | CPU request | Memory request | Instances |
|-----------|-------------|----------------|-----------|
| BankApp | 250m | 256Mi | 2-4 pods (HPA) |
| MySQL | 250m | 256Mi | 1 pod |
| Ollama | 900m | 2Gi | 1 pod |
| Init containers | 50m | 32Mi | temporary |
| System pods | ~500m | ~500Mi | per node |
| Total available | 6000m (3 nodes) | 12Gi (3 nodes) | 3x t3.medium |

### Verification

- `kubectl get gatewayclass` lists `envoy-gateway` and `kubectl get pods -n envoy-gateway-system` are Running.
- `kubectl get gateway -n bankapp` shows PROGRAMMED=True with an NLB IP/hostname; `curl http://$GATEWAY_IP` returns 200.
- `kubectl get httproute -n bankapp` and `kubectl get backendtrafficpolicy -n bankapp` exist; login persists across refreshes (cookie present).
- `kubectl get pvc -n bankapp` shows both PVCs Bound; MySQL `SHOW DATABASES` identical after pod delete.
- `kubectl top nodes` and `kubectl top pods -n bankapp` return metrics (metrics-server working).
- `kubectl get pods -n cert-manager` are Running; ClusterIssuer `letsencrypt-prod` is Ready once applied, and the Gateway annotation creates Certificate `bankapp-tls` (READY True).

### Key Learnings

- GatewayClass/ Gateway / HTTPRoute split ownership: infra team owns the class, platform opens listeners, devs own routes.
- Envoy Gateway translates Gateway objects into Envoy config plus an AWS NLB; no manual LB needed.
- TLS belongs on Gateway listeners (`mode: Terminate`) with certs in Secrets, not annotations.
- Spring form-login needs sticky sessions; ConsistentHash cookie is the Gateway-API-native fix.
- EBS is AZ-locked and ReadWriteOnce: schedule-aware provisioning plus Recreate strategy are mandatory.
- gp3 with `allowVolumeExpansion` is the current default for stateful EKS workloads.
- cert-manager HTTP-01 with `gatewayHTTPRoute` solver automates certs without an Ingress controller.
- HPA plus resource requests must fit Ollama (900m/2Gi) first; it dominates the 3-node budget.

### Troubleshooting / Gotchas

- `Gateway ADDRESS` empty for minutes: NLB still provisioning. Keep `kubectl get gateway -w` open and check EC2 Load Balancers console.
- `HTTPRoute` never becomes Accepted: GatewayClass name mismatch or missing Gateway API CRDs. Re-apply `standard-install.yaml v1.2.1` and check controller logs.
- Logged out on every click: BackendTrafficPolicy not applied or cookie blocked. Verify policy targets `bankapp-route` and inspect `Set-Cookie: BANKAPP_AFFINITY` headers.
- PVC Pending: EBS CSI add-on or IRSA missing, or pod scheduled in an AZ with no volume. Check CSI pods and StorageClass `volumeBindingMode: WaitForFirstConsumer`.
- cert-manager challenge pending: `nip.io` hostname not matching Gateway `hostname`, port 80 blocked, or cert-manager installed without `config.enableGatewayAPI=true` (Gateway API solver disabled). For labs keep HTTP; only enable ACME with a resolvable hostname.
- MySQL CrashLoop after node move: old EBS still attached to old AZ. Delete pod (Recreate) and let CSI re-attach; never use RollingUpdate with RWO EBS.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-83-eks-project-production-deployment-of-ai-bankapp"></a>
