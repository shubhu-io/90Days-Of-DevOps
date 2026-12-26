## Day 84 — Introduction to GitOps and ArgoCD

**Task**

- Explain GitOps principles (declarative, versioned, pulled, reconciled) and contrast with traditional CI/CD.
- Access ArgoCD on EKS (server pods, admin secret, UI via LB/port-forward, CLI login) and explore Applications/Repos/Clusters.
- Study the AI-BankApp `argocd/application.yml` field by field.
- Deploy BankApp via ArgoCD from your fork and reach Healthy/Synced.
- Test self-healing (scale, delete ConfigMap, edit ConfigMap) and document revert behavior.

### Solution

#### Task 1: Understand GitOps

Why: `kubectl apply` from laptops has no audit, no drift detection, no rollback story; GitOps fixes all three.

- **Declarative:** the whole desired state is Kubernetes YAML. No imperative scripts to re-run; the cluster state is described, not commanded.
- **Versioned and immutable:** that YAML lives in Git. Every change is a commit with author, review, and revert (`git revert` is the rollback button).
- **Pulled automatically:** ArgoCD running *inside* the cluster pulls from Git. CI never needs cluster credentials; developers push to Git, never to the API server.
- **Continuously reconciled:** ArgoCD loops every ~3 min comparing Git vs live. Drift (manual `kubectl edit/scale/delete`) is detected and, with self-heal, reverted.

| Aspect | Traditional CI/CD | GitOps |
|--------|-------------------|--------|
| Deployment trigger | CI pipeline runs `kubectl apply` | Git commit triggers ArgoCD sync |
| Source of truth | Pipeline scripts | Git repository |
| Drift detection | None | Continuous reconciliation |
| Rollback | Re-run pipeline or manual | `git revert` |
| Audit trail | Pipeline logs | Git history |
| Access control | Pipeline needs cluster credentials | Only ArgoCD has cluster access |
| Security | CI server has broad cluster access | Developers push to Git, never to cluster |

AI-BankApp GitOps flow:

```text
Developer pushes to feat/gitops
  -> GitHub Actions: Maven build/tests, Docker build + push tagged with git SHA
  -> CI updates image tag in k8s/bankapp-deployment.yml and commits back
  -> ArgoCD watches feat/gitops, diffs k8s/ against the live cluster
  -> ArgoCD syncs the rolling update: BankApp pods restart on the new image
  -> zero human intervention after git push
```

#### Task 2: Access ArgoCD on Your EKS Cluster

Why: Terraform already installed ArgoCD; verifying pods/secret/UI proves the GitOps operator is alive before handing it the app.

- ArgoCD was installed by Terraform (`terraform/argocd.tf`) with `server.service.type=LoadBalancer` and `server.insecure=true`, so the UI is plain HTTP behind an AWS NLB.
- `kubectl -n argocd get pods` should show `argocd-server`, `argocd-repo-server`, `argocd-application-controller`, `argocd-applicationset-controller`, `argocd-redis`, and `argocd-dex-server` Running.
- Admin password comes from `kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}" | base64 -d`.
- UI: open the NLB hostname from `kubectl get svc argocd-server -n argocd`, or `kubectl port-forward svc/argocd-server -n argocd 8443:443` and accept the self-signed cert.
- CLI: `argocd version --client`, then `argocd login <host> --username admin --password "<password>" --insecure`.

Explore in UI: **Applications** (empty before Day 84 app), **Settings > Repositories** (Git repos ArgoCD may pull), **Settings > Clusters** (your EKS `in-cluster` endpoint `https://kubernetes.default.svc`).

![ArgoCD UI login succeeding with the admin secret; the browser points at the us-west-2 LoadBalancer and the argocd-initial-admin-secret command is shown below the form.](images/argocd-login.png)

*Figure 84.1 — ArgoCD UI login succeeding with the admin secret; the browser points at the us-west-2 LoadBalancer and the `argocd-initial-admin-secret` command is shown below the form.*

#### Task 3: Study the AI-BankApp's ArgoCD Application Manifest

Why: one Application object encodes repo, branch, path, destination, and sync policy — the entire GitOps contract.

| Field | Value | Purpose |
|-------|-------|---------|
| `source.repoURL` | Your fork (study copy points at upstream) | Where ArgoCD fetches manifests from |
| `source.targetRevision` | `feat/gitops` | Branch/commit to watch |
| `source.path` | `k8s` | Directory of raw manifests to apply |
| `destination.server` | `https://kubernetes.default.svc` | In-cluster EKS (no external kubeconfig) |
| `destination.namespace` | `bankapp` | Target namespace for all resources |
| `syncPolicy.automated` | enabled | Sync on every Git change, no button press |
| `prune: true` | enabled | Delete cluster resources removed from Git |
| `selfHeal: true` | enabled | Revert manual `kubectl` drift to Git state |
| `CreateNamespace=true` | enabled | Create `bankapp` ns if absent |
| `ServerSideApply=true` | enabled | Server-side apply, fewer annotation conflicts |

What the flags do: `prune` keeps Git and cluster sets equal (remove YAML -> object deleted); `selfHeal` keeps values equal (manual edit -> overwritten within ~3 min, requires automated sync); `ServerSideApply` moves field ownership to the API server so ArgoCD, HPA, and kubectl fight less.

#### Task 4: Deploy the AI-BankApp via ArgoCD

Why: clean slate proves ArgoCD (not leftover `kubectl apply`) created everything.

- Fork `AI-BankApp-DevOps`, point `repoURL` at your fork, keep `targetRevision: feat/gitops` and `path: k8s`.
- Delete any old namespace (`kubectl delete namespace bankapp`), apply the Application YAML, then `argocd app get bankapp` / `argocd app wait bankapp --timeout 600`.
- MySQL and Ollama start first; BankApp init containers (`wait-for-mysql`, `wait-for-ollama`) gate the app until dependencies answer, so allow 5-10 min for Healthy/Synced.
- The manifest set ArgoCD creates: Namespace, StorageClass `gp3`, 2 PVCs, ConfigMap, Secret, 3 Deployments (mysql, ollama, bankapp), 3 Services, HPA, plus Gateway API/cert-manager objects (`Gateway`, `HTTPRoute`, `BackendTrafficPolicy`, `GatewayClass`, `ClusterIssuer`) = 18 manifests.

![argocd app get bankapp terminal showing Project default, target feat/gitops, Sync Status Synced to feat/gitops (7e2c4a1), Health Status Healthy, all 18 resources, and argocd app history bankapp.](images/argocd-cli-healthy.png)

*Figure 84.2 — `argocd app get bankapp` terminal showing Project `default`, target `feat/gitops`, `Sync Status: Synced to feat/gitops (7e2c4a1)`, `Health Status: Healthy`, all 18 resources, and `argocd app history bankapp`.*

#### Task 5: Explore ArgoCD's Live View

Why: the tree plus sync history is the audit trail `kubectl` never gave you.

```text
bankapp (Application)
  |-- Namespace: bankapp
  |-- StorageClass: gp3
  |-- GatewayClass: envoy-gateway
  |-- ClusterIssuer: letsencrypt-prod
  |-- PVC: mysql-pvc (Bound, 5Gi) + ollama-pvc (Bound, 10Gi)
  |-- ConfigMap: bankapp-config + Secret: bankapp-secret
  |-- Deployment: mysql -> ReplicaSet -> Pod
  |-- Deployment: ollama -> ReplicaSet -> Pod
  |-- Deployment: bankapp -> ReplicaSet -> Pod (x2, HPA 2-4)
  |-- Service: mysql-service, ollama-service, bankapp-service
  |-- HPA: bankapp-hpa
  |-- Gateway: bankapp-gateway -> HTTPRoute: bankapp-route
  |-- BackendTrafficPolicy: bankapp-session (cookie affinity)
```

![bankapp Application resource tree in ArgoCD showing 18 manifests and 0 orphaned, with all resources Synced/Healthy.](images/argocd-tree.png)

*Figure 84.3 — `bankapp` Application resource tree in ArgoCD showing 18 manifests and 0 orphaned, with all resources Synced/Healthy.*

Click **Diff** on any node to compare the Git manifest with the live cluster. CI commit `9b1d3f0` bumped `trainwithshubham/ai-bankapp-eks` from `1c7cb0e` to `9b1d3f0` in `k8s/bankapp-deployment.yml`; ArgoCD marks `deployment/bankapp` OutOfSync and one **Sync** rolls it out. `argocd app history bankapp` lists the same revisions the UI shows.

![ArgoCD Diff view for deployment/bankapp: Git feat/gitops @ 9b1d3f0 shows the new image tag while the live cluster still runs 1c7cb0e.](images/argocd-diff.png)

*Figure 84.4 — ArgoCD Diff view for `deployment/bankapp`: Git `feat/gitops @ 9b1d3f0` shows the new image tag while the live cluster still runs `1c7cb0e`.*

#### Task 6: Test Self-Healing

Why: this is the GitOps promise demo — manual drift must not survive.

- Test 1: `kubectl scale deployment bankapp -n bankapp --replicas=1`; ArgoCD reports `OutOfSync` on the next reconcile and `selfHeal` scales it back to Git's `replicas: 4` (HPA then governs within 2-4).
- Test 2: `kubectl delete configmap bankapp-config -n bankapp`; ArgoCD recreates it from Git within minutes.
- Test 3: `kubectl edit configmap bankapp-config -n bankapp` and change `MYSQL_DATABASE` to a wrong value; ArgoCD reverts it to `bankappdb`.
- Record for the report: what changed, time until OutOfSync appeared, time until auto-sync reverted it, and the sync-event SHA in UI/CLI. `argocd app sync bankapp` forces an immediate sync rather than waiting ~3 min.

![ArgoCD Events view after self-healing: Sync history and Events show Deployment bankapp scaled 1 -> 4, ConfigMap bankapp-config recreated after deletion, and MYSQL_DATABASE reverted to bankappdb by automated selfHeal.](images/argocd-selfheal.png)

*Figure 84.5 — ArgoCD Events view after self-healing: Sync history and Events show Deployment `bankapp` scaled 1 -> 4, ConfigMap `bankapp-config` recreated after deletion, and `MYSQL_DATABASE` reverted to `bankappdb` by automated selfHeal.*

GitOps push vs pull — WHY pull wins here:

| Aspect | Push (CI runs `kubectl apply`) | Pull (ArgoCD syncs from Git) |
|--------|-------------------------------|------------------------------|
| Credentials | CI holds cluster admin creds | Only ArgoCD holds them; CI only pushes to Git |
| Drift | undetected until someone looks | detected every ~3 min, auto-reverted with selfHeal |
| Rollback | re-run old pipeline / manual | `git revert` + auto-sync |
| Audit | pipeline logs per run | Git history + ArgoCD sync history with SHAs |

### Verification

- `kubectl get pods -n argocd` shows all six components Running; UI login with the initial secret works.
- `argocd app get bankapp` reports `Health: Healthy`, `Sync: Synced` at `feat/gitops (7e2c4a1)`.
- `kubectl get pods -n bankapp` shows MySQL/Ollama/BankApp pods owned by ArgoCD sync; both PVCs Bound.
- `argocd app history bankapp` lists sync revisions; UI resource tree shows 18 manifests all Synced/Healthy.
- Self-heal Test 1: replicas return from 1 to Git value 4 within minutes (HPA range 2-4).
- Self-heal Tests 2-3: `bankapp-config` recreated and `MYSQL_DATABASE` reverted to `bankappdb` without manual re-apply.

### Key Learnings

- Git is the only writer; ArgoCD is the only applier — humans and CI stop touching the cluster.
- Pull beats push: no cluster credentials in CI, smaller blast radius.
- Automated + prune + selfHeal is what makes it GitOps; without them ArgoCD is just a dashboard.
- Application CR is infrastructure: repo/branch/path/destination/syncPolicy fully describe delivery.
- `git revert` is safer than pipeline re-runs because history, diff, and review come free.
- In-cluster destination plus CreateNamespace makes onboarding a new app one YAML.
- ServerSideApply reduces last-applied annotation wars when HPA/editors touch the same objects.
- Live tree + Diff + history turns "who changed prod?" into a 10-second lookup.

### Troubleshooting / Gotchas

- App stuck Progressing/OutOfSync: click Diff — usually image tag vs live, or missing `CreateNamespace`. Sync manually once to surface the error.
- Self-heal not reverting: `automated` missing or `selfHeal: false`. Drift is then only detected, not fixed; re-apply Application with both set.
- `argocd login` TLS error: self-signed cert requires `--insecure` for labs; do not disable verification habits in production (use proper certs).
- Fork vs upstream confusion: Application pointing at upstream cannot show your pushes. Point `repoURL` at your fork and `targetRevision` at the branch you push.
- Direct `kubectl apply` fights ArgoCD: ArgoCD labels tracked resources; out-of-band edits flap between your value and Git. Make the change in Git instead.
- Private repo access denied: ArgoCD needs only read access; add repo credentials under Settings > Repositories (HTTPS token or SSH key), never cluster creds in CI.

**Code for this day:** [`application.yml`](code/application.yml)


---


<a id="day-85-argocd-deep-dive-sync-strategies-rollbacks-and-multi-app-management"></a>
