# Day 80 - Helm Project: Multi-Environment Deployment and CI/CD

## Task
- Create `values-dev.yaml`, `values-staging.yaml`, `values-prod.yaml` so one chart deploys three different AI-BankApp environments.
- Add a `pre-install`/`pre-upgrade` hook Job for DB readiness and a `test` hook Pod hitting `/actuator/health`.
- Package and version the chart (`.tgz`), install from the package, and build a repo index.
- Map how Helm fits the AI-BankApp GitOps pipeline (CI updates image tag, ArgoCD syncs the chart).
- Document production practices: `upgrade --install --atomic --wait`, `helm diff`, quotas, and secrets handling.

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu 22.04 / WSL2 + Docker Desktop, Kind cluster |
| helm | `helm version` → v3.x; plugin `helm-diff` (`helm plugin list`) [TODO - run on your machine] |
| Cluster | Kind for dev, EKS-backed ArgoCD for staging/prod [TODO - needs your AWS account for EKS-backed ArgoCD] |
| ansible | N/A for this day |
| docker compose | N/A for this day |
| promtool | N/A for this day |
| CI reference | `.github/workflows/gitops-ci.yml` in AI-BankApp-DevOps `feat/gitops`; ArgoCD with native Helm support |
| Files in this folder | `day-80-helm-project.md` (this file), `bankapp/values-dev.yaml`, `bankapp/values-staging.yaml`, `bankapp/values-prod.yaml`, `bankapp/templates/pre-install-job.yaml`, `bankapp/templates/tests/test-connection.yaml`, `bankapp/templates/resourcequota.yaml` (plus base chart from Day 79) |

## Solution

### Task 1: Create Environment-Specific Values
Why: base `values.yaml` holds defaults; each `-f` file overrides only what differs per environment. Later `-f` wins.

```bash
# Dev: cheapest, no HPA, Kind storage (assumes base chart from Day 79 in ./bankapp)
helm install bankapp-dev bankapp/ -f bankapp/values-dev.yaml -n dev --create-namespace

# Inspect without deploying
helm template bankapp-staging bankapp/ -f bankapp/values-staging.yaml | grep "replicas:"
helm template bankapp-prod bankapp/ -f bankapp/values-prod.yaml | grep "replicas:"

# Stacking: base + env overlay (explicit form CI uses)
helm template bankapp-prod bankapp/ -f bankapp/values.yaml -f bankapp/values-prod.yaml | head -40
```

```yaml
# bankapp/values-dev.yaml - full file in this folder
bankapp:
  replicaCount: 1
  image: { repository: trainwithshubham/ai-bankapp-eks, tag: "latest", pullPolicy: Always }
  autoscaling: { enabled: false }   # fixed 1 replica, no HPA object rendered
mysql:
  persistence: { size: 2Gi, storageClass: standard }
storageClass: { create: false }     # Kind already provides standard
```

| Setting | Dev | Staging | Prod |
|---------|-----|---------|------|
| BankApp replicas | 1 (fixed) | 2-3 (HPA) | 2-4 (HPA) |
| Image tag | latest | v1.2.0 | v1.2.0 |
| Image pullPolicy | Always | IfNotPresent | IfNotPresent |
| MySQL storage | 2Gi standard | 5Gi gp3 | 20Gi gp3 |
| MySQL requests | 128Mi/100m | 256Mi/250m | 512Mi/500m |
| Ollama storage | 5Gi standard | 10Gi gp3 | 10Gi gp3 |
| Ollama limits | 1.5Gi/1000m | defaults | 2.5Gi/1500m |
| StorageClass create | false | true | true |
| Gateway | disabled | disabled | enabled |

Prod pins `v1.2.0` with `IfNotPresent` (immutable deploys); dev uses `latest` with `Always` (fast iteration). Staging mirrors prod sizing at lower replica/storage counts to catch resource bugs cheaply.

![helm template grep showing dev fixed replicas: 1 with no HPA vs staging 2-3 and prod 2-4 HPA](images/env-replicas-diff.png)

### Task 2: Add Helm Hooks
Why: init containers gate pod start; hooks gate release lifecycle (DB ready before Deployments, health check on demand).

```yaml
# bankapp/templates/pre-install-job.yaml - full file in this folder
metadata:
  annotations:
    "helm.sh/hook": pre-install,pre-upgrade
    "helm.sh/hook-weight": "0"
    "helm.sh/hook-delete-policy": before-hook-creation
spec:
  template:
    spec:
      containers:
        - name: db-check
          image: busybox:1.36
          command: [/bin/sh, -c, "until nc -z <fullname>-mysql 3306; ..."]
      restartPolicy: Never
```

Annotation meaning: `pre-install,pre-upgrade` runs the Job before resources are created on install and upgrade; `hook-weight: "0"` orders multiple hooks (lower first); `before-hook-creation` deletes the prior Job before re-running so retries do not hit `AlreadyExists`. Hooks are not in `helm get manifest` and need `helm test` or log inspection to observe.

```yaml
# bankapp/templates/tests/test-connection.yaml - full file in this folder
metadata:
  annotations:
    "helm.sh/hook": test
spec:
  containers:
    - name: test
      image: busybox:1.36
      command: ['sh', '-c', 'wget -qO- http://<fullname>-service:8080/actuator/health']
  restartPolicy: Never
```

```bash
# Apply the new hook templates to the existing dev release, then run the test hook
helm upgrade bankapp-dev bankapp/ -f bankapp/values-dev.yaml -n dev
helm test bankapp-dev -n dev
# expected: test pod runs, hits Spring Boot /actuator/health, reports PASSED
kubectl logs -n dev bankapp-dev-test
# expected health JSON: status UP with db, diskSpace, ollama, ping components UP
```

Other hooks for this app: `post-install` for DB migrations, `pre-delete` for MySQL backup, `test` for smoke checks in CI.

![helm test bankapp-dev -n dev hitting /actuator/health successfully](images/helm-test-pass.png)

### Task 3: Package and Version the Chart
Why: `.tgz` is the distributable artifact; version bumps separate template changes from app changes.

```bash
helm lint bankapp/
helm package bankapp/
ls bankapp-*.tgz
# bankapp-0.1.0.tgz

# After adding hooks, bump Chart.yaml then re-package
# Chart.yaml: version: 0.2.0 (chart structure changed), appVersion: "1.1.0"
helm package bankapp/
ls bankapp-*.tgz
# bankapp-0.1.0.tgz  bankapp-0.2.0.tgz

helm upgrade --install bankapp-dev bankapp-0.2.0.tgz -f bankapp/values-dev.yaml -n dev --create-namespace

mkdir -p chart-repo
cp bankapp-*.tgz chart-repo/
helm repo index chart-repo/ --url https://your-username.github.io/helm-charts
nano chart-repo/index.yaml
```

`version` tracks chart structure (hooks added means `0.1.0` -> `0.2.0`); `appVersion` tracks the contained AI-BankApp image. Install from a `.tgz` when handing the chart to another team or pinning CI to an immutable artifact; here `helm upgrade --install` moves the existing dev release to the packaged `0.2.0` chart (revision 3).

![ls bankapp-*.tgz with 0.1.0 + 0.2.0 packages](images/helm-package-tgz.png)

### Task 4: Understand Helm in the AI-BankApp GitOps Pipeline
Why: CI builds the image once, then only the tag value moves forward; ArgoCD renders the chart so Git stays the source of truth.

```text
Raw-manifest pipeline:
push -> build image -> sed image tag in k8s/bankapp-deployment.yml -> commit -> ArgoCD syncs k8s/

Helm pipeline:
push -> build image -> yq update .bankapp.image.tag in helm-chart/bankapp/values-prod.yaml -> commit -> ArgoCD helm upgrade on EKS
```

```yaml
# GitHub Actions pattern (reference, adapt image/tag steps to your workflow)
- name: Update Helm values with new image tag
  run: |
    TAG=${{ steps.tag.outputs.sha_short }}
    yq -i '.bankapp.image.tag = "'$TAG'"' helm-chart/bankapp/values-prod.yaml
- name: Commit updated Helm values
  run: |
    git config user.name "github-actions[bot]"
    git config user.email "github-actions[bot]@users.noreply.github.com"
    git add helm-chart/bankapp/values-prod.yaml
    git diff --staged --quiet || git commit -m "ci: update bankapp image to $TAG [skip ci]"
    git push
```

```yaml
# ArgoCD Application change: raw path -> Helm chart path
source:
  path: helm-chart/bankapp   # was: k8s
  helm:
    valueFiles:
      - values-prod.yaml
```

ArgoCD natively renders Helm and diffs the rendered output, so no pre-rendered YAML is committed. Advantages over raw manifests: per-env values instead of `sed`, versioned chart releases, `helm rollback` parity, drift detection on rendered resources, and one Application covering 3 services plus HPA/hooks.

![ArgoCD Application syncing helm-chart/bankapp with values-prod.yaml](images/argocd-helm-app.png)

### Task 5: Helm Best Practices for Production
Why: blind `helm upgrade` causes half-deployed releases; these flags make upgrades previewable and self-healing.

```bash
# Idempotent production upgrade (create-or-upgrade, pin tag, wait, auto-rollback)
helm upgrade --install bankapp-prod bankapp/ \
  -f bankapp/values-prod.yaml \
  --set bankapp.image.tag=$GIT_SHA \
  -n prod --create-namespace \
  --wait --timeout 300s \
  --atomic

# Preview before committing
helm plugin install https://github.com/databus23/helm-diff
helm diff upgrade bankapp-prod bankapp/ -f bankapp/values-prod.yaml -n prod --set bankapp.image.tag=$GIT_SHA
```

```yaml
# bankapp/templates/resourcequota.yaml - full file in this folder
apiVersion: v1
kind: ResourceQuota
metadata:
  name: bankapp-quota
spec:
  hard:
    requests.cpu: "2"
    requests.memory: 4Gi
    limits.cpu: "4"
    limits.memory: 8Gi
```

Secrets rule: `values*.yaml` in this folder uses placeholder passwords for local/staging only. For prod use External Secrets Operator with AWS Secrets Manager, Sealed Secrets, or Vault, and inject real values via `--set` from CI secrets. Never commit prod passwords.

Helm vs raw vs Kustomize for AI-BankApp:

| Approach | Best for | AI-BankApp fit |
|----------|---------|----------------|
| Raw manifests | Single-env, few resources | Current `k8s/` dir; simple but duplicates per env |
| Helm | Multi-env, parameterized apps with conditionals | This chart: 3 services, HPA, hooks, per-env storage/sizing |
| Kustomize | Patch overlays without templating | Good if keeping `k8s/` and only varying tags/replicas per env |

```bash
helm list -A
helm uninstall bankapp-dev -n dev
kubectl delete namespace dev
```

| Production flag | What it does | WHY it matters |
|----------------|--------------|----------------|
| `--install` | Upsert: install if missing, upgrade if present | Same CI command for first and later deploys |
| `--wait --timeout 300s` | Block until pods ready | CI fails fast instead of marking broken deploys green |
| `--atomic` | Auto-rollback on failure | No half-deployed releases left behind |
| `helm diff upgrade` | Preview render diff | Never upgrade blind in prod |

![helm diff upgrade preview before prod upgrade](images/helm-diff-preview.png)

### Task 6: Clean Up and Review
Check what you have deployed:
```bash
helm list -A
```

![helm list -A showing the dev release](images/helm-list-all.png)

Reflect on the 3-day Helm journey (Days 78-80): Bitnami chart deploy, custom chart with Go templates, then multi-env values, hooks, packaging, and GitOps integration above.

Clean up:
```bash
helm uninstall bankapp-dev -n dev
kubectl delete namespace dev
kind delete cluster --name tws-cluster
```

## Commands Used

```bash
helm install bankapp-dev bankapp/ -f bankapp/values-dev.yaml -n dev --create-namespace
helm template bankapp-staging bankapp/ -f bankapp/values-staging.yaml | grep -E "replicas:|minReplicas:|maxReplicas:|averageUtilization:"
helm template bankapp-prod bankapp/ -f bankapp/values-prod.yaml | grep -E "replicas:|minReplicas:|maxReplicas:|averageUtilization:"
helm template bankapp-prod bankapp/ -f bankapp/values.yaml -f bankapp/values-prod.yaml | head -40
helm upgrade bankapp-dev bankapp/ -f bankapp/values-dev.yaml -n dev
helm test bankapp-dev -n dev
kubectl logs -n dev bankapp-dev-test
helm lint bankapp/
helm package bankapp/
helm upgrade --install bankapp-dev bankapp-0.2.0.tgz -f bankapp/values-dev.yaml -n dev --create-namespace
mkdir -p chart-repo && cp bankapp-*.tgz chart-repo/
helm repo index chart-repo/ --url https://your-username.github.io/helm-charts
helm plugin install https://github.com/databus23/helm-diff
helm diff upgrade bankapp-prod bankapp/ -f bankapp/values-prod.yaml -n prod --set bankapp.image.tag=$GIT_SHA
helm upgrade --install bankapp-prod bankapp/ -f bankapp/values-prod.yaml --set bankapp.image.tag=$GIT_SHA -n prod --create-namespace --wait --timeout 300s --atomic
helm list -A
helm uninstall bankapp-dev -n dev
kubectl delete namespace dev
```

## Verification

- `helm template bankapp-staging ... -f values-staging.yaml` and prod variant render different replica/storage values per the comparison table: dev renders `replicas: 1` with no HPA; staging/prod omit `replicas:` and render HPA min/max 2-3 / 2-4 [TODO - run on your machine].
- `helm install bankapp-dev ... -f values-dev.yaml` succeeds; `helm list -A` shows `bankapp-dev` in `dev` [TODO - run on your machine].
- `helm test bankapp-dev -n dev` reports success against `/actuator/health` (and `kubectl logs -n dev bankapp-dev-test` shows health JSON) [TODO - run on your machine].
- `helm package bankapp/` produces `bankapp-0.1.0.tgz`; after version bump produces `0.2.0`; install from `.tgz` works [TODO - run on your machine].
- `helm diff upgrade bankapp-prod ... -n prod` shows only intended changes before prod upgrade [TODO - run on your machine].
- ArgoCD Application with `path: helm-chart/bankapp` + `valueFiles: [values-prod.yaml]` syncs the rendered chart (13 regular resources) [TODO - needs your AWS account for EKS-backed ArgoCD].

## Key Learnings
- Later `-f` files override earlier ones; keep base defaults generic and env files minimal.
- Dev optimizes for speed (latest, 1 replica, no HPA); prod optimizes for stability (pinned tag, HPA, larger PVCs).
- Hooks run outside release lifecycle; `before-hook-creation` makes pre-install jobs re-runnable.
- `helm test` with `helm.sh/hook: test` gives CI a one-command smoke check.
- `--atomic --wait` turns failed upgrades into automatic rollbacks instead of half-deployed states.
- `yq` beats `sed` for CI tag updates because it preserves YAML structure.
- ArgoCD renders Helm server-side; committing rendered YAML defeats drift detection.
- Real secrets never live in values files; use ESO/Sealed Secrets/Vault plus `--set` from pipeline secrets.

## Troubleshooting / Gotchas
- `-f` order reversed: `helm install -f values-prod.yaml -f values.yaml` lets base overwrite prod. Always put env file last.
- Hook Job stuck `AlreadyExists` on re-install: missing `before-hook-creation` delete policy. Add the annotation from `pre-install-job.yaml`.
- `helm test` pod never completes: Service name mismatch (`-service` suffix) or BankApp not Ready yet. Check `kubectl get pods` and test the health URL manually first.
- `helm diff` says plugin missing: install `databus23/helm-diff` once per workstation/CI image; `helm plugin list` confirms.
- Prod password committed: rotate immediately, purge Git history, move to ESO/Sealed Secrets; placeholders in this folder are not prod-safe.
- Gateway flag mismatch: `values-prod.yaml` sets `gateway.enabled: true`; dev/staging leave it false. The Day-79 base chart in this folder has no gateway template yet, so the flag renders nothing here — add and verify a gateway template before expecting EKS ingress.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
