## Day 56 — Kubernetes StatefulSets

**Task**

- Show why a Deployment is wrong for a database: 3 nginx replicas, delete a pod, watch the replacement get a brand-new random name.
- Create a Headless Service (`clusterIP: None`) and confirm `CLUSTER-IP` is `None`.
- Create a 3-replica StatefulSet with `serviceName` and `volumeClaimTemplates` (100Mi RWO); observe ordered creation and one PVC per pod.
- Resolve each pod's stable DNS name from a busybox pod and match the IPs to `kubectl get pods -o wide`.
- Write unique data per pod, delete `web-0`, and prove the same PVC reattaches with the data intact.
- Scale 3 -> 5 -> 3 and confirm pods scale in order while all five PVCs are kept.
- Delete the StatefulSet and Service, confirm the PVCs survive, then remove them by hand.

![Task 1](images/01-deployment-random-names.png)

*Figure 56.1 — Task 1*

### Solution

A Deployment treats every replica as interchangeable: random pod name, no fixed hostname, and one shared or ephemeral volume. That works for stateless web servers, but a database cluster needs each member to keep its identity across restarts - `db-0` must come back as `db-0` and reattach its own disk. A **StatefulSet** provides exactly that: stable names, ordered lifecycle, and a dedicated PVC per replica.

| | Deployment | StatefulSet |
|---|---|---|
| Pod names | Random (`app-7c8bdbbd6c-4d8pp`) | Stable, ordinal (`web-0`, `web-1`, `web-2`) |
| Startup order | All at once | Ordered: `web-0` Ready, then `web-1`, then `web-2` |
| Shutdown order | Any order | Reverse ordinal: `web-2`, `web-1`, `web-0` |
| Storage | Shared PVC or ephemeral | One PVC per pod via `volumeClaimTemplates` |
| Network identity | No stable per-pod hostname | Stable DNS per pod through a Headless Service |
| Typical use | Web/API front ends | MySQL, PostgreSQL, Kafka, etcd, Elasticsearch |

Three pieces make it work together:

- **Headless Service** (`clusterIP: None`) - no virtual IP; DNS returns the individual pod IPs instead.
- **`serviceName`** - points the StatefulSet at that Headless Service so each pod gets an A record.
- **`volumeClaimTemplates`** - stamps out one PVC per ordinal (`web-data-web-0`, `web-data-web-1`, ...) and reuses it for the pod's whole life.

#### Task 1: See the Problem - Random Names and No Identity

Three nginx replicas through a Deployment. The ReplicaSet hash and the random suffix in each pod name are the point of the exercise.

![Task 2](images/02-headless-service.png)

*Figure 56.2 — Task 2*

`deployment-demo.yaml` (in this folder):

Actual output:

**Verify:** none of the three replacements (`bhrk6`, `cwfhj`, `fgsr8`) matches the deleted names (`4d8pp`, `phghc`, `s77t9`). A database replica cannot rely on "find the other nodes and rejoin" if its own hostname changes every restart, and it cannot tell which disk held its data.

#### Task 2: Create a Headless Service

With `clusterIP: None` Kubernetes creates no virtual IP. DNS answers with the pod IPs behind the selector, and - because the pods belong to a StatefulSet - also with one A record per pod.

`headless-service.yaml` (in this folder):

Actual output (trimmed to the fields that matter):

**Verify:** `CLUSTER-IP` and `IP` both show `None`. The selector `app: web` must match the StatefulSet pod labels, otherwise no DNS records are created. `Endpoints` is empty until the pods exist.

#### Task 3: Create a StatefulSet

`serviceName` must equal the Headless Service name. `volumeClaimTemplates` gives every replica its own claim, named `<template>-<statefulset>-<ordinal>`.

![Task 3](images/03-statefulset-ordered.png)

*Figure 56.3 — Task 3*

`statefulset.yaml` (in this folder):

Actual output:

**Verify:** `web-1` does not appear until `web-0` is `Running`, and `web-2` waits for `web-1`. The PVC names follow `<template-name>-<pod-name>`: `web-data-web-0/1/2`, each `Bound` at 100Mi. A Deployment would have created all three at once with a shared claim.

#### Task 4: Stable Network Identity

Each pod's DNS name is `<pod>.<service>.<namespace>.svc.cluster.local`. Because the governing Service is headless, the record points straight at that pod's IP instead of a load-balanced VIP.

Actual output:

The service name itself resolves to all three pod IPs, which is what a client uses to discover every member:

![Task 3](images/04-pvcs.png)

*Figure 56.4 — Task 3*

**Verify:** `10.244.0.12/14/16` from `nslookup` match the `IP` column of `kubectl get pods -o wide` exactly. That is the address a replica uses to reach `web-0` specifically - the basis of primary/replica topologies.

#### Task 5: Stable Storage - Data Survives Pod Deletion

Every pod is bound to its own PVC for life. Delete the pod and the replacement with the same ordinal reattaches the same claim.

Actual output:

The UID changed (`d425bc4f...` -> `1830f71d...`) and the pod IP changed (`.12` -> `.22`), so this really is a new container - yet the name stayed `web-0` and the file still says `Data from web-0`, because the new pod mounted `web-data-web-0` again.

| What was deleted | Pod name after | Volume | Data |
|---|---|---|---|
| Deployment pod | New random name | New/empty | Lost |
| StatefulSet `web-0` | Same `web-0` | Same `web-data-web-0` | Preserved |

![Task 4](images/05-dns-nslookup.png)

*Figure 56.5 — Task 4*

**Verify:** `cat` returns `Data from web-0` before and after deletion. The pod was recreated (new UID, new IP) but its PVC was not - the ordinal is the link between them.

#### Task 6: Ordered Scaling

Scale-up creates pods in ascending ordinal order; scale-down removes them in descending order. PVCs are never deleted on scale-down, so scaling back up reattaches the old data.

Actual output:

**Verify:** after scaling down to 3, only three pods remain but **five PVCs** still exist (`web-data-web-0` through `web-data-web-4`). Scaling back to 5 would put `web-3` and `web-4` on those exact claims, data included.

![Task 5](images/06-data-survives.png)

*Figure 56.6 — Task 5*

#### Task 7: Clean Up

Deleting a StatefulSet is a workload operation, not a storage operation. The PVCs are deliberately left behind.

Actual output:

The `Delete` reclaim policy then removed the backing PVs a few seconds later:

**Verify:** the StatefulSet and Service are gone but all five PVCs survived until deleted explicitly. Only after the PVCs went away did the local-path provisioner reclaim the five PVs.

### Verification

- Deleting the three Deployment pods produced three new random names (`4d8pp/phghc/s77t9` -> `bhrk6/cwfhj/fgsr8`).
- `kubectl get service web-headless` showed `CLUSTER-IP None` and `IP: None`.
- `kubectl get pods -l app=web -w` showed `web-0` reach `Running` before `web-1` was created, and `web-1` before `web-2`; `kubectl get sts web` reported `3/3`.
- `kubectl get pvc` showed `web-data-web-0/1/2`, each `Bound` at 100Mi.
- `nslookup` for `web-0/1/2.web-headless.default.svc.cluster.local` returned `10.244.0.12/14/16`, matching `kubectl get pods -o wide`.
- After `kubectl delete pod web-0` the replacement had a new UID and IP but still served `Data from web-0`.
- Scaling 3 -> 5 created `web-3` then `web-4`; scaling 5 -> 3 terminated `web-4` then `web-3` and left all five PVCs in place.
- Deleting the StatefulSet and Service left the five PVCs intact; they disappeared only after an explicit `kubectl delete pvc`.

![Task 6](images/07-scaling.png)

*Figure 56.7 — Task 6*

### Key Learnings

- Deployments are for interchangeable, stateless replicas; StatefulSets are for members that need a fixed identity (databases, Kafka, etcd).
- Pod names are ordinal and stable (`web-0`, `web-1`); a recreated pod keeps its name even though its UID and IP change.
- Creation is ordered (0 -> 1 -> 2) and termination is reverse-ordered (2 -> 1 -> 0), which lets a primary initialise before replicas join.
- A Headless Service (`clusterIP: None`) removes the VIP and gives each pod its own A record; the StatefulSet's `serviceName` must point at it.
- Per-pod DNS is `<pod>.<service>.<namespace>.svc.cluster.local`; the service name resolves to all pod IPs for discovery.
- `volumeClaimTemplates` creates one PVC per ordinal named `<template>-<statefulset>-<ordinal>` and reattaches it on every restart.
- Scale-down and StatefulSet deletion never remove PVCs - data safety is the default; clean up claims manually.
- `kubectl get sts` is the short form for StatefulSets; `kubectl get pods -w` is the easiest way to see the ordering.

### Troubleshooting / Gotchas

- StatefulSet pods stuck at `0/3`: `serviceName` does not match an existing Headless Service. Check `kubectl get svc` and `kubectl get sts web -o yaml`.
- `web-1` never appears: ordered creation is gated on `web-0` being Ready. `kubectl describe pod web-0` for the real error.
- Pods `Pending` with unbound PVCs: no default StorageClass or no provisioner for the requested class. Check `kubectl get storageclass` and `kubectl describe pvc web-data-web-0`.
- `nslookup` fails or returns NXDOMAIN: wrong FQDN, wrong namespace, or a selector mismatch between Service and pods. Use the full name including `.default.svc.cluster.local`.
- `busybox` `nslookup` exits non-zero when the search list produces NXDOMAIN for short names - harmless; use the FQDN to keep the output clean.
- Custom `index.html` disappears: the volume must be mounted exactly at `/usr/share/nginx/html`, otherwise nginx serves the image's baked-in file.
- PVCs left behind after cleanup: expected. Delete them explicitly or the next run will reuse them.
- Deleting a pod and immediately checking data: wait for `pod/web-0` to be Ready again, otherwise you may exec into the terminating container.

**Code for this day:** [`deployment-demo.yaml`](code/deployment-demo.yaml), [`headless-service.yaml`](code/headless-service.yaml), [`statefulset.yaml`](code/statefulset.yaml)


---


<a id="day-57-resource-requests-limits-and-probes"></a>
