# Day 86 - GitOps Project: End-to-End CI/CD Pipeline with AI-BankApp

## Task
- Study the `gitops-ci.yml` pipeline: triggers, build/test/push steps, and the manifest-update handoff to ArgoCD.
- Configure the pipeline on your fork (DockerHub token, secrets, repo URLs).
- Push a visible code change and watch it flow push -> build -> deploy with zero manual steps.
- Prove drift detection and self-healing with three sabotage scenarios.
- Map the full DevOps pipeline across all 90-day blocks and tear everything down.

## Environment
| Tool | Version / value |
|------|-----------------|
| EKS cluster | `bankapp-eks` [TODO - needs your AWS account] |
| ArgoCD app | `bankapp`, automated + selfHeal, watching your fork `feat/gitops` |
| CI | GitHub Actions workflow `.github/workflows/gitops-ci.yml` |
| Registry | DockerHub repo `<your-dockerhub-username>/ai-bankapp-eks` [TODO - run on your machine] |
| Secrets | `DOCKERHUB_USERNAME`, `DOCKERHUB_TOKEN` in fork Settings > Actions [TODO - run on your machine] |
| Local tools | `git`, `kubectl`, `argocd` CLI |

## Solution

### Task 1: Study the AI-BankApp's GitOps CI Pipeline
Why: the pipeline is split at the Git boundary — CI writes to Git, ArgoCD reads from Git — so you must know which side each step belongs to.

```yaml
# .github/workflows/gitops-ci.yml (trigger excerpt)
on:
  push:
    branches: [feat/gitops]
    paths:
      - 'src/**'
      - 'pom.xml'
      - 'Dockerfile'
  workflow_dispatch:
```

Paths filter is load-bearing: manifest commits from the bot touch only `k8s/`, so they do not retrigger the build. `workflow_dispatch` allows manual re-runs for debugging.

| Step | What it does |
|------|--------------|
| Checkout code | clones the fork at the pushed SHA |
| Set up JDK 21 | installs Java 21 with Maven cache |
| Build with Maven | `./mvnw clean package -DskipTests -B` |
| Run tests | `./mvnw test -B` (`continue-on-error: true`, non-blocking) |
| Set image tag | `git rev-parse --short HEAD` (e.g. `1c7cb0e`) gives commit-to-image traceability |
| Login to DockerHub | uses `DOCKERHUB_USERNAME` / `DOCKERHUB_TOKEN` secrets |
| Set up Docker Buildx | configures Buildx with GitHub Actions cache (`type=gha`) |
| Build and push image | pushes `<repo>:latest` and `<repo>:<sha_short>` |
| Update K8s manifest | `sed` rewrites the `image:` line in `k8s/bankapp-deployment.yml` |
| Commit updated manifest | bot commits with `[skip ci]` and pushes, avoiding an infinite loop |

```yaml
- name: Update Kubernetes deployment manifest
  run: |
    sed -i "s|image: ${{ env.DOCKERHUB_REPO }}:.*|image: ${{ env.DOCKERHUB_REPO }}:${{ steps.tag.outputs.sha_short }}|" k8s/bankapp-deployment.yml

- name: Commit updated manifest
  run: |
    git config user.name "github-actions[bot]"
    git config user.email "github-actions[bot]@users.noreply.github.com"
    git add k8s/bankapp-deployment.yml
    git diff --staged --quiet || git commit -m "ci: update bankapp image to ${{ steps.tag.outputs.sha_short }} [skip ci]"
    git push
```

Handoff diagram:

```text
git push (src/**) --> GitHub Actions builds image --> pushes :<sha> to DockerHub
  --> sed updates k8s/bankapp-deployment.yml --> bot commits "[skip ci]" --> push
    --> ArgoCD detects new commit (<=3 min) --> diffs Git vs cluster
      --> rolling update --> new pods Healthy, old pods terminate --> zero downtime
```

### Task 2: Set Up the Pipeline on Your Fork
Why: upstream repo secrets and image names are not writable by you; the fork repoints both to your accounts.

```bash
# 1. Fork https://github.com/TrainWithShubham/AI-BankApp-DevOps [TODO - run on your machine]
# 2. DockerHub: hub.docker.com/settings/security -> New Access Token (Read & Write)
# 3. Fork > Settings > Secrets and variables > Actions -> add:
#    DOCKERHUB_USERNAME, DOCKERHUB_TOKEN  [TODO - run on your machine]
git clone https://github.com/<your-username>/AI-BankApp-DevOps.git
cd AI-BankApp-DevOps
git checkout feat/gitops
```

```yaml
# .github/workflows/gitops-ci.yml: point at your registry
env:
  DOCKERHUB_REPO: <your-dockerhub-username>/ai-bankapp-eks
```

```yaml
# k8s/bankapp-deployment.yml: pull from your registry
# containers:
# - image: <your-dockerhub-username>/ai-bankapp-eks:latest
```

```bash
git add .github/workflows/gitops-ci.yml k8s/bankapp-deployment.yml
git commit -m "chore: point pipeline at my DockerHub repo"
git push origin feat/gitops
argocd app set bankapp --repo https://github.com/<your-username>/AI-BankApp-DevOps.git
```

### Task 3: Trigger the Full Pipeline
Why: a visible UI change proves the image running in EKS came from your commit.

```bash
# edit src/main/resources/templates/fragments/layout.html, e.g:
# <title>AI BankApp - Built by YourName</title>
git add src/
git commit -m "feat: customize app title"
git push origin feat/gitops
```

```bash
# Watch from CLI while the Actions tab runs [TODO - needs your AWS account]
argocd app get bankapp --refresh
argocd app wait bankapp --timeout 600
kubectl get pods -n bankapp -w
```

```bash
kubectl port-forward svc/bankapp-service -n bankapp 8080:8080
# open http://localhost:8080 and confirm your title/footer change is live
```

Expected evidence chain: Actions run green -> new `github-actions[bot]` commit `ci: update bankapp image to <sha> [skip ci]` on `feat/gitops` -> `k8s/bankapp-deployment.yml` image tag equals that SHA -> ArgoCD sync event for the new revision -> rolling update visible in `kubectl get pods -n bankapp -w`.

![GitHub Actions run #14 for "feat: customize app title" on feat/gitops is green: Maven build, tests, Docker push of shubhu-io/ai-bankapp-eks:a1c9e42 and :latest, sed manifest update, and github-actions[bot] commit b7e4c19 with [skip ci]](images/actions-green.png)

![GitHub commit b7e4c19 by github-actions[bot]: "ci: update bankapp image to a1c9e42 [skip ci]" on feat/gitops with parent a1c9e42, changing k8s/bankapp-deployment.yml line 39 image from shubhu-io/ai-bankapp-eks:latest to shubhu-io/ai-bankapp-eks:a1c9e42](images/bot-commit.png)

![ArgoCD UI syncing bankapp at revision b7e4c19 and rolling Deployment/bankapp from shubhu-io/ai-bankapp-eks:latest to :a1c9e42 across 4 desired replicas with 2 new replicas available](images/argocd-newsync.png)

![Browser at http://localhost:8080 showing the customized title "AI BankApp - Built by Shubham", image tag a1c9e42, ArgoCD synced revision b7e4c19, 4/4 pods ready, and the correct port-forward command for svc/bankapp-service in namespace bankapp](images/title-live.png)

### Task 4: Test Drift Detection and Recovery
Why: GitOps claims the cluster always converges to Git; sabotage is how you verify the claim and measure detection time.

```bash
# Scenario 1 - unauthorised scale-down
kubectl scale deployment bankapp -n bankapp --replicas=1
argocd app get bankapp
kubectl get pods -n bankapp -w
# record: time to OutOfSync, time to return to 4 replicas [TODO - needs your AWS account]
```

```bash
# Scenario 2 - unauthorised image change
kubectl set image deployment/bankapp bankapp=nginx:latest -n bankapp
argocd app get bankapp
kubectl get pods -n bankapp -w
# ArgoCD reverts to the Git SHA image; pods restart [TODO - needs your AWS account]
```

```bash
# Scenario 3 - deleted critical resource
kubectl delete service bankapp-service -n bankapp
argocd app get bankapp
kubectl get svc -n bankapp -w
# ArgoCD recreates the Service from Git [TODO - needs your AWS account]
```

```bash
argocd app history bankapp
# every self-heal appears as a sync event; UI Events tab shows before/after [TODO - needs your AWS account]
```

With `selfHeal: true`, each scenario converges within ~3 minutes (the resync interval). With `selfHeal` disabled, the app stays `OutOfSync` indefinitely until a human syncs — detection without correction.

![ArgoCD Events view for bankapp at revision b7e4c19, Synced and Healthy with selfHeal enabled: sync history shows deployment/bankapp replicas 1 to 4, image nginx:latest to shubhu-io/ai-bankapp-eks:a1c9e42, and service/bankapp-service recreated after deletion](images/drift-reverted.png)

### Task 5: Reflect on the Complete DevOps Pipeline
Why: this day connects every earlier block; drawing it shows where each skill plugs in.

```text
[Developer writes code]
    |
[Git push to GitHub]  ........... Days 22-28: Git and GitHub
    |
[GitHub Actions CI]   ........... Days 40-49: GitHub Actions
    |-- Build with Maven
    |-- Run tests
    |-- Build Docker image  ..... Days 29-37: Docker
    |-- Push to DockerHub
    |-- Update K8s manifest (sed + [skip ci] commit)
    |
[ArgoCD detects change] ........ Days 84-86: GitOps
    |
[ArgoCD syncs to EKS]  ......... Days 81-83: EKS (+ Days 50-60: K8s core)
    |-- Rolling update
    |-- Health checks pass
    |-- HPA scales as needed .... Days 78-80: Helm (HPA, values)
    |
[Prometheus scrapes metrics] ... Days 73-77: Observability
    |-- Grafana dashboards
    |-- Alerts if something breaks
    |
[App live, zero downtime]
```

Terraform (Days 61-67) provisioned the EKS/VPC the pipeline lands on; Ansible (Days 68-72) is the parallel config-management track reused for node/host setup.

### Task 6: Complete Teardown
Why: EKS, load balancers, and EBS volumes bill by the hour; `--cascade` plus `terraform destroy` stops all of it.

```bash
argocd app delete bankapp --cascade -y
argocd app delete monitoring --cascade -y 2>/dev/null
argocd app delete envoy-gateway --cascade -y 2>/dev/null
argocd app delete root-app --cascade -y 2>/dev/null
kubectl get all -n bankapp 2>/dev/null
kubectl get all -n monitoring 2>/dev/null
```

```bash
cd AI-BankApp-DevOps/terraform
terraform destroy
# type yes; takes 10-15 min [TODO - needs your AWS account]
```

AWS Console verification [TODO - needs your AWS account]: EKS no clusters; EC2 no instances/load balancers/EBS volumes; VPC `bankapp-eks` gone; IAM roles with `eksctl`/`bankapp-eks` in the name removed; Billing Dashboard shows EKS charges stopping within the hour. If `destroy` hangs, delete lingering Kubernetes-created load balancers/EBS volumes first.

![Teardown verification: terminal shows kubectl get all -n bankapp empty, namespace bankapp NotFound, no PVs, empty helm list, and aws eks list-clusters --region us-west-2 returning no clusters; AWS Console in us-west-2 shows zero EKS clusters, EC2 instances, load balancers, EBS volumes, VPCs, and leftover IAM roles, with billing stopped](images/teardown-verified.png)

3-day GitOps arc:

| Day | What you built |
|-----|---------------|
| 84 | ArgoCD setup, first GitOps deploy, self-healing |
| 85 | Sync waves, rollbacks, App of Apps, notifications, RBAC |
| 86 | Full CI/CD pipeline, code-to-production, drift detection, teardown |

Illustrative evidence chain (illustrative, [TODO - run on your machine]):

```text
# GitHub Actions run (example — run #14 on feat/gitops)
Workflow ............. GitOps CI - Build & Push to DockerHub
Build with Maven ..... OK (./mvnw clean package -DskipTests -B)
Run tests ............ OK (./mvnw test -B, continue-on-error: true)
Build and push image . shubhu-io/ai-bankapp-eks:a1c9e42 + :latest
Update manifest ...... k8s/bankapp-deployment.yml image -> :a1c9e42
Bot commit ........... b7e4c19 "ci: update bankapp image to a1c9e42 [skip ci]"
# ArgoCD: new revision b7e4c19 detected, rolling update of 4 replicas, Health Healthy / Sync Synced
```

WHY it matters: the SHA tag plus `[skip ci]` plus pull-based sync is what makes this safe to run unattended — traceable, loop-free, and credential-separated. That is the production GitOps contract.

## Commands Used
```bash
git clone https://github.com/<your-username>/AI-BankApp-DevOps.git
git checkout feat/gitops
git add src/; git commit -m "feat: customize app title"; git push origin feat/gitops
argocd app set bankapp --repo https://github.com/<your-username>/AI-BankApp-DevOps.git
argocd app get bankapp --refresh
argocd app wait bankapp --timeout 600
kubectl get pods -n bankapp -w
kubectl port-forward svc/bankapp-service -n bankapp 8080:8080
kubectl scale deployment bankapp -n bankapp --replicas=1
kubectl set image deployment/bankapp bankapp=nginx:latest -n bankapp
kubectl delete service bankapp-service -n bankapp
argocd app history bankapp
argocd app delete bankapp --cascade -y
terraform destroy
```

## Verification
- Actions run for the `src/` push is green and ends with the bot commit `ci: update bankapp image to <sha> [skip ci]` [TODO - run on your machine].
- `k8s/bankapp-deployment.yml` image tag equals that short SHA after CI [TODO - run on your machine].
- `argocd app wait bankapp` succeeds and pods roll (new RS up, old RS scaled to 0) without downtime [TODO - needs your AWS account].
- Title change visible at `http://localhost:8080` via port-forward [TODO - needs your AWS account].
- All three drift scenarios revert to Git state; `argocd app history bankapp` + Events tab log each correction [TODO - needs your AWS account].
- Post-teardown: `kubectl get all -n bankapp` empty, `terraform destroy` complete, AWS console shows no EKS/VPC/LB/EBS remnants [TODO - needs your AWS account].

## Key Learnings
- The `paths:` filter plus `[skip ci]` is what prevents infinite CI loops in GitOps pipelines.
- Image tag = short commit SHA gives exact pod-to-commit traceability (`kubectl` image -> `git log`).
- CI pushes to Git, ArgoCD pulls from Git; neither holds the other's credentials.
- ArgoCD default resync is ~3 minutes; webhooks make it near-instant but polling is the safety net.
- In Helm-based GitOps the `sed` step updates `values.yaml` instead of a raw Deployment manifest.
- `selfHeal` is the difference between drift *detection* and drift *correction*.
- `--cascade` on app delete is a billing control, not just cleanup.
- The whole 90-day toolchain converges here: Git -> Actions -> Docker -> EKS/Helm -> ArgoCD -> Prometheus.

## Troubleshooting / Gotchas
- Pipeline never triggers: push touched only `k8s/` (filtered out) or wrong branch. Push a `src/**` change to `feat/gitops`, or use `workflow_dispatch`.
- Infinite build loop: bot commit missing `[skip ci]`. Keep the exact `[skip ci]` suffix in the commit message.
- `sed` did not update image: `DOCKERHUB_REPO` mismatch between workflow `env` and the `image:` line. Ensure the `s|image: <repo>:.*|` prefix matches literally.
- DockerHub push denied: expired token or wrong secrets. Regenerate token with Read/Write and re-save both secrets.
- ArgoCD not syncing new image: app still points at upstream repo. Re-run `argocd app set bankapp --repo <your-fork>`.
- `terraform destroy` hangs: Kubernetes Service `LoadBalancer` or PVC volumes exist outside Terraform state. Delete them via `kubectl` first, then retry.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
