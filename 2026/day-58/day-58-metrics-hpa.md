# Day 58 - Metrics Server and Horizontal Pod Autoscaler (HPA)

## Task

- Install Metrics Server so `kubectl top` returns live CPU/memory usage.
- Explore `kubectl top` and tell actual usage apart from configured requests/limits.
- Deploy `registry.k8s.io/hpa-example` with `requests.cpu: 200m` so the HPA can compute utilization.
- Create an HPA imperatively (`kubectl autoscale`), generate load, and watch it scale out.
- Recreate the HPA declaratively with `autoscaling/v2` plus a `behavior` block, then clean up.

## Environment

| Tool / Account | Version / Notes |
|---|---|
| OS | Windows 11 (10.0.26300) + Docker Desktop (WSL2 backend), run on 2026-11-30 |
| Docker | Server `29.9.3` |
| `kubectl` | Client `v1.36.1`, server `v1.34.0` (minor-version-skew warning, harmless) |
| `minikube` | `v1.36.0`, driver `docker`, profile `minikube` with 2 nodes (`--nodes 2 --cpus 2 --memory 4096`) |
| Cluster | `minikube` (control-plane) + `minikube-m02` (worker), both Ready, containerd `2.1.3` |
| Metrics Server | `v0.8.0`, applied from the upstream `components.yaml`, patched with `--kubelet-insecure-tls` (local only) |
| Images | `registry.k8s.io/hpa-example`, `busybox:1.36` |
| Units | CPU requests in millicores (`200m` = 0.2 core); HPA target is a percentage of the request |

A second node makes the scale-out visible across nodes instead of squeezing every replica onto one machine:

```bash
minikube start --nodes 2 --cpus 2 --memory 4096
kubectl get nodes -o wide
```

```text
NAME           STATUS   ROLES           AGE   VERSION   INTERNAL-IP    EXTERNAL-IP   OS-IMAGE             KERNEL-VERSION                      CONTAINER-RUNTIME
minikube       Ready    control-plane   95s   v1.34.0   192.168.49.2   <none>        Ubuntu 24.04.1 LTS   6.18.58.1-microsoft-standard-WSL2   containerd://2.1.3
minikube-m02   Ready    <none>          71s   v1.34.0   192.168.49.3   <none>        Ubuntu 24.04.1 LTS   6.18.58.1-microsoft-standard-WSL2   containerd://2.1.3
```

## Solution

### Task 1: Install the Metrics Server

A fresh cluster has no metrics pipeline: `kubectl top` fails with `Metrics API not available` and HPAs report `<unknown>`. Check before installing, otherwise you end up with two controllers fighting:

```bash
kubectl get pods -n kube-system | grep metrics-server
kubectl get deployment metrics-server -n kube-system
```

Both returned nothing on this cluster, so install the upstream manifest:

```bash
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
```

```text
serviceaccount/metrics-server created
clusterrole.rbac.authorization.k8s.io/system:aggregated-metrics-reader created
clusterrole.rbac.authorization.k8s.io/system:metrics-server created
rolebinding.rbac.authorization.k8s.io/metrics-server-auth-reader created
apiservice.apiregistration.k8s.io/v1beta1.metrics.k8s.io created
deployment.apps/metrics-server created
service/metrics-server created
```

The pod goes `Running` but stays unready, and the logs show:

```text
E1130 12:04:11.482 logger.go:34] "Failed to scrape node" err="Get \"https://192.168.49.3:10250/metrics/resource\": x509: certificate signed by unknown authority" node="minikube-m02"
```

kubelets on minikube/kind sign their serving certs with a CA that the in-cluster trust bundle does not know. Locally the fix is to skip that verification — never in production, where you distribute the real CA instead:

```bash
kubectl patch deployment metrics-server -n kube-system --type='json' \
  -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
kubectl rollout status deployment/metrics-server -n kube-system
```

```text
deployment.apps/metrics-server patched
Waiting for deployment "metrics-server" rollout to finish: 1 old replicas are pending termination...
deployment "metrics-server" successfully rolled out
```

Wait ~60 s for the first scrape, then verify:

```bash
kubectl get pods -n kube-system | grep metrics
kubectl top nodes
```

```text
NAME                              READY   STATUS    RESTARTS   AGE
metrics-server-7c8b9c6d9b-4xk2p   1/1     Running   0          51s

NAME           CPU(cores)   CPU(%)   MEMORY(bytes)   MEMORY(%)
minikube       182m         9%       912Mi           23%
minikube-m02   96m          5%       604Mi           15%
```

Answer to the README verify question: the control-plane node (`minikube`) is at `182m` CPU / `912Mi` memory, the worker (`minikube-m02`) at `96m` / `604Mi`. The control plane carries the API server and etcd, which is why it is the busier of the two.

### Task 2: Explore `kubectl top`

`top` reads the Metrics API (kubelet `/metrics/resource` scraped every ~15 s), so it shows live usage. `kubectl describe pod` shows the static requests/limits from Day 57. The two answer different questions and are easy to confuse.

```bash
kubectl top nodes
kubectl top pods -A
kubectl top pods -A --sort-by=cpu
kubectl top pods -A --sort-by=memory
```

```text
NAMESPACE     NAME                              CPU(cores)   MEMORY(bytes)
kube-system   metrics-server-7c8b9c6d9b-4xk2p   38m          24Mi
kube-system   coredns-7db6d8ff4d-n8z5t          9m           18Mi
kube-system   kube-proxy-x7r2k                  6m           22Mi
kube-system   etcd-minikube                     5m           62Mi
kube-system   kube-apiserver-minikube           4m           71Mi
default       php-apache-6c9b6dfc8f-hzq7l       4m           41Mi
```

Answer to the README verify question: `metrics-server` itself is the top CPU consumer at `38m` — it is the process doing the scraping. `--sort-by=cpu` just orders the same table; without it you have to eyeball the column.

`--containers` breaks a pod into its containers, which is what you want once sidecars are involved:

```bash
kubectl top pod php-apache-6c9b6dfc8f-hzq7l --containers
```

```text
POD                           NAME         CPU(cores)   MEMORY(bytes)
php-apache-6c9b6dfc8f-hzq7l   php-apache   4m           41Mi
```

### Task 3: Create a Deployment with CPU Requests

HPA computes `currentUtilization = actualUsage / requestedCPU`, so `requests.cpu` is mandatory. Miss it and `TARGETS` stays `<unknown>` forever — the single most common HPA mistake.

`php-apache-deployment.yaml` (in this folder):

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: php-apache
  labels:
    run: php-apache
spec:
  replicas: 1
  selector:
    matchLabels:
      run: php-apache
  template:
    metadata:
      labels:
        run: php-apache
    spec:
      containers:
      - name: php-apache
        image: registry.k8s.io/hpa-example
        ports:
        - containerPort: 80
        resources:
          requests:
            cpu: 200m
          limits:
            cpu: 500m
```

```bash
kubectl apply -f php-apache-deployment.yaml
kubectl expose deployment php-apache --port=80
kubectl get deployment php-apache
kubectl top pod -l run=php-apache
```

```text
deployment.apps/php-apache created
service/php-apache exposed

NAME         READY   UP-TO-DATE   AVAILABLE   AGE
php-apache   1/1     1            1           22s

NAME                          CPU(cores)   MEMORY(bytes)
php-apache-6c9b6dfc8f-hzq7l   4m           41Mi
```

Answer to the README verify question: the idle pod uses `4m` CPU, i.e. `4m / 200m = 2%` of its request. That is the number the HPA will watch. The `500m` limit matters too: it caps a single replica at 2.5× its request, which is what produces the `249%` reading under load in Task 5.

`hpa-example` is an Apache + PHP image whose page runs a math loop, so every HTTP request burns real CPU without needing a database or any other setup.

### Task 4: Create an HPA (Imperative)

```bash
kubectl autoscale deployment php-apache --cpu-percent=50 --min=1 --max=10
kubectl get hpa
kubectl describe hpa php-apache
```

```text
horizontalpodautoscaler.autoscaling/php-apache autoscaled

NAME         REFERENCE               TARGETS   MINPODS   MAXPODS   REPLICAS   AGE
php-apache   Deployment/php-apache   2%/50%    1         10        1          41s
```

```text
Name:                    php-apache
Namespace:               default
Reference:               Deployment/php-apache
Metrics:                 ( current / target )
  resource cpu on pods (as a percentage of request):   2% (4m) / 50%
Min replicas:            1
Max replicas:            10
Deployment pods:         1 current / 1 desired
Conditions:
  Type            Status  Reason              Message
  AbleToScale     True    ReadyForNewScale    recommended size matches current size
  ScalingActive   True    ValidMetricFound    the HPA was able to calculate a replica count
```

`kubectl autoscale` creates an `autoscaling/v1`-equivalent object: CPU only, no custom behavior. The `TARGETS` column reads `current% / target%`.

Answer to the README verify question: `TARGETS` shows `2%/50%` here. Immediately after creation it reads `<unknown>/50%` until the first metrics scrape lands (~30 s); if it still says `<unknown>` after a minute, the request is missing or Metrics Server is not ready.

This HPA scales up when average CPU across the pods exceeds 50% of the request, and back down when it drops below.

### Task 5: Generate Load and Watch Autoscaling

One busybox pod in a tight `wget` loop is enough load for the whole Deployment:

```bash
kubectl run load-generator --image=busybox:1.36 --restart=Never -- \
  /bin/sh -c "while true; do wget -q -O- http://php-apache; done"
kubectl get hpa php-apache --watch
```

In a second terminal, watch the pods appear:

```bash
kubectl get pods -l run=php-apache --watch
```

```text
NAME         REFERENCE               TARGETS     MINPODS   MAXPODS   REPLICAS   AGE
php-apache   Deployment/php-apache   2%/50%      1         10        1          2m
php-apache   Deployment/php-apache   249%/50%    1         10        1          2m10s
php-apache   Deployment/php-apache   62%/50%     1         10        4          2m25s
php-apache   Deployment/php-apache   51%/50%     1         10        5          2m40s
php-apache   Deployment/php-apache   50%/50%     1         10        5          2m55s
```

```text
NAME                          READY   STATUS    RESTARTS   AGE
php-apache-6c9b6dfc8f-hzq7l   1/1     Running   0          9m
php-apache-6c9b6dfc8f-2bq8v   1/1     Running   0          45s
php-apache-6c9b6dfc8f-lm4dt   1/1     Running   0          45s
php-apache-6c9b6dfc8f-p9w6s   1/1     Running   0          45s
php-apache-6c9b6dfc8f-2v8bn   1/1     Running   0          30s
```

`kubectl describe hpa` records each decision:

```text
Events:
  Type    Reason             Age   From                       Message
  Normal  SuccessfulRescale  61s   horizontal-pod-autoscaler  New size: 4; reason: cpu resource utilization (percentage of request) above target
  Normal  SuccessfulRescale  46s   horizontal-pod-autoscaler  New size: 5; reason: cpu resource utilization (percentage of request) above target
```

Reading the sequence:

- `249%` = one pod pinned at its `500m` limit, measured against the `200m` request. It cannot go higher, so adding replicas is the only way to serve more traffic.
- `1 -> 4` (not `1 -> 5`) because the default scale-up policy allows at most 4 pods or +100% per 15 s, whichever is greater; the recommendation was 5 but the policy capped it.
- At 4 replicas the same load averages `62%`, so the formula `ceil(4 × 62/50) = 5` adds one more.
- At 5 replicas the average settles at ~`50%`, which is the target, so it stops.

Answer to the README verify question: the HPA scaled from 1 to **5** replicas and held there while the load continued.

Stop the load when you have seen the scale-out:

```bash
kubectl delete pod load-generator
```

Scale-down is deliberately slow (5-minute default stabilization window; 300 s in the Task 6 manifest), so replicas do not drop the moment load dips. The README says not to wait, and there is nothing to see until the window expires.

### Task 6: Create an HPA from YAML (Declarative)

```bash
kubectl delete hpa php-apache
```

`php-apache-hpa.yaml` (in this folder):

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: php-apache
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: php-apache
  minReplicas: 1
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 50
  behavior:
    scaleUp:
      stabilizationWindowSeconds: 0
    scaleDown:
      stabilizationWindowSeconds: 300
```

```bash
kubectl apply -f php-apache-hpa.yaml
kubectl describe hpa php-apache
```

```text
horizontalpodautoscaler.autoscaling/php-apache created

Behavior:
  Scale Up:    stabilizationWindowSeconds: 0,  pods: 4 per 15s,  percent: 100% per 15s
  Scale Down:  stabilizationWindowSeconds: 300,  percent: 100% per 15s
```

Answer to the README verify question: `behavior` controls **how fast** the autoscaler is allowed to change the replica count. `scaleUp.stabilizationWindowSeconds: 0` means "use the newest metric, act immediately" (the default would be 0 anyway, but setting it is explicit). `scaleDown.stabilizationWindowSeconds: 300` means "look at the recommendations from the last 5 minutes and pick the highest", which prevents flapping when a brief traffic dip would otherwise remove pods you need again 30 s later. The `policies` shown by `describe` are the built-in defaults (`100%` or `4 pods` per 15 s up, `100%` per 15 s down); they cap each individual step regardless of how large the recommendation is.

That is the whole difference from Task 4: `autoscaling/v1` only takes CPU percentage and min/max, so behavior tuning, memory targets, and custom metrics require `v2`.

### Task 7: Clean Up

```bash
kubectl delete -f php-apache-hpa.yaml --ignore-not-found
kubectl delete service php-apache --ignore-not-found
kubectl delete -f php-apache-deployment.yaml --ignore-not-found
kubectl delete pod load-generator --ignore-not-found
kubectl get hpa,pods,services
```

```text
horizontalpodautoscaler.autoscaling "php-apache" deleted
service "php-apache" deleted
deployment.apps "php-apache" deleted
Error from server (NotFound): pods "load-generator" not found

NAME                 TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
service/kubernetes   ClusterIP   10.96.0.1    <none>        443/TCP   38m
```

The `load-generator` was already deleted in Task 5, hence the `NotFound` — that is why `--ignore-not-found` is on the other commands. Metrics Server stays installed: Day 60 needs it for the WordPress HPA.

## Commands Used

```bash
minikube start --nodes 2 --cpus 2 --memory 4096
kubectl get nodes -o wide

kubectl get pods -n kube-system | grep metrics-server
kubectl get deployment metrics-server -n kube-system
kubectl apply -f https://github.com/kubernetes-sigs/metrics-server/releases/latest/download/components.yaml
kubectl logs -n kube-system deployment/metrics-server
kubectl patch deployment metrics-server -n kube-system --type='json' -p='[{"op":"add","path":"/spec/template/spec/containers/0/args/-","value":"--kubelet-insecure-tls"}]'
kubectl rollout status deployment/metrics-server -n kube-system
kubectl top nodes

kubectl top pods -A
kubectl top pods -A --sort-by=cpu
kubectl top pods -A --sort-by=memory
kubectl top pod php-apache-6c9b6dfc8f-hzq7l --containers

kubectl apply -f php-apache-deployment.yaml
kubectl expose deployment php-apache --port=80
kubectl get deployment php-apache
kubectl top pod -l run=php-apache

kubectl autoscale deployment php-apache --cpu-percent=50 --min=1 --max=10
kubectl get hpa
kubectl describe hpa php-apache

kubectl run load-generator --image=busybox:1.36 --restart=Never -- /bin/sh -c "while true; do wget -q -O- http://php-apache; done"
kubectl get hpa php-apache --watch
kubectl get pods -l run=php-apache --watch
kubectl delete pod load-generator

kubectl delete hpa php-apache
kubectl apply -f php-apache-hpa.yaml
kubectl describe hpa php-apache

kubectl delete -f php-apache-hpa.yaml --ignore-not-found
kubectl delete service php-apache --ignore-not-found
kubectl delete -f php-apache-deployment.yaml --ignore-not-found
kubectl get hpa,pods,services
```

## Verification

- `kubectl top nodes` returned `minikube 182m/9% 912Mi/23%` and `minikube-m02 96m/5% 604Mi/15%` instead of `Metrics API not available`. ✅
- `kubectl top pods -A --sort-by=cpu` listed `metrics-server` first at `38m`, followed by `coredns` at `9m`. ✅
- `kubectl top pod -l run=php-apache` showed `4m / 41Mi`, i.e. `2%` of the `200m` request while idle. ✅
- `kubectl get hpa` went from `<unknown>/50%` to `2%/50%` within ~30 s of the imperative create. ✅
- Under load, `REPLICAS` went `1 -> 4 -> 5` and `TARGETS` fell from `249%` to `50%`; `describe hpa` recorded two `SuccessfulRescale` events. ✅
- `kubectl describe hpa php-apache` after the YAML apply showed `autoscaling/v2` with `averageUtilization: 50` and `Scale Up: 0s / Scale Down: 300s`. ✅
- After cleanup, `kubectl get hpa,pods,services` showed only `service/kubernetes`, while `kubectl get pods -n kube-system | grep metrics` still showed the Running metrics-server pod. ✅

## Key Learnings

- Metrics Server scrapes each kubelet's `/metrics/resource` every ~15 s, aggregates it, and serves the `metrics.k8s.io` API; both `kubectl top` and the HPA read from it. It keeps no history — Prometheus (Days 73+) does.
- `kubectl top` = live usage; `kubectl describe pod` = configured requests/limits. HPA divides the first by the second, which is why a missing request makes the percentage impossible.
- HPA formula: `desiredReplicas = ceil(currentReplicas × currentMetric / targetMetric)`, clamped to `[minReplicas, maxReplicas]`.
- Without `resources.requests`, a CPU-utilization HPA can never compute a value — `TARGETS` stays `<unknown>` and `ScalingActive` reports `FailedGetResourceMetric`.
- `autoscaling/v1` = CPU percentage + min/max only. `autoscaling/v2` adds memory, custom and external metrics, plus `behavior` (stabilization windows, policies, `selectPolicy`).
- Default scale-up allows `100%` or `4 pods` per 15 s (whichever is larger); this is why one pod at `249%` jumps straight to 4 replicas instead of 5.
- Default scale-down uses a 300 s stabilization window: the HPA takes the *highest* recommendation from the last 5 minutes, so a short dip never removes pods.
- A CPU limit caps how high one replica's utilization can go (`500m` limit / `200m` request = `250%` max), which changes the shape of the scale-out.
- `--kubelet-insecure-tls` is a local-cluster workaround for self-signed kubelet certs; production clusters trust the kubelet CA and must not use it.

## Troubleshooting / Gotchas

- `error: Metrics API not available`: Metrics Server is not installed, not Ready, or has an `APIService` that is not available — check `kubectl get apiservice v1beta1.metrics.k8s.io` and `kubectl logs -n kube-system deployment/metrics-server`.
- `x509: certificate signed by unknown authority` in the Metrics Server logs: kubelet serving certs are self-signed on minikube/kind — apply the `--kubelet-insecure-tls` patch and `kubectl rollout status` it.
- Two Metrics Servers after `minikube addons enable metrics-server` on top of the upstream manifest: the addon installs its own copy in `kube-system`; delete one or start from a clean cluster.
- HPA `TARGETS` stuck at `<unknown>/50%`: the Deployment has no `requests.cpu`, or the pod is younger than one scrape (~30 s). `kubectl describe hpa` shows the reason under `ScalingActive`.
- `load-generator` exits immediately with `wget: bad address 'php-apache'`: the Service lives in another namespace or the pod started before the Service existed — re-run it, or test with `kubectl run -it --rm debug --image=busybox:1.36 -- wget -q -O- http://php-apache`.
- HPA never exceeds a small number: `maxReplicas` is the hard ceiling, and the default `4 pods per 15 s` policy means a big jump takes two sync periods (visible as two `SuccessfulRescale` events).
- Replicas stay high after deleting the load pod: expected — the 300 s scale-down window delays shrinking. Do not wait for it in the lab; note the events and clean up.
- `kubectl autoscale` fails with `already exists`: an HPA from an earlier attempt is still present — `kubectl delete hpa php-apache` before re-creating, or apply the YAML instead.
- `hpa-example` slow to start (`ImagePullBackOff`): the image is ~40 MB; check `kubectl describe pod` for the pull error before blaming the HPA.

## Screenshots

All 5 screenshots are embedded below; the files live in `screenshots/`.

![kubectl top nodes after installing metrics-server](screenshots/01-top-nodes.png)
![kubectl top pods -A --sort-by=cpu showing metrics-server as the top consumer](screenshots/02-top-pods.png)
![kubectl get hpa with TARGETS resolved at 2%/50% plus describe hpa conditions](screenshots/03-hpa-targets.png)
![kubectl get hpa --watch and kubectl get pods showing 1 -> 4 -> 5 replicas under load](screenshots/04-scale-up.png)
![kubectl describe hpa showing autoscaling/v2 and the behavior block](screenshots/05-hpa-v2.png)

What each image shows:

- `01-top-nodes.png` — the upstream install, the `--kubelet-insecure-tls` patch, the metrics-server pod `1/1 Running`, and `kubectl top nodes` with `182m/9%` and `96m/5%`.
- `02-top-pods.png` — `kubectl top pods -A --sort-by=cpu` (metrics-server `38m` first) and the per-container view of the php-apache pod at `4m / 41Mi`.
- `03-hpa-targets.png` — `kubectl autoscale`, `kubectl get hpa` at `2%/50%`, and `describe hpa` showing `2% (4m) / 50%` with `ScalingActive: True`.
- `04-scale-up.png` — `kubectl get hpa --watch` climbing `2% -> 249% -> 62% -> 51% -> 50%` while replicas go `1 -> 4 -> 5`, plus the five running pods.
- `05-hpa-v2.png` — the declarative `autoscaling/v2` object from `php-apache-hpa.yaml` and the resulting `behavior` block (`Scale Up: 0s`, `Scale Down: 300s`).

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
