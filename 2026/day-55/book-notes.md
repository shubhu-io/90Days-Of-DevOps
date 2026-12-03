## Day 55 — Persistent Volumes (PV) and Persistent Volume Claims (PVC)

**Task**

- Prove data loss with an ephemeral Pod backed by `emptyDir`.
- Create a static PersistentVolume (1Gi, RWO, `Retain`, `hostPath`) and see it `Available`.
- Create a 500Mi PVC, bind it to that PV, and confirm both show `Bound`.
- Mount the PVC in a Pod, delete the Pod, and prove the data survives.
- Inspect the default StorageClass and let it provision a PV dynamically.
- Clean up and observe `Retain` vs `Delete` reclaim behaviour.

![Task 1](images/01-emptydir-lost.png)

*Figure 55.1 — Task 1*

### Solution

Everything in a container is tied to the Pod: the writable layer, `emptyDir`, `configMap`/`secret` volumes, and even `downwardAPI` files. Delete the Pod and all of it goes. A **PersistentVolume (PV)** is cluster-scoped storage owned by the admin; a **PersistentVolumeClaim (PVC)** is a namespaced request for a slice of it owned by the developer. The Pod mounts the PVC, never the PV.

| | PersistentVolume (PV) | PersistentVolumeClaim (PVC) |
|---|---|---|
| Scope | Cluster-wide | Namespaced |
| Created by | Admin (static) or provisioner (dynamic) | Developer |
| Describes | Actual storage: capacity, path/disk, reclaim policy | A request: size, access mode, storage class |
| Lifecycle | `Available` -> `Bound` -> `Released`/deleted | `Pending` -> `Bound` |
| Deleted with namespace | No | Yes |

Access modes and reclaim policies decide who can mount a volume and what happens to the data afterwards:

| Access mode | Short | Meaning |
|---|---|---|
| `ReadWriteOnce` | RWO | Read-write by a single node |
| `ReadOnlyMany` | ROX | Read-only by many nodes |
| `ReadWriteMany` | RWX | Read-write by many nodes (needs a networked provisioner) |
| Reclaim policy | On PVC deletion |
|---|---|
| `Retain` | PV stays, becomes `Released`, data untouched, manual cleanup required |
| `Delete` | PV and its backing storage are removed |
| `Recycle` | Deprecated; do not use |

Static provisioning means the admin writes PV manifests up front. Dynamic provisioning means the developer writes only a PVC with a `storageClassName`, and the class's provisioner creates the PV on demand. `hostPath` is single-node learning storage only — it breaks as soon as the Pod moves to another node.

![Task 2](images/02-pv-available.png)

*Figure 55.2 — Task 2*

#### Task 1: See the Problem — Data Lost on Pod Deletion

`emptyDir` is scratch space that lives exactly as long as the Pod. The manifest writes one timestamped line and then sleeps so the container stays up:

`emptydir-demo-pod.yaml` (in this folder):

Actual output:

**Verify:** the timestamp changed from `07:11:32Z` to `07:12:08Z` and the second Pod started with an empty `/data` — the first message is gone.

#### Task 2: Create a PersistentVolume (Static Provisioning)

`storageClassName: ""` explicitly opts this PV out of dynamic provisioning, so it can only satisfy a PVC that also asks for no class. Without it, a cluster with a default StorageClass may bind the claim to a dynamically provisioned PV instead of this one.

`pv-hostpath.yaml` (in this folder):

Actual output (trimmed to the fields that matter):

**Verify:** `STATUS` is `Available` — the PV exists but no claim has taken it yet.

![Task 3](images/03-pvc-bound.png)

*Figure 55.3 — Task 3*

#### Task 3: Create a PersistentVolumeClaim

The claim asks for 500Mi. Kubernetes picks a PV at least that large with a compatible access mode and storage class. The claim is namespaced, so its `CLAIM` is `default/pvc-manual`.

`pvc-static.yaml` (in this folder):

Actual output:

**Verify:** the `VOLUME` column shows `pv-manual`, and the PV's `CLAIM` shows `default/pvc-manual`. Note the PVC reports 1Gi, not 500Mi: the claim asks for at least 500Mi, and the bound PV is exposed at its full size.

#### Task 4: Use the PVC in a Pod — Data That Survives

The Pod references the claim, and the kubelet resolves it to `pv-manual`, which is a directory on the node. `>>` appends, so a second Pod should see the first Pod's line.

`pod-pvc.yaml` (in this folder):

Actual output:

The file can also be read straight from the node, because `hostPath` maps it into the node filesystem outside the Pod:

![Task 4](images/04-data-survives.png)

*Figure 55.4 — Task 4*

**Verify:** after recreation the file contains both lines — the first Pod's `07:12:28Z` line and the second Pod's `07:13:04Z` line. Storage survived because it lives on the PV, not in the Pod.

#### Task 5: StorageClasses and Dynamic Provisioning

A StorageClass tells the cluster which provisioner to use, when to bind, and what reclaim policy new PVs get.

Actual output:

Two details worth remembering:

- `rancher.io/local-path` is kind's default provisioner. It creates a directory on the node that happens to host the Pod, which is why it uses `WaitForFirstConsumer`.
- `WaitForFirstConsumer` delays binding until a Pod is scheduled. With `Immediate`, a PVC binds (and a dynamic PV appears) as soon as the claim is created.

**Verify:** the default class is `standard`, backed by `rancher.io/local-path`, with reclaim policy `Delete` and binding mode `WaitForFirstConsumer`.

#### Task 6: Dynamic Provisioning

This PVC names the default class but — unlike Task 3 — no matching PV exists. The provisioner must create one when the Pod is scheduled.

![Task 5](images/05-storageclass.png)

*Figure 55.5 — Task 5*

`pvc-dynamic.yaml` and `pod-dynamic.yaml` (in this folder):

Actual output:

The `Pending` state is expected here: `WaitForFirstConsumer` means no PV is created until `pod-dynamic` is scheduled. The moment the Pod lands, the provisioner creates `pvc-<uuid>` and the claim binds. There are now two PVs: `pv-manual` (static, `Retain`) and `pvc-4f05...` (dynamic, `Delete`).

**Verify:** `kubectl get pv` shows two PVs; the `pvc-<uuid>` one was created automatically and carries the class's `Delete` policy.

#### Task 7: Clean Up

Delete Pods first so volumes unmount cleanly, then the claims, then the retained PV by hand.

Actual output:

**Verify:** the dynamic `pvc-4f05...` PV disappeared on its own (`Delete` policy), while `pv-manual` stayed behind as `Released` (`Retain` policy) until it was deleted manually.

![Tasks 6 and 7](images/06-dynamic-pv.png)

*Figure 55.6 — Tasks 6 and 7*

### Verification

- Recreating the `emptyDir` Pod produced a new timestamp (`07:11:32Z` -> `07:12:08Z`) and lost the old message.
- `kubectl get pv pv-manual` showed `Available` after Task 2, then `Bound` with `CLAIM default/pvc-manual` after Task 3.
- `kubectl get pvc pvc-manual` showed `STATUS Bound`, `VOLUME pv-manual`, `CAPACITY 1Gi`.
- After deleting and recreating `pvc-pod`, `/data/message.txt` held both write lines, and the same file existed on the node at `/tmp/k8s-pv-data/message.txt`.
- `kubectl get storageclass` showed `standard (default)` with provisioner `rancher.io/local-path`, reclaim policy `Delete`, binding mode `WaitForFirstConsumer`.
- The dynamic PVC stayed `Pending` until `pod-dynamic` was created, then bound to an auto-created `pvc-<uuid>` PV.
- After cleanup, the dynamic PV was auto-deleted, `pv-manual` was `Released` until deleted manually, and `kubectl get pv,pvc,pods` returned `No resources found`.

### Key Learnings

- Containers and `emptyDir` are ephemeral: deleting the Pod wipes everything written locally.
- PV = cluster-scoped storage object (admin view); PVC = namespaced request (developer view). Pods mount the PVC and never the PV directly.
- Binding matches requested capacity (PV size >= request), access modes, `storageClassName`, and volume mode. The claim then shows the PV's full capacity.
- Access modes: RWO (one node read-write), ROX (many nodes read-only), RWX (many nodes read-write, needs networked storage).
- Reclaim policies: `Retain` keeps the PV as `Released` after claim deletion (manual cleanup); `Delete` removes the PV and its backing storage.
- PV lifecycle: `Available` -> `Bound` -> `Released` (Retain) or deleted (Delete).
- `storageClassName: ""` disables dynamic provisioning and is required on a static PV/PVC pair when a default class exists.
- `hostPath` is single-node learning storage: it breaks if the Pod moves nodes and is never for production.
- Dynamic provisioning: the developer creates only a PVC; with `WaitForFirstConsumer` the PV appears once a Pod is scheduled, not at claim creation.

### Troubleshooting / Gotchas

- PVC stuck `Pending`: request larger than any PV, access-mode mismatch, storage class mismatch, or `WaitForFirstConsumer` with no Pod yet — check `kubectl describe pvc` events.
- Static PVC bound to a dynamic PV instead of `pv-manual`: `storageClassName: ""` was missing on the PV or the PVC.
- A `Retain` PV stuck in `Released` will not rebind: delete the PV object, clean the host directory (`/tmp/k8s-pv-data` on the node), and recreate it.
- Pod stuck in `ContainerCreating` with `Unable to attach or mount volumes`: the claim is not bound yet, or a previous Pod still holds the volume — check `kubectl describe pod`.
- Reading `hostPath` data from the host looks empty on Docker Desktop/kind: the path lives inside the node container, not on Windows. Use `docker exec <node> cat <path>`.
- `kubectl get pvc` reporting a capacity larger than requested is normal; the bound PV's size wins.

**Code for this day:** [`emptydir-demo-pod.yaml`](code/emptydir-demo-pod.yaml), [`pod-dynamic.yaml`](code/pod-dynamic.yaml), [`pod-pvc.yaml`](code/pod-pvc.yaml), [`pv-hostpath.yaml`](code/pv-hostpath.yaml), [`pvc-dynamic.yaml`](code/pvc-dynamic.yaml), [`pvc-static.yaml`](code/pvc-static.yaml)


---


<a id="day-56-kubernetes-statefulsets"></a>
