## Day 85 — ArgoCD Deep Dive: Sync Strategies, Rollbacks, and Multi-App Management

**Task**

- Compare automated vs manual sync and show manual sync with preview (`diff`, `--dry-run`) and selective sync.
- Add sync-wave annotations to AI-BankApp manifests so dependencies deploy in order.
- Show ArgoCD rollback vs GitOps-correct `git revert`.
- Implement the App of Apps pattern (`root-app` managing `bankapp`, `monitoring`, `envoy-gateway`).
- Configure ArgoCD notifications (triggers + templates) and Projects/RBAC for multi-team isolation.

### Solution

#### Task 1: Understand Sync Strategies

Why: production needs a review gate; manual sync detects drift without auto-applying it.

Automated vs manual:

| Aspect | Automated (`prune: true, selfHeal: true`) | Manual (`syncPolicy: {}`) |
|--------|-------------------------------------------|---------------------------|
| Trigger | every Git change syncs within ~3 min | human runs `argocd app sync` / clicks Sync |
| Drift | auto-reverted | detected only, stays `OutOfSync` |
| Prune | deletes resources removed from Git | nothing deleted until manual sync |
| Use when | dev/staging, fast iteration | production, change-window / approval gate |
| Risk | bad commit reaches prod immediately | drift accumulates if nobody syncs |

Selective sync (sync only one resource from an `OutOfSync` app): `argocd app sync bankapp --resource apps:Deployment:bankapp/bankapp`.

![Terminal showing manual sync policy: argocd app get reports OutOfSync from feat/gitops (4c1e9b7) with Health Healthy, argocd app diff shows APP_NAME added to bankapp-config, and --dry-run previews 1 resource update.](images/manual-outofsync.png)

*Figure 85.1 — Manual sync in action: `argocd app set bankapp --sync-policy none`, `argocd app get` reporting `OutOfSync from feat/gitops (4c1e9b7)` while Healthy, `argocd app diff` showing `APP_NAME` added to `bankapp-config`, and `--dry-run` previewing 1 update.*

#### Task 2: Sync Waves and Resource Ordering

Why: MySQL/PVCs/ConfigMaps must exist before BankApp; waves enforce that order instead of relying on retries.

Sync-wave annotations applied (exact values from README):

| Wave | Resources | Files |
|------|-----------|-------|
| `-2` | Namespace `bankapp`, StorageClass `gp3` | `k8s/namespace.yml`, `k8s/pv.yml` |
| `-1` | PVCs (`mysql-pvc`, `ollama-pvc`), ConfigMap, Secret | `k8s/pvc.yml`, `k8s/configmap.yml`, `k8s/secrets.yml` |
| `0` | MySQL Deployment, Ollama Deployment, all Services | `k8s/mysql-deployment.yml`, `k8s/ollama-deployment.yml`, `k8s/service.yml` |
| `1` | BankApp Deployment | `k8s/bankapp-deployment.yml` |
| `2` | HPA | `k8s/hpa.yml` |

Add `argocd.argoproj.io/sync-wave: "<wave>"` under `metadata.annotations` in each file above.

![ArgoCD UI mid-sync of revision 2f8a1c4 showing waves -2 to 2: Namespace and StorageClass synced, Secret/ConfigMap/PVCs synced, mysql/ollama deployments and all 3 services synced, BankApp deployment progressing, HPA waiting.](images/syncwave-deploy.png)

*Figure 85.2 — ArgoCD UI mid-sync of revision `2f8a1c4` showing waves `-2` to `2`: Namespace/StorageClass, Secret/ConfigMap/PVCs, mysql/ollama deployments + services Synced, BankApp `2/4` pods Progressing, HPA Waiting.*

ArgoCD syncs each wave in ascending order; resources in the same wave sync in parallel, and ArgoCD waits for a wave to be Healthy before starting the next.

#### Task 3: ArgoCD Rollbacks

Why: knowing which rollback preserves the GitOps audit trail prevents "fixed in cluster, lost in Git" incidents.

| Aspect | `argocd app rollback <id>` | `git revert HEAD` + push |
|--------|----------------------------|--------------------------|
| Changes Git? | No | Yes (new revert commit) |
| Survivability | next automated sync overwrites it | permanent, ArgoCD syncs it |
| Audit trail | only in ArgoCD history | in Git log, PR review, blame |
| Use when | emergency stop-gap (buy minutes) | the real fix, always follow up |

GitOps-correct approach is `git revert`; ArgoCD rollback is a temporary cluster-only fix.

![Terminal showing argocd app history bankapp revisions on feat/gitops, argocd app rollback bankapp 3 leaving the app OutOfSync from newer Git HEAD 5e8b3d2, git revert 5e8b3d2 creating commit d6a41c8, and the history showing the synced revert commit.](images/rollback-history.png)

*Figure 85.3 — `argocd app rollback bankapp 3` leaves the app `OutOfSync` from newer Git HEAD `5e8b3d2`; `git revert --no-edit 5e8b3d2` creates commit `d6a41c8` on `feat/gitops`, which ArgoCD syncs and records in history.*

#### Task 4: App of Apps Pattern

Why: one parent Application turns "add an app" into "add a YAML file to Git" and scales to dozens of apps.

Child applications are the auxiliary files in `code/` (`bankapp.yaml`, `monitoring.yaml`, `envoy-gateway.yaml`); the parent is `root-app.yaml`. Replace `<your-username>` with your fork.

`finalizers: resources-finalizer.argocd.argoproj.io` on child apps means deleting the Application also deletes its Kubernetes resources (cascade).

![ArgoCD Applications page showing root-app parent with child apps bankapp, monitoring, envoy-gateway all Synced/Healthy, with a table listing sources argocd-apps/, k8s/, Helm 65.4.0, Helm v1.4.2 and revision d6a41c8 for root-app and bankapp.](images/approot-apps.png)

*Figure 85.4 — ArgoCD Applications page showing `root-app` managing `bankapp`, `monitoring`, and `envoy-gateway` (all Synced/Healthy); source/revision table shows raw manifests, Helm `65.4.0`, Helm `v1.4.2`, and `d6a41c8` on `feat/gitops`.*

#### Task 5: ArgoCD Notifications

Why: sync success/failure/degraded-health must reach humans without watching the UI.

The `argocd-notifications-cm` ConfigMap defines the generic `service.webhook.webhook` receiver (replace `https://webhook.example.com/argocd` with your own endpoint), the three `trigger.on-*` rules, and the three `template.app-*` messages. For Slack, add a `service.slack` entry with your webhook URL; triggers and templates stay identical.

![Terminal showing the argocd-notifications-cm ConfigMap with the webhook service, sync-succeeded/sync-failed/health-degraded triggers and templates, bankapp subscribe annotations applied, and the notifications-controller pod Running.](images/notifications-cm.png)

*Figure 85.5 — `argocd-notifications-cm` triggers/templates + webhook service, `bankapp` `subscribe.*` annotations applied via `kubectl annotate`, and the `notifications-controller` pod Running.*

#### Task 6: ArgoCD Projects and RBAC

Why: without Projects, any app can deploy to any namespace; without RBAC, every developer can rollback prod.

Projects constrain *where* (allowed repos + clusters/namespaces); RBAC constrains *who* (which group may get/sync/rollback). A second team gets its own Project with its own repos/namespaces, so neither team can deploy into or delete the other's namespaces.

ArgoCD sync policies — WHY each exists:

| Policy | Behavior | Use when |
|--------|----------|----------|
| Automated + prune + selfHeal | every commit syncs in ~3 min, deletions propagate, drift reverted | dev/staging, fast iteration |
| Manual (`syncPolicy: {}`) | drift detected, nothing applied until human syncs | production change windows / approval gates |
| Automated with sync windows | auto-sync only inside allowed hours | prod with deploy freezes |

### Verification

- `argocd app diff bankapp` under manual sync shows the ConfigMap delta while sync status stays `OutOfSync` without auto-applying.
- `argocd app sync bankapp --dry-run` previews changes; real sync returns app to `Synced/Healthy`.
- After pushing sync-wave annotations, ArgoCD history shows a new revision and UI deploys waves in -2, -1, 0, 1, 2 order.
- `argocd app history bankapp` lists revisions; `rollback 3` makes app `OutOfSync` (cluster behind Git), `git revert` brings it back via a new commit.
- `argocd app list` shows `root-app`, `bankapp`, `monitoring`, `envoy-gateway` once `root-app.yaml` is applied.
- Notification ConfigMap keys (`trigger.*`, `template.*`) exist and `bankapp` carries the three `subscribe.*` annotations.

### Key Learnings

- Automated sync = speed; manual sync = control. Production typically uses manual or automated-with-approval windows.
- Sync waves are integers as string annotations; negative first, same wave in parallel, next wave waits for Healthy.
- Put infrastructure (Namespace, StorageClass) in early waves, config next, stateful deps next, app last, autoscaling last.
- ArgoCD rollback is cluster-only and ephemeral; `git revert` is the durable GitOps rollback with audit trail.
- App of Apps makes the cluster bootstrappable from one `kubectl apply -f root-app.yaml`; onboarding = new file in `argocd-apps/`.
- One Application can source raw manifests, another Helm charts, another Kustomize; all managed uniformly.
- Notifications separate trigger (when), template (what to say), service (where to send), subscription (which app).
- Projects + RBAC give multi-tenancy: source/destination allow-lists plus per-action group permissions.

### Troubleshooting / Gotchas

- Self-heal not reverting drift: `automated` section missing or `selfHeal: false`. Re-run `argocd app set bankapp --sync-policy automated --self-heal --auto-prune`.
- App stuck `OutOfSync` after waves: one wave unhealthy blocks later waves. Check the failing wave's pods/events first.
- `argocd app sync --dry-run` flag name varies by version; if rejected, use UI Sync preview dialog instead.
- Helm chart `targetRevision: "65.*"` resolves at sync time; pin tighter in production to avoid surprise minor upgrades.
- `resources-finalizer` means deleting the Application deletes workloads. Remove the finalizer first if you want to keep resources.
- Notification annotations with empty value (`webhook=""`) subscribe to the default webhook service; for Slack you must configure the service URL first.

**Code for this day:** [`bankapp.yaml`](code/bankapp.yaml), [`envoy-gateway.yaml`](code/envoy-gateway.yaml), [`monitoring.yaml`](code/monitoring.yaml), [`root-app.yaml`](code/root-app.yaml)


---


<a id="day-86-gitops-project-end-to-end-ci-cd-pipeline-with-ai-bankapp"></a>
