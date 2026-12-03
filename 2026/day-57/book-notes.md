## Day 57 — Resource Requests, Limits, and Probes

**Task**

- Set CPU/memory requests and limits on a Pod and identify its QoS class.
- Trigger and observe `OOMKilled` (exit 137) with a memory-stress container.
- Create an unschedulable Pod (excessive requests) and read the scheduler event.
- Configure liveness, readiness, and startup probes and observe their different failure behaviours.
- Clean up all Pods and Services.

![`kubectl describe pod resources-demo` (Requests `100m/128Mi`, Limits `250m/256Mi`, QoS `Burstable`).](images/01-resources-describe.png)

*Figure 57.1 — `kubectl describe pod resources-demo` (Requests `100m/128Mi`, Limits `250m/256Mi`, QoS `Burstable`).*

### Solution

#### Task 1: Resource Requests and Limits

Requests reserve scheduling space (the scheduler places the Pod only where those requests fit); limits enforce runtime maxima (kubelet throttles CPU or kills memory). Different values give QoS `Burstable`.

`pod-resources.yaml` (in this folder):

Real output:

`describe` shows `Requests: cpu 100m, memory 128Mi`, `Limits: cpu 250m, memory 256Mi`, `QoS Class: Burstable`. Equal requests/limits would be `Guaranteed`; no resources at all would be `BestEffort`.

**Verify:** The Pod is `Burstable` because requests and limits differ.

#### Task 2: OOMKilled — Exceeding Memory Limits

CPU over limit is throttled; memory over limit is incompressible, so the kernel OOM-killer terminates the container with exit 137 (128 + SIGKILL).

`pod-oomkilled.yaml` (in this folder):

Why 200M vs 100Mi: the stressor allocates twice the allowed memory, guaranteeing the kernel OOM-killer fires.

![`kubectl get pod oom-demo` (`OOMKilled`) plus `describe` (`Reason: OOMKilled`, `Exit Code: 137`, `Restart Count: 0`).](images/02-oomkilled.png)

*Figure 57.2 — `kubectl get pod oom-demo` (`OOMKilled`) plus `describe` (`Reason: OOMKilled`, `Exit Code: 137`, `Restart Count: 0`).*

Real output:

With `restartPolicy: Never` the Pod stays `OOMKilled`/`Error` — there is no restart loop. `kubectl logs --previous` returns `previous terminated container "stress" not found`, because the container was killed on its first (and only) run.

**Verify:** An OOMKilled container exits with code `137` (128 + SIGKILL).

#### Task 3: Pending Pod — Requesting Too Much

The scheduler refuses placement if no node can satisfy requests, leaving the Pod `Pending` forever.

`pod-pending.yaml` (in this folder):

Real output:

The reason is `FailedScheduling` with `0/1 nodes are available: 1 Insufficient cpu, 1 Insufficient memory` — the scheduler also confirms preemption would not help. Delete it promptly so it does not confuse later tasks.

![`kubectl get pod pending-demo` (`Pending`) plus `describe` Events (`FailedScheduling`, insufficient cpu/memory).](images/03-pending.png)

*Figure 57.3 — `kubectl get pod pending-demo` (`Pending`) plus `describe` Events (`FailedScheduling`, insufficient cpu/memory).*

**Verify:** The scheduler event is `FailedScheduling` / `Insufficient cpu, Insufficient memory`.

#### Task 4: Liveness Probe

Liveness failure restarts the container. This Pod deletes its own health file after 30s; the `exec` probe then fails 3 times and triggers a restart.

`pod-liveness.yaml` (in this folder):

Real output:

Timeline: the file is deleted at t=30s, probes fail at ~35/40/45s, the third failure crosses `failureThreshold: 3`, and kubelet sends SIGTERM. The default 30s termination grace means the replacement container actually starts ~30s later, so `RESTARTS` increments around t=75s. Because each new container repeats the same 30s health window, the cycle continues — after 4m22s the count was already 3.

**Verify:** The container restarted; `RESTARTS` is `3` after 4m22s (1 at ~75s, then repeats).

![`kubectl get pod liveness-demo` (`RESTARTS 3`) plus `Unhealthy` x3 and `Killing` events.](images/04-liveness-restart.png)

*Figure 57.4 — `kubectl get pod liveness-demo` (`RESTARTS 3`) plus `Unhealthy` x3 and `Killing` events.*

#### Task 5: Readiness Probe

Readiness failure removes the Pod from Service endpoints but never restarts it. Breaking the nginx content simulates a bad deploy.

`pod-readiness.yaml` (in this folder):

Real output:

Note the probe status is `403`, not `404`: with `index.html` gone, nginx refuses the directory listing rather than returning a missing-file response. `kubectl get endpoints` also warns that the v1 Endpoints API is deprecated in v1.33+ in favour of EndpointSlices — the behaviour is unchanged.

**Verify:** No, the container was not restarted — `RESTARTS` stayed `0`; readiness only gates traffic.

![endpoints before/after (`10.244.0.8:80` → `<none>`), `0/1` READY with `RESTARTS 0`, and the readiness `403`.](images/05-readiness-notready.png)

*Figure 57.5 — endpoints before/after (`10.244.0.8:80` → `<none>`), `0/1` READY with `RESTARTS 0`, and the readiness `403`.*

#### Task 6: Startup Probe

While the startup probe runs, liveness/readiness are disabled, giving slow containers a grace budget. Here the app needs 20s; the startup probe allows 60s (5s x 12).

`pod-startup.yaml` (in this folder):

Real output:

I also tested the counter-case with `failureThreshold: 2` (10s budget) on a throwaway Pod:

With `failureThreshold: 2` the 10s budget expires before the 20s app is ready, kubelet kills the container (exit 137 after the 30s grace), and with `restartPolicy: Never` the Pod ends in `Error`. Under `restartPolicy: Always` the same manifest would loop in `CrashLoopBackOff`. With 12 (60s budget) startup succeeds once and liveness takes over afterwards.

**Verify:** With `failureThreshold: 2`, the container is killed before it can start and restarts in a loop (`CrashLoopBackOff` with `restartPolicy: Always`).

![`kubectl get pod startup-demo` at 10s (`0/1`) and 31s (`1/1`), plus the startup/liveness probe definitions and startup failure event.](images/06-startup.png)

*Figure 57.6 — `kubectl get pod startup-demo` at 10s (`0/1`) and 31s (`1/1`), plus the startup/liveness probe definitions and startup failure event.*

#### Task 7: Clean Up

### Verification

- `kubectl describe pod resources-demo` showed Requests `cpu 100m / memory 128Mi`, Limits `cpu 250m / memory 256Mi`, `QoS Class: Burstable`. ✅
- `kubectl get pod oom-demo` showed `STATUS OOMKilled`; `describe` showed `Reason: OOMKilled`, `Exit Code: 137`. ✅
- `kubectl get pod pending-demo` stayed `Pending`; `describe` Events showed `FailedScheduling: 0/1 nodes are available: 1 Insufficient cpu, 1 Insufficient memory`. ✅
- `kubectl get pod liveness-demo` showed `RESTARTS 3 (37s ago)` after 4m22s, with `Unhealthy` x3 and `Killing` events. ✅
- `kubectl get pod readiness-demo` showed `0/1 READY` with `RESTARTS 0` after breaking the page, and `kubectl get endpoints readiness-svc` became empty (`<none>`). ✅
- `kubectl describe pod startup-demo` showed the startup probe failing until ~20s, then `1/1` Ready with `RESTARTS 0`; the `failureThreshold: 2` variant was killed and ended in `Error`. ✅

### Key Learnings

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

### Troubleshooting / Gotchas

- OOM Pod shows `Completed` instead of `OOMKilled`: stress args too small or memory limit too generous — verify `--vm-bytes 200M` vs `limits.memory: 100Mi`.
- `kubectl logs --previous` says `previous terminated container "stress" not found`: expected with `restartPolicy: Never`, since there was no earlier instance to read.
- `pending-demo` never schedules but blocks `kubectl get pods -w` watches: delete it before probe tasks or its `Pending` status confuses output.
- Liveness seems not to restart: check `kubectl describe pod` for the `Killing` event, then wait out the 30s termination grace — `RESTARTS` only increments when the new container starts.
- Readiness stays `1/1` after `rm index.html`: nginx may still serve from cache or the probe period has not elapsed — wait 15s and look for the `Unhealthy` event. The probe reports `403`, not `404`, because nginx refuses the directory listing.
- `kubectl expose pod` fails with `AlreadyExists`: a previous `readiness-svc` exists — delete the service first.
- `polinux/stress` image pull slow or rate-limited: pre-pull with `docker pull polinux/stress:latest` or substitute `busybox` + `tail /dev/zero`; keep the 100Mi limit to still trigger OOM.
- `kind` not found in PowerShell: it may be installed outside `PATH` (here `C:\Users\Shubh\bin\kind.exe`); call it by full path or add the folder to `PATH`.
- Docker Desktop must be running before `kind create cluster`; if the context exists but `kubectl get nodes` fails with `dial tcp 127.0.0.1:16443`, the cluster containers are gone — recreate the cluster.

**Code for this day:** [`pod-liveness.yaml`](code/pod-liveness.yaml), [`pod-oomkilled.yaml`](code/pod-oomkilled.yaml), [`pod-pending.yaml`](code/pod-pending.yaml), [`pod-readiness.yaml`](code/pod-readiness.yaml), [`pod-resources.yaml`](code/pod-resources.yaml), [`pod-startup.yaml`](code/pod-startup.yaml)


---


<a id="day-58-metrics-server-and-horizontal-pod-autoscaler-hpa"></a>
