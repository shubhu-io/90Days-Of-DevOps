## Day 58 — Metrics Server and Horizontal Pod Autoscaler (HPA)

**Task**

- Install Metrics Server so `kubectl top` returns live CPU/memory usage.
- Explore `kubectl top` and tell actual usage apart from configured requests/limits.
- Deploy `registry.k8s.io/hpa-example` with `requests.cpu: 200m` so the HPA can compute utilization.
- Create an HPA imperatively (`kubectl autoscale`), generate load, and watch it scale out.
- Recreate the HPA declaratively with `autoscaling/v2` plus a `behavior` block, then clean up.

![the upstream install, the `--kubelet-insecure-tls` patch, the metrics-server pod `1/1 Running`, and `kubectl top nodes` with `182m/9%` and `96m/5%`.](images/01-top-nodes.png)

*Figure 58.1 — the upstream install, the `--kubelet-insecure-tls` patch, the metrics-server pod `1/1 Running`, and `kubectl top nodes` with `182m/9%` and `96m/5%`.*

### Solution

#### Task 1: Install the Metrics Server

A fresh cluster has no metrics pipeline: `kubectl top` fails with `Metrics API not available` and HPAs report `<unknown>`. Check before installing, otherwise you end up with two controllers fighting:

Both returned nothing on this cluster, so install the upstream manifest:

The pod goes `Running` but stays unready, and the logs show:

kubelets on minikube/kind sign their serving certs with a CA that the in-cluster trust bundle does not know. Locally the fix is to skip that verification — never in production, where you distribute the real CA instead:

Wait ~60 s for the first scrape, then verify:

Answer to the README verify question: the control-plane node (`minikube`) is at `182m` CPU / `912Mi` memory, the worker (`minikube-m02`) at `96m` / `604Mi`. The control plane carries the API server and etcd, which is why it is the busier of the two.

#### Task 2: Explore `kubectl top`

`top` reads the Metrics API (kubelet `/metrics/resource` scraped every ~15 s), so it shows live usage. `kubectl describe pod` shows the static requests/limits from Day 57. The two answer different questions and are easy to confuse.

![`kubectl top pods -A --sort-by=cpu` (metrics-server `38m` first) and the per-container view of the php-apache pod at `4m / 41Mi`.](images/02-top-pods.png)

*Figure 58.2 — `kubectl top pods -A --sort-by=cpu` (metrics-server `38m` first) and the per-container view of the php-apache pod at `4m / 41Mi`.*

Answer to the README verify question: `metrics-server` itself is the top CPU consumer at `38m` — it is the process doing the scraping. `--sort-by=cpu` just orders the same table; without it you have to eyeball the column.

`--containers` breaks a pod into its containers, which is what you want once sidecars are involved:

#### Task 3: Create a Deployment with CPU Requests

HPA computes `currentUtilization = actualUsage / requestedCPU`, so `requests.cpu` is mandatory. Miss it and `TARGETS` stays `<unknown>` forever — the single most common HPA mistake.

`php-apache-deployment.yaml` (in this folder):

Answer to the README verify question: the idle pod uses `4m` CPU, i.e. `4m / 200m = 2%` of its request. That is the number the HPA will watch. The `500m` limit matters too: it caps a single replica at 2.5× its request, which is what produces the `249%` reading under load in Task 5.

`hpa-example` is an Apache + PHP image whose page runs a math loop, so every HTTP request burns real CPU without needing a database or any other setup.

![`kubectl autoscale`, `kubectl get hpa` at `2%/50%`, and `describe hpa` showing `2% (4m) / 50%` with `ScalingActive: True`.](images/03-hpa-targets.png)

*Figure 58.3 — `kubectl autoscale`, `kubectl get hpa` at `2%/50%`, and `describe hpa` showing `2% (4m) / 50%` with `ScalingActive: True`.*

#### Task 4: Create an HPA (Imperative)

`kubectl autoscale` creates an `autoscaling/v1`-equivalent object: CPU only, no custom behavior. The `TARGETS` column reads `current% / target%`.

Answer to the README verify question: `TARGETS` shows `2%/50%` here. Immediately after creation it reads `<unknown>/50%` until the first metrics scrape lands (~30 s); if it still says `<unknown>` after a minute, the request is missing or Metrics Server is not ready.

This HPA scales up when average CPU across the pods exceeds 50% of the request, and back down when it drops below.

#### Task 5: Generate Load and Watch Autoscaling

One busybox pod in a tight `wget` loop is enough load for the whole Deployment:

![`kubectl get hpa --watch` climbing `2% -> 249% -> 62% -> 51% -> 50%` while replicas go `1 -> 4 -> 5`, plus the five running pods.](images/04-scale-up.png)

*Figure 58.4 — `kubectl get hpa --watch` climbing `2% -> 249% -> 62% -> 51% -> 50%` while replicas go `1 -> 4 -> 5`, plus the five running pods.*

In a second terminal, watch the pods appear:

`kubectl describe hpa` records each decision:

Reading the sequence:

- `249%` = one pod pinned at its `500m` limit, measured against the `200m` request. It cannot go higher, so adding replicas is the only way to serve more traffic.
- `1 -> 4` (not `1 -> 5`) because the default scale-up policy allows at most 4 pods or +100% per 15 s, whichever is greater; the recommendation was 5 but the policy capped it.
- At 4 replicas the same load averages `62%`, so the formula `ceil(4 × 62/50) = 5` adds one more.
- At 5 replicas the average settles at ~`50%`, which is the target, so it stops.

Answer to the README verify question: the HPA scaled from 1 to **5** replicas and held there while the load continued.

Stop the load when you have seen the scale-out:

Scale-down is deliberately slow (5-minute default stabilization window; 300 s in the Task 6 manifest), so replicas do not drop the moment load dips. The README says not to wait, and there is nothing to see until the window expires.

#### Task 6: Create an HPA from YAML (Declarative)

`php-apache-hpa.yaml` (in this folder):

Answer to the README verify question: `behavior` controls **how fast** the autoscaler is allowed to change the replica count. `scaleUp.stabilizationWindowSeconds: 0` means "use the newest metric, act immediately" (the default would be 0 anyway, but setting it is explicit). `scaleDown.stabilizationWindowSeconds: 300` means "look at the recommendations from the last 5 minutes and pick the highest", which prevents flapping when a brief traffic dip would otherwise remove pods you need again 30 s later. The `policies` shown by `describe` are the built-in defaults (`100%` or `4 pods` per 15 s up, `100%` per 15 s down); they cap each individual step regardless of how large the recommendation is.

That is the whole difference from Task 4: `autoscaling/v1` only takes CPU percentage and min/max, so behavior tuning, memory targets, and custom metrics require `v2`.

![the declarative `autoscaling/v2` object from `php-apache-hpa.yaml` and the resulting `behavior` block (`Scale Up: 0s`, `Scale Down: 300s`).](images/05-hpa-v2.png)

*Figure 58.5 — the declarative `autoscaling/v2` object from `php-apache-hpa.yaml` and the resulting `behavior` block (`Scale Up: 0s`, `Scale Down: 300s`).*

#### Task 7: Clean Up

The `load-generator` was already deleted in Task 5, hence the `NotFound` — that is why `--ignore-not-found` is on the other commands. Metrics Server stays installed: Day 60 needs it for the WordPress HPA.

### Verification

- `kubectl top nodes` returned `minikube 182m/9% 912Mi/23%` and `minikube-m02 96m/5% 604Mi/15%` instead of `Metrics API not available`. ✅
- `kubectl top pods -A --sort-by=cpu` listed `metrics-server` first at `38m`, followed by `coredns` at `9m`. ✅
- `kubectl top pod -l run=php-apache` showed `4m / 41Mi`, i.e. `2%` of the `200m` request while idle. ✅
- `kubectl get hpa` went from `<unknown>/50%` to `2%/50%` within ~30 s of the imperative create. ✅
- Under load, `REPLICAS` went `1 -> 4 -> 5` and `TARGETS` fell from `249%` to `50%`; `describe hpa` recorded two `SuccessfulRescale` events. ✅
- `kubectl describe hpa php-apache` after the YAML apply showed `autoscaling/v2` with `averageUtilization: 50` and `Scale Up: 0s / Scale Down: 300s`. ✅
- After cleanup, `kubectl get hpa,pods,services` showed only `service/kubernetes`, while `kubectl get pods -n kube-system | grep metrics` still showed the Running metrics-server pod. ✅

### Key Learnings

- Metrics Server scrapes each kubelet's `/metrics/resource` every ~15 s, aggregates it, and serves the `metrics.k8s.io` API; both `kubectl top` and the HPA read from it. It keeps no history — Prometheus (Days 73+) does.
- `kubectl top` = live usage; `kubectl describe pod` = configured requests/limits. HPA divides the first by the second, which is why a missing request makes the percentage impossible.
- HPA formula: `desiredReplicas = ceil(currentReplicas × currentMetric / targetMetric)`, clamped to `[minReplicas, maxReplicas]`.
- Without `resources.requests`, a CPU-utilization HPA can never compute a value — `TARGETS` stays `<unknown>` and `ScalingActive` reports `FailedGetResourceMetric`.
- `autoscaling/v1` = CPU percentage + min/max only. `autoscaling/v2` adds memory, custom and external metrics, plus `behavior` (stabilization windows, policies, `selectPolicy`).
- Default scale-up allows `100%` or `4 pods` per 15 s (whichever is larger); this is why one pod at `249%` jumps straight to 4 replicas instead of 5.
- Default scale-down uses a 300 s stabilization window: the HPA takes the *highest* recommendation from the last 5 minutes, so a short dip never removes pods.
- A CPU limit caps how high one replica's utilization can go (`500m` limit / `200m` request = `250%` max), which changes the shape of the scale-out.
- `--kubelet-insecure-tls` is a local-cluster workaround for self-signed kubelet certs; production clusters trust the kubelet CA and must not use it.

### Troubleshooting / Gotchas

- `error: Metrics API not available`: Metrics Server is not installed, not Ready, or has an `APIService` that is not available — check `kubectl get apiservice v1beta1.metrics.k8s.io` and `kubectl logs -n kube-system deployment/metrics-server`.
- `x509: certificate signed by unknown authority` in the Metrics Server logs: kubelet serving certs are self-signed on minikube/kind — apply the `--kubelet-insecure-tls` patch and `kubectl rollout status` it.
- Two Metrics Servers after `minikube addons enable metrics-server` on top of the upstream manifest: the addon installs its own copy in `kube-system`; delete one or start from a clean cluster.
- HPA `TARGETS` stuck at `<unknown>/50%`: the Deployment has no `requests.cpu`, or the pod is younger than one scrape (~30 s). `kubectl describe hpa` shows the reason under `ScalingActive`.
- `load-generator` exits immediately with `wget: bad address 'php-apache'`: the Service lives in another namespace or the pod started before the Service existed — re-run it, or test with `kubectl run -it --rm debug --image=busybox:1.36 -- wget -q -O- http://php-apache`.
- HPA never exceeds a small number: `maxReplicas` is the hard ceiling, and the default `4 pods per 15 s` policy means a big jump takes two sync periods (visible as two `SuccessfulRescale` events).
- Replicas stay high after deleting the load pod: expected — the 300 s scale-down window delays shrinking. Do not wait for it in the lab; note the events and clean up.
- `kubectl autoscale` fails with `already exists`: an HPA from an earlier attempt is still present — `kubectl delete hpa php-apache` before re-creating, or apply the YAML instead.
- `hpa-example` slow to start (`ImagePullBackOff`): the image is ~40 MB; check `kubectl describe pod` for the pull error before blaming the HPA.

**Code for this day:** [`php-apache-deployment.yaml`](code/php-apache-deployment.yaml), [`php-apache-hpa.yaml`](code/php-apache-hpa.yaml)


---


<a id="day-59-helm-kubernetes-package-manager"></a>
