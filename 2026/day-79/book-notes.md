## Day 79 — Creating a Custom Helm Chart for AI-BankApp

**Task**

- Scaffold a custom `bankapp` Helm chart and map each of the 12 raw `k8s/` manifests to its chart equivalent.
- Define `Chart.yaml` and `values.yaml` so every hardcoded image, replica, resource, storage, secret, and gateway setting becomes configurable.
- Convert ConfigMap, Secret, StorageClass/PVCs, three Deployments, Services, and HPA into Go-templated manifests with conditionals.
- Preserve init containers, probes, `envFrom`, EBS mounts, Ollama `postStart` model pull, and session affinity from the raw manifests.
- Validate with `helm lint`, `helm template` (including `--set` overrides and `ollama.enabled=false`), dry-run, install on Kind, and document the result.

### Solution

#### Task 1: Scaffold the Chart and Study the Raw Manifests

Why: the chart replaces 12 imperative files, so you first list what each file does before templating it.

Mapping used in this chart: `configmap.yml` -> `templates/configmap.yaml`, `secrets.yml` -> `templates/secrets.yaml`, `pv.yml`+`pvc.yml` -> `templates/storage.yaml`, `bankapp/mysql/ollama-deployment.yml` -> three deployment templates, `service.yml` -> `templates/services.yaml`, `hpa.yml` -> `templates/hpa.yaml`. Namespace is supplied by `helm install -n bankapp --create-namespace`, Gateway/cert-manager are left out (cluster infrastructure, optional via `gateway.enabled` flag).

#### Task 2: Define Chart.yaml and values.yaml

Why: metadata versions the package; values extract every environment-specific literal so templates stay generic.

#### Task 3: Write the Core Templates

Why: shows the mechanical change from literal to `{{ .Values }}` plus `b64enc` removing manual base64.

Third comparison: raw `ollama-deployment.yml` hardcodes `ollama pull tinyllama`; the chart uses `ollama pull {{ .Values.ollama.model }}`, so a model swap is a values change.

#### Task 4: Write the Deployment Templates

Why: seven functions cover almost all production chart logic.

`include` returns a string you can pipe (`| quote`, `| nindent`); `template` streams directly and cannot be piped. Use `{{-` to strip preceding whitespace/newline and avoid stray blank lines in rendered YAML.

#### Task 5: Write the Services and HPA Templates

Why: each preserves the production behavior (Recreate strategy for volume-backed pods, probes, affinity) while adding conditionals.

Key decisions: BankApp omits `replicas:` when HPA is enabled (HPA owns the count); `wait-for-ollama` init container is inside `{{- if .Values.ollama.enabled }}`; MySQL/Ollama Deployments use `strategy: Recreate` (ReadWriteOnce EBS cannot attach to two pods); probes are `httpGet /actuator/health` (Spring Boot), `exec mysqladmin ping` (MySQL), `exec ollama list | grep` + `httpGet /` (Ollama); BankApp Service keeps `sessionAffinity: ClientIP` (3600s) from the raw manifest.

#### Task 6: Validate and Deploy

Why: `lint` catches syntax, `template` renders without a cluster, dry-run validates against the API server.

![`helm lint bankapp/` with 0 failed under `--strict` and `--set` overrides.](images/helm-lint-ok.png)

*Figure 79.1 — `helm lint bankapp/` with 0 failed under `--strict` and `--set` overrides.*

![`helm template my-bankapp bankapp/` head output and kind counts for the 12 rendered objects.](images/helm-template-render.png)

*Figure 79.2 — `helm template my-bankapp bankapp/` head output and kind counts for the 12 rendered objects.*

Disabling Ollama (`ollama.enabled=false`) removes four things at once: `ollama-deployment.yaml` renders nothing, the Ollama Service block is skipped, the Ollama PVC block is skipped, and the `wait-for-ollama` init container disappears from the BankApp pod. One boolean gates the whole AI component.

![`--set ollama.enabled=false` reducing the render from 12 objects to 9 and Deployments from 3 to 2.](images/helm-ollama-disabled.png)

*Figure 79.3 — `--set ollama.enabled=false` reducing the render from 12 objects to 9 and Deployments from 3 to 2.*

![`helm install my-bankapp`, `helm list -n bankapp` and `kubectl get all -n bankapp` showing the rendered stack.](images/helm-list-bankapp.png)

*Figure 79.4 — `helm install my-bankapp`, `helm list -n bankapp` and `kubectl get all -n bankapp` showing the rendered stack.*

![AI-BankApp login page at `localhost:8080/login` via port-forward, pod `my-bankapp-6b8d7f9c5-2xv7q` in namespace `bankapp`.](images/bankapp-login-page.png)

*Figure 79.5 — AI-BankApp login page at `localhost:8080/login` via port-forward, pod `my-bankapp-6b8d7f9c5-2xv7q` in namespace `bankapp`.*

| Helm values vs templates | Meaning | Example in this chart |
|--------------------------|---------|----------------------|
| `values.yaml` holds data | Templates hold shape | `ollama.model: tinyllama` + `ollama pull {{ .Values.ollama.model }}` |
| Conditionals gate resources | `{{- if .Values.x.enabled }}` | Ollama Deployment/Service/PVC/init-container all gated |
| Helpers keep names consistent | `{{ include "bankapp.fullname" . }}` | Service name, env vars, PVC claims, init-container targets agree |

WHY it matters: data/shape separation is what lets one chart serve Kind (storageClass `standard`, no gateway) and EKS (gp3, gateway on) without forking manifests.

### Verification

- `helm lint bankapp/` reports 0 failed.
- `helm template my-bankapp bankapp/` renders with no remaining `{{` and `kubectl apply --dry-run=client -f` accepts the output.
- `helm template ... --set ollama.enabled=false` yields 2 Deployments (no `kind: Deployment` with `ollama` in the name), 9 objects total, and no `11434` Service.
- `helm list -n bankapp` shows the release; `kubectl get pods -n bankapp` reaches Ready (Ollama takes minutes for the model pull).
- `kubectl get pvc -n bankapp` shows Bound volumes with requested sizes (5Gi/10Gi defaults, or Kind overrides).
- Port-forward to `http://localhost:8080` serves the AI-BankApp login page.

### Key Learnings

- One `helm install` replaces 12 `kubectl apply` calls with versioned, rollback-safe releases.
- Values are the environment switch; templates must never hardcode tags, sizes, hosts, or credentials.
- `fullname` helper keeps Service/DNS names consistent across init containers, env, and PVC claims.
- Omit `replicas` when HPA is enabled to avoid Deployment/HPA fighting over replica count.
- `Recreate` strategy is required for single-writer EBS-backed Deployments.
- `b64enc` plus `quote` removes manual base64 and quoting bugs in Secrets.
- `toYaml | nindent` is the only safe way to inject nested resources/limits blocks.
- Ollama startup is slow by design (model pull in `postStart` + high `failureThreshold` on readiness).

### Troubleshooting / Gotchas

- Nested quotes break YAML: `command: ["... {{ include "x" . }} ..."]` is invalid. Use single-quoted outer list as in `bankapp-deployment.yaml` in this folder.
- `helm template` shows empty docs with just `---`: an `{{- if }}` evaluated false. Check the enabling value (`mysql.enabled`, `ollama.enabled`, `autoscaling.enabled`).
- PVC Pending on Kind: `storageClass.create=true` plus `gp3` has no provisioner locally. Install with `storageClass.create=false` and `standard` classes.
- BankApp CrashLoop with `ollama.enabled=false` but stale ConfigMap: old `OLLAMA_URL` still points at the deleted Service. Re-render or set `config.ollamaUrl` explicitly.
- Secret change not picked up: Deployments mount via `envFrom`/`valueFrom` at pod start. Run `helm upgrade` and restart pods; changing the Secret alone does not rolling-update unless you add a checksum annotation.
- `replicas` and HPA both set: `helm template` with autoscaling enabled must omit `replicas`. The `{{- if not ... }}` guard in this chart handles it; removing the guard causes constant replica flapping.

**Code for this day:** [`bankapp/Chart.yaml`](code/bankapp/Chart.yaml), [`bankapp/templates/NOTES.txt`](code/bankapp/templates/NOTES.txt), [`bankapp/templates/_helpers.tpl`](code/bankapp/templates/_helpers.tpl), [`bankapp/templates/bankapp-deployment.yaml`](code/bankapp/templates/bankapp-deployment.yaml), [`bankapp/templates/configmap.yaml`](code/bankapp/templates/configmap.yaml), [`bankapp/templates/hpa.yaml`](code/bankapp/templates/hpa.yaml), [`bankapp/templates/mysql-deployment.yaml`](code/bankapp/templates/mysql-deployment.yaml), [`bankapp/templates/ollama-deployment.yaml`](code/bankapp/templates/ollama-deployment.yaml), [`bankapp/templates/secrets.yaml`](code/bankapp/templates/secrets.yaml), [`bankapp/templates/services.yaml`](code/bankapp/templates/services.yaml), [`bankapp/templates/storage.yaml`](code/bankapp/templates/storage.yaml), [`bankapp/values.yaml`](code/bankapp/values.yaml)


---


<a id="day-80-helm-project-multi-environment-deployment-and-ci-cd"></a>
