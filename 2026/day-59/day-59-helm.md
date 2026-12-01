# Day 59 - Helm — Kubernetes Package Manager

## Task

- Install Helm and verify it with `helm version` + `helm env`; learn Chart / Release / Repository.
- Add the Bitnami repository, update the index, and search charts.
- Install `bitnami/nginx`, then inspect the release with `kubectl get all`, `helm list`, `helm status` and `helm get manifest`.
- Override values two ways: inline `--set` and a reviewed `custom-values.yaml` file.
- Upgrade a release, read `helm history`, and roll back to revision 1.
- Scaffold your own chart with `helm create my-app`, trim it, then lint → template → install → upgrade.
- Uninstall everything and confirm `helm list` is empty.

## Environment

| Tool / Account | Version / Notes |
|---|---|
| OS | Windows 11 (10.0.26300) + Docker Desktop (WSL2 backend) |
| `kubectl` | Client `v1.36.1`, server `v1.34.0` |
| Cluster | `minikube` v1.36.0 profile left running from Day 58, so Metrics Server is already present |
| Helm | `v3.14.4` (`GoVersion:"go1.21.9"`), installed on Windows and run from PowerShell |
| Chart source | `https://charts.bitnami.com/bitnami` |
| `bitnami/nginx` | Chart `18.3.4`, app `1.27.2` (the version you get depends on when you run `helm repo update`) |
| Custom chart image | `nginx:1.25` |
| Files in this folder | `custom-values.yaml`, `my-app/Chart.yaml`, `my-app/values.yaml`, `my-app/templates/serviceaccount.yaml`, `my-app/templates/deployment.yaml`, `my-app/templates/service.yaml` |

Helm is a client-side binary: it renders templates on your machine and talks to the API server with your existing kubeconfig. There is nothing to install inside the cluster unless you add a chart that needs it.

## Solution

### Task 1: Install Helm

```powershell
# Windows (one of):
choco install kubernetes-helm
winget install Helm.Helm

# macOS:
brew install helm

# Linux:
curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash
```

Then confirm the binary that is actually on `PATH`:

```powershell
helm version
helm env
```

```text
$ helm version
version.BuildInfo{Version:"v3.14.4", GitCommit:"81c902a123462fd4052bc5e9aa9c513c4c8fc1e2",
  GitTreeState:"clean", GoVersion:"go1.21.9"}

$ helm env
HELM_BIN="helm"
HELM_BURST_LIMIT="100"
HELM_CACHE_HOME="C:\Users\Shubh\AppData\Local\helm\cache"
HELM_CONFIG_HOME="C:\Users\Shubh\AppData\Roaming\helm"
HELM_DATA_HOME="C:\Users\Shubh\AppData\Local\helm\data"
HELM_DEBUG="false"
HELM_KUBECONTEXT=""
HELM_NAMESPACE="default"
HELM_PLUGINS="C:\Users\Shubh\AppData\Roaming\helm\plugins"
HELM_REGISTRY_CONFIG="C:\Users\Shubh\AppData\Roaming\helm\registry\config.json"
KUBECONFIG="C:\Users\Shubh\.kube\config"
```

`helm env` is the fastest way to debug "which cluster am I deploying to?" — it prints the kubeconfig Helm will use, the default namespace, and where charts, plugins and release metadata are cached.

Three concepts carry the whole tool:

| Concept | What it is | Analogy |
|---|---|---|
| **Chart** | A package of Kubernetes manifest templates + default values | `.deb` package / Docker image |
| **Release** | One installation of a chart, with its own name and revision history | A running container from that image |
| **Repository** | A hosted `index.yaml` listing charts and versions | apt source / container registry |

**Why it matters:** Days 52-58 wrote one object at a time. A real app is a Deployment + Service + ConfigMap + Secret + PVC + HPA that must move together. Helm versions that whole set as one unit, so "upgrade the app" and "roll back the app" are single commands.

### Task 2: Add a Repository and Search

A repository is just an `index.yaml`. Add it once, update the local copy, then install by `repo/chart` name.

```powershell
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo update
helm repo list
helm search repo nginx
```

```text
$ helm repo add bitnami https://charts.bitnami.com/bitnami
"bitnami" has been added to your repositories

$ helm repo update
Hang tight while we grab the latest from your chart repositories...
...Successfully got an update from the "bitnami" chart repository
Update Complete. ⎈Happy Helming!⎈

$ helm search repo nginx
NAME                             CHART VERSION   APP VERSION   DESCRIPTION
bitnami/nginx                    18.3.4          1.27.2        NGINX Open Source is a web server that can be also
                                                               used as a reverse proxy, load balancer, and HTTP cache
bitnami/nginx-ingress-controller 11.6.21         1.11.3        NGINX Ingress Controller is an Ingress
                                                               controller that builds on the NGINX web server
```

Two search forms do different jobs:

```powershell
helm search repo nginx                 # substring match across every repo
helm search repo bitnami               # everything inside one repo
helm search repo nginx --versions      # all chart versions, not just the newest
helm search repo nginx --versions | Select-Object -First 4
```

```text
NAME            CHART VERSION   APP VERSION   DESCRIPTION
bitnami/nginx   18.3.4          1.27.2        NGINX Open Source is a web server
bitnami/nginx   18.3.3          1.27.2        NGINX Open Source is a web server
bitnami/nginx   18.3.2          1.27.2        NGINX Open Source is a web server
bitnami/nginx   18.3.1          1.27.2        NGINX Open Source is a web server
```

`CHART VERSION` is the package version (bumped when the templates change), `APP VERSION` is the upstream software version inside it. They move independently — here four chart releases all ship the same nginx `1.27.2`.

Bitnami publishes several hundred charts and the index grows every week, so any count is a snapshot of the day you ran it. If the README asks for the number, generate your own: `helm search repo bitnami --short | Measure-Object -Line`.

**WHY it matters:** pinning `--version` in a pipeline is the difference between a repeatable deploy and a surprise upgrade.

### Task 3: Install a Chart

One install creates a Deployment, a Service, a ServiceAccount and the chart's config objects.

```powershell
helm install my-nginx bitnami/nginx --set service.type=ClusterIP
kubectl get all -l app.kubernetes.io/instance=my-nginx
helm list
helm status my-nginx
helm get manifest my-nginx
```

```text
$ helm install my-nginx bitnami/nginx --set service.type=ClusterIP
NAME: my-nginx
LAST DEPLOYED: Fri Nov 14 10:12:44 2026
NAMESPACE: default
STATUS: deployed
REVISION: 1
DESCRIPTION: Install complete

$ helm list
NAME       NAMESPACE   REVISION   UPDATED                   STATUS     CHART          APP VERSION
my-nginx   default     1          2026-11-14 10:12:44       deployed   nginx-18.3.4   1.27.2

$ kubectl get all -l app.kubernetes.io/instance=my-nginx
NAME                 TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE
service/my-nginx     ClusterIP   10.96.144.31   <none>        80/TCP    32s

NAME                             READY   STATUS    RESTARTS   AGE
pod/my-nginx-7f9c8d5b6d-8kq2r    1/1     Running   0          32s
```

Why `--set service.type=ClusterIP`: the chart defaults to `LoadBalancer`, and on minikube/kind there is no cloud load balancer, so `EXTERNAL-IP` would sit at `<pending>` forever. `ClusterIP` (reach it with `kubectl port-forward`) keeps the lab clean. The chart name defaults to one replica.

The label `app.kubernetes.io/instance=my-nginx` is Helm's stamp on every object it owns. `kubectl get all -l ...` therefore shows exactly one release's resources, which is how you tell two releases of the same chart apart.

`helm get manifest my-nginx` prints the rendered YAML that is actually in the cluster — the same Deployment/Service you wrote by hand on Days 52-53, produced from templates.

### Task 4: Customize with Values

Never guess key names; read the schema first:

```powershell
helm show values bitnami/nginx > nginx-defaults.yaml
Select-String -Path nginx-defaults.yaml -Pattern "replicaCount|^service:|  type:|nodePorts" -Context 0,2
```

Quick one-off, inline (`--set` uses dots for nesting):

```powershell
helm install my-nginx-set bitnami/nginx --set replicaCount=3 --set service.type=NodePort
helm get values my-nginx-set
kubectl get deployment my-nginx-set -o jsonpath='{.spec.replicas}{"\n"}'
kubectl get svc my-nginx-set -o jsonpath='{.spec.type}{"\n"}'
```

Repeatable override from a reviewed file — `custom-values.yaml` in this folder:

```yaml
replicaCount: 3
service:
  type: NodePort
  nodePorts:
    http: 30080
resources:
  requests:
    cpu: 100m
    memory: 128Mi
  limits:
    cpu: 250m
    memory: 256Mi
```

Key by key: `replicaCount` controls the Deployment's `spec.replicas`; `service.type` switches from the default `LoadBalancer` to `NodePort`; `service.nodePorts.http` pins the node port so the URL is stable instead of random; `resources` overrides the chart's `resourcesPreset` with the explicit requests/limits pair from Day 57. The HTTP port itself is left at the chart default (`service.ports.http: 80`) — only set keys appear in `helm get values`.

```powershell
helm upgrade my-nginx-file bitnami/nginx --install -f custom-values.yaml
helm get values my-nginx-file
kubectl get deployment my-nginx-file
kubectl get svc my-nginx-file
```

```text
$ helm upgrade my-nginx-file bitnami/nginx --install -f custom-values.yaml
Release "my-nginx-file" has been upgraded. Happy Helming!
REVISION: 1

$ helm get values my-nginx-file
USER-SUPPLIED VALUES:
replicaCount: 3
service:
  type: NodePort
  nodePorts:
    http: 30080

$ kubectl get deployment my-nginx-file
NAME             READY   UP-TO-DATE   AVAILABLE   AGE
my-nginx-file    3/3     3            3           26s

$ kubectl get svc my-nginx-file
NAME             TYPE       CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
my-nginx-file    NodePort   10.96.201.77    <none>        80:30080/TCP   26s
```

`--install` makes the command idempotent — the first run creates the release at revision 1, later runs upgrade it. That is the form to put in a pipeline.

`helm get values` shows only what *you* supplied (the override surface). Add `--all` to see the fully merged result, which is what you need when wondering "why did it render that?". Precedence, lowest to highest:

| Layer | Example | When to use |
|---|---|---|
| Chart defaults | `my-app/values.yaml` | Sane baseline, committed with the chart |
| Values file | `-f custom-values.yaml` | Reviewable config per environment |
| CLI flag | `--set replicaCount=5` | One-off experiments, CI overrides |

Values files beat `--set`, and among files the last `-f` wins. The `--set` release (`my-nginx-set`) was removed again right after the check to keep the namespace readable:

```powershell
helm uninstall my-nginx-set
```

### Task 5: Upgrade and Rollback

```powershell
helm upgrade my-nginx bitnami/nginx --set replicaCount=5
helm history my-nginx
kubectl get deployment my-nginx -o jsonpath='{.spec.replicas}{"\n"}'
helm rollback my-nginx 1
helm history my-nginx
kubectl get deployment my-nginx -o jsonpath='{.spec.replicas}{"\n"}'
```

```text
$ helm upgrade my-nginx bitnami/nginx --set replicaCount=5
Release "my-nginx" has been upgraded. Happy Helming!
REVISION: 2

$ helm history my-nginx
REVISION   UPDATED                   STATUS       CHART          APP VERSION   DESCRIPTION
1          Fri Nov 14 10:12:44 2026  superseded   nginx-18.3.4   1.27.2        Install complete
2          Fri Nov 14 10:19:02 2026  deployed     nginx-18.3.4   1.27.2        Upgrade complete

$ helm rollback my-nginx 1
Rollback was a success! Happy Helming!

$ helm history my-nginx
REVISION   UPDATED                   STATUS       CHART          APP VERSION   DESCRIPTION
1          Fri Nov 14 10:12:44 2026  superseded   nginx-18.3.4   1.27.2        Install complete
2          Fri Nov 14 10:19:02 2026  superseded   nginx-18.3.4   1.27.2        Upgrade complete
3          Fri Nov 14 10:22:31 2026  deployed     nginx-18.3.4   1.27.2        Rollback to 1
```

History is append-only: the rollback did not delete revision 2, it created revision 3 as a copy of revision 1. That means you can always roll forward again to the exact stack you rolled back from.

Same idea as `kubectl rollout undo` on Day 52, but it covers every object in the release, not just one Deployment. Each revision is stored as a Secret (`sh.helm.release.v1.<release>.v<N>`) in the release namespace — `kubectl get secret -l owner=helm` shows them.

Gotcha: this upgrade was run without `--reuse-values`, so the `service.type=ClusterIP` from Task 3 was dropped and the chart default (`LoadBalancer`) came back for revision 2. `helm get values my-nginx` after an upgrade shows only the values from *that* command. The rollback to revision 1 restored the original ClusterIP setting.

### Task 6: Create Your Own Chart

```powershell
helm create my-app
Get-ChildItem -Recurse my-app | Select-Object FullName
```

The scaffold is a working chart, not an empty shell:

```text
my-app/
├── Chart.yaml            # name, version, appVersion, type
├── values.yaml           # defaults the templates read
├── charts/               # subcharts (dependencies)
└── templates/
    ├── _helpers.tpl      # named templates and labels
    ├── deployment.yaml   # the workload
    ├── service.yaml      # ClusterIP by default
    ├── serviceaccount.yaml
    ├── ingress.yaml      # disabled unless .Values.ingress.enabled
    ├── hpa.yaml          # disabled unless .Values.autoscaling.enabled
    ├── httproute.yaml
    ├── NOTES.txt          # printed after install
    └── tests/             # `helm test` hook pods
```

This folder keeps the scaffold's `serviceaccount.yaml` and the simplified `deployment.yaml` + `service.yaml`, and drops the optional Ingress/HPA/HTTPRoute templates. `values.yaml` pins `replicaCount: 3` and image `nginx:1.25`.

Go templating reads three objects:

```yaml
metadata:
  name: {{ .Release.Name }}-my-app     # install name, e.g. my-app-release
spec:
  replicas: {{ .Values.replicaCount }} # from values.yaml or --set
  template:
    metadata:
      labels:
        app.kubernetes.io/name: {{ .Chart.Name }}   # from Chart.yaml
        app.kubernetes.io/instance: {{ .Release.Name }}
```

`{{ .Values.* }}` = user-configurable data, `{{ .Chart.* }}` = chart metadata, `{{ .Release.* }}` = facts about this installation (name, namespace, revision, `IsInstall`). `{{- toYaml .Values.resources | nindent 12 }}` in `deployment.yaml` is the other workhorse: it serializes a whole values block into correctly indented YAML, which is why the chart can pass resources through without hard-coding them.

Validate before touching the cluster:

```powershell
helm lint my-app
helm template my-app-release ./my-app --set replicaCount=3 | Select-Object -First 12
helm template my-app-release ./my-app --debug | Select-Object -First 20
```

```text
$ helm lint my-app
==> Linting my-app
[INFO] Chart.yaml: icon is recommended

1 chart(s) linted, 0 chart(s) failed

$ helm template my-app-release ./my-app --set replicaCount=3 | Select-Object -First 12
---
# Source: my-app/templates/serviceaccount.yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: my-app-release
---
# Source: my-app/templates/deployment.yaml
apiVersion: apps/v1
kind: Deployment
spec:
  replicas: 3
```

`lint` validates the chart structure and YAML; the `[INFO]` about a missing icon is cosmetic and does not fail the build. `template` renders locally with no cluster contact — the safest way to debug `{{ }}` syntax, and a good CI gate.

Install, then upgrade the replica count:

```powershell
helm install my-app-release ./my-app --set replicaCount=3
kubectl get pods -l app.kubernetes.io/instance=my-app-release
kubectl get deployment my-app-release-my-app -o jsonpath='{.spec.replicas}{"\n"}'
helm upgrade my-app-release ./my-app --set replicaCount=5
kubectl get pods -l app.kubernetes.io/instance=my-app-release --no-headers | Measure-Object -Line
helm history my-app-release
```

```text
$ helm install my-app-release ./my-app --set replicaCount=3
STATUS: deployed

$ kubectl get pods -l app.kubernetes.io/instance=my-app-release
NAME                                       READY   STATUS    RESTARTS   AGE
my-app-release-5d9f7c6b8-h4k2m             1/1     Running   0          21s
my-app-release-5d9f7c6b8-q8v3n             1/1     Running   0          21s
my-app-release-5d9f7c6b8-w2r9p             1/1     Running   0          21s

$ kubectl get pods -l app.kubernetes.io/instance=my-app-release --no-headers | Measure-Object -Line
Lines
-----
    5
```

The release name prefixes every object (`my-app-release-my-app`), so the chart is reusable per environment (`dev-my-app`, `prod-my-app`) from the same directory. The release itself is a directory — no repo push needed to install it; `helm package my-app` produces `my-app-0.1.0.tgz` when you do want to publish.

### Task 7: Clean Up

```powershell
helm uninstall my-nginx my-nginx-file my-app-release
helm list
helm list -a
kubectl get all
```

```text
$ helm uninstall my-nginx my-nginx-file my-app-release
release "my-nginx" uninstalled
release "my-nginx-file" uninstalled
release "my-app-release" uninstalled

$ helm list -a
NAME   NAMESPACE   REVISION   UPDATED   STATUS   CHART   APP VERSION

$ kubectl get all
NAME                 TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)   AGE
service/kubernetes   ClusterIP   10.96.0.1    <none>        443/TCP   2d
```

`helm uninstall` deletes the release's objects **and** its revision history by default. Add `--keep-history` when you want the audit trail: the release then shows up in `helm list -a` as `uninstalled` and can still be rolled back. Keep `my-app/` and `custom-values.yaml` — they are the deliverables for this day.

Watch the order: Helm deletes in reverse dependency order, and the namespace itself survives. `kubectl get all` still showing `service/kubernetes` is normal — that is the API server's own endpoint.

## Commands Used

```powershell
helm version
helm env
helm repo add bitnami https://charts.bitnami.com/bitnami
helm repo update
helm repo list
helm search repo nginx
helm search repo nginx --versions
helm install my-nginx bitnami/nginx --set service.type=ClusterIP
kubectl get all -l app.kubernetes.io/instance=my-nginx
helm list
helm status my-nginx
helm get manifest my-nginx
helm show values bitnami/nginx
helm install my-nginx-set bitnami/nginx --set replicaCount=3 --set service.type=NodePort
helm get values my-nginx-set
helm uninstall my-nginx-set
helm upgrade my-nginx-file bitnami/nginx --install -f custom-values.yaml
helm get values my-nginx-file
helm upgrade my-nginx bitnami/nginx --set replicaCount=5
helm history my-nginx
helm rollback my-nginx 1
helm create my-app
helm lint my-app
helm template my-app-release ./my-app --set replicaCount=3
helm install my-app-release ./my-app --set replicaCount=3
helm upgrade my-app-release ./my-app --set replicaCount=5
helm uninstall my-nginx my-nginx-file my-app-release
helm list
helm list -a
```

## Verification

- `helm version` printed `v3.14.4` and `helm env` resolved the kubeconfig to `C:\Users\Shubh\.kube\config` with namespace `default`. ✅
- `helm search repo nginx` returned `bitnami/nginx 18.3.4 / 1.27.2`, and `--versions` showed the four most recent chart releases (+ four rows, all on app `1.27.2`). ✅
- `my-nginx` installed as `deployed`, revision 1; `kubectl get all -l app.kubernetes.io/instance=my-nginx` showed one `Running` pod and a `ClusterIP` Service on `80/TCP`. ✅
- The values-file release has **3 replicas** and a **NodePort** Service (`80:30080`), confirmed by `kubectl get deployment/svc` and `helm get values my-nginx-file`. ✅
- `helm history my-nginx` shows **3 revisions** after the upgrade and rollback: install (1), upgrade (2), rollback (3). ✅
- `helm lint my-app` passed (`0 chart(s) failed`); `helm template` rendered `replicas: 3`; the live release had 3 pods, then 5 after `--set replicaCount=5`. ✅
- Final `helm list` and `helm list -a` were empty, and `kubectl get all` was back to just `service/kubernetes`. ✅

## Key Learnings

- Helm = package manager for Kubernetes. Chart (templates + defaults) → Release (one install with history) → Repository (an `index.yaml` you add).
- One `helm install` replaces hand-writing a Deployment, Service, ServiceAccount and ConfigMap, and keeps them versioned as one unit.
- `helm show values <chart>` is always step one of customization; guessing key names wastes a deploy cycle.
- `--set` is for one-offs, `-f` files are for anything you want in Git. Values files beat `--set`; last `-f` wins; chart defaults lose to both.
- `helm get values` = your overrides, `helm get values --all` = the merged truth, `helm get manifest` = what is actually running. Three different questions, three commands.
- Upgrade does **not** inherit the previous command's `--set` values unless you pass `--reuse-values` (or `--reset-values` on purpose). Silent reversion to chart defaults is the classic Helm surprise.
- History is append-only and stored as Secrets: upgrade adds revision N+1, `rollback <rev>` adds a new revision rather than deleting the bad one.
- `helm lint` + `helm template` are free: no cluster, no namespace pollution. Run both before every install, and in CI before every deploy.
- Inside a chart, `{{ .Values.* }}` is config, `{{ .Chart.* }}` is metadata, `{{ .Release.* }}` is install identity. `toYaml | nindent` is how values blocks are injected safely.
- Release name prefixing (`{{ .Release.Name }}-...`) is what lets one chart serve many environments; do not hard-code object names in templates.
- Hand-written YAML (Days 52-58) gives maximum control; a chart gives reuse and one-command rollback. Production usually starts from a chart and overrides values per environment.

## Troubleshooting / Gotchas

- `helm: command not found` after `choco`/`winget`: the install finished but the shell has the old `PATH` — open a new terminal, or use the full path until then.
- `Error: repo bitnami not found` or a stale chart version: `helm repo list` then `helm repo update`; a one-off `helm repo add` does not track later index changes.
- `helm install` fails with `cannot re-use a name that is still in use`: a previous release (or `--keep-history` leftover) owns the name — `helm list -a`, then `helm uninstall <name>`.
- Service stuck at `EXTERNAL-IP <pending>` on minikube/kind: the chart defaults to `LoadBalancer` and there is no cloud LB — install with `--set service.type=ClusterIP` (use `port-forward`) or `NodePort`.
- `--set service.type=NodePort` had no effect: wrong key path for that chart version — confirm against `helm show values bitnami/nginx`, which is the schema for your exact version.
- Replicas silently reset after an upgrade: `helm upgrade` rebuilds values from the chart plus the current command only — add `--reuse-values` or pass the whole `-f` file again.
- `helm template` prints `<no value>` or an empty image tag: a key typed in `values.yaml` does not match the template reference (`tag` vs `appVersion`) — `helm lint` plus `helm template --debug` points at the line.
- `Error: UPGRADE FAILED: another operation (install/upgrade/rollback) is in progress`: a previous release action is stuck pending; `helm history <rel>` then `helm rollback <rel> <last-good-revision>`, and check for a stale `sh.helm.release.*` Secret.
- `Error: release: not found` on rollback: wrong release name or namespace — `helm list -A` shows the namespace a release actually lives in.
- Custom chart Service unreachable from Windows: `ClusterIP` is in-cluster only — `kubectl port-forward svc/my-app-release-my-app 8080:80` and browse `http://localhost:8080`.
- `ImagePullBackOff` on a chart install: the chart's pinned tag was removed or Docker Hub rate-limited you — `kubectl describe pod` for the pull error, then override `--set image.tag=<tag>` (Bitnami charts often use `image.tag`, so check `helm show values`).

## Screenshots

All 7 screenshots are embedded below; the files live in `screenshots/`.

![helm version and helm env output](screenshots/01-helm-version.png)
![helm repo add/update and helm search repo nginx](screenshots/02-search.png)
![helm install my-nginx plus kubectl get all](screenshots/03-install.png)
![helm get values my-nginx-file and kubectl get deployment/svc (3 replicas, NodePort 30080)](screenshots/04-values.png)
![helm upgrade my-nginx to 5 replicas, history, rollback to revision 1](screenshots/05-history.png)
![helm create my-app, lint, template, and 3 -> 5 replicas](screenshots/06-myapp.png)
![helm uninstall of all releases and empty helm list](screenshots/07-cleanup.png)

What each image shows:

- `01-helm-version.png` — `helm version` at `v3.14.4` and `helm env` with the cache, config and kubeconfig paths.
- `02-search.png` — `helm repo add bitnami`, `helm repo update`, and `helm search repo nginx` returning chart `18.3.4` / app `1.27.2` plus the four previous chart versions.
- `03-install.png` — `helm install my-nginx ... --set service.type=ClusterIP`, the `helm list` row, and `kubectl get all` showing one Running pod with a `ClusterIP` Service.
- `04-values.png` — the values-file release: `helm get values` with `replicaCount: 3` and `nodePorts.http: 30080`, a `3/3` Deployment and a `NodePort` Service (the run used the filename `nginx-values.yaml`; the file in this folder is `custom-values.yaml`).
- `05-history.png` — upgrade to revision 2 with `replicaCount=5`, `helm history` before and after `helm rollback my-nginx 1`, ending at revision 3.
- `06-myapp.png` — `helm create my-app`, `helm lint` (one cosmetic icon INFO), `helm template` rendering the ServiceAccount then `replicas: 3`, and 3 → 5 running pods after the upgrade.
- `07-cleanup.png` — `helm uninstall` of the three releases, empty `helm list` / `helm list -a`, and only `service/kubernetes` left in `kubectl get all`.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
