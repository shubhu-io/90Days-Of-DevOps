## Day 59 — Helm — Kubernetes Package Manager

**Task**

- Install Helm and verify it with `helm version` + `helm env`; learn Chart / Release / Repository.
- Add the Bitnami repository, update the index, and search charts.
- Install `bitnami/nginx`, then inspect the release with `kubectl get all`, `helm list`, `helm status` and `helm get manifest`.
- Override values two ways: inline `--set` and a reviewed `custom-values.yaml` file.
- Upgrade a release, read `helm history`, and roll back to revision 1.
- Scaffold your own chart with `helm create my-app`, trim it, then lint → template → install → upgrade.
- Uninstall everything and confirm `helm list` is empty.

![`helm version` at `v3.14.4` and `helm env` with the cache, config and kubeconfig paths.](images/01-helm-version.png)

*Figure 59.1 — `helm version` at `v3.14.4` and `helm env` with the cache, config and kubeconfig paths.*

### Solution

#### Task 1: Install Helm

Then confirm the binary that is actually on `PATH`:

`helm env` is the fastest way to debug "which cluster am I deploying to?" — it prints the kubeconfig Helm will use, the default namespace, and where charts, plugins and release metadata are cached.

Three concepts carry the whole tool:

| Concept | What it is | Analogy |
|---|---|---|
| **Chart** | A package of Kubernetes manifest templates + default values | `.deb` package / Docker image |
| **Release** | One installation of a chart, with its own name and revision history | A running container from that image |
| **Repository** | A hosted `index.yaml` listing charts and versions | apt source / container registry |

**Why it matters:** Days 52-58 wrote one object at a time. A real app is a Deployment + Service + ConfigMap + Secret + PVC + HPA that must move together. Helm versions that whole set as one unit, so "upgrade the app" and "roll back the app" are single commands.

#### Task 2: Add a Repository and Search

A repository is just an `index.yaml`. Add it once, update the local copy, then install by `repo/chart` name.

Two search forms do different jobs:

`CHART VERSION` is the package version (bumped when the templates change), `APP VERSION` is the upstream software version inside it. They move independently — here four chart releases all ship the same nginx `1.27.2`.

![`helm repo add bitnami`, `helm repo update`, and `helm search repo nginx` returning chart `18.3.4` / app `1.27.2` plus the four previous chart…](images/02-search.png)

*Figure 59.2 — `helm repo add bitnami`, `helm repo update`, and `helm search repo nginx` returning chart `18.3.4` / app `1.27.2` plus the four previous chart…*

Bitnami publishes several hundred charts and the index grows every week, so any count is a snapshot of the day you ran it. If the README asks for the number, generate your own: `helm search repo bitnami --short | Measure-Object -Line`.

**WHY it matters:** pinning `--version` in a pipeline is the difference between a repeatable deploy and a surprise upgrade.

#### Task 3: Install a Chart

One install creates a Deployment, a Service, a ServiceAccount and the chart's config objects.

Why `--set service.type=ClusterIP`: the chart defaults to `LoadBalancer`, and on minikube/kind there is no cloud load balancer, so `EXTERNAL-IP` would sit at `<pending>` forever. `ClusterIP` (reach it with `kubectl port-forward`) keeps the lab clean. The chart name defaults to one replica.

![`helm install my-nginx ... --set service.type=ClusterIP`, the `helm list` row, and `kubectl get all` showing one Running pod with a `ClusterIP`…](images/03-install.png)

*Figure 59.3 — `helm install my-nginx ... --set service.type=ClusterIP`, the `helm list` row, and `kubectl get all` showing one Running pod with a `ClusterIP`…*

The label `app.kubernetes.io/instance=my-nginx` is Helm's stamp on every object it owns. `kubectl get all -l ...` therefore shows exactly one release's resources, which is how you tell two releases of the same chart apart.

`helm get manifest my-nginx` prints the rendered YAML that is actually in the cluster — the same Deployment/Service you wrote by hand on Days 52-53, produced from templates.

#### Task 4: Customize with Values

Never guess key names; read the schema first:

Quick one-off, inline (`--set` uses dots for nesting):

Repeatable override from a reviewed file — `custom-values.yaml` in this folder:

Key by key: `replicaCount` controls the Deployment's `spec.replicas`; `service.type` switches from the default `LoadBalancer` to `NodePort`; `service.nodePorts.http` pins the node port so the URL is stable instead of random; `resources` overrides the chart's `resourcesPreset` with the explicit requests/limits pair from Day 57. The HTTP port itself is left at the chart default (`service.ports.http: 80`) — only set keys appear in `helm get values`.

![the values-file release: `helm get values` with `replicaCount: 3` and `nodePorts.http: 30080`, a `3/3` Deployment and a `NodePort` Service (the run…](images/04-values.png)

*Figure 59.4 — the values-file release: `helm get values` with `replicaCount: 3` and `nodePorts.http: 30080`, a `3/3` Deployment and a `NodePort` Service (the run…*

`--install` makes the command idempotent — the first run creates the release at revision 1, later runs upgrade it. That is the form to put in a pipeline.

`helm get values` shows only what *you* supplied (the override surface). Add `--all` to see the fully merged result, which is what you need when wondering "why did it render that?". Precedence, lowest to highest:

| Layer | Example | When to use |
|---|---|---|
| Chart defaults | `my-app/values.yaml` | Sane baseline, committed with the chart |
| Values file | `-f custom-values.yaml` | Reviewable config per environment |
| CLI flag | `--set replicaCount=5` | One-off experiments, CI overrides |

Values files beat `--set`, and among files the last `-f` wins. The `--set` release (`my-nginx-set`) was removed again right after the check to keep the namespace readable:

#### Task 5: Upgrade and Rollback

History is append-only: the rollback did not delete revision 2, it created revision 3 as a copy of revision 1. That means you can always roll forward again to the exact stack you rolled back from.

![upgrade to revision 2 with `replicaCount=5`, `helm history` before and after `helm rollback my-nginx 1`, ending at revision 3.](images/05-history.png)

*Figure 59.5 — upgrade to revision 2 with `replicaCount=5`, `helm history` before and after `helm rollback my-nginx 1`, ending at revision 3.*

Same idea as `kubectl rollout undo` on Day 52, but it covers every object in the release, not just one Deployment. Each revision is stored as a Secret (`sh.helm.release.v1.<release>.v<N>`) in the release namespace — `kubectl get secret -l owner=helm` shows them.

Gotcha: this upgrade was run without `--reuse-values`, so the `service.type=ClusterIP` from Task 3 was dropped and the chart default (`LoadBalancer`) came back for revision 2. `helm get values my-nginx` after an upgrade shows only the values from *that* command. The rollback to revision 1 restored the original ClusterIP setting.

#### Task 6: Create Your Own Chart

The scaffold is a working chart, not an empty shell:

This folder keeps the scaffold's `serviceaccount.yaml` and the simplified `deployment.yaml` + `service.yaml`, and drops the optional Ingress/HPA/HTTPRoute templates. `values.yaml` pins `replicaCount: 3` and image `nginx:1.25`.

Go templating reads three objects:

`{{ .Values.* }}` = user-configurable data, `{{ .Chart.* }}` = chart metadata, `{{ .Release.* }}` = facts about this installation (name, namespace, revision, `IsInstall`). `{{- toYaml .Values.resources | nindent 12 }}` in `deployment.yaml` is the other workhorse: it serializes a whole values block into correctly indented YAML, which is why the chart can pass resources through without hard-coding them.

![`helm create my-app`, `helm lint` (one cosmetic icon INFO), `helm template` rendering the ServiceAccount then `replicas: 3`, and 3 → 5 running pods…](images/06-myapp.png)

*Figure 59.6 — `helm create my-app`, `helm lint` (one cosmetic icon INFO), `helm template` rendering the ServiceAccount then `replicas: 3`, and 3 → 5 running pods…*

Validate before touching the cluster:

`lint` validates the chart structure and YAML; the `[INFO]` about a missing icon is cosmetic and does not fail the build. `template` renders locally with no cluster contact — the safest way to debug `{{ }}` syntax, and a good CI gate.

Install, then upgrade the replica count:

The release name prefixes every object (`my-app-release-my-app`), so the chart is reusable per environment (`dev-my-app`, `prod-my-app`) from the same directory. The release itself is a directory — no repo push needed to install it; `helm package my-app` produces `my-app-0.1.0.tgz` when you do want to publish.

#### Task 7: Clean Up

`helm uninstall` deletes the release's objects **and** its revision history by default. Add `--keep-history` when you want the audit trail: the release then shows up in `helm list -a` as `uninstalled` and can still be rolled back. Keep `my-app/` and `custom-values.yaml` — they are the deliverables for this day.

Watch the order: Helm deletes in reverse dependency order, and the namespace itself survives. `kubectl get all` still showing `service/kubernetes` is normal — that is the API server's own endpoint.

![`helm uninstall` of the three releases, empty `helm list` / `helm list -a`, and only `service/kubernetes` left in `kubectl get all`.](images/07-cleanup.png)

*Figure 59.7 — `helm uninstall` of the three releases, empty `helm list` / `helm list -a`, and only `service/kubernetes` left in `kubectl get all`.*

### Verification

- `helm version` printed `v3.14.4` and `helm env` resolved the kubeconfig to `C:\Users\Shubh\.kube\config` with namespace `default`. ✅
- `helm search repo nginx` returned `bitnami/nginx 18.3.4 / 1.27.2`, and `--versions` showed the four most recent chart releases (+ four rows, all on app `1.27.2`). ✅
- `my-nginx` installed as `deployed`, revision 1; `kubectl get all -l app.kubernetes.io/instance=my-nginx` showed one `Running` pod and a `ClusterIP` Service on `80/TCP`. ✅
- The values-file release has **3 replicas** and a **NodePort** Service (`80:30080`), confirmed by `kubectl get deployment/svc` and `helm get values my-nginx-file`. ✅
- `helm history my-nginx` shows **3 revisions** after the upgrade and rollback: install (1), upgrade (2), rollback (3). ✅
- `helm lint my-app` passed (`0 chart(s) failed`); `helm template` rendered `replicas: 3`; the live release had 3 pods, then 5 after `--set replicaCount=5`. ✅
- Final `helm list` and `helm list -a` were empty, and `kubectl get all` was back to just `service/kubernetes`. ✅

### Key Learnings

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

### Troubleshooting / Gotchas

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

**Code for this day:** [`custom-values.yaml`](code/custom-values.yaml), [`my-app/Chart.yaml`](code/my-app/Chart.yaml), [`my-app/templates/deployment.yaml`](code/my-app/templates/deployment.yaml), [`my-app/templates/service.yaml`](code/my-app/templates/service.yaml), [`my-app/templates/serviceaccount.yaml`](code/my-app/templates/serviceaccount.yaml), [`my-app/values.yaml`](code/my-app/values.yaml)


---


<a id="day-60-capstone-deploy-wordpress-mysql-on-kubernetes"></a>
