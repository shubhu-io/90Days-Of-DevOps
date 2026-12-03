## Day 50 — Kubernetes Architecture and Cluster Setup

**Task**

- **Task 1 — Recall the Kubernetes Story:** From memory write why K8s was created (what Docker-alone cannot do), who created it / what inspired it, and what "Kubernetes" means; then verify against official docs.
- **Task 2 — Draw the Architecture:** Diagram control plane (API Server, etcd, Scheduler, Controller Manager) + worker node (kubelet, kube-proxy, Container Runtime); answer: trace `kubectl apply -f pod.yaml` through components; what if API server goes down; what if a worker node goes down.
- **Task 3 — Install kubectl:** Install per-OS (brew / curl / choco) and verify with `kubectl version --client`.
- **Task 4 — Local Cluster:** Choose kind (Option A) or minikube (Option B); install, create/start cluster, `kubectl cluster-info` + `kubectl get nodes`; note which you chose and why.
- **Task 5 — Explore:** `cluster-info`, `get nodes`, `describe node`, `get namespaces`, `get pods -A`, `get pods -n kube-system`; match each kube-system pod to the Task 2 diagram.
- **Task 6 — Lifecycle:** Delete + recreate the cluster, `get nodes` again; practice `config current-context / get-contexts / config view`; explain what kubeconfig is and where it lives.
- **Documentation deliverable:** `day-50-k8s-setup.md` with history (3–4 sentences), architecture diagram, kind/minikube choice + why, `get nodes` + `kube-system` screenshots, per-pod roles.

![Task 3](images/terminal-kubectl-version.png)

*Figure 50.1 — Task 3*

### Solution

#### Task 1: Recall the Kubernetes Story

Write this from memory first, then verify against `kubernetes.io/docs/concepts/overview/`:

1. **Why Kubernetes?** Docker packages and runs containers on *one* host. It does not schedule hundreds of containers across servers, restart crashed ones, load-balance traffic, scale on demand, roll out updates safely, or provide service discovery. Kubernetes is the *orchestrator* solving exactly those fleet-level problems — desired state in, running reality out.
2. **Who / inspired by?** Created by **Google**, open-sourced in **2014** (v1.0 in 2015, CNCF stewardship). Inspired by Google's internal systems **Borg** (and Omega) — a decade of planet-scale container management distilled into an open platform. Abbreviated **K8s** (8 letters between K and s).
3. **Name:** Greek **κυβερνήτης** — "helmsman / pilot", the one steering the ship — so the ship's-wheel logo and nautical terms (helm charts, etc.).

History in 3–4 sentences (docs deliverable): Google ran containers at planetary scale with Borg for a decade, then open-sourced the pattern as Kubernetes in 2014 and donated it to the CNCF, where it became the de-facto container orchestrator. Enterprises adopted it because Docker solved the single-host half while Kubernetes solved scheduling, healing, scaling, and service networking across fleets. Today every cloud offers managed control planes (EKS/GKE/AKS) with the same `kubectl` API you practice locally on kind.

**WHY it matters for DevOps:** Everything from Day 45 on (registries, pipelines, deploys) points here — K8s is where those immutable image tags actually run, heal, and scale.

![Task 4](images/terminal-kind-create.png)

*Figure 50.2 — Task 4*

#### Task 2: Draw the Kubernetes Architecture

Trace `kubectl apply -f pod.yaml`:

1. `kubectl` loads kubeconfig context, sends the Pod manifest to the **API Server** (auth, schema validation, admission webhooks).
2. API Server persists desired state to **etcd** and returns.
3. **Scheduler** watches for unbound Pods, scores nodes (resources, affinity, taints), writes `spec.nodeName` via the API.
4. That node's **kubelet** sees its assigned Pod, pulls the image through the **runtime** (containerd), starts containers, configures probes.
5. **kube-proxy** programs Service/load-balancer rules so the Pod is reachable; kubelet reports status back through the API Server (`kubectl get pods` reads it from etcd).

Failure table:

| Failure | Running workloads | New changes |
|---|---|---|
| API Server down | Keep running (kubelets cache specs) | All reads/writes fail — no apply/scale/delete/logs via API |
| etcd quorum lost | Keep running briefly | Cluster brain-damaged — no state writes; restore from backup |
| Worker node down | Its Pods die | Controllers reschedule ReplicaSet-managed Pods elsewhere; bare Pods are lost |
| Scheduler down | Keep running | New Pods stay `Pending` forever |

**WHY it matters for DevOps:** Deployments, rollbacks, and self-healing are just controllers chasing desired state — understanding this loop turns `kubectl` from magic into predictable API calls.

![Node Ready and control-plane role](images/kubectl-get-nodes.png)

*Figure 50.3 — Node Ready and control-plane role*

#### Task 3: Install kubectl

Expected output (example — your values will differ):

No cluster needed for `--client` — it only proves the binary works. Full `kubectl version` also contacts the server.

#### Task 4: Set Up Your Local Cluster

Chose **kind** (Kubernetes-in-Docker): no VM/driver to configure, clusters spin up in ~60s as Docker containers, delete/recreate is trivial for daily practice, and it reuses the Docker Desktop already installed for Days 36–45. minikube is equally valid (better for testing NodePort/ingress/drivers and multi-node profiles).

![Cluster info and the active kind context](images/kubectl-cluster-info.png)

*Figure 50.4 — Cluster info and the active kind context*

Minikube equivalent (reference — pick one):

Expected output (example — your values will differ):

| Tool | Provisioning | Best when |
|---|---|---|
| kind | Cluster = Docker containers | Fast throwaway clusters, CI pipelines, this course |
| minikube | VM or container via driver | Testing drivers, addons (`ingress`, `registry`), multi-node |

#### Task 5: Explore Your Cluster

Expected `kube-system` listing on kind (example):

Pod → diagram mapping:

| Pod | Architecture component | Role |
|---|---|---|
| `etcd-*` | etcd | All cluster state (the only source of truth) |
| `kube-apiserver-*` | API Server | Front door for kubectl/kubelets/controllers |
| `kube-scheduler-*` | Scheduler | Binds Pending Pods to nodes |
| `kube-controller-manager-*` | Controller Manager | Reconciliation loops (deployments, nodes, jobs) |
| `coredns-*` | Cluster DNS (addon) | `service.namespace.svc.cluster.local` resolution |
| `kube-proxy-*` | kube-proxy | Node-level Service NAT/load-balancing rules |
| `kindnet-*` | CNI plugin (kind-specific) | Pod overlay networking on kind |

Single-node kind runs control-plane *and* workloads on one node (taints removed) — production splits them, but the pods are identical.

![Control-plane components running as pods in kube-system](images/kubectl-kube-system.png)

*Figure 50.5 — Control-plane components running as pods in kube-system*

**WHY it matters for DevOps:** The control plane is not abstract — it is *these pods*. `kubectl get pods -n kube-system` makes Task 2's boxes observable.

#### Task 6: Practice Cluster Lifecycle

Expected output (example — your values will differ):

What is kubeconfig: the YAML file (default `~/.kube/config`, Windows `%USERPROFILE%\.kube\config`, override via `$KUBECONFIG`) holding **clusters** (server URLs + CA), **users** (client certs/tokens), and **contexts** (cluster + user + namespace bundles). `kubectl` acts as `current-context`; `kubectl config use-context <name>` switches clusters; `kind`/`minikube`/`cloud CLIs` all just edit this file. Deleting a kind cluster removes its containers *and* its etcd — everything in it is gone, which is why managed K8s backs etcd up.

Guard when `kubectl` cannot connect:

### Verification

- `kubectl version --client` prints a client version (no cluster required).
- `kind get clusters` (or `minikube status`) lists `devops-cluster` as running.
- `kubectl cluster-info` returns the control-plane URL without errors.
- `kubectl get nodes` shows the node as `Ready` (control-plane role on kind single-node).
- `kubectl get pods -n kube-system` shows etcd, apiserver, scheduler, controller-manager, coredns, kube-proxy (+ kindnet) all `Running`.
- Each kube-system pod is matched to a Task 2 diagram box in notes.
- `kubectl config current-context` returns `kind-devops-cluster`.
- After `kind delete` + recreate, `kubectl get nodes` is `Ready` again and `get-contexts` lists the context.
- Notes state the kubeconfig path (`~/.kube/config`) and what clusters/users/contexts mean.

![Task 6](images/terminal-lifecycle.png)

*Figure 50.6 — Task 6*

### Key Learnings

- Docker containers run apps; Kubernetes orchestrates fleets — scheduling, healing, scaling, rollouts, discovery.
- Control plane = API Server + etcd + Scheduler + Controller Manager; node = kubelet + kube-proxy + runtime (+ CNI).
- Every change flows kubectl → apiserver → etcd → scheduler → kubelet → runtime; status flows back the same pipe.
- kind nests clusters in Docker (fast, disposable); minikube drives VMs/containers (drivers, addons) — same `kubectl` either way.
- Control-plane components run *as pods* in `kube-system` — the architecture is observable, not theoretical.
- `~/.kube/config` + contexts multiplex many clusters behind one CLI; `use-context` switches the target.
- Single-node kind is a full API with training wheels — taints removed so workloads schedule beside the control plane.
- Deleting a cluster destroys its etcd — local state is disposable by design; production backs etcd up.

### Troubleshooting / Gotchas

- **`connection refused` / `Unable to connect to the server`:** cause — cluster deleted/stopped but context still points at it. Fix — `kind get clusters` / `minikube status`, recreate or `kubectl config use-context <live>`.
- **`kind create cluster` hangs or fails:** cause — Docker Desktop stopped or under-provisioned. Fix — start Docker, raise to ≥4 CPU/8 GB, `docker ps` sanity check first.
- **Image pull `ImagePullBackOff` inside kind:** cause — kind nodes cannot see host-private registries without loading. Fix — `kind load docker-image myapp:latest --name devops-cluster`.
- **Fresh Pods stuck `Pending`:** cause — CNI (kindnet) still initializing or Scheduler not yet ready. Fix — wait ~30s, `kubectl get pods -n kube-system` must be all-Running first.
- **Wrong cluster targeted (prod scare):** cause — stale `current-context` after juggling clusters. Fix — always `kubectl config current-context` + `--minify` before destructive commands; use explicit `--context`.
- **Port-forward/`cluster-info` shows 127.0.0.1 URLs on WSL:** cause — kind binds to the WSL2 VM loopback. Fix — run browsers/curls from inside WSL, or `kubectl port-forward` with `--address 0.0.0.0`.
- **`kubectl` version skew warnings:** cause — client far newer/older than server (±1 minor is supported). Fix — match `dl.k8s.io` stable close to the kind node image (`kindest/node:v1.30.x` ↔ client v1.30.x).

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-51-kubernetes-manifests-and-your-first-pods"></a>
