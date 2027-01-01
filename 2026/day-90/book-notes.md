## Day 90 — Grand Finale: The Complete DevOps Journey

**Task**

- Trace one code change end to end through every block from Linux to AI agents.
- Recap what the AI-BankApp tied together across Days 78-86.
- Complete an honest skills inventory and note which blocks to redo.
- Record top aha moments, the hardest day, next steps, and advice for Day 1 starters.
- Draft the graduation LinkedIn post and note the screenshot collage to attach.

### Solution

#### Task 1: The End-to-End Pipeline

Why: nothing was learned in isolation; one commit exercises every layer, so tracing it proves the blocks connect.

1. A developer writes code on Linux (Days 1-13) using shell scripts (Days 16-21) and Git (Days 22-28).
2. Push to GitHub triggers GitHub Actions (Days 38-49).
3. The CI pipeline builds a Docker image (Days 29-37) and pushes it to DockerHub.
4. The pipeline updates the Kubernetes manifest in Git with the new image tag.
5. ArgoCD (Days 84-86) detects the change and syncs to the EKS cluster (Days 81-83).
6. The EKS cluster, provisioned by Terraform (Days 59-67) and configured by Ansible (Days 68-72), runs the app.
7. Helm (Days 78-80) manages the deployment with environment-specific values.
8. Prometheus, Grafana, and Loki (Days 73-77) monitor metrics, logs, and traces.
9. If something breaks, an AI agent (Days 87-89) diagnoses the issue and proposes a fix.
10. The fix goes through Git, ArgoCD syncs it, and the cycle continues.

![terminal outputs montage: `kubectl get all -n bankapp`, `argocd app list`, and KubeHealer diagnosis plus approval.](images/collage-terminal.png)

*Figure 90.1 — terminal outputs montage: `kubectl get all -n bankapp`, `argocd app list`, and KubeHealer diagnosis plus approval.*

![Grafana dashboard for namespace bankapp, Prometheus query, and ArgoCD Applications view side by side.](images/collage-observability.png)

*Figure 90.2 — Grafana dashboard for namespace `bankapp`, Prometheus query, and ArgoCD Applications view side by side.*

![AI-BankApp served from EKS with the title "AI BankApp - Built by Shubham", agent approval prompt, and Temporal workflow audit history.](images/collage-app-agent.png)

*Figure 90.3 — AI-BankApp served from EKS with the customized title, agent approval prompt, and Temporal workflow audit history.*

#### Task 2: What You Built with the AI-BankApp

Why: one real project carried every advanced tool, so it is the portfolio anchor to cite.

| Day | What was done with the AI-BankApp |
|-----|-----------------------------------|
| 78 | Deployed its MySQL dependency via Helm chart |
| 79 | Converted its 12 raw K8s manifests into a Helm chart |
| 80 | Created dev/staging/prod values, hooks, CI/CD integration |
| 81 | Provisioned EKS using its `terraform/` configs |
| 82 | Gateway API, EBS storage, session persistence from its `k8s/` manifests |
| 83 | Full production deployment with monitoring |
| 84 | Deployed via ArgoCD using its `argocd/application.yml` |
| 85 | Sync waves, App of Apps, RBAC |
| 86 | GitHub Actions pipeline for end-to-end GitOps |

##### The 90-day timeline

Why: a week-level map turns 90 scattered days into a story you can retell in interviews.

| Weeks | Days | Block | One-line takeaway |
|-------|------|-------|-------------------|
| 1-2 | 1-13 | Linux fundamentals | Every tool runs on Linux; permissions and processes explain most errors. |
| 2 | 14-15 | Networking | DNS, IP, subnets, ports explain how machines find each other. |
| 3 | 16-21 | Shell scripting | Automate what you would otherwise type by hand. |
| 4 | 22-28 | Git and GitHub | Version control is the backbone of CI/CD and GitOps. |
| 5-6 | 29-37 | Docker | Package once, run the same everywhere. |
| 6-7 | 38-49 | CI/CD and GitHub Actions | Build, test, and push on every commit; scan for secrets. |
| 8-9 | 50-58 | Kubernetes | Declare desired state; controllers reconcile. |
| 9-10 | 59-67 | TerraWeek (Terraform) | Provision cloud declaratively; state is the source of truth. |
| 10-11 | 68-72 | Ansible | Converge servers to desired configuration idempotently. |
| 11 | 73-77 | Observability | Metrics, logs, traces tell you why things break. |
| 12 | 78-80 | Helm | One chart, many environments via values. |
| 12 | 81-83 | Amazon EKS | Managed control plane plus Terraform networking and storage. |
| 13 | 84-86 | ArgoCD and GitOps | Git is the single source of truth; the cluster follows it. |
| 13 | 87-89 | Agentic AI | ReAct agents diagnose; MCP shares tools; Temporal plus approval makes fixes safe. |
| 13 | 90 | Graduation | Connect the blocks, measure skills, plan what is next. |

![the 90-day block map from Linux to Agentic AI as completed in the journal.](images/timeline-90days.png)

*Figure 90.4 — the 90-day block map from Linux to Agentic AI as completed in the journal.*

#### Task 3: Skills Inventory

Why: a number per block tells you exactly which folders to reopen; anything below 3 gets redone.

| Skill | Days | Confidence (1-5) |
|-------|------|------------------|
| Linux command line | 1-13 | 4 |
| Shell scripting | 16-21 | 3 |
| Git and GitHub | 22-28 | 4 |
| Docker | 29-37 | 4 |
| CI/CD (GitHub Actions) | 38-49 | 3 |
| Kubernetes | 50-58 | 4 |
| Terraform | 59-67 | 3 |
| Ansible | 68-72 | 3 |
| Observability (Prometheus, Grafana, Loki) | 73-77 | 3 |
| Helm | 78-80 | 3 |
| Amazon EKS | 81-83 | 2 |
| ArgoCD / GitOps | 84-86 | 3 |
| Agentic AI for DevOps | 87-89 | 2 |

Result: 11 skills at 3 or above, 2 flagged for redo (Amazon EKS and Agentic AI for DevOps). Rule used here: any block below 3 means redoing that block's day folders before claiming the skill. EKS and Agentic AI most often need live accounts, so low scores there usually mean "need more reps", not "failed".

![filled skills table with honest 1-5 scores and sub-3 redo flags.](images/skills-inventory.png)

*Figure 90.5 — filled skills table with honest 1-5 scores and sub-3 redo flags.*

##### Top 5 aha moments

Why: these are the transferable patterns that survive tool churn.

1. Declarative state everywhere: Kubernetes manifests, Terraform state, Ansible desired state, and ArgoCD sync all say "describe what you want, let a loop enforce it".
2. Docstrings route agents: the ReAct tool description, not the code, decides which CLI the LLM calls. Clear one-line triggers beat clever code.
3. Truncation is a feature: capping `gh` and `kubectl` output at 5000 chars made agents smarter by removing noise.
4. Git as the control plane: the same push that triggers CI also drives GitOps deploys and AI-fix pull requests. One history, many consumers.
5. Guardrails before autonomy: approval gates, scope limits, and Temporal replay turned a chatbot demo into something fit for production.

##### Hardest day and how pushed through

Why: naming the struggle makes the advice to others concrete.

Hardest stretch recorded here: the EKS plus ArgoCD plus AI-agent run (Days 81-89), where each layer's failure (Terraform apply, Gateway routes, Claude quota) masked the next. What worked was shrinking the loop: verify one layer (`terraform plan`, then `kubectl get pods`, then `gh run list`) before touching the next, keeping a per-day notes file, and cleaning up Kind clusters between attempts so state never leaked across days. Anything needing live AWS or Anthropic spend was marked TODO in that day's notes and retried once quotas reset, rather than faked.

#### Task 4: What Comes Next

Why: Day 90 closes the challenge but not the learning; a short list prevents drifting.

Deepen: multi-cluster Kubernetes, advanced Terraform (Terragrunt, drift detection), service mesh (Istio/Linkerd), secrets management (Vault, External Secrets Operator), database operations (backups, blue-green migrations), chaos engineering (Litmus), FinOps.

Certifications to consider: AWS Solutions Architect, CKA, CKAD, HashiCorp Terraform Associate, GitHub Actions certification. Next 90 days: CKA prep plus a from-scratch portfolio build (app → EKS → GitOps → agent), while the two below-3 blocks (EKS and Agentic AI) get a second live pass first.

Portfolio project (from scratch, then blog plus LinkedIn):

1. Write an app (any language)
2. Dockerize it
3. Create a Helm chart
4. Provision EKS with Terraform
5. Deploy with ArgoCD
6. Monitor with Prometheus + Grafana
7. Set up the full GitOps CI/CD pipeline
8. Add an AI agent for troubleshooting

Each step maps to one block above.

##### Advice for someone starting Day 1

Why: the person starting tomorrow needs habits, not hype.

- Show up daily; 45 focused minutes beats weekend binges.
- Type every command; do not copy-paste whole blocks blind.
- Keep the journal the same day you lab; memory fades faster than pods.
- Break things on purpose (wrong image, closed port, bad YAML) and read the error before searching.
- Learn in public weekly; one honest post teaches more than ten silent labs.
- Mark cloud-gated steps TODO and return with credits; never paste keys or invent outputs.
- Redo any block you rated below 3 instead of skipping ahead.

#### Task 5: Write Your Graduation Post

Why: the README asks for a shareable summary; drafting it here keeps the journal as the source of truth.

```text
I just completed the #90DaysOfDevOps challenge by @TrainWithShubham.

90 days ago I started with Linux commands. Today I have a production-grade pipeline:

- Infrastructure provisioned with Terraform
- Containers orchestrated on Amazon EKS
- Applications packaged with Helm
- CI/CD automated with GitHub Actions
- Deployments managed by ArgoCD (GitOps)
- Full observability with Prometheus, Grafana, and Loki
- AI agents that diagnose and fix Kubernetes issues

The biggest lesson: DevOps is not about tools. It is about connecting tools
into a pipeline where code flows from a developer's laptop to production
with confidence, speed, and visibility.

Thank you to the community for the support.

What is next: CKA prep plus a from-scratch portfolio build (app → EKS → GitOps → agent).

#90DaysOfDevOps #DevOpsKaJosh #TrainWithShubham #Kubernetes #GitOps #AIOps
```

Screenshot collage to attach from `images/` in this folder: terminal outputs, Grafana dashboard, Prometheus query, ArgoCD UI, AI-BankApp on EKS, agent approval prompt, and Temporal workflow view. The three evidence collages in Task 1 fold those views together; the timeline in Task 2 and the skills inventory in Task 3 cover the journey, and the post preview below shows the draft before publishing.

![graduation post preview with hashtags before publishing.](images/linkedin-draft.png)

*Figure 90.6 — graduation post preview with hashtags before publishing.*

#### Task 6: Share Your Achievement

Why: graduation needs a countable record — what was produced, what it cost, and what was intentionally deferred.

| Item | Detail |
|------|--------|
| Journal files | one write-up per day (`day-01` through `day-90`) |
| Capstone project | AI-BankApp on EKS + Gateway + ArgoCD + monitoring + agents (Days 78-89) |
| Lab spend (approx) | EKS block ~$30-35 total for 72h depending on uptime and data transfer; Kind and AI-agent labs free; Claude API free-tier credits (confirm in your billing dashboard) |
| Live dependencies | AWS account (EKS), DockerHub + GitHub (GitOps pipeline), Anthropic API (KubeHealer); IDs and keys are not recorded |
| Secrets hygiene | no account IDs, ARNs, IPs, or API keys recorded; machine-specific outputs marked illustrative or deferred |

Handoff: scores below 3 in the inventory map to exact folders to redo (Amazon EKS and Agentic AI for DevOps); the 8-step portfolio build in Task 4 reuses the same order as the capstone; the LinkedIn draft above is the public summary. Nothing new to install — Day 90 is review, scoring, and planning.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.

### Verification

- End-to-end trace lists all 10 stages with day ranges and no isolated block.
- AI-BankApp table covers Days 78-86 with one concrete artifact per day.
- Timeline table covers every block from Days 1 to 90.
- Skills inventory table is filled with honest 1-5 scores; 11 at 3+, 2 flagged redo (Amazon EKS, Agentic AI for DevOps).
- Top 5 aha moments, hardest stretch, next steps, Day 1 advice, and LinkedIn draft all present.
- No new tools, configs, credentials, or fabricated outputs introduced.
- `git log --oneline -15` shows the journal commits; `git status --short` is clean after committing this file.
- All six files in `images/` are embedded inline (Task 1: terminal, observability, app + agent; Task 2: timeline; Task 3: skills; Task 5: LinkedIn draft); no trailing Screenshots section remains.

### Key Learnings

- Patterns outlive tools: declarative state, containerization, orchestration, observability, GitOps, automation.
- One commit can exercise Linux, Git, CI, Docker, GitOps, EKS, Helm, observability, and AI remediation.
- The AI-BankApp proved the advanced stack on a single real codebase.
- Honest scoring beats completion streaks; redo sub-3 blocks.
- Guarded autonomy (approval plus audit plus replay) is the only AI pattern worth promoting to production.
- Public notes compound: each day's file makes the next block faster to debug.
- Certifications validate; the portfolio build (app to EKS to GitOps to agent) shows.
- Discipline (daily reps) mattered more than any single tool version.
- Every cloud-gated lab gets a TODO, not a fabricated screenshot — the journal stays trustworthy.
- Teaching one concept per week in public locks in the other six days of practice.

### Troubleshooting / Gotchas

- Timeline feels overwhelming: reread one block's notes at a time instead of all 90 days at once.
- Low confidence on EKS or agents: usually a quota or account gap, not a knowledge gap. Schedule a second live pass; both rows are flagged Redo in the skills inventory.
- Portfolio scope creep: fix the 8-step app-to-agent list and do not add a service mesh on the first pass.
- LinkedIn draft sounds generic: replace one bullet with your hardest-day story and your next-step date.
- Screenshot collage too large: pick one image per block (terminal, Grafana, ArgoCD, EKS app, agent, Temporal) and link the rest.
- Journal gaps (missed days): do not backfill with invented outputs. Mark the day TODO, note the blocker (quota, time, env), and redo it live.
- Comparing scores with others: the inventory is a personal redo-list, not a leaderboard. A 2 with a redo plan beats a 4 with no evidence.

**Code for this day:** none — notes, planning or terminal-only practice.


---


## Closing

Ninety days, one loop: learn the concept, run the command, read the output, break it, fix it, write it down. Notes and evidence sit in `images/`, the journal holds the reasoning, and the repository becomes a record you can defend in an interview, not just a checklist.

`#90DaysOfDevOps` `#DevOpsKaJosh` `#TrainWithShubham`

<a id="day-90-grand-finale-the-complete-devops-journey"></a>
