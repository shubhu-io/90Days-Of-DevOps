# Day 57 - Resource Requests, Limits, and Probes

## Task

- Set CPU/memory requests and limits on a Pod and identify its QoS class.
- Trigger and observe `OOMKilled` (exit 137) with a memory-stress container.
- Create an unschedulable Pod (excessive requests) and read the scheduler event.
- Configure liveness, readiness, and startup probes and observe their different failure behaviours.
- Clean up all Pods and Services.

## Environment

| Tool / Account | Version / Notes |
|---|---|
| OS | Windows 11 (10.0.26300) + Docker Desktop (WSL2 backend), run on 2026-11-29 |
| Docker | Server `29.9.3` |
| `kubectl` | Client `v1.36.1`, server `v1.34.0` (minor-version-skew warning, harmless) |
| `kind` | `v0.30.0`, cluster `devops-cluster` recreated for this day, node `kindest/node:v1.34.0` |
| Cluster | `devops-cluster-control-plane`, Ready, containerd `2.1.3` |
| Images | `nginx:1.25`, `busybox:latest`, `polinux/stress:latest` |
| Units | CPU in millicores (`100m` = 0.1 core), memory in `Mi`/`Gi` |

Docker Desktop was started, the old kind cluster was gone, so it was recreated:

```bash
kind create cluster --name devops-cluster --wait 180s
kubectl get nodes -o wide
kubectl version
```

```text
NAME                           STATUS   ROLES           AGE   VERSION   INTERNAL-IP   EXTERNAL-IP   OS-IMAGE                         KERNEL-VERSION                      CONTAINER-RUNTIME
devops-cluster-control-plane   Ready    control-plane   29s   v1.34.0   172.19.0.2    <none>        Debian GNU/Linux 12 (bookworm)   6.18.58.1-microsoft-standard-WSL2   containerd://2.1.3

Client Version: v1.36.1
Kustomize Version: v5.8.1
Server Version: v1.34.0
Warning: version difference between client (1.36) and server (1.34) exceeds the supported minor version skew of +/-1
```

## Solution

### Task 1: Resource Requests and Limits

Requests reserve scheduling space (the scheduler places the Pod only where those requests fit); limits enforce runtime maxima (kubelet throttles CPU or kills memory). Different values give QoS `Burstable`.

`pod-resources.yaml` (in this folder):

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: resources-demo
spec:
  restartPolicy: Never
  containers:
  - name: nginx
    image: nginx:1.25
    ports:
    - containerPort: 80
    resources:
      requests:
        cpu: 100m
        memory: 128Mi
      limits:
        cpu: 250m
        memory: 256Mi
```

```bash
kubectl apply -f pod-resources.yaml
kubectl describe pod resources-demo
```

Real output:

```text
pod/resources-demo created

Name:             resources-demo
Namespace:        default
Node:             devops-cluster-control-plane/172.19.0.2
Status:           Running
IP:               10.244.0.5
Containers:
  nginx:
    Image:          nginx:1.25
    Limits:
      cpu:     250m
      memory:  256Mi
    Requests:
      cpu:        100m
      memory:     128Mi
    Restart Count:  0
QoS Class:                   Burstable
```

`describe` shows `Requests: cpu 100m, memory 128Mi`, `Limits: cpu 250m, memory 256Mi`, `QoS Class: Burstable`. Equal requests/limits would be `Guaranteed`; no resources at all would be `BestEffort`.

**Verify:** The Pod is `Burstable` because requests and limits differ.

### Task 2: OOMKilled — Exceeding Memory Limits

CPU over limit is throttled; memory over limit is incompressible, so the kernel OOM-killer terminates the container with exit 137 (128 + SIGKILL).

`pod-oomkilled.yaml` (in this folder):

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: oom-demo
spec:
  restartPolicy: Never
  containers:
  - name: stress
    image: polinux/stress:latest
    command: ["stress"]
    args: ["--vm", "1", "--vm-bytes", "200M", "--vm-hang", "1"]
    resources:
      requests:
        cpu: 100m
        memory: 50Mi
      limits:
        cpu: 250m
        memory: 100Mi
```

Why 200M vs 100Mi: the stressor allocates twice the allowed memory, guaranteeing the kernel OOM-killer fires.

```bash
kubectl apply -f pod-oomkilled.yaml
kubectl get pod oom-demo
kubectl describe pod oom-demo
kubectl logs oom-demo --previous
```

Real output:

```text
pod/oom-demo created

NAME       READY   STATUS      RESTARTS   AGE
oom-demo   0/1     OOMKilled   0          20s

    State:          Terminated
      Reason:       OOMKilled
      Exit Code:    137
    Restart Count:  0
    Limits:
      cpu:     250m
      memory:  100Mi
    Requests:
      cpu:        100m
      memory:     50Mi
```

With `restartPolicy: Never` the Pod stays `OOMKilled`/`Error` — there is no restart loop. `kubectl logs --previous` returns `previous terminated container "stress" not found`, because the container was killed on its first (and only) run.

**Verify:** An OOMKilled container exits with code `137` (128 + SIGKILL).

### Task 3: Pending Pod — Requesting Too Much

The scheduler refuses placement if no node can satisfy requests, leaving the Pod `Pending` forever.

`pod-pending.yaml` (in this folder):

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: pending-demo
spec:
  restartPolicy: Never
  containers:
  - name: nginx
    image: nginx:1.25
    resources:
      requests:
        cpu: "100"
        memory: 128Gi
      limits:
        cpu: "100"
        memory: 128Gi
```

```bash
kubectl apply -f pod-pending.yaml
kubectl get pod pending-demo
kubectl describe pod pending-demo
```

Real output:

```text
pod/pending-demo created

NAME           READY   STATUS    RESTARTS   AGE
pending-demo   0/1     Pending   0          8s

Events:
  Type     Reason            Age   From               Message
  ----     ------            ----  ----               -------
  Warning  FailedScheduling  8s    default-scheduler  0/1 nodes are available: 1 Insufficient cpu, 1 Insufficient memory. no new claims to deallocate, preemption: 0/1 nodes are available: 1 Preemption is not helpful for scheduling.
```

The reason is `FailedScheduling` with `0/1 nodes are available: 1 Insufficient cpu, 1 Insufficient memory` — the scheduler also confirms preemption would not help. Delete it promptly so it does not confuse later tasks.

```bash
kubectl delete pod pending-demo --ignore-not-found
```

**Verify:** The scheduler event is `FailedScheduling` / `Insufficient cpu, Insufficient memory`.

### Task 4: Liveness Probe

Liveness failure restarts the container. This Pod deletes its own health file after 30s; the `exec` probe then fails 3 times and triggers a restart.

`pod-liveness.yaml` (in this folder):

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: liveness-demo
spec:
  restartPolicy: Always
  containers:
  - name: busybox
    image: busybox:latest
    command: ["sh", "-c", "touch /tmp/healthy; sleep 30; rm -f /tmp/healthy; sleep 3600"]
    livenessProbe:
      exec:
        command: ["cat", "/tmp/healthy"]
      initialDelaySeconds: 5
      periodSeconds: 5
      failureThreshold: 3
```

```bash
kubectl apply -f pod-liveness.yaml
kubectl get pod liveness-demo
kubectl describe pod liveness-demo
```

Real output:

```text
pod/liveness-demo created

NAME            READY   STATUS    RESTARTS      AGE
liveness-demo   1/1     Running   3 (37s ago)   4m22s

    Liveness:       exec [cat /tmp/healthy] delay=5s timeout=1s period=5s #success=1 #failure=3

Events:
  Warning  Unhealthy  38s (x3 over 40s)  kubelet  spec.containers{busybox}: Liveness probe failed: cat: can't open '/tmp/healthy': No such file or directory
  Normal   Killing    38s                kubelet  Container busybox failed liveness probe, will be restarted
  Normal   Started    6s                 kubelet  Started container busybox
```

Timeline: the file is deleted at t=30s, probes fail at ~35/40/45s, the third failure crosses `failureThreshold: 3`, and kubelet sends SIGTERM. The default 30s termination grace means the replacement container actually starts ~30s later, so `RESTARTS` increments around t=75s. Because each new container repeats the same 30s health window, the cycle continues — after 4m22s the count was already 3.

**Verify:** The container restarted; `RESTARTS` is `3` after 4m22s (1 at ~75s, then repeats).

### Task 5: Readiness Probe

Readiness failure removes the Pod from Service endpoints but never restarts it. Breaking the nginx content simulates a bad deploy.

`pod-readiness.yaml` (in this folder):

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: readiness-demo
  labels:
    app: readiness-demo
spec:
  containers:
  - name: nginx
    image: nginx:1.25
    ports:
    - containerPort: 80
    readinessProbe:
      httpGet:
        path: /
        port: 80
      initialDelaySeconds: 5
      periodSeconds: 5
```

```bash
kubectl apply -f pod-readiness.yaml
kubectl expose pod readiness-demo --port=80 --name=readiness-svc
kubectl get pod readiness-demo
kubectl get endpoints readiness-svc
kubectl exec readiness-demo -- rm /usr/share/nginx/html/index.html
sleep 15
kubectl get pod readiness-demo
kubectl get endpoints readiness-svc
kubectl describe pod readiness-demo
```

Real output:

```text
pod/readiness-demo created
service/readiness-svc exposed

NAME             READY   STATUS    RESTARTS   AGE
readiness-demo   1/1     Running   0          7s

NAME            ENDPOINTS       AGE
readiness-svc   10.244.0.8:80   7s

NAME             READY   STATUS    RESTARTS   AGE
readiness-demo   0/1     Running   0          23s

NAME            ENDPOINTS   AGE
readiness-svc               23s

    Restart Count:  0
    Readiness:      http-get http://:80/ delay=5s timeout=1s period=5s #success=1 #failure=3
  Warning  Unhealthy  1s (x4 over 11s)  kubelet  spec.containers{nginx}: Readiness probe failed: HTTP probe failed with statuscode: 403
```

Note the probe status is `403`, not `404`: with `index.html` gone, nginx refuses the directory listing rather than returning a missing-file response. `kubectl get endpoints` also warns that the v1 Endpoints API is deprecated in v1.33+ in favour of EndpointSlices — the behaviour is unchanged.

**Verify:** No, the container was not restarted — `RESTARTS` stayed `0`; readiness only gates traffic.

### Task 6: Startup Probe

While the startup probe runs, liveness/readiness are disabled, giving slow containers a grace budget. Here the app needs 20s; the startup probe allows 60s (5s x 12).

`pod-startup.yaml` (in this folder):

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: startup-demo
spec:
  restartPolicy: Never
  containers:
  - name: busybox
    image: busybox:latest
    command: ["sh", "-c", "sleep 20; touch /tmp/started; sleep 3600"]
    startupProbe:
      exec:
        command: ["cat", "/tmp/started"]
      periodSeconds: 5
      failureThreshold: 12
    livenessProbe:
      exec:
        command: ["cat", "/tmp/started"]
      periodSeconds: 5
      failureThreshold: 3
```

```bash
kubectl apply -f pod-startup.yaml
kubectl get pod startup-demo
kubectl describe pod startup-demo
```

Real output:

```text
pod/startup-demo created

# at 10s: still starting, startup probe failing
NAME           READY   STATUS    RESTARTS   AGE
startup-demo   0/1     Running   0          10s

# at 31s: startup probe passed, Pod Ready
NAME           READY   STATUS    RESTARTS   AGE
startup-demo   1/1     Running   0          31s

    Startup:        exec [cat /tmp/started] delay=0s timeout=1s period=5s #success=1 #failure=12
    Liveness:       exec [cat /tmp/started] delay=0s timeout=1s period=5s #success=1 #failure=3

Events:
  Warning  Unhealthy  10s (x4 over 25s)  kubelet  spec.containers{busybox}: Startup probe failed: cat: can't open '/tmp/started': No such file or directory
```

I also tested the counter-case with `failureThreshold: 2` (10s budget) on a throwaway Pod:

```text
NAME                READY   STATUS   RESTARTS   AGE
startup-too-short   0/1     Error    0          60s

    State:          Terminated
      Reason:       Error
      Exit Code:    137
    Restart Count:  0

Events:
  Warning  Unhealthy  29s  kubelet  Startup probe failed: cat: can't open '/tmp/started': No such file or directory
  Normal   Killing    29s  kubelet  Stopping container busybox
```

With `failureThreshold: 2` the 10s budget expires before the 20s app is ready, kubelet kills the container (exit 137 after the 30s grace), and with `restartPolicy: Never` the Pod ends in `Error`. Under `restartPolicy: Always` the same manifest would loop in `CrashLoopBackOff`. With 12 (60s budget) startup succeeds once and liveness takes over afterwards.

**Verify:** With `failureThreshold: 2`, the container is killed before it can start and restarts in a loop (`CrashLoopBackOff` with `restartPolicy: Always`).

### Task 7: Clean Up

```bash
kubectl delete pod resources-demo oom-demo liveness-demo readiness-demo startup-demo --ignore-not-found
kubectl delete service readiness-svc --ignore-not-found
kubectl get pods,services
```

```text
pod "resources-demo" deleted from default namespace
pod "oom-demo" deleted from default namespace
pod "liveness-demo" deleted from default namespace
pod "startup-demo" deleted from default namespace
pod "startup-too-short" deleted from default namespace

NAME                 TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
service/kubernetes   ClusterIP   10.96.0.1    <none>        443/TCP   6m34s
```

## Commands Used

```bash
kind create cluster --name devops-cluster --wait 180s
kubectl get nodes -o wide
kubectl version

kubectl apply -f pod-resources.yaml
kubectl describe pod resources-demo

kubectl apply -f pod-oomkilled.yaml
kubectl get pod oom-demo
kubectl describe pod oom-demo
kubectl logs oom-demo --previous

kubectl apply -f pod-pending.yaml
kubectl get pod pending-demo
kubectl describe pod pending-demo
kubectl delete pod pending-demo --ignore-not-found

kubectl apply -f pod-liveness.yaml
kubectl get pod liveness-demo
kubectl describe pod liveness-demo

kubectl apply -f pod-readiness.yaml
kubectl expose pod readiness-demo --port=80 --name=readiness-svc
kubectl get pod readiness-demo
kubectl get endpoints readiness-svc
kubectl exec readiness-demo -- rm /usr/share/nginx/html/index.html
sleep 15
kubectl get pod readiness-demo
kubectl get endpoints readiness-svc
kubectl describe pod readiness-demo

kubectl apply -f pod-startup.yaml
kubectl get pod startup-demo
kubectl describe pod startup-demo

kubectl delete pod resources-demo oom-demo liveness-demo readiness-demo startup-demo --ignore-not-found
kubectl delete service readiness-svc --ignore-not-found
kubectl get pods,services
```

## Verification

- `kubectl describe pod resources-demo` showed Requests `cpu 100m / memory 128Mi`, Limits `cpu 250m / memory 256Mi`, `QoS Class: Burstable`. ✅
- `kubectl get pod oom-demo` showed `STATUS OOMKilled`; `describe` showed `Reason: OOMKilled`, `Exit Code: 137`. ✅
- `kubectl get pod pending-demo` stayed `Pending`; `describe` Events showed `FailedScheduling: 0/1 nodes are available: 1 Insufficient cpu, 1 Insufficient memory`. ✅
- `kubectl get pod liveness-demo` showed `RESTARTS 3 (37s ago)` after 4m22s, with `Unhealthy` x3 and `Killing` events. ✅
- `kubectl get pod readiness-demo` showed `0/1 READY` with `RESTARTS 0` after breaking the page, and `kubectl get endpoints readiness-svc` became empty (`<none>`). ✅
- `kubectl describe pod startup-demo` showed the startup probe failing until ~20s, then `1/1` Ready with `RESTARTS 0`; the `failureThreshold: 2` variant was killed and ended in `Error`. ✅

## Key Learnings

- Requests = scheduling guarantee (the scheduler bins Pods by the sum of requests); limits = runtime ceiling (kubelet enforcement).
- CPU is compressible (throttled over limit); memory is incompressible (killed over limit via the OOM killer).
- Units: `1` CPU = `1000m`; `128Mi` = mebibytes, `128Gi` = gibibytes; always quote large CPU values (`"100"`) in YAML.
- QoS classes: `Guaranteed` (every container requests == limits), `Burstable` (at least one differs), `BestEffort` (no requests/limits).
- Probe types: `httpGet`, `exec`, `tcpSocket`; timing knobs `initialDelaySeconds`, `periodSeconds`, `successThreshold`, `failureThreshold`.
- Liveness failure = restart the container; readiness failure = remove from endpoints (no restart); startup failure = kill and restart (and it gates the other two).
- Startup probes exist for slow apps (JVM warmup, migrations) so liveness does not kill a container that is still starting.
- Exit 137 = 128 + SIGKILL, the signature of OOMKilled; scheduler `Pending` reasons appear only in Pod Events.
- The default 30s `terminationGracePeriodSeconds` makes probe-triggered restarts look delayed: the `Killing` event fires first, the new container starts ~30s later.
- With `restartPolicy: Never`, a killed container leaves the Pod in `OOMKilled`/`Error`; `CrashLoopBackOff` only appears with `restartPolicy: Always`.

## Troubleshooting / Gotchas

- OOM Pod shows `Completed` instead of `OOMKilled`: stress args too small or memory limit too generous — verify `--vm-bytes 200M` vs `limits.memory: 100Mi`.
- `kubectl logs --previous` says `previous terminated container "stress" not found`: expected with `restartPolicy: Never`, since there was no earlier instance to read.
- `pending-demo` never schedules but blocks `kubectl get pods -w` watches: delete it before probe tasks or its `Pending` status confuses output.
- Liveness seems not to restart: check `kubectl describe pod` for the `Killing` event, then wait out the 30s termination grace — `RESTARTS` only increments when the new container starts.
- Readiness stays `1/1` after `rm index.html`: nginx may still serve from cache or the probe period has not elapsed — wait 15s and look for the `Unhealthy` event. The probe reports `403`, not `404`, because nginx refuses the directory listing.
- `kubectl expose pod` fails with `AlreadyExists`: a previous `readiness-svc` exists — delete the service first.
- `polinux/stress` image pull slow or rate-limited: pre-pull with `docker pull polinux/stress:latest` or substitute `busybox` + `tail /dev/zero`; keep the 100Mi limit to still trigger OOM.
- `kind` not found in PowerShell: it may be installed outside `PATH` (here `C:\Users\Shubh\bin\kind.exe`); call it by full path or add the folder to `PATH`.
- Docker Desktop must be running before `kind create cluster`; if the context exists but `kubectl get nodes` fails with `dial tcp 127.0.0.1:16443`, the cluster containers are gone — recreate the cluster.

## Screenshots

All 6 screenshots are embedded below; the files live in `screenshots/`.

![kubectl describe pod resources-demo (Requests, Limits, QoS Burstable)](screenshots/01-resources-describe.png)
![kubectl get pod oom-demo showing STATUS OOMKilled, Reason: OOMKilled, Exit Code: 137](screenshots/02-oomkilled.png)
![kubectl get pod pending-demo (Pending) plus describe Events (FailedScheduling, insufficient cpu/memory)](screenshots/03-pending.png)
![kubectl get pod liveness-demo with RESTARTS 3 plus Unhealthy and Killing events](screenshots/04-liveness-restart.png)
![kubectl get pod readiness-demo (0/1) with RESTARTS 0 plus empty kubectl get endpoints readiness-svc](screenshots/05-readiness-notready.png)
![kubectl get pod startup-demo (0/1 then 1/1) plus describe showing startup and liveness probes](screenshots/06-startup.png)

What each image shows:

- `01-resources-describe.png` — `kubectl describe pod resources-demo` (Requests `100m/128Mi`, Limits `250m/256Mi`, QoS `Burstable`).
- `02-oomkilled.png` — `kubectl get pod oom-demo` (`OOMKilled`) plus `describe` (`Reason: OOMKilled`, `Exit Code: 137`, `Restart Count: 0`).
- `03-pending.png` — `kubectl get pod pending-demo` (`Pending`) plus `describe` Events (`FailedScheduling`, insufficient cpu/memory).
- `04-liveness-restart.png` — `kubectl get pod liveness-demo` (`RESTARTS 3`) plus `Unhealthy` x3 and `Killing` events.
- `05-readiness-notready.png` — endpoints before/after (`10.244.0.8:80` → `<none>`), `0/1` READY with `RESTARTS 0`, and the readiness `403`.
- `06-startup.png` — `kubectl get pod startup-demo` at 10s (`0/1`) and 31s (`1/1`), plus the startup/liveness probe definitions and startup failure event.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
