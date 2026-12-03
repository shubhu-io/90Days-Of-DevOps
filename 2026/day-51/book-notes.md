## Day 51 — Kubernetes Manifests and Your First Pods

**Task**

- Task 1: Create your first Pod (`nginx-pod.yaml` with nginx:latest), apply it, and explore with `describe`, `logs`, and `exec` + in-pod `curl`.
- Task 2: Write a custom Pod from scratch (`busybox-pod.yaml` with `command` keeping it alive) and verify `Hello from BusyBox` in logs.
- Task 3: Compare imperative (`kubectl run`, `kubectl get -o yaml`, `--dry-run=client -o yaml`) vs declarative (`kubectl apply -f`) workflows.
- Task 4: Validate manifests before applying with `--dry-run=client` / `--dry-run=server`, including an intentionally broken manifest.
- Task 5: Practice Pod labels and filtering (`--show-labels`, `-l`, `kubectl label`), plus a third Pod with at least 3 labels (app, environment, team).
- Task 6: Clean up all Pods and observe that a standalone Pod is gone forever (motivation for Deployments on Day 52).

![kubectl get pods and -o wide showing the pod Running](images/01-get-pods.png)

*Figure 51.1 — kubectl get pods and -o wide showing the pod Running*

### Solution

#### Manifest anatomy (the four required fields)

Every Kubernetes resource is a YAML manifest with four top-level fields:

| Field | What it does | Pod value today | Later values |
|---|---|---|---|
| `apiVersion` | Which API group serves the resource | `v1` | `apps/v1` (Deployment), `v1` (Service) |
| `kind` | Resource type | `Pod` | `Deployment`, `Service`, `ConfigMap` |
| `metadata` | Identity: `name` (required), `labels`, `namespace` | `name: nginx-pod` | Same shape everywhere |
| `spec` | Desired state (what you want running) | `containers[]` | Replicas, selector, template |
- For Pods `apiVersion` is always `v1` (later: `apps/v1` for Deployments, etc.).
- `labels` are user-defined key-values - Kubernetes itself ignores their meaning; selectors use them.
- **WHY it matters:** every Day 52-60 manifest reuses this skeleton. Learn it once, read any resource.

#### Task 1: Create Your First Pod (Nginx)

`nginx-pod.yaml` (matches the file in this folder):

All four pods from today's tasks were applied together, so `get pods` shows them side by side:

(The trailing `NOMINATED NODE` / `READINESS GATES` columns were trimmed here for width.)

`describe` excerpt - the pod is scheduled, the image is pulled, and the container is running:

![kubectl describe pod nginx-pod with Events and container state](images/02-describe-nginx.png)

*Figure 51.2 — kubectl describe pod nginx-pod with Events and container state*

`curl` from *inside* the nginx container returns the real welcome page:

- `apply` creates the Pod; `-o wide` adds node + pod IP.
- `describe` shows Events - the debugging timeline (Scheduled, Pulled, Created, Started).
- `logs` shows container stdout/stderr; `exec` gives a shell (`/bin/bash` on nginx, `/bin/sh` on busybox/alpine).
- In-pod `curl localhost:80` returning HTML proves the container really serves traffic, not just that it is Running.

#### Task 2: Create a Custom Pod (BusyBox)

`busybox-pod.yaml` (written from scratch, matches the file in this folder):

Actual log output:

BusyBox has no long-lived server, so without the `command` that keeps it alive, the container exits immediately and the pod enters `CrashLoopBackOff`. The `command` field overrides the image `ENTRYPOINT` - `sleep 3600` keeps PID 1 alive.

![Exec into nginx and curl localhost:80 returning the welcome page](images/04-exec-curl.png)

*Figure 51.3 — Exec into nginx and curl localhost:80 returning the welcome page*

**WHY it matters:** one-off/debug tools (busybox, curl images) always need a sleep/loop command; servers (nginx, redis) do not.

#### Task 3: Imperative vs Declarative

Real dry-run output - compare it with the handwritten `nginx-pod.yaml`:

`kubectl get pod redis-pod -o yaml` is much bigger - the server adds `creationTimestamp`, `generation`, `resourceVersion`, `uid`, `namespace`, `status`, node assignment, volumes, tolerations, and more:

| Approach | Command | Strength | Weakness |
|---|---|---|---|
| Imperative | `kubectl run`, `kubectl create`, `kubectl expose` | Fast, great for probes/templates | Not reviewable, not in git |
| Declarative | YAML + `kubectl apply -f` | Git-friendly, reviewable, repeatable | Slower for one-offs |
- **Imperative**: tell Kubernetes *what to do now*. Quick, good for probes/templates.
- **Declarative**: declare *what you want* in YAML and `kubectl apply` reconciles it. Git-friendly, reviewable, repeatable - the production way.
- The dry-run YAML already has the same four-field skeleton (`apiVersion`, `kind`, `metadata`, `spec`) as the handwritten file; only the label key (`run=`) and scaffolding (`resources: {}`, `dnsPolicy`, `restartPolicy`, `status: {}`) differ.
- **WHY it matters:** Days 52-60 are all declarative files in git. Use imperative only to scaffold, then save to a file.

![Task 2](images/03-logs-busybox.png)

*Figure 51.4 — Task 2*

#### Task 4: Validate Before Applying

Now break it on purpose - remove the `image:` line into a throwaway copy (never commit the broken file) and re-run:

Actual behaviour on kubectl v1.36 / Kubernetes v1.34:

This is the key lesson: `--dry-run=client` validates YAML and basic structure only. Required-field validation (and defaulting, quotas, admission) happens **server-side** - the API server rejects the pod because the container runtime would have nothing to pull and run.

#### Task 5: Pod Labels and Filtering

Real output:

Note: in current kubectl, `kubectl run` labels the pod `run=<name>` (older releases used `app=<name>`), so on this cluster `-l app=redis` returns nothing and you must select with `-l run=redis-pod`.

![Task 5](images/05-labels-filter.png)

*Figure 51.5 — Task 5*

Third pod with 3 labels (`webapp-pod.yaml`, matches the file in this folder):

Selectors are case-sensitive and exact-match; `--show-labels` is how you debug a filter that returns nothing.

#### Task 6: Clean Up

Actual output:

Deleting a standalone Pod removes it forever - nothing recreates it. That is why production uses Deployments (Day 52) which keep the desired replica count via a controller.

| Object | After `kubectl delete pod` | Who recreates it? |
|---|---|---|
| Standalone Pod | Gone forever | Nobody (you must re-apply) |
| Deployment-managed Pod (Day 52) | Replacement created in seconds | Deployment controller |

![Task 6](images/06-cleanup.png)

*Figure 51.6 — Task 6*

### Verification

- `kubectl get pods` showed `nginx-pod`, `busybox-pod`, `redis-pod`, `webapp-pod` all `1/1 Running` (checked with `kubectl wait --for=condition=Ready`).
- `kubectl get pods -o wide` showed pod IPs `10.244.0.5`-`10.244.0.8` on `devops-cluster-control-plane`.
- `kubectl describe pod nginx-pod` showed `State: Running`, `Ready: True`, `Restart Count: 0`, plus a `Scheduled` event.
- `kubectl logs busybox-pod` printed `Hello from BusyBox`.
- `kubectl exec nginx-pod -- curl -s localhost:80` returned the `Welcome to nginx!` HTML.
- `kubectl run test-pod --image=nginx --dry-run=client -o yaml` printed a manifest with the same four top-level fields (`apiVersion`, `kind`, `metadata`, `spec`) as the handwritten files.
- Removing `image:` from a copy of `nginx-pod.yaml` passed `--dry-run=client` but failed `--dry-run=server` with `spec.containers[0].image: Required value`.
- `kubectl get pods -l team=payments` returned only `webapp-pod`; `-l environment=dev` returned only `busybox-pod`.
- `kubectl get pods -l 'team in (payments, backend)'` returned only `webapp-pod`.
- `kubectl label pod nginx-pod environment=production` then `environment-` added and removed the label (`app=nginx` remained).
- After deleting all pods, `kubectl get pods` reported `No resources found in default namespace.`
- Deleting with `kubectl delete -f webapp-pod.yaml` also removed the pod, proving manifest-based cleanup works.

### Key Learnings

- A manifest = apiVersion + kind + metadata + spec; that shape covers every K8s resource.
- Pods are the smallest schedulable unit; normally you manage them via controllers, not bare.
- `command:` keeps short-lived tools alive; otherwise they exit and CrashLoopBackOff.
- Imperative = act now; declarative = desired state in YAML + apply. Declarative wins in teams.
- `--dry-run=client` checks YAML shape only; `--dry-run=server` is what actually rejects invalid required fields.
- `kubectl run` now labels pods `run=<name>` - do not assume `app=` in selectors.
- Labels are arbitrary key-values used only by selectors - your organizational layer.
- `kubectl describe` Events are the first debugging stop; `logs` is the second; `exec` is the third.
- Deleting a bare Pod is permanent; controllers (Deployments) are what give resilience.

### Troubleshooting / Gotchas

- Pod stuck `CrashLoopBackOff` - cause: container exits immediately (missing/ended `command` on busybox). Fix: check `kubectl logs <pod>` and `kubectl describe pod`; add `sleep 3600` to the command.
- `ImagePullBackOff` / `ErrImagePull` - cause: typo in image name/tag or no network/rate limit. Fix: `kubectl describe pod` shows the pull error; correct the tag, pre-pull, or retry.
- `kubectl exec` says `/bin/bash not found` - cause: minimal images (busybox, alpine) ship only `/bin/sh`. Fix: use `kubectl exec -it <pod> -- /bin/sh`.
- `apply` says `spec.containers[0].image: Required value` - cause: a required field got dropped while hand-editing. Fix: restore `image:` and re-run `--dry-run=server` (client-side dry-run will not catch it).
- Label selector returns nothing - cause: spelling/case mismatch, or assuming `kubectl run` sets `app=` instead of `run=`. Fix: `kubectl get pods --show-labels` and copy the exact key=value.
- `curl localhost:80` fails inside pod - cause: nginx not Ready yet or wrong `containerPort`. Fix: `kubectl get pod -w` until `1/1 Running`, then exec again.
- Old pod still showing after delete - cause: it is `Terminating` (grace period). Fix: wait, or as a last resort `kubectl delete pod <name> --force --grace-period=0`.
- Broken YAML `unknown field "foo"` - cause: indentation error or invented field. Fix: validate with `--dry-run=client` and check 2-space indentation.
- `kubectl` warns `version difference between client (1.36) and server (1.34) exceeds the supported minor version skew of +/-1` - cause: kubectl is two minors newer than the kind node image. Fix: use a client within +/-1 minor of the server (or accept the warning for local practice; every command here still worked).

**Code for this day:** [`busybox-pod.yaml`](code/busybox-pod.yaml), [`nginx-pod.yaml`](code/nginx-pod.yaml), [`webapp-pod.yaml`](code/webapp-pod.yaml)


---


<a id="day-52-kubernetes-namespaces-and-deployments"></a>
