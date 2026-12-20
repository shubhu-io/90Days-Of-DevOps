## Day 78 — Introduction to Helm and Chart Basics

**Task**

- Explain Helm concepts (chart, release, repository, values) and why they beat raw manifests.
- Install Helm, connect it to a cluster, and inventory the AI-BankApp's 12 raw YAML files.
- Deploy MySQL from the Bitnami chart with AI-BankApp-compatible settings.
- Reproduce the deployment with a values file (`mysql-values.yaml`) instead of `--set`.
- Practice release management (upgrade, history, rollback, uninstall) and dissect chart structure.

### Solution

#### Task 1: Understand Helm Concepts

Why: raw manifests force one-file-per-resource editing per environment; Helm separates the template (shared) from values (per environment).

- **Helm:** package manager for Kubernetes (apt-like). It templates, packages, versions, and deploys groups of manifests as one unit.
- **Chart:** the package: `Chart.yaml` (metadata) + `values.yaml` (defaults) + `templates/` (Go-templated manifests) + optional `charts/` (dependencies). One chart renders Deployment + Service + Secret + PVC together.
- **Release:** one installed instance of a chart (name + namespace + revision). Same chart installs many times (`bankapp-mysql` for dev, another release for prod).
- **Repository:** chart store (like DockerHub). `helm repo add bitnami ...` + `helm repo update` caches the index locally.
- **Values:** the per-deployment configuration (replicas, passwords, sizes, flags). `--set` overrides single keys; `-f values.yaml` overrides whole trees. Values flow into templates as `{{ .Values.<path> }}`.

AI-BankApp pain without Helm: 12 files (`bankapp-deployment.yml`, `configmap.yml`, `gateway.yml`, `mysql-deployment.yml`, `namespace.yml`, `ollama-deployment.yml`, `pv.yml`, `pvc.yml`, `secrets.yml`, `service.yml`, `hpa.yml`, `cert-manager.yml`) with hardcoded tags, secrets, and sizes. Per-environment change means editing files by hand with no versioning. Helm replaces that with one chart + `values-dev.yaml` / `values-prod.yaml`, versioned releases, `helm rollback`, and a MySQL dependency instead of a hand-rolled StatefulSet.

#### Task 2: Install Helm and Explore the AI-BankApp

Why: Helm is a client-side binary talking to the cluster API; confirming `helm list` works proves kubeconfig is correct before spending time on charts.

![`helm version`, Kind cluster nodes, empty `helm list -A`, and `ls k8s/` showing the 12 raw manifests.](images/helm-version-list.png)

*Figure 78.1 — `helm version`, Kind cluster nodes, empty `helm list -A`, and `ls k8s/` showing the 12 raw manifests.*

#### Task 3: Deploy MySQL Using a Helm Chart

Why: one `helm install` renders Secret + StatefulSet + Service + PVC that raw YAML spreads across five files; flags here match what AI-BankApp expects.

Raw YAML vs Helm for the same MySQL:

| Aspect | Raw `k8s/mysql-deployment.yml` + friends | Bitnami chart |
|--------|------------------------------------------|---------------|
| Files touched | `mysql-deployment.yml` + `secrets.yml` + `pvc.yml` + `pv.yml` + `service.yml` | One `helm install` command |
| Password | Hardcoded base64 in `secrets.yml` | `auth.rootPassword` value, Secret generated |
| Storage | Manual PV/PVC/StorageClass files | `primary.persistence.size` value |
| Sizing | Hardcoded requests/limits | `primary.resources.*` values |
| Env differences | Copy/edit YAML per env | `-f values-dev.yaml` vs `-f values-prod.yaml` |
| Rollback | `git revert` + re-apply | `helm rollback <release> <revision>` |

![`helm install bankapp-mysql bitnami/mysql` with `Test@123`, `bankappdb`, resource limits and 5Gi persistence.](images/helm-mysql-install.png)

*Figure 78.2 — `helm install bankapp-mysql bitnami/mysql` with `Test@123`, `bankappdb`, resource limits and 5Gi persistence.*

![`helm list` and `helm status` showing the `bankapp-mysql` release deployed.](images/helm-list-mysql.png)

*Figure 78.3 — `helm list` and `helm status` showing the `bankapp-mysql` release deployed.*

![`SHOW DATABASES;` output listing `bankappdb`.](images/mysql-show-databases.png)

*Figure 78.4 — `SHOW DATABASES;` output listing `bankappdb`.*

#### Task 4: Customize a Deployment with Values Files

Why: `--set` is fine for two flags; files are reviewable, repeatable, and Git-versioned, which is what Day 79 needs.

Field meaning: `auth.*` sets root password and creates `bankappdb` on init. `primary.resources` requests/limits match the Task 3 sizing (scheduler guarantee vs hard cap). `persistence.size: 5Gi` sizes the PVC; `storageClass: ""` pins the cluster default (set a real class name for Kind/hostpath if default provisioning is absent). `metrics.enabled: true` adds the mysqld-exporter sidecar; `serviceMonitor.enabled: false` skips the Prometheus-Operator CR (correct when scraping with plain Prometheus).

Prefer `-f` over long `--set` chains beyond one or two keys; `--set` quoting of `Test@123` varies by shell, while YAML is unambiguous.

#### Task 5: Manage Releases -- Upgrade, Rollback, Uninstall

Why: Helm records every install/upgrade/rollback as a revision, so recovery is one command instead of YAML archaeology.

`helm upgrade --install` (upsert) is the idempotent form CI uses: installs when missing, upgrades when present. `kubectl apply` has no equivalent revision log; rollback there means finding and re-applying old YAML.

![`helm upgrade` to revision 2 with metrics enabled, rollback to revision 1, and `helm history` showing revision 3 as `Rollback to 1`.](images/helm-history-rollback.png)

*Figure 78.5 — `helm upgrade` to revision 2 with metrics enabled, rollback to revision 1, and `helm history` showing revision 3 as `Rollback to 1`.*

#### Task 6: Explore a Chart's Structure

Why: Day 79 builds a chart for AI-BankApp; knowing which file does what turns that into assembly instead of guesswork.

`Chart.yaml` versioning: `version` tracks the chart (templates/structure changes bump it); `appVersion` tracks the app inside (MySQL `8.0.36`). Bumping app patches without template changes bumps only `appVersion`; template refactors bump `version`.

![`ls mysql/` + `Chart.yaml`/`values.yaml`/`templates/` layout.](images/chart-structure-ls.png)

*Figure 78.6 — `ls mysql/` + `Chart.yaml`/`values.yaml`/`templates/` layout.*

Why the 12 AI-BankApp files want charting: one `helm install bankapp ./bankapp-chart -f values-prod.yaml` replaces 12 `kubectl apply` calls; image tag, replica count, secrets, and storage change per environment without editing templates; `helm history`/`rollback` covers bad deploys; MySQL/Ollama become chart dependencies instead of copied YAML.

| Helm values concept | Template side | Override side | WHY it matters |
|---------------------|--------------|---------------|----------------|
| `values.yaml` defaults | `{{ .Values.primary.replicaCount }}` | Ships sane Kind-compatible defaults | Fresh install works with zero flags |
| `--set` | Same placeholder | `--set primary.replicaCount=3` | Fast one-off experiments |
| `-f values-prod.yaml` | Same placeholder | Whole environment tree | Reviewable, Git-versioned env switch |

### Verification

- `helm version` prints v3 and `helm list` works against the cluster (proves kubeconfig connectivity).
- `ls k8s/` in the `feat/gitops` clone shows the 12 raw files listed in Step 2.
- `helm list` shows `bankapp-mysql` after install; label-filtered `kubectl get all/pvc/secret` return chart-owned resources.
- `mysql -uroot -pTest@123 -e "SHOW DATABASES;"` lists `bankappdb`.
- `helm install bankapp-mysql-v2 ... -f mysql-values.yaml` succeeds; `helm uninstall bankapp-mysql-v2` removes it.
- `helm history bankapp-mysql` shows revisions 1, 2, then 3 after `helm rollback bankapp-mysql 1`.
- `helm pull bitnami/mysql --untar` exposes `Chart.yaml`, `values.yaml`, `templates/`; Go template placeholders (`{{ .Values... }}`) located.
- `version` vs `appVersion` difference documented.

### Key Learnings

- Chart = package, release = installed instance, repository = store, values = per-deploy config.
- One chart serves many environments; values files are the environment switch.
- `--set` for quick overrides, `-f` for anything real or reviewed.
- `helm upgrade --install` is the idempotent CI form; `helm template` debugs without touching the cluster.
- Revisions make `rollback` trivial; raw `kubectl apply` has no built-in equivalent.
- `Chart.yaml version` (chart) vs `appVersion` (contained app) evolve independently.
- `storageClass: ""` means cluster default, not "no storage"; Kind needs a provisioner or hostpath class.
- `serviceMonitor.enabled` requires Prometheus Operator CRDs; leave false on plain Prometheus.
- Community charts bundle production concerns (metrics sidecars, init scripts, replication) that hand-written YAML omits.

### Troubleshooting / Gotchas

- `helm list` empty/wrong cluster: wrong namespace or context. Check `kubectl config current-context` and `helm list -A`.
- Bitnami repo stale versions: run `helm repo update` before `install`/`show values`; cached index otherwise hides new chart versions.
- `kubectl exec ... mysql` auth fails: shell history expansion of `!`/`@` in `Test@123`. Quote the password (`-p'Test@123'`) and prefer the values file over `--set` for special characters.
- PVC stays Pending on Kind: no default StorageClass or `storageClass: ""` mismatch. Check `kubectl get sc` and set a real class in `mysql-values.yaml`.
- Metrics sidecar CrashLoop: `metrics.enabled: true` without enough resources or network policy blocking scrape; `helm status` + `kubectl describe pod` first, then decide whether to keep metrics on.
- `serviceMonitor.enabled: true` errors on plain Prometheus: CRD `ServiceMonitor` unknown. Keep it `false` unless Prometheus Operator is installed.
- Forgot the second release name: `helm install` with the same release name fails ("already exists"). Use distinct names (`bankapp-mysql` vs `bankapp-mysql-v2`) or `helm upgrade --install`.

**Code for this day:** [`mysql-values.yaml`](code/mysql-values.yaml)


---


<a id="day-79-creating-a-custom-helm-chart-for-ai-bankapp"></a>
