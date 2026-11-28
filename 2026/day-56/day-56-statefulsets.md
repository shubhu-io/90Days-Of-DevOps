# Day 56 - Kubernetes StatefulSets

## Task

- Show why a Deployment is wrong for a database: 3 nginx replicas, delete a pod, watch the replacement get a brand-new random name.
- Create a Headless Service (`clusterIP: None`) and confirm `CLUSTER-IP` is `None`.
- Create a 3-replica StatefulSet with `serviceName` and `volumeClaimTemplates` (100Mi RWO); observe ordered creation and one PVC per pod.
- Resolve each pod's stable DNS name from a busybox pod and match the IPs to `kubectl get pods -o wide`.
- Write unique data per pod, delete `web-0`, and prove the same PVC reattaches with the data intact.
- Scale 3 -> 5 -> 3 and confirm pods scale in order while all five PVCs are kept.
- Delete the StatefulSet and Service, confirm the PVCs survive, then remove them by hand.

## Environment

| OS / Tool | Version / Notes |
|---|---|
| OS | Windows 11 (10.0.26300) + Docker Desktop (WSL2 backend), run on 2026-11-28 |
| Docker | Server `29.9.3` (needed for kind) |
| `kubectl` | Client `v1.36.1`, server `v1.34.0` (minor-version-skew warning, harmless) |
| `kind` | `v0.30.0`, cluster `devops-cluster` reused from Day 50/53/54/55, node `kindest/node:v1.34.0` |
| Cluster | `devops-cluster-control-plane`, Ready, containerd `2.1.3` |
| Images | `nginx:1.25`, `busybox:latest` |
| Storage | Default StorageClass `standard` (`rancher.io/local-path`), `WaitForFirstConsumer` |

The Day 55 cluster was still there, so nothing had to be recreated:

```bash
kubectl get nodes -o wide
kubectl version
kind version
```

```text
NAME                           STATUS   ROLES           AGE    VERSION   INTERNAL-IP   EXTERNAL-IP   OS-IMAGE                         KERNEL-VERSION                      CONTAINER-RUNTIME
devops-cluster-control-plane   Ready    control-plane   3d8h   v1.34.0   172.19.0.2    <none>        Debian GNU/Linux 12 (bookworm)   6.18.58.1-microsoft-standard-WSL2   containerd://2.1.3

Client Version: v1.36.1
Kustomize Version: v5.8.1
Server Version: v1.34.0
Warning: version difference between client (1.36) and server (1.34) exceeds the supported minor version skew of +/-1

kind v0.30.0 go1.24.6 windows/amd64
```

## Solution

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

### Task 1: See the Problem - Random Names and No Identity

Three nginx replicas through a Deployment. The ReplicaSet hash and the random suffix in each pod name are the point of the exercise.

`deployment-demo.yaml` (in this folder):

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: stateless-demo
spec:
  replicas: 3
  selector:
    matchLabels:
      app: stateless-demo
  template:
    metadata:
      labels:
        app: stateless-demo
    spec:
      containers:
      - name: nginx
        image: nginx:1.25
        ports:
        - containerPort: 80
```

```bash
kubectl apply -f deployment-demo.yaml
kubectl wait --for=condition=Ready pod -l app=stateless-demo --timeout=120s
kubectl get pods -l app=stateless-demo
kubectl delete pod -l app=stateless-demo --grace-period=0 --force
kubectl get pods -l app=stateless-demo
kubectl delete deployment stateless-demo
```

Actual output:

```text
deployment.apps/stateless-demo created
pod/stateless-demo-7c8bdbbd6c-4d8pp condition met
pod/stateless-demo-7c8bdbbd6c-phghc condition met
pod/stateless-demo-7c8bdbbd6c-s77t9 condition met
NAME                              READY   STATUS    RESTARTS   AGE
stateless-demo-7c8bdbbd6c-4d8pp   1/1     Running   0          1s
stateless-demo-7c8bdbbd6c-phghc   1/1     Running   0          1s
stateless-demo-7c8bdbbd6c-s77t9   1/1     Running   0          1s
Warning: Immediate deletion does not wait for confirmation that the running resource has been terminated. The resource may continue to run on the cluster indefinitely.
pod "stateless-demo-7c8bdbbd6c-4d8pp" force deleted from default namespace
pod "stateless-demo-7c8bdbbd6c-phghc" force deleted from default namespace
pod "stateless-demo-7c8bdbbd6c-s77t9" force deleted from default namespace
NAME                              READY   STATUS    RESTARTS   AGE
stateless-demo-7c8bdbbd6c-bhrk6   1/1     Running   0          8s
stateless-demo-7c8bdbbd6c-cwfhj   1/1     Running   0          8s
stateless-demo-7c8bdbbd6c-fgsr8   1/1     Running   0          8s
deployment.apps "stateless-demo" deleted from default namespace
```

![Deployment pods return with new random names](screenshots/01-deployment-random-names.png)

**Verify:** none of the three replacements (`bhrk6`, `cwfhj`, `fgsr8`) matches the deleted names (`4d8pp`, `phghc`, `s77t9`). A database replica cannot rely on "find the other nodes and rejoin" if its own hostname changes every restart, and it cannot tell which disk held its data.

### Task 2: Create a Headless Service

With `clusterIP: None` Kubernetes creates no virtual IP. DNS answers with the pod IPs behind the selector, and - because the pods belong to a StatefulSet - also with one A record per pod.

`headless-service.yaml` (in this folder):

```yaml
apiVersion: v1
kind: Service
metadata:
  name: web-headless
  labels:
    app: web
spec:
  clusterIP: None
  selector:
    app: web
  ports:
  - name: http
    port: 80
    targetPort: 80
```

```bash
kubectl apply -f headless-service.yaml
kubectl get service web-headless
kubectl describe service web-headless
```

Actual output (trimmed to the fields that matter):

```text
Warning: spec.SessionAffinity is ignored for headless services
service/web-headless created
NAME           TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
web-headless   ClusterIP   None         <none>        80/TCP    0s

Name:                     web-headless
Namespace:                default
Selector:                 app=web
Type:                     ClusterIP
IP:                       None
IPs:                      None
Port:                     http  80/TCP
TargetPort:               80/TCP
Session Affinity:         None
```

![Headless Service reports CLUSTER-IP None](screenshots/02-headless-service.png)

**Verify:** `CLUSTER-IP` and `IP` both show `None`. The selector `app: web` must match the StatefulSet pod labels, otherwise no DNS records are created. `Endpoints` is empty until the pods exist.

### Task 3: Create a StatefulSet

`serviceName` must equal the Headless Service name. `volumeClaimTemplates` gives every replica its own claim, named `<template>-<statefulset>-<ordinal>`.

`statefulset.yaml` (in this folder):

```yaml
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: web
spec:
  serviceName: web-headless
  replicas: 3
  selector:
    matchLabels:
      app: web
  template:
    metadata:
      labels:
        app: web
    spec:
      containers:
      - name: nginx
        image: nginx:1.25
        ports:
        - containerPort: 80
          name: web
        volumeMounts:
        - name: web-data
          mountPath: /usr/share/nginx/html
  volumeClaimTemplates:
  - metadata:
      name: web-data
    spec:
      accessModes: ["ReadWriteOnce"]
      resources:
        requests:
          storage: 100Mi
```

```bash
kubectl apply -f statefulset.yaml
kubectl get pods -l app=web -w --request-timeout=50s
kubectl get pods -l app=web -o wide
kubectl get sts web
kubectl get pvc
```

Actual output:

```text
statefulset.apps/web created
NAME    READY   STATUS    RESTARTS   AGE
web-0   0/1     Pending   0          0s
web-0   0/1     Pending   0          4s
web-0   0/1     ContainerCreating   0          4s
web-0   1/1     Running             0          5s
web-1   0/1     Pending             0          0s
web-1   0/1     Pending             0          4s
web-1   0/1     ContainerCreating   0          4s
web-1   1/1     Running             0          5s
web-2   0/1     Pending             0          0s
web-2   0/1     Pending             0          4s
web-2   0/1     ContainerCreating   0          4s
web-2   1/1     Running             0          5s
```

```text
NAME    READY   STATUS    RESTARTS   AGE   IP            NODE
web-0   1/1     Running   0          54s   10.244.0.12   devops-cluster-control-plane
web-1   1/1     Running   0          49s   10.244.0.14   devops-cluster-control-plane
web-2   1/1     Running   0          44s   10.244.0.16   devops-cluster-control-plane

NAME   READY   AGE
web    3/3     54s

NAME             STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   AGE
web-data-web-0   Bound    pvc-7eb10bc6-0756-435a-b0a0-a45e0bb8936d   100Mi      RWO            standard       54s
web-data-web-1   Bound    pvc-bc60d528-8c0d-4a4d-af77-5983aeb1dcd0   100Mi      RWO            standard       49s
web-data-web-2   Bound    pvc-11f5ac39-b18c-4bf8-b247-c45a72467aea   100Mi      RWO            standard       44s
```

![StatefulSet creates web-0, web-1, web-2 in order](screenshots/03-statefulset-ordered.png)

![One PersistentVolumeClaim per replica](screenshots/04-pvcs.png)

**Verify:** `web-1` does not appear until `web-0` is `Running`, and `web-2` waits for `web-1`. The PVC names follow `<template-name>-<pod-name>`: `web-data-web-0/1/2`, each `Bound` at 100Mi. A Deployment would have created all three at once with a shared claim.

### Task 4: Stable Network Identity

Each pod's DNS name is `<pod>.<service>.<namespace>.svc.cluster.local`. Because the governing Service is headless, the record points straight at that pod's IP instead of a load-balanced VIP.

```bash
kubectl run dns-check --image=busybox:latest --rm -i --restart=Never -- \
  nslookup web-0.web-headless.default.svc.cluster.local
kubectl run dns-check --image=busybox:latest --rm -i --restart=Never -- \
  nslookup web-1.web-headless.default.svc.cluster.local
kubectl run dns-check --image=busybox:latest --rm -i --restart=Never -- \
  nslookup web-2.web-headless.default.svc.cluster.local
kubectl get pods -o wide -l app=web
```

Actual output:

```text
Server:		10.96.0.10
Address:	10.96.0.10:53

Name:	web-0.web-headless.default.svc.cluster.local
Address: 10.244.0.12

Server:		10.96.0.10
Address:	10.96.0.10:53

Name:	web-1.web-headless.default.svc.cluster.local
Address: 10.244.0.14

Server:		10.96.0.10
Address:	10.96.0.10:53

Name:	web-2.web-headless.default.svc.cluster.local
Address: 10.244.0.16
```

The service name itself resolves to all three pod IPs, which is what a client uses to discover every member:

```bash
kubectl run dns-svc --image=busybox:latest --rm -i --restart=Never -- \
  nslookup web-headless.default.svc.cluster.local
```

```text
Name:	web-headless.default.svc.cluster.local
Address: 10.244.0.14
Name:	web-headless.default.svc.cluster.local
Address: 10.244.0.12
Name:	web-headless.default.svc.cluster.local
Address: 10.244.0.16
```

![Per-pod DNS resolves to each pod IP](screenshots/05-dns-nslookup.png)

**Verify:** `10.244.0.12/14/16` from `nslookup` match the `IP` column of `kubectl get pods -o wide` exactly. That is the address a replica uses to reach `web-0` specifically - the basis of primary/replica topologies.

### Task 5: Stable Storage - Data Survives Pod Deletion

Every pod is bound to its own PVC for life. Delete the pod and the replacement with the same ordinal reattaches the same claim.

```bash
kubectl exec web-0 -- sh -c "echo 'Data from web-0' > /usr/share/nginx/html/index.html"
kubectl exec web-1 -- sh -c "echo 'Data from web-1' > /usr/share/nginx/html/index.html"
kubectl exec web-2 -- sh -c "echo 'Data from web-2' > /usr/share/nginx/html/index.html"
kubectl exec web-0 -- cat /usr/share/nginx/html/index.html
kubectl get pod web-0 -o jsonpath='{.metadata.uid}{"\n"}'
kubectl delete pod web-0
kubectl wait --for=condition=Ready pod/web-0 --timeout=120s
kubectl exec web-0 -- cat /usr/share/nginx/html/index.html
kubectl get pod web-0 -o jsonpath='{.metadata.uid}{"\n"}{.status.podIP}{"\n"}'
```

Actual output:

```text
Data from web-0
d425bc4f-1eeb-49c9-b1f7-ecb9e3d1cc7c
pod "web-0" deleted from default namespace
NAME    READY   STATUS              RESTARTS   AGE
web-0   0/1     ContainerCreating   0          1s
web-1   1/1     Running             0          96s
web-2   1/1     Running             0          91s
pod/web-0 condition met
Data from web-0
1830f71d-457e-48b0-956b-051dadc0f5e9
10.244.0.22
```

The UID changed (`d425bc4f...` -> `1830f71d...`) and the pod IP changed (`.12` -> `.22`), so this really is a new container - yet the name stayed `web-0` and the file still says `Data from web-0`, because the new pod mounted `web-data-web-0` again.

| What was deleted | Pod name after | Volume | Data |
|---|---|---|---|
| Deployment pod | New random name | New/empty | Lost |
| StatefulSet `web-0` | Same `web-0` | Same `web-data-web-0` | Preserved |

![web-0 keeps its data after deletion](screenshots/06-data-survives.png)

**Verify:** `cat` returns `Data from web-0` before and after deletion. The pod was recreated (new UID, new IP) but its PVC was not - the ordinal is the link between them.

### Task 6: Ordered Scaling

Scale-up creates pods in ascending ordinal order; scale-down removes them in descending order. PVCs are never deleted on scale-down, so scaling back up reattaches the old data.

```bash
kubectl scale statefulset web --replicas=5
kubectl get pods -l app=web -w --request-timeout=35s
kubectl get pvc
kubectl scale statefulset web --replicas=3
kubectl get pods -l app=web -w --request-timeout=30s
kubectl get pods -l app=web
kubectl get pvc
```

Actual output:

```text
statefulset.apps/web scaled
NAME    READY   STATUS    RESTARTS   AGE
web-0   1/1     Running   0          12s
web-1   1/1     Running   0          107s
web-2   1/1     Running   0          102s
web-3   0/1     Pending   0          0s
web-3   0/1     Pending   0          3s
web-3   0/1     ContainerCreating   0          3s
web-3   1/1     Running             0          4s
web-4   0/1     Pending             0          0s
web-4   0/1     Pending             0          4s
web-4   0/1     ContainerCreating   0          4s
web-4   1/1     Running             0          5s
```

```text
NAME             STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   AGE
web-data-web-0   Bound    pvc-7eb10bc6-0756-435a-b0a0-a45e0bb8936d   100Mi      RWO            standard       2m31s
web-data-web-1   Bound    pvc-bc60d528-8c0d-4a4d-af77-5983aeb1dcd0   100Mi      RWO            standard       2m26s
web-data-web-2   Bound    pvc-11f5ac39-b18c-4bf8-b247-c45a72467aea   100Mi      RWO            standard       2m21s
web-data-web-3   Bound    pvc-f383b7ad-d093-479c-9507-312211f902d1   100Mi      RWO            standard       39s
web-data-web-4   Bound    pvc-8656febb-d591-4df6-b62b-2ed6ac4fb36f   100Mi      RWO            standard       35s
```

```text
statefulset.apps/web scaled
NAME    READY   STATUS        RESTARTS   AGE
web-0   1/1     Running       0          51s
web-1   1/1     Running       0          2m26s
web-2   1/1     Running       0          2m21s
web-3   1/1     Running       0          39s
web-4   1/1     Terminating   0          35s
web-4   0/1     Completed     0          35s
web-3   1/1     Terminating   0          40s
web-3   0/1     Completed     0          40s
```

```text
NAME    READY   STATUS    RESTARTS   AGE
web-0   1/1     Running   0          87s
web-1   1/1     Running   0          3m2s
web-2   1/1     Running   0          2m57s

NAME             STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   AGE
web-data-web-0   Bound    pvc-7eb10bc6-0756-435a-b0a0-a45e0bb8936d   100Mi      RWO            standard       3m7s
web-data-web-1   Bound    pvc-bc60d528-8c0d-4a4d-af77-5983aeb1dcd0   100Mi      RWO            standard       3m2s
web-data-web-2   Bound    pvc-11f5ac39-b18c-4bf8-b247-c45a72467aea   100Mi      RWO            standard       2m57s
web-data-web-3   Bound    pvc-f383b7ad-d093-479c-9507-312211f902d1   100Mi      RWO            standard       75s
web-data-web-4   Bound    pvc-8656febb-d591-4df6-b62b-2ed6ac4fb36f   100Mi      RWO            standard       71s
```

![Scale to 5, back to 3 - PVCs remain](screenshots/07-scaling.png)

**Verify:** after scaling down to 3, only three pods remain but **five PVCs** still exist (`web-data-web-0` through `web-data-web-4`). Scaling back to 5 would put `web-3` and `web-4` on those exact claims, data included.

### Task 7: Clean Up

Deleting a StatefulSet is a workload operation, not a storage operation. The PVCs are deliberately left behind.

```bash
kubectl delete statefulset web
kubectl delete service web-headless
kubectl get pods -l app=web
kubectl get pvc
kubectl delete pvc web-data-web-0 web-data-web-1 web-data-web-2 web-data-web-3 web-data-web-4
kubectl get pods,pvc,sts,svc -l app=web
kubectl get pv
```

Actual output:

```text
statefulset.apps "web" deleted from default namespace
service "web-headless" deleted from default namespace

NAME    READY   STATUS        RESTARTS   AGE
web-0   1/1     Terminating   0          94s
web-1   1/1     Terminating   0          3m9s
web-2   0/1     Completed     0          3m4s

NAME             STATUS   VOLUME                                     CAPACITY   ACCESS MODES   STORAGECLASS   AGE
web-data-web-0   Bound    pvc-7eb10bc6-0756-435a-b0a0-a45e0bb8936d   100Mi      RWO            standard       3m14s
web-data-web-1   Bound    pvc-bc60d528-8c0d-4a4d-af77-5983aeb1dcd0   100Mi      RWO            standard       3m9s
web-data-web-2   Bound    pvc-11f5ac39-b18c-4bf8-b247-c45a72467aea   100Mi      RWO            standard       3m4s
web-data-web-3   Bound    pvc-f383b7ad-d093-479c-9507-312211f902d1   100Mi      RWO            standard       82s
web-data-web-4   Bound    pvc-8656febb-d591-4df6-b62b-2ed6ac4fb36f   100Mi      RWO            standard       78s

persistentvolumeclaim "web-data-web-0" deleted from default namespace
persistentvolumeclaim "web-data-web-1" deleted from default namespace
persistentvolumeclaim "web-data-web-2" deleted from default namespace
persistentvolumeclaim "web-data-web-3" deleted from default namespace
persistentvolumeclaim "web-data-web-4" deleted from default namespace

No resources found in default namespace.
```

The `Delete` reclaim policy then removed the backing PVs a few seconds later:

```text
$ kubectl get pv
No resources found
```

**Verify:** the StatefulSet and Service are gone but all five PVCs survived until deleted explicitly. Only after the PVCs went away did the local-path provisioner reclaim the five PVs.

## Commands Used

```bash
kubectl apply -f deployment-demo.yaml
kubectl wait --for=condition=Ready pod -l app=stateless-demo --timeout=120s
kubectl get pods -l app=stateless-demo
kubectl delete pod -l app=stateless-demo --grace-period=0 --force
kubectl get pods -l app=stateless-demo
kubectl delete deployment stateless-demo

kubectl apply -f headless-service.yaml
kubectl get service web-headless
kubectl describe service web-headless

kubectl apply -f statefulset.yaml
kubectl get pods -l app=web -w --request-timeout=50s
kubectl get pods -l app=web -o wide
kubectl get sts web
kubectl get pvc

kubectl run dns-check --image=busybox:latest --rm -i --restart=Never -- nslookup web-0.web-headless.default.svc.cluster.local
kubectl run dns-check --image=busybox:latest --rm -i --restart=Never -- nslookup web-1.web-headless.default.svc.cluster.local
kubectl run dns-check --image=busybox:latest --rm -i --restart=Never -- nslookup web-2.web-headless.default.svc.cluster.local
kubectl run dns-svc --image=busybox:latest --rm -i --restart=Never -- nslookup web-headless.default.svc.cluster.local

kubectl exec web-0 -- sh -c "echo 'Data from web-0' > /usr/share/nginx/html/index.html"
kubectl exec web-1 -- sh -c "echo 'Data from web-1' > /usr/share/nginx/html/index.html"
kubectl exec web-2 -- sh -c "echo 'Data from web-2' > /usr/share/nginx/html/index.html"
kubectl exec web-0 -- cat /usr/share/nginx/html/index.html
kubectl delete pod web-0
kubectl wait --for=condition=Ready pod/web-0 --timeout=120s
kubectl exec web-0 -- cat /usr/share/nginx/html/index.html

kubectl scale statefulset web --replicas=5
kubectl get pods -l app=web -w --request-timeout=35s
kubectl get pvc
kubectl scale statefulset web --replicas=3
kubectl get pods -l app=web -w --request-timeout=30s
kubectl get pods -l app=web
kubectl get pvc

kubectl delete statefulset web
kubectl delete service web-headless
kubectl get pvc
kubectl delete pvc web-data-web-0 web-data-web-1 web-data-web-2 web-data-web-3 web-data-web-4
kubectl get pods,pvc,sts,svc -l app=web
kubectl get pv
```

## Verification

- Deleting the three Deployment pods produced three new random names (`4d8pp/phghc/s77t9` -> `bhrk6/cwfhj/fgsr8`).
- `kubectl get service web-headless` showed `CLUSTER-IP None` and `IP: None`.
- `kubectl get pods -l app=web -w` showed `web-0` reach `Running` before `web-1` was created, and `web-1` before `web-2`; `kubectl get sts web` reported `3/3`.
- `kubectl get pvc` showed `web-data-web-0/1/2`, each `Bound` at 100Mi.
- `nslookup` for `web-0/1/2.web-headless.default.svc.cluster.local` returned `10.244.0.12/14/16`, matching `kubectl get pods -o wide`.
- After `kubectl delete pod web-0` the replacement had a new UID and IP but still served `Data from web-0`.
- Scaling 3 -> 5 created `web-3` then `web-4`; scaling 5 -> 3 terminated `web-4` then `web-3` and left all five PVCs in place.
- Deleting the StatefulSet and Service left the five PVCs intact; they disappeared only after an explicit `kubectl delete pvc`.

## Key Learnings

- Deployments are for interchangeable, stateless replicas; StatefulSets are for members that need a fixed identity (databases, Kafka, etcd).
- Pod names are ordinal and stable (`web-0`, `web-1`); a recreated pod keeps its name even though its UID and IP change.
- Creation is ordered (0 -> 1 -> 2) and termination is reverse-ordered (2 -> 1 -> 0), which lets a primary initialise before replicas join.
- A Headless Service (`clusterIP: None`) removes the VIP and gives each pod its own A record; the StatefulSet's `serviceName` must point at it.
- Per-pod DNS is `<pod>.<service>.<namespace>.svc.cluster.local`; the service name resolves to all pod IPs for discovery.
- `volumeClaimTemplates` creates one PVC per ordinal named `<template>-<statefulset>-<ordinal>` and reattaches it on every restart.
- Scale-down and StatefulSet deletion never remove PVCs - data safety is the default; clean up claims manually.
- `kubectl get sts` is the short form for StatefulSets; `kubectl get pods -w` is the easiest way to see the ordering.

## Troubleshooting / Gotchas

- StatefulSet pods stuck at `0/3`: `serviceName` does not match an existing Headless Service. Check `kubectl get svc` and `kubectl get sts web -o yaml`.
- `web-1` never appears: ordered creation is gated on `web-0` being Ready. `kubectl describe pod web-0` for the real error.
- Pods `Pending` with unbound PVCs: no default StorageClass or no provisioner for the requested class. Check `kubectl get storageclass` and `kubectl describe pvc web-data-web-0`.
- `nslookup` fails or returns NXDOMAIN: wrong FQDN, wrong namespace, or a selector mismatch between Service and pods. Use the full name including `.default.svc.cluster.local`.
- `busybox` `nslookup` exits non-zero when the search list produces NXDOMAIN for short names - harmless; use the FQDN to keep the output clean.
- Custom `index.html` disappears: the volume must be mounted exactly at `/usr/share/nginx/html`, otherwise nginx serves the image's baked-in file.
- PVCs left behind after cleanup: expected. Delete them explicitly or the next run will reuse them.
- Deleting a pod and immediately checking data: wait for `pod/web-0` to be Ready again, otherwise you may exec into the terminating container.

## Screenshots

All screenshots are embedded above, directly under the task they prove. Files live in `screenshots/`:

- `01-deployment-random-names.png` - Task 1
- `02-headless-service.png` - Task 2
- `03-statefulset-ordered.png` - Task 3
- `04-pvcs.png` - Task 3
- `05-dns-nslookup.png` - Task 4
- `06-data-survives.png` - Task 5
- `07-scaling.png` - Task 6

Pod names, UIDs, IPs and ages are from the actual run on 2026-11-28; substitute your own output when you re-capture them.
