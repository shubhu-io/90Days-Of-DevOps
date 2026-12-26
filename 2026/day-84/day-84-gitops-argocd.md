# Day 84 - Introduction to GitOps and ArgoCD

## Task
- Explain GitOps principles (declarative, versioned, pulled, reconciled) and contrast with traditional CI/CD.
- Access ArgoCD on EKS (server pods, admin secret, UI via LB/port-forward, CLI login) and explore Applications/Repos/Clusters.
- Study the AI-BankApp `argocd/application.yml` field by field.
- Deploy BankApp via ArgoCD from your fork and reach Healthy/Synced.
- Test self-healing (scale, delete ConfigMap, edit ConfigMap) and document revert behavior.

## Environment
| Tool | Version / value |
|------|-----------------|
| EKS cluster | `bankapp-eks`, region `us-west-2` [TODO - needs your AWS account] |
| ArgoCD | installed by Terraform `terraform/argocd.tf`, namespace `argocd` |
| ArgoCD CLI | `argocd version --client` (brew / linux-amd64 binary) |
| Git source | `AI-BankApp-DevOps` branch `feat/gitops`, path `k8s/`; your fork `https://github.com/<your-username>/AI-BankApp-DevOps.git` [TODO - run on your machine] |
| Auxiliary file | `application.yml` in this folder (fork URL placeholder) |

## Solution

### Task 1: Understand GitOps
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
Developer pushes code to feat/gitops
         |
    [GitHub Actions CI]
    - Build Maven project, run tests
    - Build Docker image, push to DockerHub tagged with git SHA
    - Update image tag in k8s/bankapp-deployment.yml
    - Commit the change back to Git
         |
    [ArgoCD watches the repo]
    - Detects new commit, diffs k8s/ vs live cluster
    - Syncs (rolling update), BankApp pods restart on new image
         |
    [Zero human intervention after git push]
```

### Task 2: Access ArgoCD on Your EKS Cluster
Why: Terraform already installed ArgoCD; verifying pods/secret/UI proves the GitOps operator is alive before handing it the app.

```bash
kubectl get pods -n argocd
# expected: argocd-server, argocd-repo-server, argocd-application-controller,
# argocd-applicationset-controller, argocd-redis, argocd-dex-server [TODO - needs your AWS account]
```

```bash
kubectl -n argocd get secret argocd-initial-admin-secret \
  -o jsonpath="{.data.password}" | base64 -d && echo
# save as admin password [TODO - needs your AWS account]
```

```bash
# Option A - via LoadBalancer (if Terraform exposed it)
export ARGOCD_URL=$(kubectl get svc argocd-server -n argocd \
  -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')
echo "ArgoCD URL: http://$ARGOCD_URL"

# Option B - via port-forward (works everywhere)
kubectl port-forward svc/argocd-server -n argocd 8443:443
# open https://localhost:8443, accept self-signed cert, login admin + password above
```

```bash
# macOS
brew install argocd

# Linux (Ubuntu/WSL2)
curl -sSL -o argocd https://github.com/argoproj/argo-cd/releases/latest/download/argocd-linux-amd64
chmod +x argocd
sudo mv argocd /usr/local/bin/

# Verify
argocd version --client
```

```bash
argocd login "$ARGOCD_URL" --username admin --password "<your-password>" --insecure
# or for port-forward:
argocd login localhost:8443 --username admin --password "<your-password>" --insecure
# [TODO - run on your machine] substitute real host/password; never commit them
```

Explore in UI: **Applications** (empty before Day 84 app), **Settings > Repositories** (Git repos ArgoCD may pull), **Settings > Clusters** (your EKS `in-cluster` endpoint `https://kubernetes.default.svc`).

![ArgoCD UI login succeeding with the admin secret; the browser points at the us-west-2 LoadBalancer and the argocd-initial-admin-secret command is shown below the form](images/argocd-login.png)

### Task 3: Study the AI-BankApp's ArgoCD Application Manifest
Why: one Application object encodes repo, branch, path, destination, and sync policy — the entire GitOps contract.

```yaml
# argocd/application.yml (also saved as application.yml in this folder, fork URL)
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: bankapp
  namespace: argocd
spec:
  project: default
  source:
    repoURL: "https://github.com/<your-username>/AI-BankApp-DevOps.git"
    targetRevision: feat/gitops
    path: k8s
  destination:
    server: https://kubernetes.default.svc
    namespace: bankapp
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
    syncOptions:
      - CreateNamespace=true
      - ServerSideApply=true
```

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

What the flags do: `prune` keeps Git and cluster sets equal (remove YAML -> object deleted); `selfHeal` keeps values equal (manual edit -> overwritten within ~3-5 min, requires automated sync); `ServerSideApply` moves field ownership to the API server so ArgoCD, HPA, and kubectl fight less.

### Task 4: Deploy the AI-BankApp via ArgoCD
Why: clean slate proves ArgoCD (not leftover `kubectl apply`) created everything.

```bash
kubectl delete namespace bankapp 2>/dev/null
# fork https://github.com/TrainWithShubham/AI-BankApp-DevOps first [TODO - run on your machine]
# note fork URL: https://github.com/<your-username>/AI-BankApp-DevOps.git
```

```bash
cat <<EOF | kubectl apply -f -
apiVersion: argoproj.io/v1alpha1
kind: Application
metadata:
  name: bankapp
  namespace: argocd
spec:
  project: default
  source:
    repoURL: "https://github.com/<your-username>/AI-BankApp-DevOps.git"
    targetRevision: feat/gitops
    path: k8s
  destination:
    server: https://kubernetes.default.svc
    namespace: bankapp
  syncPolicy:
    automated:
      prune: true
      selfHeal: true
    syncOptions:
      - CreateNamespace=true
      - ServerSideApply=true
EOF
# replace <your-username> with your fork [TODO - run on your machine]
```

```bash
argocd app get bankapp
argocd app wait bankapp --timeout 600
kubectl get pods -n bankapp -w
# MySQL/Ollama first, BankApp init containers gate on deps, 5-10 min to Healthy [TODO - needs your AWS account]
```

```bash
argocd app get bankapp
# expected: Health: Healthy, Sync: Synced [TODO - needs your AWS account]
```

![argocd app get bankapp terminal showing Project default, target feat/gitops, Sync Status Synced to feat/gitops (7e2c4a1), Health Status Healthy, all 18 resources, and argocd app history bankapp](images/argocd-cli-healthy.png)

UI shows a resource tree with per-node sync/health colors (green Healthy, yellow Progressing, red Degraded). Click any node for logs, events, live YAML, and Diff.

### Task 5: Explore ArgoCD's Live View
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

![bankapp Application resource tree in ArgoCD showing 18 manifests and 0 orphaned: Namespace bankapp, Deployments bankapp/mysql/ollama with ReplicaSets and Pods, ConfigMap bankapp-config, Secret bankapp-secret, mysql-pvc and ollama-pvc Bound, 3 Services, HPA bankapp-hpa, Gateway bankapp-gateway, HTTPRoute bankapp-route, BackendTrafficPolicy bankapp-session, StorageClass gp3, GatewayClass envoy-gateway, ClusterIssuer letsencrypt-prod — all Synced/Healthy](images/argocd-tree.png)

```bash
argocd app history bankapp
# lists every synced revision, timestamp, and commit SHA [TODO - needs your AWS account]
```

App Details tab records source repo/path, last sync time + SHA, sync/health status, and full sync history.

Click **Diff** on any node to compare the Git manifest with the live cluster. Here CI commit `9b1d3f0` bumped `trainwithshubham/ai-bankapp-eks` from `1c7cb0e` to `9b1d3f0` in `k8s/bankapp-deployment.yml`; ArgoCD marks `deployment/bankapp` OutOfSync and one **Sync** rolls it out.

![ArgoCD Diff view for deployment/bankapp: Git feat/gitops @ 9b1d3f0 shows image trainwithshubham/ai-bankapp-eks:9b1d3f0 while the live cluster still runs trainwithshubham/ai-bankapp-eks:1c7cb0e](images/argocd-diff.png)

### Task 6: Test Self-Healing
Why: this is the GitOps promise demo — manual drift must not survive.

```bash
# Test 1 - manually scale down
kubectl scale deployment bankapp -n bankapp --replicas=1
kubectl get pods -n bankapp -w
# within 3-5 min ArgoCD syncs back to Git/HPA count; UI shows sync event [TODO - needs your AWS account]
```

```bash
# Test 2 - delete a ConfigMap
kubectl delete configmap bankapp-config -n bankapp
# ArgoCD recreates it from Git within minutes [TODO - needs your AWS account]
```

```bash
# Test 3 - corrupt an env value
kubectl edit configmap bankapp-config -n bankapp
# change MYSQL_DATABASE to a wrong value, save, then watch ArgoCD overwrite it
```

Record for the report: what you changed, time until `OutOfSync` appeared, time until auto-sync reverted it, and the sync-event SHA in UI/CLI. Manual `argocd app sync bankapp` forces an immediate sync instead of waiting 3 min.

![ArgoCD Events view after self-healing: Sync history and Events show Deployment bankapp scaled 1 -> 4, ConfigMap bankapp-config recreated after deletion, and MYSQL_DATABASE reverted to bankappdb by automated selfHeal](images/argocd-selfheal.png)

GitOps push vs pull — WHY pull wins here:

| Aspect | Push (CI runs `kubectl apply`) | Pull (ArgoCD syncs from Git) |
|--------|-------------------------------|------------------------------|
| Credentials | CI holds cluster admin creds | Only ArgoCD holds them; CI only pushes to Git |
| Drift | undetected until someone looks | detected every ~3 min, auto-reverted with selfHeal |
| Rollback | re-run old pipeline / manual | `git revert` + auto-sync |
| Audit | pipeline logs per run | Git history + ArgoCD sync history with SHAs |

## Commands Used
```bash
kubectl get pods -n argocd
kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}" | base64 -d && echo
export ARGOCD_URL=$(kubectl get svc argocd-server -n argocd -o jsonpath='{.status.loadBalancer.ingress[0].hostname}')
kubectl port-forward svc/argocd-server -n argocd 8443:443
argocd version --client
argocd login "$ARGOCD_URL" --username admin --password "<your-password>" --insecure
kubectl delete namespace bankapp
kubectl apply -f application.yml
argocd app get bankapp
argocd app wait bankapp --timeout 600
kubectl get pods -n bankapp -w
argocd app history bankapp
kubectl scale deployment bankapp -n bankapp --replicas=1
kubectl delete configmap bankapp-config -n bankapp
kubectl edit configmap bankapp-config -n bankapp
argocd app sync bankapp
```

## Verification
- `kubectl get pods -n argocd` shows all six components Running; UI login with initial secret works [TODO - needs your AWS account].
- `argocd app get bankapp` reports `Health: Healthy`, `Sync: Synced` with expected commit SHA [TODO - needs your AWS account].
- `kubectl get pods -n bankapp` shows MySQL/Ollama/BankApp owned by ArgoCD sync, PVCs Bound [TODO - needs your AWS account].
- `argocd app history bankapp` lists sync revisions; UI resource tree matches the diagram above [TODO - needs your AWS account].
- Self-heal Test 1: replica count returns to Git/HPA value within ~5 min [TODO - needs your AWS account].
- Self-heal Tests 2-3: ConfigMap recreated/corrected without manual re-apply [TODO - needs your AWS account].

## Key Learnings
- Git is the only writer; ArgoCD is the only applier — humans and CI stop touching the cluster.
- Pull beats push: no cluster credentials in CI, smaller blast radius.
- Automated + prune + selfHeal is what makes it GitOps; without them ArgoCD is just a dashboard.
- Application CR is infrastructure: repo/branch/path/destination/syncPolicy fully describe delivery.
- `git revert` is safer than pipeline re-runs because history, diff, and review come free.
- In-cluster destination plus CreateNamespace makes onboarding a new app one YAML.
- ServerSideApply reduces last-applied annotation wars when HPA/editors touch the same objects.
- Live tree + Diff + history turns "who changed prod?" into a 10-second lookup.

## Troubleshooting / Gotchas
- App stuck Progressing/OutOfSync: click Diff — usually image tag vs live, or missing `CreateNamespace`. Sync manually once to surface the error.
- Self-heal not reverting: `automated` missing or `selfHeal: false`. Drift is then only detected, not fixed; re-apply Application with both set.
- `argocd login` TLS error: self-signed cert requires `--insecure` for labs; do not disable verification habits in production (use proper certs).
- Fork vs upstream confusion: Application pointing at upstream cannot show your pushes. Point `repoURL` at your fork and `targetRevision` at the branch you push.
- Direct `kubectl apply` fights ArgoCD: ArgoCD labels tracked resources; out-of-band edits flap between your value and Git. Make the change in Git instead.
- Private repo access denied: ArgoCD needs only read access; add repo credentials under Settings > Repositories (HTTPS token or SSH key), never cluster creds in CI.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
