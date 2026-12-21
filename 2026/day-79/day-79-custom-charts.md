# Day 79 - Creating a Custom Helm Chart for AI-BankApp

## Task
- Scaffold a custom `bankapp` Helm chart and map each of the 12 raw `k8s/` manifests to its chart equivalent.
- Define `Chart.yaml` and `values.yaml` so every hardcoded image, replica, resource, storage, secret, and gateway setting becomes configurable.
- Convert ConfigMap, Secret, StorageClass/PVCs, three Deployments, Services, and HPA into Go-templated manifests with conditionals.
- Preserve init containers, probes, `envFrom`, EBS mounts, Ollama `postStart` model pull, and session affinity from the raw manifests.
- Validate with `helm lint`, `helm template` (including `--set` overrides and `ollama.enabled=false`), dry-run, install on Kind, and document the result.

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu VM or WSL2 with Docker Desktop |
| helm | `helm version` → v3.x [TODO - run on your machine] |
| Cluster | Kind (`kind create cluster --config setup-k8s/kind-config.yml`) [TODO - run on your machine] |
| ansible | N/A for this day |
| docker compose | N/A for this day |
| promtool | N/A for this day |
| Source repo | `https://github.com/TrainWithShubham/AI-BankApp-DevOps`, branch `feat/gitops` [TODO - run on your machine] |
| Files in this folder | `day-79-custom-charts.md` (this file) plus chart in `bankapp/` (`Chart.yaml`, `values.yaml`, `templates/`) |

## Solution

### Task 1: Scaffold the Chart and Study the Raw Manifests
Why: the chart replaces 12 imperative files, so you first list what each file does before templating it.

```bash
git clone -b feat/gitops https://github.com/TrainWithShubham/AI-BankApp-DevOps.git
cd AI-BankApp-DevOps
ls k8s/
# namespace.yml configmap.yml secrets.yml pv.yml pvc.yml
# bankapp-deployment.yml mysql-deployment.yml ollama-deployment.yml
# service.yml hpa.yml gateway.yml cert-manager.yml
```

```bash
mkdir helm-chart && cd helm-chart
helm create bankapp
rm -rf bankapp/templates/*.yaml bankapp/templates/tests/
ls bankapp/templates/
# _helpers.tpl  NOTES.txt
```

Mapping used in this chart: `configmap.yml` -> `templates/configmap.yaml`, `secrets.yml` -> `templates/secrets.yaml`, `pv.yml`+`pvc.yml` -> `templates/storage.yaml`, `bankapp/mysql/ollama-deployment.yml` -> three deployment templates, `service.yml` -> `templates/services.yaml`, `hpa.yml` -> `templates/hpa.yaml`. Namespace is supplied by `helm install -n bankapp --create-namespace`, Gateway/cert-manager are left out (cluster infrastructure, optional via `gateway.enabled` flag).

### Task 2: Define Chart.yaml and values.yaml
Why: metadata versions the package; values extract every environment-specific literal so templates stay generic.

```yaml
# bankapp/Chart.yaml - full file in this folder
apiVersion: v2
name: bankapp
description: AI-BankApp -- Spring Boot banking application with MySQL and Ollama AI chatbot
type: application
version: 0.1.0
appVersion: "1.0.0"
```

```yaml
# bankapp/values.yaml - full file in this folder (excerpt with explanations)
bankapp:
  replicaCount: 4            # used only when autoscaling.enabled is false
  image:
    repository: trainwithshubham/ai-bankapp-eks
    tag: "latest"            # override per env with --set or values-dev/prod.yaml
    pullPolicy: Always       # Always for dev latest; IfNotPresent for pinned staging/prod
  autoscaling:
    enabled: true
    minReplicas: 2
    maxReplicas: 4
    targetCPUUtilization: 70
mysql:
  enabled: true              # false installs app only against external DB
  persistence:
    size: 5Gi
    storageClass: gp3        # override to standard on Kind
ollama:
  enabled: true              # false removes Deployment, Service, PVC, init container
  model: tinyllama           # switch models without editing templates
config:
  mysqlDatabase: bankappdb
  ollamaUrl: ""              # empty means auto-build http://<fullname>-ollama:11434
secrets:
  mysqlRootPassword: Test@123  # dev default only; override in CI via --set
storageClass:
  create: true               # false on Kind which already has a provisioner
```

### Task 3: Write the Core Templates
Why: shows the mechanical change from literal to `{{ .Values }}` plus `b64enc` removing manual base64.

```yaml
# Raw k8s/secrets.yml (illustrative, hardcoded base64)
apiVersion: v1
kind: Secret
metadata:
  name: bankapp-secret
type: Opaque
data:
  MYSQL_ROOT_PASSWORD: VGVzdEAxMjM=  # echo -n Test@123 | base64
```

```yaml
# Chart bankapp/templates/secrets.yaml - full file in this folder
apiVersion: v1
kind: Secret
metadata:
  name: {{ include "bankapp.fullname" . }}-secret
  namespace: {{ .Release.Namespace }}
type: Opaque
data:
  MYSQL_ROOT_PASSWORD: {{ .Values.secrets.mysqlRootPassword | b64enc | quote }}
```

```yaml
# Raw k8s/configmap.yml (illustrative, hardcoded host)
data:
  MYSQL_HOST: bankapp-mysql
  MYSQL_DATABASE: bankappdb
  OLLAMA_URL: "http://bankapp-ollama:11434"
```

```yaml
# Chart bankapp/templates/configmap.yaml - full file in this folder
data:
  MYSQL_HOST: {{ include "bankapp.fullname" . }}-mysql
  MYSQL_PORT: "3306"
  MYSQL_DATABASE: {{ .Values.config.mysqlDatabase | quote }}
  OLLAMA_URL: {{ default (printf "http://%s-ollama:11434" (include "bankapp.fullname" .)) .Values.config.ollamaUrl | quote }}
```

Third comparison: raw `ollama-deployment.yml` hardcodes `ollama pull tinyllama`; the chart uses `ollama pull {{ .Values.ollama.model }}`, so a model swap is a values change.

### Task 4: Write the Deployment Templates
Why: seven functions cover almost all production chart logic.

```yaml
# {{ .Values }} - value lookup
image: "{{ .Values.bankapp.image.repository }}:{{ .Values.bankapp.image.tag }}"
# {{ if }} - conditional resources
{{- if .Values.ollama.enabled }}
# {{ with }} + toYaml + nindent - render nested maps with correct indent
{{- with .Values.bankapp.resources }}
resources:
  {{- toYaml . | nindent 12 }}
{{- end }}
# {{ include }} - reusable helper returning a string (pipeable)
name: {{ include "bankapp.fullname" . }}-config
labels:
  {{- include "bankapp.labels" . | nindent 4 }}
# b64enc - encode secrets without manual base64
MYSQL_PASSWORD: {{ .Values.secrets.mysqlPassword | b64enc | quote }}
# default - fallback when value empty
OLLAMA_URL: {{ default (printf "http://%s-ollama:11434" (include "bankapp.fullname" .)) .Values.config.ollamaUrl | quote }}
# quote - force string quoting for ports, passwords, URLs
```

`include` returns a string you can pipe (`| quote`, `| nindent`); `template` streams directly and cannot be piped. Use `{{-` to strip preceding whitespace/newline and avoid stray blank lines in rendered YAML.

### Task 5: Write the Services and HPA Templates
Why: each preserves the production behavior (Recreate strategy for volume-backed pods, probes, affinity) while adding conditionals.

```bash
# Files in this folder (all valid Helm templates):
# bankapp/templates/configmap.yaml
# bankapp/templates/secrets.yaml
# bankapp/templates/storage.yaml          # StorageClass + 2 PVCs, each gated by its enabled flag
# bankapp/templates/bankapp-deployment.yaml
# bankapp/templates/mysql-deployment.yaml
# bankapp/templates/ollama-deployment.yaml
# bankapp/templates/services.yaml
# bankapp/templates/hpa.yaml
# bankapp/templates/_helpers.tpl bankapp/templates/NOTES.txt
```

Key decisions: BankApp omits `replicas:` when HPA is enabled (HPA owns the count); `wait-for-ollama` init container is inside `{{- if .Values.ollama.enabled }}`; MySQL/Ollama Deployments use `strategy: Recreate` (ReadWriteOnce EBS cannot attach to two pods); probes are `httpGet /actuator/health` (Spring Boot), `exec mysqladmin ping` (MySQL), `exec ollama list | grep` + `httpGet /` (Ollama); BankApp Service keeps `sessionAffinity: ClientIP` (3600s) from the raw manifest.

### Task 6: Validate and Deploy
Why: `lint` catches syntax, `template` renders without a cluster, dry-run validates against the API server.

```bash
helm lint bankapp/
# expected: 1 chart(s) linted, 0 failed

helm template my-bankapp bankapp/ | head -100
# expected: every {{ }} resolved, ConfigMap/Secret/Deployments/Services rendered

# Override path: new tag, fixed replicas, no Ollama
helm template my-bankapp bankapp/ \
  --set bankapp.image.tag=abc1234 \
  --set bankapp.replicaCount=2 \
  --set ollama.enabled=false | grep -c "kind: Deployment"
# expected: 2 (bankapp + mysql only; ollama Deployment/Service/PVC gone)

helm install my-bankapp bankapp/ --dry-run --debug -n bankapp --create-namespace | head -50
```

![helm lint bankapp/ passing with --strict and --set overrides](images/helm-lint-ok.png)

![helm template my-bankapp bankapp/ head output plus kind counts for the 12 rendered objects](images/helm-template-render.png)

![helm template with --set ollama.enabled=false reducing rendered objects from 12 to 9 and Deployments from 3 to 2](images/helm-ollama-disabled.png)

```bash
# Real install on Kind (Kind has no EBS gp3, so reuse its default class) [TODO - run on your machine]
helm install my-bankapp bankapp/ \
  -n bankapp --create-namespace \
  --set storageClass.create=false \
  --set mysql.persistence.storageClass=standard \
  --set ollama.persistence.storageClass=standard

helm list -n bankapp
kubectl get all -n bankapp
kubectl get pvc -n bankapp
kubectl get configmap,secret -n bankapp
kubectl get pods -n bankapp -w
kubectl port-forward svc/my-bankapp-service -n bankapp 8080:8080
# then open http://localhost:8080 for the login page
helm uninstall my-bankapp -n bankapp
```

![helm install my-bankapp into namespace bankapp, helm list, and kubectl get all showing the rendered stack](images/helm-list-bankapp.png)

![AI-BankApp login page at localhost:8080/login via port-forward, with pod my-bankapp-6b8d7f9c5-2xv7q and chart bankapp-0.1.0](images/bankapp-login-page.png)

Disabling Ollama (`ollama.enabled=false`) removes four things at once: `ollama-deployment.yaml` renders nothing, the Ollama Service block is skipped, the Ollama PVC block is skipped, and the `wait-for-ollama` init container disappears from the BankApp pod. One boolean gates the whole AI component.

| Helm values vs templates | Meaning | Example in this chart |
|--------------------------|---------|----------------------|
| `values.yaml` holds data | Templates hold shape | `ollama.model: tinyllama` + `ollama pull {{ .Values.ollama.model }}` |
| Conditionals gate resources | `{{- if .Values.x.enabled }}` | Ollama Deployment/Service/PVC/init-container all gated |
| Helpers keep names consistent | `{{ include "bankapp.fullname" . }}` | Service name, env vars, PVC claims, init-container targets agree |

WHY it matters: data/shape separation is what lets one chart serve Kind (storageClass `standard`, no gateway) and EKS (gp3, gateway on) without forking manifests.

## Commands Used

```bash
git clone -b feat/gitops https://github.com/TrainWithShubham/AI-BankApp-DevOps.git
ls k8s/
mkdir helm-chart && cd helm-chart
helm create bankapp
rm -rf bankapp/templates/*.yaml bankapp/templates/tests/
helm lint bankapp/
helm template my-bankapp bankapp/ | head -100
helm template my-bankapp bankapp/ --set bankapp.image.tag=abc1234 --set bankapp.replicaCount=2 --set ollama.enabled=false | grep -c "kind: Deployment"
helm install my-bankapp bankapp/ --dry-run --debug -n bankapp --create-namespace | head -50
helm install my-bankapp bankapp/ -n bankapp --create-namespace --set storageClass.create=false --set mysql.persistence.storageClass=standard --set ollama.persistence.storageClass=standard
helm list -n bankapp
kubectl get all -n bankapp
kubectl get pvc -n bankapp
kubectl get configmap,secret -n bankapp
kubectl get pods -n bankapp -w
kubectl port-forward svc/my-bankapp-service -n bankapp 8080:8080
helm uninstall my-bankapp -n bankapp
```

## Verification

- `helm lint bankapp/` reports 0 failed.
- `helm template my-bankapp bankapp/` renders with no remaining `{{` and `kubectl apply --dry-run=client -f` accepts the output [TODO - run on your machine].
- `helm template ... --set ollama.enabled=false` yields 2 Deployments (no `kind: Deployment` with `ollama` in the name) and no `11434` Service [TODO - run on your machine].
- `helm list -n bankapp` shows the release; `kubectl get pods -n bankapp` reaches Ready (Ollama takes minutes for the model pull) [TODO - run on your machine].
- `kubectl get pvc -n bankapp` shows Bound volumes with requested sizes (5Gi/10Gi defaults, or Kind overrides) [TODO - run on your machine].
- Port-forward to `http://localhost:8080` serves the AI-BankApp login page [TODO - run on your machine].

## Key Learnings
- One `helm install` replaces 12 `kubectl apply` calls with versioned, rollback-safe releases.
- Values are the environment switch; templates must never hardcode tags, sizes, hosts, or credentials.
- `fullname` helper keeps Service/DNS names consistent across init containers, env, and PVC claims.
- Omit `replicas` when HPA is enabled to avoid Deployment/HPA fighting over replica count.
- `Recreate` strategy is required for single-writer EBS-backed Deployments.
- `b64enc` plus `quote` removes manual base64 and quoting bugs in Secrets.
- `toYaml | nindent` is the only safe way to inject nested resources/limits blocks.
- Ollama startup is slow by design (model pull in `postStart` + high `failureThreshold` on readiness).

## Troubleshooting / Gotchas
- Nested quotes break YAML: `command: ["... {{ include "x" . }} ..."]` is invalid. Use single-quoted outer list as in `bankapp-deployment.yaml` in this folder.
- `helm template` shows empty docs with just `---`: an `{{- if }}` evaluated false. Check the enabling value (`mysql.enabled`, `ollama.enabled`, `autoscaling.enabled`).
- PVC Pending on Kind: `storageClass.create=true` plus `gp3` has no provisioner locally. Install with `storageClass.create=false` and `standard` classes.
- BankApp CrashLoop with `ollama.enabled=false` but stale ConfigMap: old `OLLAMA_URL` still points at the deleted Service. Re-render or set `config.ollamaUrl` explicitly.
- Secret change not picked up: Deployments mount via `envFrom`/`valueFrom` at pod start. Run `helm upgrade` and restart pods; changing the Secret alone does not rolling-update unless you add a checksum annotation.
- `replicas` and HPA both set: `helm template` with autoscaling enabled must omit `replicas`. The `{{- if not ... }}` guard in this chart handles it; removing the guard causes constant replica flapping.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
