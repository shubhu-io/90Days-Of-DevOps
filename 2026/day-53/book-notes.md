## Day 53 — Kubernetes Services

**Task**

- Task 1: Deploy a 3-replica nginx Deployment (`app-deployment.yaml`) and note that pod IPs change on restart.
- Task 2: Expose it with a ClusterIP Service (`clusterip-service.yaml`) and test from inside the cluster with a busybox client.
- Task 3: Use Kubernetes DNS for service discovery (short name vs FQDN, `nslookup` check).
- Task 4: Expose it with a NodePort Service (`nodeport-service.yaml`, 30080) and access it from outside the cluster.
- Task 5: Create a LoadBalancer Service (`loadbalancer-service.yaml`) and explain why EXTERNAL-IP stays `<pending>` locally.
- Task 6: Compare the three service types side by side (`get services -o wide`, `describe`, `get endpoints`).
- Task 7: Clean up Deployment + all three Services.

![Task 1: three web-app pods and their IPs](images/01-pods-wide.png)

*Figure 53.1 — Task 1: three web-app pods and their IPs*

### Solution

#### Why Services exist

Every Pod gets its own IP, and that IP dies with the Pod. A Deployment also runs several identical Pods, so there is no single Pod IP a client could safely use. A Service fixes both problems:

- **Stable virtual IP + DNS name** — survives Pod restarts, scaling and rollouts.
- **Label-based load balancing** — kube-proxy spreads connections across every Ready Pod whose labels match the Service selector.
- **Decoupling** — clients talk to `web-app-clusterip`, not to `10.244.0.x`.

A Service does **not** run a proxy process. kube-proxy programs iptables/IPVS rules on every node, and the Service IP is virtual — it only exists in those rules. That is why a ClusterIP cannot be pinged or reached from your laptop.

#### Task 1: Deploy the Application

`app-deployment.yaml` (matches the file in this folder):

Actual output:

Delete any one of these Pods and its replacement comes back with a different IP — the Deployment hash (`fb95cd5b7`) stays, the Pod suffix and IP do not. Those addresses are exactly what a client must never hardcode.

**Verify:** all 3 pods were Running, each with a distinct IP (`10.244.0.2`, `.4`, `.5`) on the single kind node.

#### Task 2: ClusterIP Service (Internal Access)

ClusterIP is the default type: a stable internal IP reachable only from inside the cluster.

![Task 2: ClusterIP created, endpoints, and all Service types](images/02-services.png)

*Figure 53.2 — Task 2: ClusterIP created, endpoints, and all Service types*

`clusterip-service.yaml` (matches the file in this folder):

- `selector.app: web-app` picks every Pod carrying that label — the same label the Deployment stamps on its Pods.
- `port: 80` is what the Service listens on; `targetPort: 80` is the container port. They do not have to match.

Actual output:

The **Endpoints** object is the bridge between the Service and the Pods: the Service selector is resolved into the list of Pod IPs, and kube-proxy load-balances across exactly those. Empty endpoints = the Service matches nothing (usually a label typo).

Test from inside the cluster, because the ClusterIP does not exist outside it:

Actual output:

**Verify:** the Service responded with the nginx welcome page. Both requests hit `10.96.207.25:80` and were forwarded to a Ready Pod — never to the Pod IP directly.

#### Task 3: Discover Services with DNS

CoreDNS gives every Service an A record: `<service>.<namespace>.svc.cluster.local`. Short names work inside the same namespace thanks to the Pod's DNS search path (`default.svc.cluster.local`, `svc.cluster.local`, `cluster.local`).

![Task 2: in-cluster `wget` against the ClusterIP](images/03-clusterip-wget.png)

*Figure 53.3 — Task 2: in-cluster `wget` against the ClusterIP*

Actual output:

`10.96.0.10` is the CoreDNS Service (`kube-dns`), and the answer `10.96.207.25` is exactly the CLUSTER-IP from `kubectl get services`.

**Verify:** `nslookup` returned the same IP as the ClusterIP. The short name `web-app-clusterip` resolves too when queried from a Pod in `default`.

**WHY it matters:** DNS is how services find each other without hardcoded IPs — Day 60's WordPress reaches MySQL by name (`mysql-0.mysql.capstone.svc.cluster.local`), not by IP.

#### Task 4: NodePort Service (External Access via Node)

NodePort opens the same port on every node, then forwards it to the Service (which forwards to the Pods). Range is fixed at 30000-32767.

![Task 3: DNS resolving the Service name to its ClusterIP](images/04-dns-nslookup.png)

*Figure 53.4 — Task 3: DNS resolving the Service name to its ClusterIP*

`nodeport-service.yaml` (matches the file in this folder):

Actual output:

On kind, `localhost:30080` only works because `kind-config.yaml` publishes `hostPort 30080 -> containerPort 30080` on the node container. Without that mapping the port exists only **inside** the kind node, and `curl localhost:30080` from the host fails even though the Service is healthy. (Day 50's plain `kind create cluster` had no mapping, which is why the cluster was recreated for today's task.)

**Verify:** `curl` from Windows returned the nginx welcome page on `localhost:30080`, so traffic went host -> kind node port -> Service -> Pod:80.

#### Task 5: LoadBalancer Service (Cloud External Access)

In a cloud, a LoadBalancer Service asks the cloud controller manager to provision a real external load balancer (AWS NLB/ELB, GCP forwarding rule, Azure LB). Locally there is no cloud controller, so the EXTERNAL-IP stays `<pending>` forever — expected, not broken.

`loadbalancer-service.yaml` (matches the file in this folder):

Actual output:

**Verify:** EXTERNAL-IP showed `<pending>` because kind has no cloud provider to allocate a load balancer. Kubernetes still allocated a ClusterIP and a NodePort (`30671`) behind the scenes.

![Task 4: `curl localhost:30080` through the NodePort](images/05-nodeport-browser.png)

*Figure 53.5 — Task 4: `curl localhost:30080` through the NodePort*

**WHY it matters:** the same manifest is what you ship to EKS. The cloud controller fills in the external address there; nothing in your YAML changes.

#### Task 6: Understand the Service Types Side by Side

Actual output:

| Type | Accessible From | Use Case | What it adds |
|---|---|---|---|
| ClusterIP | Inside the cluster only | Internal service-to-service traffic | Stable virtual IP + DNS |
| NodePort | Outside via `<NodeIP>:<NodePort>` | Dev/test, direct node access | A port (30000-32767) on every node |
| LoadBalancer | Outside via cloud load balancer | Production traffic in cloud | Cloud LB + external IP |

Each type builds on the previous one: LoadBalancer contains a NodePort, which contains a ClusterIP. The `describe` above proves it — the LoadBalancer Service has `IP: 10.96.200.77` **and** `NodePort: 30671`.

**Verify:** all three Services resolved to the same three Pod endpoints (`10.244.0.2`, `.4`, `.5`), and the LoadBalancer Service had a ClusterIP and an auto-assigned NodePort.

#### Task 7: Clean Up

Actual output:

Only the built-in `kubernetes` Service remains. Deleting the Deployment also removed its ReplicaSet and Pods, and deleting each Service released its ClusterIP and NodePort.

![Task 6: LoadBalancer describe + shared endpoints](images/06-describe-endpoints.png)

*Figure 53.6 — Task 6: LoadBalancer describe + shared endpoints*

**Verify:** no workload Pods and no `web-app-*` Services remained.

### Verification

- [x] `kubectl get pods -o wide` showed 3 Running pods with IPs `10.244.0.2`, `.4`, `.5`.
- [x] `kubectl get services` showed `web-app-clusterip` at `10.96.207.25:80`.
- [x] `wget` from a busybox pod returned the nginx welcome page twice.
- [x] `nslookup web-app-clusterip.default.svc.cluster.local` returned `10.96.207.25` (same as the ClusterIP).
- [x] `curl localhost:30080` from the Windows host returned the nginx page through the NodePort.
- [x] `web-app-loadbalancer` showed `EXTERNAL-IP <pending>` and an auto NodePort `30671` on kind.
- [x] `describe` showed ClusterIP + NodePort + LoadBalancer on the same Service.
- [x] `kubectl get endpoints` listed the same 3 pod IPs for all three Services.
- [x] After cleanup, only the built-in `kubernetes` Service remained and no pods were left.

### Key Learnings

- A Service is a stable virtual IP + DNS name in front of volatile Pods; kube-proxy does the load balancing with iptables/IPVS rules.
- The selector must match Pod labels, and Endpoints are the resolved Pod IP list — empty Endpoints means broken routing.
- ClusterIP is internal-only; NodePort adds a fixed port on every node; LoadBalancer adds a cloud LB and includes the other two.
- DNS: short name inside the namespace, `<service>.<ns>.svc.cluster.local` across namespaces; CoreDNS answers at `10.96.0.10`.
- `port` (Service) and `targetPort` (Pod) are independent — a Service can map 80 to 8080.
- On kind, a NodePort is only reachable from the host if the cluster was created with `extraPortMappings`; otherwise it lives inside the node container.
- LoadBalancer `<pending>` on a local cluster is normal — there is no cloud controller to provision an external LB.
- Deleting a Service releases its ClusterIP and NodePort; never hardcode either, always use DNS.
- `v1 Endpoints` is deprecated in 1.33+; `EndpointSlice` is the replacement, but `kubectl get endpoints` still works and is the fastest debugging view.

### Troubleshooting / Gotchas

- `wget` to the ClusterIP fails from your laptop — cause: ClusterIP only exists inside the cluster. Fix: test from a temporary busybox pod (`kubectl run ... --rm -i`).
- Service has `<none>` endpoints — cause: selector labels do not match Pod labels (or Pods are not Ready). Fix: `kubectl get pods --show-labels`, then align `spec.selector`.
- `curl localhost:30080` refused on kind — cause: the cluster was created without `extraPortMappings`, so the NodePort exists only inside the node container. Fix: recreate with a kind config mapping host 30080 to container 30080, or test from inside the node (`docker exec devops-cluster-control-plane curl -s localhost:30080`).
- NodePort rejected on apply — cause: port outside 30000-32767 or already allocated. Fix: omit `nodePort` and let Kubernetes assign one, or pick a free port in range.
- LoadBalancer stuck `<pending>` — cause: no cloud provider on kind/minikube. Fix: expected; use `minikube tunnel`, NodePort, or `kubectl port-forward` for local access.
- `nslookup` prints NXDOMAIN lines before the answer — cause: busybox tries the DNS search domains (`svc.cluster.local`, `cluster.local`) first. Fix: query the FQDN (`web-app-clusterip.default.svc.cluster.local`) for clean output; the answer is still correct.
- `Warning: v1 Endpoints is deprecated in v1.33+` — cause: kubectl is warning about the Endpoints API, not an error. Fix: ignore for now; use `kubectl get endpointslice` going forward.
- Stale ClusterIP after delete/recreate — cause: ClusterIPs are reallocated. Fix: never hardcode a ClusterIP; always use the Service DNS name.
- `kubectl` says `connection refused` to `127.0.0.1:<port>` — cause: the kind cluster was removed (e.g. Docker Desktop restart) but the context still points at it. Fix: `kind get clusters`; recreate and the context is rewritten.
- Client/server version skew (`1.36` vs `1.34`) — harmless for these commands; keep kubectl within one minor version of the cluster in CI.

**Code for this day:** [`app-deployment.yaml`](code/app-deployment.yaml), [`clusterip-service.yaml`](code/clusterip-service.yaml), [`kind-config.yaml`](code/kind-config.yaml), [`loadbalancer-service.yaml`](code/loadbalancer-service.yaml), [`nodeport-service.yaml`](code/nodeport-service.yaml)


---


<a id="day-54-kubernetes-configmaps-and-secrets"></a>
