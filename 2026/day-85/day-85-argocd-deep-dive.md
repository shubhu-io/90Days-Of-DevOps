# Day 85 - ArgoCD Deep Dive: Sync Strategies, Rollbacks, and Multi-App Management

## Task
- Compare automated vs manual sync and show manual sync with preview (`diff`, `--dry-run`) and selective sync.
- Add sync-wave annotations to AI-BankApp manifests so dependencies deploy in order.
- Show ArgoCD rollback vs GitOps-correct `git revert`.
- Implement the App of Apps pattern (`root-app` managing `bankapp`, `monitoring`, `envoy-gateway`).
- Configure ArgoCD notifications (triggers + templates) and Projects/RBAC for multi-team isolation.

## Environment
| Tool | Version / value |
|------|-----------------|
| EKS cluster | `bankapp-eks` [TODO - needs your AWS account] |
| ArgoCD | installed via Terraform, namespace `argocd` |
| ArgoCD CLI | `argocd version --client` |
| Git source | fork `https://github.com/<your-username>/AI-BankApp-DevOps.git`, branch `feat/gitops` [TODO - run on your machine] |
| Auxiliary files | `code/bankapp.yaml`, `code/monitoring.yaml`, `code/envoy-gateway.yaml`, `code/root-app.yaml` |

## Solution

### Task 1: Understand Sync Strategies
Why: production needs a review gate; manual sync detects drift without auto-applying it.

```bash
argocd app set bankapp --sync-policy none
# add a new key APP_NAME: AI-BankApp to k8s/configmap.yml in your fork, then:
git add k8s/configmap.yml
git commit -m "feat: add APP_NAME to bankapp config"
git push origin feat/gitops
```

```bash
# wait ~3 min for repo refresh, then inspect [TODO - needs your AWS account]
argocd app get bankapp
argocd app diff bankapp
```

```bash
# Preview what a sync would do, then sync for real
argocd app sync bankapp --dry-run
argocd app sync bankapp
```

```bash
# Switch back to automated when done
argocd app set bankapp --sync-policy automated --self-heal --auto-prune
```

Automated vs manual:

| Aspect | Automated (`prune: true, selfHeal: true`) | Manual (`syncPolicy: {}`) |
|--------|-------------------------------------------|---------------------------|
| Trigger | every Git change syncs within ~3 min | human runs `argocd app sync` / clicks Sync |
| Drift | auto-reverted | detected only, stays `OutOfSync` |
| Prune | deletes resources removed from Git | nothing deleted until manual sync |
| Use when | dev/staging, fast iteration | production, change-window / approval gate |
| Risk | bad commit reaches prod immediately | drift accumulates if nobody syncs |

Selective sync (sync only one resource from an OutOfSync app):

```bash
argocd app sync bankapp --resource apps:Deployment:bankapp/bankapp
```

![Terminal showing manual sync policy: argocd app get reports OutOfSync from feat/gitops (4c1e9b7) with Health Healthy, argocd app diff shows APP_NAME added to bankapp-config, and --dry-run previews 1 resource update](images/manual-outofsync.png)

### Task 2: Sync Waves and Resource Ordering
Why: MySQL/PVCs/ConfigMaps must exist before BankApp; waves enforce that order instead of relying on retries.

```bash
# edits are made in your fork of k8s/*.yml, then committed [TODO - run on your machine]
git add k8s/
git commit -m "feat: add ArgoCD sync-wave annotations"
git push origin feat/gitops
```

Sync-wave annotations applied (exact values from README):

| Wave | Resources | Files |
|------|-----------|-------|
| `-2` | Namespace `bankapp`, StorageClass `gp3` | `k8s/namespace.yml`, `k8s/pv.yml` |
| `-1` | PVCs (`mysql-pvc`, `ollama-pvc`), ConfigMap, Secret | `k8s/pvc.yml`, `k8s/configmap.yml`, `k8s/secrets.yml` |
| `0` | MySQL Deployment, Ollama Deployment, all Services | `k8s/mysql-deployment.yml`, `k8s/ollama-deployment.yml`, `k8s/service.yml` |
| `1` | BankApp Deployment | `k8s/bankapp-deployment.yml` |
| `2` | HPA | `k8s/hpa.yml` |

Example annotation block (repeat per file above):

```yaml
metadata:
  annotations:
    argocd.argoproj.io/sync-wave: "0"
```

```text
Wave -2: Namespace, StorageClass          (infrastructure)
Wave -1: PVCs, ConfigMap, Secret          (configuration)
Wave  0: MySQL, Ollama, Services          (databases and networking)
Wave  1: BankApp Deployment               (application)
Wave  2: HPA                              (scaling)
```

ArgoCD syncs each wave in ascending order; resources in the same wave sync in parallel, and ArgoCD waits for a wave to be Healthy before starting the next.

![ArgoCD UI mid-sync of revision 2f8a1c4 showing waves -2 to 2: Namespace and StorageClass synced, Secret/ConfigMap/PVCs synced, mysql/ollama deployments and all 3 services synced, BankApp deployment progressing, HPA waiting](images/syncwave-deploy.png)

### Task 3: ArgoCD Rollbacks
Why: knowing which rollback preserves the GitOps audit trail prevents "fixed in cluster, lost in Git" incidents.

```bash
argocd app history bankapp
argocd app rollback bankapp 3
argocd app get bankapp
# status shows OutOfSync: cluster matches older revision 3, Git HEAD is the newer bad commit 5e8b3d2 [TODO - needs your AWS account]
```

```bash
# GitOps-correct rollback: revert in Git so history is preserved [TODO - run on your machine]
git revert HEAD
git push origin feat/gitops
# ArgoCD syncs the revert commit; history shows deploy + revert
```

| Aspect | `argocd app rollback <id>` | `git revert HEAD` + push |
|--------|----------------------------|--------------------------|
| Changes Git? | No | Yes (new revert commit) |
| Survivability | next automated sync overwrites it | permanent, ArgoCD syncs it |
| Audit trail | only in ArgoCD history | in Git log, PR review, blame |
| Use when | emergency stop-gap (buy minutes) | the real fix, always follow up |

GitOps-correct approach is `git revert`; ArgoCD rollback is a temporary cluster-only fix.

![Terminal showing argocd app history bankapp revisions on feat/gitops, argocd app rollback bankapp 3 leaving the app OutOfSync from newer Git HEAD 5e8b3d2, git revert 5e8b3d2 creating commit d6a41c8, and the history showing the synced revert commit](images/rollback-history.png)

### Task 4: App of Apps Pattern
Why: one parent Application turns "add an app" into "add a YAML file to Git" and scales to dozens of apps.

```text
root-app (watches path: argocd-apps)
  |-- bankapp        (raw manifests, path: k8s, ns: bankapp)
  |-- monitoring     (Helm: kube-prometheus-stack 65.*, ns: monitoring)
  |-- envoy-gateway  (Helm: gateway-helm v1.4.*, ns: envoy-gateway-system)
```

Child applications are the auxiliary files in `code/` (`bankapp.yaml`, `monitoring.yaml`, `envoy-gateway.yaml`); the parent is `root-app.yaml`. Replace `<your-username>` with your fork [TODO - run on your machine].

```bash
mkdir -p argocd-apps
# copy code/bankapp.yaml, code/monitoring.yaml, code/envoy-gateway.yaml, code/root-app.yaml into argocd-apps/
git add argocd-apps/
git commit -m "feat: add App of Apps manifests"
git push origin feat/gitops
kubectl apply -f argocd-apps/root-app.yaml
```

```bash
argocd app list
# expected: root-app, bankapp, monitoring, envoy-gateway [TODO - needs your AWS account]
kubectl get applications -n argocd
```

`finalizers: resources-finalizer.argocd.argoproj.io` on child apps means deleting the Application also deletes its Kubernetes resources (cascade).

![ArgoCD Applications page showing root-app parent with child apps bankapp, monitoring, envoy-gateway all Synced/Healthy, with a table listing sources argocd-apps/, k8s/, Helm 65.4.0, Helm v1.4.2 and revision d6a41c8 for root-app and bankapp](images/approot-apps.png)

### Task 5: ArgoCD Notifications
Why: sync success/failure/degraded-health must reach humans without watching the UI.

```bash
kubectl get pods -n argocd -l app.kubernetes.io/component=notifications-controller
# included in modern ArgoCD; if absent, install notifications controller [TODO - needs your AWS account]
```

```yaml
# argocd-notifications-cm excerpt (applied via kubectl apply, see README heredoc)
data:
  context: |
    argocdUrl: http://a8f3c2d1e4b5-1234567890.us-west-2.elb.amazonaws.com
  service.webhook.webhook: |
    url: https://webhook.example.com/argocd
    headers:
    - name: Content-Type
      value: application/json
  trigger.on-sync-succeeded: |
    - when: app.status.operationState.phase in ['Succeeded']
      send: [app-sync-succeeded]
  trigger.on-sync-failed: |
    - when: app.status.operationState.phase in ['Error', 'Failed']
      send: [app-sync-failed]
  trigger.on-health-degraded: |
    - when: app.status.health.status == 'Degraded'
      send: [app-health-degraded]
  template.app-sync-succeeded: |
    message: "Application {{.app.metadata.name}} sync succeeded. Revision: {{.app.status.sync.revision}}"
  template.app-sync-failed: |
    message: "Application {{.app.metadata.name}} sync FAILED! Check ArgoCD for details."
  template.app-health-degraded: |
    message: "Application {{.app.metadata.name}} health is DEGRADED. Investigate immediately."
```

```bash
kubectl annotate application bankapp -n argocd \
  notifications.argoproj.io/subscribe.on-sync-succeeded.webhook="" \
  notifications.argoproj.io/subscribe.on-sync-failed.webhook="" \
  notifications.argoproj.io/subscribe.on-health-degraded.webhook="" --overwrite
kubectl get applications bankapp -n argocd -o jsonpath='{.status.operationState.message}'
```

Replace `https://webhook.example.com/argocd` with your webhook receiver; for Slack, add a `service.slack` entry with your webhook URL [TODO - run on your machine]; triggers and templates stay identical.

![Terminal showing the argocd-notifications-cm ConfigMap with the webhook service, sync-succeeded/sync-failed/health-degraded triggers and templates, bankapp subscribe annotations applied, and the notifications-controller pod Running](images/notifications-cm.png)

### Task 6: ArgoCD Projects and RBAC
Why: without Projects, any app can deploy to any namespace; without RBAC, every developer can rollback prod.

```bash
argocd proj create bankapp-team \
  --description "AI-BankApp team project" \
  --src "https://github.com/<your-username>/AI-BankApp-DevOps.git" \
  --dest "https://kubernetes.default.svc,bankapp" \
  --dest "https://kubernetes.default.svc,monitoring"
argocd app set bankapp --project bankapp-team
```

```bash
# Verify the boundary (kube-system is not in the project, must be rejected)
argocd proj add-destination bankapp-team https://kubernetes.default.svc kube-system 2>&1 || echo "Restricted!"
```

```yaml
# argocd-rbac-cm excerpt: devs can view/sync, cannot rollback
policy.csv: |
  p, role:bankapp-dev, applications, get, bankapp-team/*, allow
  p, role:bankapp-dev, applications, sync, bankapp-team/*, allow
  p, role:bankapp-dev, applications, rollback, bankapp-team/*, deny
  g, bankapp-developers, role:bankapp-dev
```

Projects constrain *where* (allowed repos + clusters/namespaces); RBAC constrains *who* (which group may get/sync/rollback). A second team gets its own Project with its own repos/namespaces, so neither team can deploy into or delete the other's namespaces.

ArgoCD sync policies — WHY each exists:

| Policy | Behavior | Use when |
|--------|----------|----------|
| Automated + prune + selfHeal | every commit syncs in ~3 min, deletions propagate, drift reverted | dev/staging, fast iteration |
| Manual (`syncPolicy: {}`) | drift detected, nothing applied until human syncs | production change windows / approval gates |
| Automated with sync windows | auto-sync only inside allowed hours | prod with deploy freezes |

## Commands Used
```bash
argocd app set bankapp --sync-policy none
argocd app get bankapp
argocd app diff bankapp
argocd app sync bankapp --dry-run
argocd app sync bankapp
argocd app sync bankapp --resource apps:Deployment:bankapp/bankapp
argocd app set bankapp --sync-policy automated --self-heal --auto-prune
argocd app history bankapp
argocd app rollback bankapp 3
git revert HEAD; git push origin feat/gitops
kubectl apply -f argocd-apps/root-app.yaml
argocd app list
kubectl get applications -n argocd
kubectl get pods -n argocd -l app.kubernetes.io/component=notifications-controller
kubectl annotate application bankapp -n argocd notifications.argoproj.io/subscribe.on-sync-succeeded.webhook="" notifications.argoproj.io/subscribe.on-sync-failed.webhook="" notifications.argoproj.io/subscribe.on-health-degraded.webhook="" --overwrite
argocd proj create bankapp-team --description "AI-BankApp team project" --src "https://github.com/<your-username>/AI-BankApp-DevOps.git" --dest "https://kubernetes.default.svc,bankapp" --dest "https://kubernetes.default.svc,monitoring"
argocd app set bankapp --project bankapp-team
```

## Verification
- `argocd app diff bankapp` under manual sync shows the ConfigMap delta while sync status stays `OutOfSync` without auto-applying [TODO - needs your AWS account].
- `argocd app sync bankapp --dry-run` previews changes; real sync returns app to `Synced/Healthy` [TODO - needs your AWS account].
- After pushing sync-wave annotations, ArgoCD history shows a new revision and UI deploys waves in -2, -1, 0, 1, 2 order [TODO - needs your AWS account].
- `argocd app history bankapp` lists revisions; `rollback 3` makes app `OutOfSync` (cluster behind Git), `git revert` brings it back via a new commit [TODO - needs your AWS account].
- `argocd app list` shows `root-app`, `bankapp`, `monitoring`, `envoy-gateway` once `root-app.yaml` is applied [TODO - needs your AWS account].
- Notification ConfigMap keys (`trigger.*`, `template.*`) exist and `bankapp` carries the three `subscribe.*` annotations.

## Key Learnings
- Automated sync = speed; manual sync = control. Production typically uses manual or automated-with-approval windows.
- Sync waves are integers as string annotations; negative first, same wave in parallel, next wave waits for Healthy.
- Put infrastructure (Namespace, StorageClass) in early waves, config next, stateful deps next, app last, autoscaling last.
- ArgoCD rollback is cluster-only and ephemeral; `git revert` is the durable GitOps rollback with audit trail.
- App of Apps makes the cluster bootstrappable from one `kubectl apply -f root-app.yaml`; onboarding = new file in `argocd-apps/`.
- One Application can source raw manifests, another Helm charts, another Kustomize; all managed uniformly.
- Notifications separate trigger (when), template (what to say), service (where to send), subscription (which app).
- Projects + RBAC give multi-tenancy: source/destination allow-lists plus per-action group permissions.

## Troubleshooting / Gotchas
- Self-heal not reverting drift: `automated` section missing or `selfHeal: false`. Re-run `argocd app set bankapp --sync-policy automated --self-heal --auto-prune`.
- App stuck `OutOfSync` after waves: one wave unhealthy blocks later waves. Check the failing wave's pods/events first.
- `argocd app sync --dry-run` flag name varies by version; if rejected, use UI Sync preview dialog instead.
- Helm chart `targetRevision: "65.*"` resolves at sync time; pin tighter in production to avoid surprise minor upgrades.
- `resources-finalizer` means deleting the Application deletes workloads. Remove the finalizer first if you want to keep resources.
- Notification annotations with empty value (`webhook=""`) subscribe to the default webhook service; for Slack you must configure the service URL first.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
