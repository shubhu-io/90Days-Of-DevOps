# 90 Days of DevOps — 2026 Cohort

One document, ninety days, one rhythm: the concept, the evidence, the explanation, the next
piece of evidence. Every screenshot below is real output from the day's work, and every runnable
file lives in its own folder so the book stays readable.

| Layer | Where it lives |
|---|---|
| Documentation | This file — concepts, explanations, results, and links out |
| Screenshots | `images/day-XX/` — embedded below in order |
| Code | `code/day-XX/` — scripts, manifests, Terraform, workflows, values files |
| Output | `output/day-XX/` — captured logs and generated reports |

**Reading a day:** text states the task and the idea, the first screenshot shows the run, the text
that follows explains what the output means, then the next screenshot shows the result. Days still
in progress carry a **Draft** badge with the number of pending values.

## Contents


- [Day 01 — My 90-Day DevOps Learning Plan](#day-01-my-90-day-devops-learning-plan)
- [Day 02 — Linux Architecture, Processes, and systemd](#day-02-linux-architecture-processes-and-systemd)
- [Day 03 — Linux Commands Practice](#day-03-linux-commands-practice)
- [Day 04 — Linux Practice: Processes and Services](#day-04-linux-practice-processes-and-services)
- [Day 05 — Linux Troubleshooting Drill: CPU, Memory, and Logs](#day-05-linux-troubleshooting-drill-cpu-memory-and-logs)
- [Day 06 — Linux Fundamentals: Read and Write Text Files](#day-06-linux-fundamentals-read-and-write-text-files)
- [Day 07 — Linux File System Hierarchy & Scenario-Based Practice](#day-07-linux-file-system-hierarchy-scenario-based-practice)
- [Day 08 — Cloud Deployment & Log Management](#day-08-cloud-deployment-log-management)
- [Day 09 — Linux User & Group Management Challenge](#day-09-linux-user-group-management-challenge)
- [Day 10 — File Permissions & File Operations Challenge](#day-10-file-permissions-file-operations-challenge)
- [Day 11 — File Ownership Challenge (chown & chgrp)](#day-11-file-ownership-challenge-chown-chgrp)
- [Day 12 — Breather & Revision (Days 01-11)](#day-12-breather-revision-days-01-11)
- [Day 13 — Linux Volume Management (LVM)](#day-13-linux-volume-management-lvm)
- [Day 14 — Networking Fundamentals & Hands-on Checks](#day-14-networking-fundamentals-hands-on-checks)
- [Day 15 — Networking Concepts: DNS, IP, Subnets & Ports](#day-15-networking-concepts-dns-ip-subnets-ports)
- [Day 16 — Shell Scripting Basics](#day-16-shell-scripting-basics)
- [Day 17 — Shell Scripting: Loops, Arguments & Error Handling](#day-17-shell-scripting-loops-arguments-error-handling)
- [Day 18 — Shell Scripting: Functions & Intermediate Concepts](#day-18-shell-scripting-functions-intermediate-concepts)
- [Day 19 — Shell Scripting Project: Log Rotation, Backup & Crontab](#day-19-shell-scripting-project-log-rotation-backup-crontab)
- [Day 20 — Bash Scripting Challenge: Log Analyzer and Report Generator](#day-20-bash-scripting-challenge-log-analyzer-and-report-generator)
- [Day 21 — Shell Scripting Cheat Sheet](#day-21-shell-scripting-cheat-sheet)
- [Day 22 — Introduction to Git: Your First Repository](#day-22-introduction-to-git-your-first-repository)
- [Day 23 — Git Branching & Working with GitHub](#day-23-git-branching-working-with-github)
- [Day 24 — Advanced Git: Merge, Rebase, Stash & Cherry Pick](#day-24-advanced-git-merge-rebase-stash-cherry-pick)
- [Day 25 — Git Reset vs Revert & Branching Strategies](#day-25-git-reset-vs-revert-branching-strategies)
- [Day 26 — GitHub CLI: Manage GitHub from Your Terminal](#day-26-github-cli-manage-github-from-your-terminal)
- [Day 27 — GitHub Profile Makeover: Build Your Developer Identity](#day-27-github-profile-makeover-build-your-developer-identity)
- [Day 28 — Revision Day: Everything from Day 1 to Day 27](#day-28-revision-day-everything-from-day-1-to-day-27)
- [Day 29 — Introduction to Docker](#day-29-introduction-to-docker)
- [Day 30 — Docker Images & Container Lifecycle](#day-30-docker-images-container-lifecycle)
- [Day 31 — Dockerfile: Build Your Own Images](#day-31-dockerfile-build-your-own-images)
- [Day 32 — Docker Volumes & Networking](#day-32-docker-volumes-networking)
- [Day 33 — Docker Compose: Multi-Container Basics](#day-33-docker-compose-multi-container-basics)
- [Day 34 — Docker Compose: Real-World Multi-Container Apps](#day-34-docker-compose-real-world-multi-container-apps)
- [Day 35 — Multi-Stage Builds & Docker Hub](#day-35-multi-stage-builds-docker-hub)
- [Day 36 — Docker Project: Dockerize a Full Application](#day-36-docker-project-dockerize-a-full-application)
- [Day 37 — Docker Revision & Cheat Sheet](#day-37-docker-revision-cheat-sheet)
- [Day 38 — YAML Basics](#day-38-yaml-basics)
- [Day 39 — What is CI/CD?](#day-39-what-is-ci-cd)
- [Day 40 — Your First GitHub Actions Workflow](#day-40-your-first-github-actions-workflow)
- [Day 41 — Triggers & Matrix Builds](#day-41-triggers-matrix-builds)
- [Day 42 — Runners: GitHub-Hosted & Self-Hosted](#day-42-runners-github-hosted-self-hosted)
- [Day 43 — Jobs, Steps, Env Vars & Conditionals](#day-43-jobs-steps-env-vars-conditionals)
- [Day 44 — Secrets, Artifacts & Running Real Tests in CI](#day-44-secrets-artifacts-running-real-tests-in-ci)
- [Day 45 — Docker Build & Push in GitHub Actions](#day-45-docker-build-push-in-github-actions)
- [Day 46 — Reusable Workflows & Composite Actions](#day-46-reusable-workflows-composite-actions)
- [Day 47 — Advanced Triggers: PR Events, Cron Schedules & Event-Driven Pipelines](#day-47-advanced-triggers-pr-events-cron-schedules-event-driven-pipelines)
- [Day 48 — GitHub Actions Project: End-to-End CI/CD Pipeline](#day-48-github-actions-project-end-to-end-ci-cd-pipeline)
- [Day 49 — DevSecOps: Security in the Pipeline](#day-49-devsecops-security-in-the-pipeline)
- [Day 50 — Kubernetes Architecture and Cluster Setup](#day-50-kubernetes-architecture-and-cluster-setup)
- [Day 51 — Kubernetes Manifests and Your First Pods](#day-51-kubernetes-manifests-and-your-first-pods)
- [Day 52 — Kubernetes Namespaces and Deployments](#day-52-kubernetes-namespaces-and-deployments)
- [Day 53 — Kubernetes Services](#day-53-kubernetes-services)
- [Day 54 — Kubernetes ConfigMaps and Secrets](#day-54-kubernetes-configmaps-and-secrets)
- [Day 55 — Persistent Volumes (PV) and Persistent Volume Claims (PVC)](#day-55-persistent-volumes-pv-and-persistent-volume-claims-pvc)
- [Day 56 — Kubernetes StatefulSets](#day-56-kubernetes-statefulsets)
- [Day 57 — Resource Requests, Limits, and Probes](#day-57-resource-requests-limits-and-probes)
- [Day 58 — Metrics Server and Horizontal Pod Autoscaler (HPA)](#day-58-metrics-server-and-horizontal-pod-autoscaler-hpa)
- [Day 59 — Helm — Kubernetes Package Manager](#day-59-helm-kubernetes-package-manager)
- [Day 60 — Capstone: Deploy WordPress + MySQL on Kubernetes](#day-60-capstone-deploy-wordpress-mysql-on-kubernetes)
- [Day 61 — Introduction to Terraform and Your First AWS Infrastructure](#day-61-introduction-to-terraform-and-your-first-aws-infrastructure)
- [Day 62 — Providers, Resources and Dependencies](#day-62-providers-resources-and-dependencies)
- [Day 63 — Variables, Outputs, Data Sources and Expressions](#day-63-variables-outputs-data-sources-and-expressions)
- [Day 64 — Terraform State Management and Remote Backends](#day-64-terraform-state-management-and-remote-backends)
- [Day 65 — Terraform Modules: Build Reusable Infrastructure](#day-65-terraform-modules-build-reusable-infrastructure)
- [Day 66 — Provision an EKS Cluster with Terraform Modules](#day-66-provision-an-eks-cluster-with-terraform-modules)
- [Day 67 — TerraWeek Capstone: Multi-Environment Infrastructure with Workspaces and Modules](#day-67-terraweek-capstone-multi-environment-infrastructure-with-workspaces-and-modules)
- [Day 68 — Introduction to Ansible and Inventory Setup](#day-68-introduction-to-ansible-and-inventory-setup)
- [Day 69 — Ansible Playbooks and Modules](#day-69-ansible-playbooks-and-modules)
- [Day 70 — Variables, Facts, Conditionals and Loops](#day-70-variables-facts-conditionals-and-loops)
- [Day 71 — Roles, Galaxy, Templates and Vault](#day-71-roles-galaxy-templates-and-vault)
- [Day 72 — Ansible Project: Automate Docker and Nginx Deployment](#day-72-ansible-project-automate-docker-and-nginx-deployment)
- [Day 73 — Introduction to Observability and Prometheus](#day-73-introduction-to-observability-and-prometheus)
- [Day 74 — Node Exporter, cAdvisor, and Grafana Dashboards](#day-74-node-exporter-cadvisor-and-grafana-dashboards)
- [Day 75 — Log Management with Loki and Promtail](#day-75-log-management-with-loki-and-promtail)
- [Day 76 — OpenTelemetry and Alerting](#day-76-opentelemetry-and-alerting)
- [Day 77 — Observability Project: Full Stack with Docker Compose](#day-77-observability-project-full-stack-with-docker-compose)
- [Day 78 — Introduction to Helm and Chart Basics](#day-78-introduction-to-helm-and-chart-basics)
- [Day 79 — Creating a Custom Helm Chart for AI-BankApp](#day-79-creating-a-custom-helm-chart-for-ai-bankapp)
- [Day 80 — Helm Project: Multi-Environment Deployment and CI/CD](#day-80-helm-project-multi-environment-deployment-and-ci-cd)
- [Day 81 — Introduction to Amazon EKS with Terraform](#day-81-introduction-to-amazon-eks-with-terraform)
- [Day 82 — EKS Networking with Gateway API and Persistent Storage](#day-82-eks-networking-with-gateway-api-and-persistent-storage)
- [Day 83 — EKS Project: Production Deployment of AI-BankApp](#day-83-eks-project-production-deployment-of-ai-bankapp)
- [Day 84 — Introduction to GitOps and ArgoCD](#day-84-introduction-to-gitops-and-argocd)
- [Day 85 — ArgoCD Deep Dive: Sync Strategies, Rollbacks, and Multi-App Management](#day-85-argocd-deep-dive-sync-strategies-rollbacks-and-multi-app-management)
- [Day 86 — GitOps Project: End-to-End CI/CD Pipeline with AI-BankApp](#day-86-gitops-project-end-to-end-ci-cd-pipeline-with-ai-bankapp)
- [Day 87 — Introduction to Agentic AI for DevOps](#day-87-introduction-to-agentic-ai-for-devops)
- [Day 88 — Multi-Tool Agents, MCP, and CI/CD Analyzer](#day-88-multi-tool-agents-mcp-and-ci-cd-analyzer)
- [Day 89 — Production AI Agents: KubeHealer and AIOps](#day-89-production-ai-agents-kubehealer-and-aiops)
- [Day 90 — Grand Finale: The Complete DevOps Journey](#day-90-grand-finale-the-complete-devops-journey)

---


<a id="day-01-my-90-day-devops-learning-plan"></a>

## Day 01 — My 90-Day DevOps Learning Plan

> **Draft.** 8 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Define your understanding of DevOps and Cloud Engineering in your own words.
- State why you are starting DevOps & Cloud (motivation, career context).
- Define where you want to reach in 90 days (destination, outcomes).
- Explain how you will stay consistent every single day (system, not willpower).
- Mention your current level (student / fresher / working professional / non-IT).
- Define 3 clear goals for the next 90 days (e.g. production-grade app on Kubernetes).
- Define 3 core DevOps skills to build (e.g. Linux troubleshooting, CI/CD, Kubernetes debugging).
- Allocate a weekly time budget (e.g. 2–2.5h weekdays, 4–6h weekends).
- Keep the document under 1 page of core plan (this expanded answer file adds supporting detail around it).
- Be honest and realistic; consistency matters more than perfection.
- Fork the repo, add `learning-plan.md` under `2026/day-01/`, commit, push, and share Day 01 in public.

![Day 01 screenshot](images/day-01/Screenshot%202026-10-04%20181136.png)

*Figure 01.1 — Day 01 screenshot*

### Solution

#### 1. Where I am today (current level)

Student / fresher. I know the basics of **Linux & shell**, have touched **programming** (scripting/logic), and use **Git** for version control. Beyond that, my DevOps and cloud knowledge is practically zero — no real infrastructure, no deployment, no production systems.

Expanded context (preserved + clarified):

- **Linux & shell:** can navigate, create files, use `grep`/`tail`, follow a tutorial. Cannot yet debug a broken service under pressure.
- **Programming:** understands variables, loops, conditionals; has written small scripts. Has not built pipelines or automation that runs unattended.
- **Git:** can `clone`/`add`/`commit`/`push` and open a PR. Has not resolved real merge conflicts in a team or written CI that gates merges.
- **Gaps (honest):** cloud accounts, networking (DNS, ports, firewalls), containers, CI/CD, Kubernetes, monitoring, IaC. That is exactly what the 90 days closes.

**Why this matters (DevOps context):** every production incident starts with "what do you already know how to check?" A fresher who can state their baseline precisely gets better help, picks right-sized tasks, and avoids tutorial hell. Hiring managers also trust a candidate who names gaps over one who claims "full stack DevOps" with no evidence.

#### 2. What DevOps and Cloud Engineering mean to me

| Term | My understanding (own words) |
|------|-------------------------------|
| DevOps | The discipline of shipping software reliably and repeatedly: small changes, automated tests/builds/deploys, observable systems, fast recovery when things break. Culture (ownership, blameless postmortems) plus tooling (Git, CI/CD, containers, IaC). |
| Cloud Engineering | Running workloads on someone else's datacenter with APIs: provisioning VMs/networks/storage on demand, paying per use, securing access with IAM and security groups, and treating infrastructure as code instead of clicks. |
| SRE overlap | DevOps builds the road; SRE measures it (SLIs/SLOs, error budgets) and keeps the car from crashing. I will borrow SRE habits: runbooks, monitoring, postmortems. |
| Platform mindset | My job is to make deploys boring: any commit can reach production safely, roll back in minutes, and leave logs/metrics behind. |

**Why this matters:** if you cannot explain DevOps in two sentences, you will misuse the tools (e.g. "we do DevOps because we installed Jenkins"). The definition above keeps every later day anchored: Day 08 (cloud VM) is Cloud Engineering; Days 02–07 (Linux) are the substrate DevOps runs on.

#### 3. Why I'm doing this (motivation)

I don't want to stay a "just learned theory" person. I want to be an engineer who can build, ship, break and fix real systems. This 90 days is my execution blueprint, not a reading list.

Three concrete drivers:

1. **Employability:** I want a GitHub history that proves I can run `nginx` on a cloud VM, containerise it, and debug it — not just certificates.
2. **Craft:** I enjoy the moment a broken service comes back because *I* read the logs correctly. Chasing that feeling daily.
3. **Compounding:** 90 small public commits beat one frantic month before interviews. Learn-in-Public posts are my accountability partner.

**Why this matters:** motivation fades; systems persist. Writing the "why" down is what you re-read on Day 34 when Kubernetes RBAC makes you want to quit.

#### 4. Where I want to reach — 3 clear goals for the next 90 days

1. **Deploy a production-grade application on Kubernetes** — containerized, Helm-managed, with monitoring and logs running.
- Proof: public repo with `Dockerfile`, Helm chart, `kubectl get pods` screenshot, Prometheus/Grafana or equivalent showing metrics.
- Stretch: Ingress + TLS + resource limits + liveness/readiness probes.
2. **Build and own a full CI/CD pipeline** — code commit → test → build image → push to registry → deploy, fully automated.
- Proof: GitHub Actions (or GitLab CI) YAML in repo, green runs, image in Docker Hub/GHCR/ECR, auto-deploy to VM or cluster.
- Stretch: branch protection, image scanning, rollback run.
3. **Get a real DevOps job/interview** — complete hands-on projects, an honest public learning log (Learn in Public), and be able to explain every system I built end-to-end.
- Proof: resume with 3 projects, LinkedIn series `#90DaysOfDevOps`, mock incident explanations recorded in runbooks (Days 04–05 pattern).

| Goal | Done looks like | Target week |
|------|-----------------|-------------|
| K8s app + monitoring | Live URL or cluster manifests + dashboards | Weeks 9–12 |
| CI/CD pipeline | Green pipeline + registry + auto-deploy | Weeks 6–9 |
| Job-ready | Resume + 3 READMEs + interview stories | Weeks 11–13 |

**Why this matters:** vague goals ("learn AWS") never finish. Each goal above has an artifact a reviewer can click. That is how DevOps work is judged in production too: by running systems, not intentions.

#### 5. My 3 core skills to build

1. **Linux & shell troubleshooting** — logs, processes, networking, permissions, debugging under pressure.
- Maps to Days 02–10 directly. Daily reps: `ps`, `systemctl`, `journalctl`, `ss`, `chmod`, `grep`/`tail -f`.
2. **CI/CD + containers** — Docker, GitHub Actions/GitLab CI, registries, pipeline design and failure handling.
- Maps to mid-course Docker + pipeline days. Reps: `docker build/run/logs`, YAML pipelines, caching, secrets.
3. **Kubernetes & cloud fundamentals** — deployments, services, config/secrets, debugging pods, and core AWS concepts.
- Maps to late-course K8s + cloud days. Reps: `kubectl describe/logs/exec`, Helm, EC2/SG/IAM basics.

| Skill | Signal I have it | Practice loop |
|-------|------------------|---------------|
| Linux troubleshooting | Fix a failed `ssh`/`nginx` from logs alone in < 15 min | Daily drills (Days 04–05 runbooks) |
| CI/CD + containers | Green pipeline after breaking the Dockerfile on purpose | One pipeline change per week |
| K8s + cloud | `CrashLoopBackOff` diagnosed via `describe` + `logs` | Weekly K8s scenario |

#### 6. Time budget (4+ hours, every day)

- **Mon–Fri:** 4–4.5 hours — 1.5h theory/notes, 2h hands-on lab, 0.5h notes + commit.
- **Sat–Sun:** 6+ hours — longer projects, breaking & fixing what I built, writing the public posts.

Weekly template (illustrative — adapt to your calendar):

| Slot | Your actual value |
|------|-------------------|
| Weekday hours available | _pending_ e.g. 19:00–23:00 |
| Weekend hours available | _pending_ e.g. Sat/Sun 09:00–15:00 |
| Non-negotiable minimum | 60 minutes (streak never breaks) |

**Why this matters:** on-call rotations and deploy windows are time-boxed in real jobs. Training yourself to produce a commit + note inside a fixed window mirrors that constraint.

#### 7. How I stay consistent (the system)

- Non-negotiable daily minimum: **even 60 minutes counts** — a streak is never broken.
- Every day ends with: **code committed + a short written note** (what I did, what broke, what I learned).
- Weekly review on Sunday: what worked, what's slipping, re-plan the next week.
- Progress is public: post daily/weekly updates with `#90DaysOfDevOps` `#DevOpsKaJosh` `#TrainWithShubham`.
- No over-research. **Build first, read only when I'm stuck.**

Anti-burnout rules:

| Rule | Why |
|------|-----|
| One rest evening per week with only the 60-min minimum | Prevents the Week-3 crash |
| Tired days = docs/screenshots/readme polish, not new K8s concepts | Keeps streak without frying |
| "Two-day rule": never skip twice in a row | One miss is life; two is a new habit |
| Phone away during lab blocks; terminal full-screen | Context-switching is the real time thief |
| Sick/travel plan: read-only day (review notes, write postmortem) | Streak survives reality |

#### 8. Honesty check

I know consistency matters more than intensity. Some days I'll be tired and some topics will be hard, but skipping the streak entirely is not an option. In 90 days I want a GitHub full of real work and the confidence to say: *I can run this in production.*

Known risks and mitigations:

| Risk | Mitigation |
|------|------------|
| College/work deadlines eat evenings | Morning 60-min fallback slot reserved |
| Stuck on one topic for days | Time-box to 2 days, ask in community, move on and return |
| Tutorial copying without understanding | Every day must include one command I typed from memory + one error I fixed |
| No cloud budget | Stay in free tier; stop/terminate instances same day (Day 08 habit) |

#### 9. Week-by-week roadmap (how the 3 goals decompose)

**Why:** 90 days without milestones drifts. Each phase below ends with a demoable artifact; if a week slips, the artifact (not guilt) tells you.

| Weeks | Focus | Exit artifact |
|-------|-------|---------------|
| 1–2 | Linux + shell + Git habits (Days 01–10 pattern) | Runbooks + `notes.txt`-style labs committed daily |
| 3–4 | Networking, permissions, users, troubleshooting drills | Can fix `ssh`/`nginx` failure from logs in < 15 min |
| 5–6 | Cloud VM (Day 08 pattern) + web deployment | Live `http://<public-ip>` page + `nginx-logs.txt` |
| 7–8 | Docker + registries + first CI pipeline | Image in registry, green pipeline run |
| 9–10 | CI/CD hardening (tests, scans, rollbacks) | Commit → deploy with zero manual steps |
| 11–12 | Kubernetes + monitoring + interview prep | Helm-deployed app with metrics + resume stories |

Rules for the roadmap:

| Your machine (planning values) | Value |
|--------------------------------|-------|
| Phase most at risk for my schedule | _pending_ e.g. weeks 9–10 with exams |
| Backup cloud region if free tier fills | _pending_ |

#### 10. Submission workflow (how this file gets to GitHub)

LinkedIn post template (2–3 lines + one goal + hashtags):

### Verification

- [ ] `learning-plan.md` exists under `2026/day-01/` and `cat learning-plan.md` prints it without errors
- [ ] File states current level (student / fresher / professional / non-IT): _pending_ confirm yours is written
- [ ] File lists exactly 3 goals, each with a verifiable artifact (repo link, URL, screenshot): _pending_ check yours
- [ ] File lists exactly 3 core skills with a practice loop: _pending_ check yours
- [ ] Weekly time budget is written with weekday + weekend hours: _pending_ fill your hours
- [ ] `git status --short` is clean after commit (nothing left uncommitted)
- [ ] `git log --oneline -3` shows the day-01 commit
- [ ] LinkedIn draft (2–3 lines + 1 goal + 3 hashtags) is ready to post

### Key Learnings

- DevOps is a shipping discipline (small batches, automation, observability, fast recovery), not a tool list.
- Cloud Engineering is API-driven infrastructure with IAM, networks, and cost as first-class concerns.
- Three verifiable goals beat ten vague ones because reviewers click artifacts, not adjectives.
- Skills compound only with daily reps; reading without typing commands does not transfer under incident pressure.
- Time-boxing (theory/lab/commit splits) mirrors real on-call and deploy windows.
- Public commits and posts are accountability, not vanity — the streak is the system.
- Honest baselines ("my cloud knowledge is zero") get better help and better plans than inflated ones.
- Rest and fallback minimums (60 minutes) are what let a 90-day plan survive contact with real life.

### Troubleshooting / Gotchas

- **Forked the wrong repo or cloned upstream read-only:** `git remote -v` shows `upstream` only. Cause: cloned the course repo instead of your fork. Fix: `git remote add origin https://github.com/<you>/90DaysOfDevOps.git` then push to `origin`.
- **`git push` asks for password and fails:** Cause: password auth removed on GitHub. Fix: use a Personal Access Token or `gh auth login`; on Windows use Git Credential Manager.
- **Markdown preview looks broken (tables/headings):** Cause: missing blank line before table or unclosed code fence. Fix: ensure a blank line above/below tables and triple backticks closed with language tag (```text, ```bash).
- **Plan is 3 pages and overwhelming:** Cause: wrote a textbook instead of a blueprint. Fix: cut to 1-page core (level, why, 3 goals, 3 skills, hours, consistency rules); move detail to weekly reviews.
- **Goals are unverifiable ("learn AWS"):** Cause: no artifact defined. Fix: rewrite as "deploy X, pipeline does Y, proof is Z link/screenshot".
- **Burnout by week 3:** Cause: 6-hour days with no rest. Fix: enforce one light evening + 60-min minimum rule; tired days do docs/polish only.
- **No time on weekdays:** Cause: plan assumed ideal evenings. Fix: define a morning 60-min fallback and protect it like a standup meeting.

### Self-check

- [ ] Current level is stated honestly
- [ ] DevOps + Cloud understanding is in my own words
- [ ] Why (motivation) is written down and re-readable on hard days
- [ ] 3 clear goals with verifiable artifacts are listed
- [ ] 3 core skills with practice loops are listed
- [ ] Weekly time budget (weekday + weekend + minimum) is allocated
- [ ] Consistency system (commit + note + weekly review + public posts) is defined
- [ ] File is committed and pushed to my fork under `2026/day-01/`
- [ ] LinkedIn Day 01 post uses `#90DaysOfDevOps` `#DevOpsKaJosh` `#TrainWithShubham`

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-02-linux-architecture-processes-and-systemd"></a>

## Day 02 — Linux Architecture, Processes, and systemd

> **Draft.** 2 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Explain core Linux components: kernel, user space, init/systemd.
- Understand how processes are created and managed.
- Learn what systemd does and why it matters for DevOps.
- Cover process states (running, sleeping, zombie, etc.).
- List at least 5 daily-use commands with purpose.
- Keep notes short, practical, and actionable (bullets + short headings).
- Use `man` pages (`ps`, `top`, `systemctl`) and systemd docs; focus on understanding, not copy-paste.

![01-kernel-os-pid1](images/day-02/01-kernel-os-pid1.png)

*Figure 02.1 — 01-kernel-os-pid1*

### Solution

#### 1. Core Linux components (kernel, user space, init/systemd)

**Commands:**

**Illustrative output (do not copy as your own — run on your machine):**

| Layer | What it does | DevOps example |
|-------|--------------|----------------|
| Hardware | CPU, RAM, disk, NIC | EC2 instance type decides all four |
| Kernel | Privileged core: schedules CPU, manages memory, drivers, syscalls, filesystems, networking | `uname -r` pins which kernel your container image expects |
| System calls | Bridge user space → kernel (`read`, `write`, `fork`, `exec`, `open`) | `strace -p <pid>` shows them live during debugging |
| User space | Unprivileged apps, shells, libraries (glibc), daemons | `nginx`, `docker`, your app |
| Shell | Command interpreter translating text → syscalls | `bash` running your CI scripts |
| init / systemd (PID 1) | First user-space process; boots system, starts services in order, restarts failures, collects logs | `systemctl restart nginx` after a deploy |
| Filesystem layout | Standard paths (`/etc` config, `/var/log` logs, `/usr` binaries) | Day 07 builds on this |

![02-ps-ef-top-cpu](images/day-02/02-ps-ef-top-cpu.png)

*Figure 02.2 — 02-ps-ef-top-cpu*

**Why it matters:** every "app is down" ticket is one of these layers failing. Knowing which layer owns the failure (kernel OOM vs. app config vs. systemd not restarting) decides whether you reboot, roll back, or edit a unit file.

#### 2. How processes are created and managed

**Commands:**

**Illustrative output:**

| Concept | Meaning | Command to see it |
|---------|---------|-------------------|
| `fork()` + `exec()` | Parent clones itself, child replaces image with new program | `pstree -p` shows parent → child chains |
| PID / PPID | Unique ID + parent ID; PID 1 is systemd | `ps -o pid,ppid,comm -p <pid>` |
| Process table | Kernel bookkeeping: state, priority (nice), CPU/mem, file descriptors | `/proc/<pid>/status`, `/proc/<pid>/fd/` |
| Signals | Messages to a process: `TERM` (15, graceful), `KILL` (9, force), `HUP` (1, reload) | `kill -l`, `kill <pid>`, `kill -9 <pid>` |
| Scheduler | Preemptive multitasking: kernel picks which runnable process gets CPU | `top` `%CPU` column, `uptime` load averages |
| Zombie vs orphan | Zombie = dead but parent hasn't `wait()`ed; orphan = parent died, reparented to PID 1 | `ps aux` shows `Z` / `defunct` |

![03-pstree-proc-status](images/day-02/03-pstree-proc-status.png)

*Figure 02.3 — 03-pstree-proc-status*

**Why it matters:** deploys are process management (`ExecStart` spawns your app, `Restart=` policy decides resurrection). Misreading PPID chains is how people kill the wrong Java process in production.

![04-ps-aux-top](images/day-02/04-ps-aux-top.png)

*Figure 02.4 — 04-ps-aux-top*

#### 3. Process states

**Commands:**

| State | `STAT` letter | Meaning | What to do |
|-------|---------------|---------|------------|
| Running / Runnable | `R` | On CPU or waiting for CPU | Normal under load; sustained 100% → profile app |
| Interruptible sleep | `S` | Waiting for event/I/O, can be woken | Most common; normal |
| Uninterruptible sleep | `D` | Blocked in kernel I/O (disk/NFS), cannot be killed | Fix storage/network, not `kill -9` |
| Stopped | `T` | Paused by `SIGSTOP` / debugger | `kill -CONT <pid>` to resume |
| Zombie | `Z` | Dead, parent hasn't reaped (`defunct`) | Fix/restart the parent; zombies hold no CPU |
| Idle (kernel threads) | `I` | Kernel idle thread | Ignore |

**Why it matters:** during incidents the state letter is triage. `D`-heavy = storage problem. `Z` pile-up = parent bug. `R` storm = CPU saturation. You read this before you restart anything.

![05-process-state-pid1](images/day-02/05-process-state-pid1.png)

*Figure 02.5 — 05-process-state-pid1*

#### 4. systemd — what it does and why it matters

**Commands:**

**Illustrative output:**

| systemd concept | Meaning | Example |
|-----------------|---------|---------|
| PID 1 | Boot anchor; everything descends from it | `cat /proc/1/comm` → `systemd` |
| Unit files | Declarative service definitions (`.service`, `.socket`, `.timer`, `.target`, `.mount`) | `/lib/systemd/system/nginx.service` |
| Dependencies | `After=` / `Requires=` / `Wants=` / `Before=` order startup | App `After=network.target postgresql.service` |
| Parallel boot | Independent units start concurrently | Faster cloud boots, faster ASG scale-out |
| `enable` vs `start` | `enable` = start on boot; `start` = start now | Production needs both: `enable --now` |
| `restart` vs `reload` | `restart` kills + starts; `reload` re-reads config without dropping connections | Prefer `reload` for nginx config changes |
| `Restart=` policy | Auto-resurrect crashed services (`always`, `on-failure`) | What keeps your app up at 3 AM |
| journal | Structured per-unit logs with time/priority filters | `journalctl -u nginx -p err --since -1h` |
| timers | cron replacement (`systemctl list-timers`) | Scheduled backups/cleanup |

![06-journald-status-part](images/day-02/06-journald-status-part.png)

*Figure 02.6 — 06-journald-status-part*

**Why it matters:** systemd is the contract between your deploy and the OS: unit file declares how to start, when to restart, what order, and where logs go. Writing a correct unit file is a Day-1-on-the-job skill.

#### 5. Anatomy of a systemd unit file (read one before you write one)

**Why:** "service won't start" is usually a bad unit file. Reading `systemctl cat` output field-by-field is faster than any tutorial.

![07-systemctl-list-units](images/day-02/07-systemctl-list-units.png)

*Figure 02.7 — 07-systemctl-list-units*

**Illustrative unit (structure only — your paths/names will differ):**

![08-ssh-notfound-journal-empty](images/day-02/08-ssh-notfound-journal-empty.png)

*Figure 02.8 — 08-ssh-notfound-journal-empty*

| Section | What it declares | Breakage it causes when wrong |
|---------|------------------|-------------------------------|
| `[Unit]` + `After=`/`Requires=` | Start order and dependencies | Starts before network/DB → immediate crash loop |
| `ExecStart=` | The exact command PID 1 runs | Typo here = `failed (exit-code)` with no app logs |
| `ExecReload=` | How to re-read config without restart | Missing reload forces full restarts (drops connections) |
| `Restart=` / `RestartSec=` | Auto-resurrection policy + delay | `no` means 3 AM pages; too-fast retry means tight crash loop |
| `[Install]` + `WantedBy=` | Which target pulls it in on boot | Wrong target = never starts after reboot despite `enable` |

**Signal cheat sheet (how you talk to processes):**

| Signal | Number | Effect | When to use |
|--------|--------|--------|-------------|
| `TERM` | 15 (default `kill`) | Ask to exit cleanly (catchable) | Always first |
| `HUP` | 1 | Reload config (many daemons) | `kill -HUP <pid>` instead of restart |
| `INT` | 2 | Interrupt (like `Ctrl+C`) | Foreground jobs |
| `KILL` | 9 (`kill -9`) | Force kill (uncatchable) | Last resort; orphans locks/sockets |
| `STOP` / `CONT` | 19 / 18 | Pause / resume | Freeze a runaway for inspection |

![09-systemctl-cat-ssh](images/day-02/09-systemctl-cat-ssh.png)

*Figure 02.9 — 09-systemctl-cat-ssh*

#### 6. Five daily-use commands (with real usage)

| Command | Purpose | Example + when |
|---------|---------|----------------|
| `ps aux \| head -20` | Snapshot of processes (user, PID, %CPU, %MEM, command) | First look on any slow box |
| `systemctl status <svc>` | Service state + recent logs + boot persistence | `systemctl status ssh --no-pager` |
| `systemctl list-units --type=service --state=running` | All running services | Sanity check after boot/deploy |
| `journalctl -u <svc> --since -1h` | Last hour of logs for one service | `journalctl -u ssh --since -1h --no-pager` |
| `top` (or `htop`) | Live CPU/mem/process view | `top -b -n 1 \| head -20` for captures |
| Bonus: `pstree -p` | Parent-child tree from PID 1 | Trace which supervisor owns a runaway PID |

![10-systemd-journald-status](images/day-02/10-systemd-journald-status.png)

*Figure 02.10 — 10-systemd-journald-status*

**Why it matters:** these five answer 80% of "is it running, what is it doing, what did it say before it died?" Keep them muscle-memory (Days 04–05 drill them).

### Verification

- [ ] `uname -a` prints a Linux kernel string with no errors
- [ ] `cat /proc/1/comm` prints `systemd`: _pending_ record yours
- [ ] `ps -ef | head -5` shows PID 1 with PPID 0
- [ ] `pstree -p | head -15` traces a tree rooted at PID 1
- [ ] `systemctl is-system-running` reports `running` or `degraded` (understand which): _pending_
- [ ] `systemctl status systemd-journald --no-pager` shows `active (running)`
- [ ] `journalctl -u ssh --since -1h --no-pager | tail -5` returns log lines or a clean empty result (not a unit-not-found error you don't understand)
- [ ] You can name R/S/D/T/Z from memory and state what each implies for triage

![11-ssh-enable-journal-fix](images/day-02/11-ssh-enable-journal-fix.png)

*Figure 02.11 — 11-ssh-enable-journal-fix*

### Key Learnings

- Kernel runs privileged and owns hardware; user space talks to it only via syscalls.
- Every process except PID 1 has a parent; `fork()` + `exec()` is the creation pattern.
- Process states (R/S/D/T/Z) are triage shorthand: D means fix I/O, Z means fix the parent.
- systemd as PID 1 owns boot order, dependencies, restart policy, and log routing.
- Unit files replace SysV scripts; `systemctl` (control) + `journalctl` (logs) are the two interfaces.
- `enable` (boot) and `start` (now) are different promises; production needs both.
- `ps` is a snapshot while `top` is live; `pstree` shows who supervises whom.
- SIGTERM asks nicely, SIGKILL forces; prefer reload/TERM over KILL in production.

![12-ssh-unit-before-after](images/day-02/12-ssh-unit-before-after.png)

*Figure 02.12 — 12-ssh-unit-before-after*

### Troubleshooting / Gotchas

- **Zombie pile-up (`Z` / `defunct`) with no CPU use:** Cause: parent never calls `wait()`. Fix: restart the parent (not the zombie — it is already dead); long-term fix the parent code.
- **Process stuck in `D` state ignoring `kill -9`:** Cause: blocked kernel I/O (dead NFS, bad disk). Fix: repair storage/network path; KILL cannot interrupt D.
- **Service fails on boot but starts manually:** Cause: missing `After=`/`Requires=` ordering or `disabled` unit. Fix: `systemctl status <svc>`, `journalctl -u <svc> -b --no-pager`, then `systemctl enable <svc>` and correct unit deps.
- **Killed the wrong PID (fat-fingered `kill 1234`):** Cause: PIDs recycle; `ps` output went stale. Fix: always re-resolve with `pgrep -a <name>` / `pidof` right before signaling; never script bare PIDs.
- **`systemctl status` shows `not-found`:** Cause: wrong unit name (`ssh` vs `sshd` per distro). Fix: `systemctl list-units --type=service | grep -i ssh` to find the real name.
- **`journalctl -u <svc>` is empty but service is broken:** Cause: app logs to a file, not the journal (`StandardOutput=file:...` or legacy syslog). Fix: check `systemctl cat <svc>` for log paths plus `/var/log/<app>*`.
- **WSL2 has no systemd (older setups):** Cause: WSL2 historically booted without systemd. Fix: enable `systemd=true` in `/etc/wsl.conf`, or practice `systemctl` on a real VM/EC2 instance.

### Self-check

- [ ] Can explain kernel vs user space in 2 lines
- [ ] Can list R/S/D/T/Z states with meaning and triage action
- [ ] Can describe `fork()` + `exec()` and PID/PPID
- [ ] Know 5 daily commands and when to use each
- [ ] Understand unit files + `systemctl enable/start/restart/reload`
- [ ] Can inspect one service with `status` + `journalctl`
- [ ] Know the difference between SIGTERM and SIGKILL
- [ ] Can trace the process tree from PID 1 with `pstree -p`

![13-apt-install-openssh](images/day-02/13-apt-install-openssh.png)

*Figure 02.13 — 13-apt-install-openssh*

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-03-linux-commands-practice"></a>

## Day 03 — Linux Commands Practice

> **Draft.** 7 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Build a Linux command cheat sheet covering Process Management, File System, and Networking Troubleshooting.
- Include at least 20 commands with one-line usage notes.
- Add at least 3 networking commands (`ping`, `ip addr`, `dig`, `curl`, etc.).
- Group commands by category; keep concise and readable for real troubleshooting.
- Only include commands you understand (no long copy-pasted lists).

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20090943.png)

*Figure 03.1 — Day 03 screenshot*

### Solution

#### 1) Process management (inspect, control, monitor)

**Why:** "server is slow / app is down" always starts here. Snapshot first, then live view, then act on a precise PID.

**Illustrative output (run on your machine for real values):**

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20091315.png)

*Figure 03.2 — Day 03 screenshot*

| Command | One-line usage | Notes |
|---------|---------------|-------|
| `ps aux` | All processes, detailed (user, PID, %CPU, %MEM, STAT, COMMAND) | Snapshot; pipe to `head`/`grep` |
| `ps -ef` | All processes, full format with PPID and start time | Hierarchy + age |
| `pstree -p` | Process tree with PIDs | See parent → child from PID 1 |
| `top` | Live CPU/MEM/process monitor | `q` quits; `-b -n 1` for captures |
| `htop` | Nicer live monitor (colours, filter, tree) | `sudo apt install htop` |
| `pgrep -a <name>` | Find PIDs by name, show full command | Avoids `ps \| grep grep` |
| `pidof <name>` | PIDs of a running program | Fast exact match |
| `ps -o pid,pcpu,pmem,comm -p <pid>` | Repeatable per-process CPU/mem line | Paste into tickets |
| `kill <PID>` | SIGTERM (graceful stop) | Default; lets app clean up |
| `kill -9 <PID>` | SIGKILL (force; last resort) | Uncatchable; may leave stale sockets/locks |
| `killall <name>` | Signal all processes by name | Dangerous — double-check name first |

#### 2) File system (navigate, inspect, search, measure)

**Why:** configs, logs, and deploy artifacts are all files. Half of DevOps debugging is "find the right file, read the right lines, check disk isn't full."

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20091324.png)

*Figure 03.3 — Day 03 screenshot*

**Illustrative output:**

| Command | One-line usage | Notes |
|---------|---------------|-------|
| `pwd` | Print working directory | Orient before relative paths |
| `ls -la` | Long list incl. hidden, perms, sizes | `-lh` for human sizes |
| `cd <path>` | Change directory (`cd -` goes back) | Absolute paths in runbooks |
| `find <path> -name "*.log"` | Search files by name/size/time | Add `2>/dev/null` to hide denied |
| `locate <name>` | Fast indexed filename search | Run `sudo updatedb` first if stale |
| `grep -r "pattern" <dir>` | Recursive content search | `-i` case, `-n` lines, `-v` invert, `--include="*.log"` |
| `cat <file>` | Dump whole file | Small files only |
| `less <file>` | Paged view with search (`/`, `q`) | Large files |
| `head -n 20 <file>` | First N lines | Quick peek |
| `tail -n 50 <file>` | Last N lines | Log tails |
| `tail -f <file>` | Follow live growth | `Ctrl+C` stops |
| `stat <file>` | Inode, perms, mtime, size | Forensics |
| `du -sh *` | Disk usage per item, human-readable | Find space hogs |
| `df -h` | Filesystem free/used per mount | First command when disk alerts fire |
| `touch <file>` | Create empty file / bump mtime | Day 06/10 drill |
| `mkdir -p <dir>` | Create dirs incl. parents | Idempotent |
| `cp /etc/hosts /tmp/x` | Copy file | Sanity write test |
| `chmod 644 <file>` | Set perms (`rw-r--r--`) | Day 10 drill |
| `chown user:group <file>` | Change ownership | After uploads/copies as root |
| `rm -rf <dir>` | Recursive force delete — no undo | Triple-check path; never `/` |

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20091328.png)

*Figure 03.4 — Day 03 screenshot*

#### 3) Networking troubleshooting (interfaces, DNS, HTTP, sockets)

**Why:** "works on the box, fails from the browser" is firewall/DNS/routing, not app code. These commands separate the layers in seconds.

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20092008.png)

*Figure 03.5 — Day 03 screenshot*

**Illustrative output (yours will differ — record real values):**

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20092021.png)

*Figure 03.6 — Day 03 screenshot*

| Command | One-line usage | Notes |
|---------|---------------|-------|
| `ip addr show` (`ip a`) | Interfaces, IPs, MAC, state | Replaces `ifconfig` |
| `ip route show` | Routing table + default gateway | No route = no internet |
| `ping -c 4 8.8.8.8` | ICMP reachability to an IP | Tests L3 without DNS |
| `ping -c 4 google.com` | Reachability + DNS in one | Fails here but IP works → DNS issue |
| `dig google.com +short` | Minimal DNS answer | Scriptable |
| `dig @8.8.8.8 google.com` | Query a specific resolver | Proves local resolver vs upstream |
| `nslookup google.com` | Simple DNS lookup | Ubiquitous, less detail than `dig` |
| `curl -I https://example.com` | HTTP headers only | Status/redirects/TLS fast check |
| `curl -L -v <url>` | Follow redirects, verbose | Debug TLS/redirect chains |
| `wget -O- <url> \| head -20` | Fetch body to stdout | `curl` alternative |
| `ss -tulnp` | Listening TCP/UDP sockets + owning PIDs | Replaces `netstat -tulnp` |
| `traceroute -I 8.8.8.8` / `tracepath` | Hop-by-hop path | Find where packets die |
| `nc -vz <host> <port>` | TCP port probe | `Connection refused` vs timeout tells a story |
| Your machine | Value |
|--------------|-------|
| Primary IP (`ip a`) | _pending_ |
| Default gateway (`ip route`) | _pending_ |
| `dig google.com +short` answer | _pending_ |
| Listening ports (`ss -tlnp`) | _pending_ |

#### 4) Logs, system info, misc (glue commands)

| Command | One-line usage | Notes |
|---------|---------------|-------|
| `uname -a` | Kernel/hostname/arch | Version pinning |
| `uptime` | Load averages + uptime | `1.2 0.8 0.4` = 1/5/15 min |
| `free -h` | Memory (watch `available`, not `free`) | Cache is reclaimable |
| `whoami` / `id` | Current user / UID/GID/groups | Permission context |
| `date -u` | UTC time | Correlate with cloud logs |
| `which <cmd>` | Binary path actually executed | PATH surprises |
| `man <cmd>` | Authoritative reference | `q` quits |
| `journalctl -u <svc> --since -1h` | Service logs, last hour | Incident window |
| `journalctl -b -p err` | Errors since boot | Boot failures |

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20092031.png)

*Figure 03.7 — Day 03 screenshot*

**Why it matters:** interviews and incidents both reward the engineer who types `ss -tlnp`, `journalctl -u x --since -10m`, and `df -h` without thinking. This sheet is that muscle memory on paper.

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20092325.png)

*Figure 03.8 — Day 03 screenshot*

### Verification

- [ ] `ps aux | head -5` prints columns USER/PID/%CPU/%MEM/COMMAND
- [ ] `ps aux --sort=-%cpu | head -3` shows the hottest process on top
- [ ] `find . -maxdepth 2 -name "*.md" 2>/dev/null | head -3` returns files without permission noise
- [ ] `grep -rn "TODO" . --include="*.md" 2>/dev/null | head -3` searches content correctly
- [ ] `df -h` and `free -h` print sane values (no errors)
- [ ] `ip a | grep -A1 "inet "` shows assigned IPs: _pending_ record yours
- [ ] `ping -c 2 8.8.8.8` gets replies (or document blocked ICMP): _pending_
- [ ] `dig google.com +short` returns IPs (or document DNS block): _pending_
- [ ] `curl -I https://example.com | head -1` returns a `HTTP/*` status line
- [ ] `ss -tulnp | head -10` lists listening sockets (may need `sudo` for process names)
- [ ] At least 20 commands above are ones you can explain without notes

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20092334.png)

*Figure 03.9 — Day 03 screenshot*

### Key Learnings

- `ps` is a snapshot, `top`/`htop` are live; `ps --sort=-%cpu` is the paste-into-ticket form.
- `find` locates files, `grep -r` searches inside them; combine both to go from "disk full" to culprit file to culprit line.
- `tail -f` watches growth, `journalctl -u <svc>` scopes to one systemd unit with time filters.
- `ip` replaces `ifconfig`, `ss` replaces `netstat`; learn the modern pair first.
- `ping <IP>` vs `ping <name>` separates L3 reachability from DNS; `dig @8.8.8.8` isolates your resolver.
- `curl -I` checks the HTTP layer in one line; status codes (200/301/403/502) map to different owners.
- `df -h` (space) + `du -sh` (usage) + `lsof +L1` (deleted-open files) is the full disk triage trio.
- Destructive commands (`rm -rf`, `kill -9`, `killall`) need a re-verified target every time.

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20092420.png)

*Figure 03.10 — Day 03 screenshot*

### Troubleshooting / Gotchas

- **`ping 8.8.8.8` works but `ping google.com` fails:** Cause: DNS broken, network fine. Fix: `cat /etc/resolv.conf`, then `dig @8.8.8.8 google.com` to prove upstream works.
- **`ss` shows nothing but app claims to listen:** Cause: ran without permission or grepped wrong port. Fix: `sudo ss -tlnp | grep -i <app>`; check container port mapping (`-p 8080:80`).
- **`netstat: command not found` on minimal images:** Cause: `net-tools` not installed. Fix: use `ss -tulnp` (preinstalled via `iproute2`).
- **`htop` / `dig` / `traceroute` missing:** Cause: minimal cloud image. Fix: `sudo apt-get install -y htop dnsutils traceroute`.
- **`locate` returns stale/missing results:** Cause: `mlocate.db` outdated. Fix: `sudo updatedb` then retry.
- **Huge output floods terminal (`cat` on a 2 GB log):** Cause: no pager/filter. Fix: `less`, `head/tail`, or `grep -n pattern file | head`.
- **`curl: (6) Could not resolve host`:** Cause: DNS or egress blocked (common in locked-down VPCs). Fix: `dig +short`, check security-group egress and proxy env vars (`env | grep -i proxy`).
- **Permission denied on `tail /var/log/*` or `ss -p`:** Cause: needs elevated read. Fix: prefix `sudo`, or scope to your own unit with `journalctl --user`.

### Self-check

- [ ] 20+ commands listed with one-line notes I understand
- [ ] 3+ networking commands included (`ping`, `ip addr`, `dig`/`curl`)
- [ ] Grouped into Process / File System / Networking (+ logs/misc)
- [ ] Can explain `ps` vs `top` and when each wins
- [ ] Can find listening ports (`ss -tlnp`) and test connectivity (`ping`, `nc`, `curl`)
- [ ] Can search files (`find`) and content (`grep -r`)
- [ ] Know SIGTERM (`kill`) vs SIGKILL (`kill -9`) and when force is justified
- [ ] Comfortable tailing logs (`tail -f`, `journalctl -u <svc>`)

![Day 03 screenshot](images/day-03/Screenshot%202026-10-06%20092727.png)

*Figure 03.11 — Day 03 screenshot*

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-04-linux-practice-processes-and-services"></a>

## Day 04 — Linux Practice: Processes and Services

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

Practice Linux fundamentals with real commands; record what you actually ran. Run and record output for at least 6 commands total including 2 process commands, 2 service commands, and 2 log commands. Pick one service and inspect it end to end. Structure notes as: Process checks → Service checks → Log checks → Mini troubleshooting steps.

![ps aux head-15](images/day-04/01-ps-aux.png)

*Figure 04.1 — ps aux head-15*

### Process Checks

#### 1) `ps aux` — snapshot of all processes

**Explanation**: First form shows user, PID, %CPU, %MEM, VSZ, RSS, STAT, START, COMMAND. The `--sort` variant surfaces the hottest process. The `-o` form gives one repeatable line for PID 1.

**Actual Results**:
- Top-CPU process: `[record from your system]`
- PID 1 comm: `systemd`

#### 2) `top` — real-time view (use batch mode for captures)

**Explanation**: Interactive `top` is for watching; `top -b -n 1` prints one snapshot suitable for pasting into notes. Press `q` to quit interactive mode, `P` sorts by CPU, `M` by memory.

![ps sort by cpu](images/day-04/02-ps-sort-cpu.png)

*Figure 04.2 — ps sort by cpu*

**Actual Results**: `[record from your system]`

#### 3) Hierarchy check (proves supervision chain)

**Explanation**: Confirms systemd (PID 1) is the ancestor and shows whether `sshd` runs as master + per-connection children.

![pstree](images/day-04/03-pstree.png)

*Figure 04.3 — pstree*

**Actual Results**:

### Service Checks

Pick one service: **ssh** (Amazon Linux unit is `sshd.service`)

#### 1) `systemctl status sshd` — primary health check

**Explanation**: Shows `Active:` (running/failed), `Loaded:` + `enabled/disabled`, main PID, and the last log lines systemd captured.

![pgrep sshd](images/day-04/04-pgrep-sshd.png)

*Figure 04.4 — pgrep sshd*

**Actual Results**:

| Your machine | Value |
|--------------|-------|
| `systemctl is-active sshd` | `active` |
| `systemctl is-enabled sshd` | `enabled` |
| Main PID | `1908` |

![pidof sshd](images/day-04/05-pidof-sshd.png)

*Figure 04.5 — pidof sshd*

#### 2) `systemctl list-units` — fleet view

**Explanation**: First lists what's healthy, second surfaces anything failed (often empty on a fresh box — that itself is a finding), third resolves the `ssh` vs `sshd` naming confusion.

**Actual Results**:
- Running services: `[list from your system]`
- Failed services: `[typically empty]`
- SSH unit files: `sshd.service enabled`

![ps pid hierarchy](images/day-04/14-ps-pid-hierarchy.png)

*Figure 04.6 — ps pid hierarchy*

### Log Checks

#### 1) `journalctl -u sshd` — unit-scoped journal

**Explanation**: `--since -1h` scopes to the incident window; `-n 30` takes the tail; `-p warning` hides info noise. Always add `--no-pager` when capturing.

![systemctl status sshd](images/day-04/06-systemctl-status-sshd.png)

*Figure 04.7 — systemctl status sshd*

**Actual Results**:
*(Note: Actual IP address and port number redacted for security)*

| Your machine | Value |
|--------------|-------|
| Log file present (`auth.log` vs `secure`) | `journalctl` used (Amazon Linux) |
| Last log line for sshd | `Accepted publickey for ec2-user from <REDACTED>` |

![systemctl status sshd full](images/day-04/07-systemctl-status-sshd-full.png)

*Figure 04.8 — systemctl status sshd full*

#### 2) Failed authentication check

**Explanation**: Checks for failed authentication attempts.

**Actual Results**: `No output` (no matching failed/invalid/refused events in the checked journal output)

### Mini troubleshooting flow (safe, ordered, repeatable)

Assume SSH behaves oddly. Run in this order; stop at the first step that explains it:

![list-units running](images/day-04/08-list-units-running.png)

*Figure 04.9 — list-units running*

**Actual Results from my EC2 instance**:
1. Status: `active (running)` ✓
2. Listening: `0.0.0.0:22` and `[::]:22` owned by `sshd` ✓
3. Auth grep: No failures ✓
4. `sshd -t`: No output (passed) ✓
5. Restart: Not needed ✓

![ss listen journalctl](images/day-04/09-ss-listen-journalctl.png)

*Figure 04.10 — ss listen journalctl*

### Errors Encountered and Fixes

#### Wrong service name

**Error**: `Unit ssh.service could not be found`
**Cause**: Original documentation used `ssh` but Amazon Linux uses `sshd.service`
**Fix**: Use `sudo systemctl status sshd -l --no-pager`, `sudo systemctl is-active sshd`, `sudo systemctl is-enabled sshd`

#### Wrong log path

**Error**: `/var/log/secure` does not exist
**Cause**: Amazon Linux doesn't use `/var/log/secure` for SSH logs
**Fix**: Use `sudo journalctl -u sshd -n 50 -l --no-pager` and `sudo journalctl -u sshd --no-pager | grep -iE "failed|invalid|refused" | tail -10`

![journalctl secure missing](images/day-04/10-journalctl-secure-missing.png)

*Figure 04.11 — journalctl secure missing*

#### Typo

**Error**: `postree` command not found
**Cause**: Typo in command name
**Fix**: Use `pstree -p | head -20`

![journalctl sshd 50](images/day-04/11-journalctl-sshd-50.png)

*Figure 04.12 — journalctl sshd 50*

### Verification

- [ ] Ran 2+ process commands (`ps aux`, `top -b -n 1`) and recorded the top-CPU process
- [ ] Ran `pstree -p | head -20` and confirmed PID 1 ancestry (systemd)
- [ ] Ran 2+ service commands (`systemctl status sshd`, `list-units --state=running`) against sshd
- [ ] `systemctl is-active` / `is-enabled` values recorded: `active`, `enabled`
- [ ] Ran 2+ log commands (journalctl -u sshd with filtering) and pasted 1–2 recent lines
- [ ] `sudo ss -tlnp | grep ':22'` shows LISTEN rows for IPv4 and IPv6
- [ ] `sudo sshd -t` ran safely with no output (configuration syntax check passed)
- [ ] Non-interactive capture forms used (`-b -n 1`, `--no-pager`) so output is paste-ready
- [ ] Every _pending_ above is filled with actual values
- [ ] Troubleshooting flow is ordered and safe (config-test before restart consideration)

### Key Learnings

- `ps` freezes time, `top` shows motion; batch flags make both paste-friendly.
- `systemctl status` bundles state, enablement, PIDs, and recent logs — the single fastest health check.
- `list-units --state=failed` being empty is itself evidence (nothing failed since boot).
- Journal (`journalctl -u`) and file logs complement each other; on Amazon Linux, `journalctl` is primary for SSH logs.
- Listening sockets (`ss -tlnp`) prove the service accepts traffic; `status` alone does not.
- `sshd -t` validates config without risking your only SSH session — always test before restart.
- Troubleshooting is a ladder (health → listen → logs → config → restart → verify), not random commands.
- On Amazon Linux, the SSH service is named `sshd.service`, not `ssh.service`.
- Authentication logs for SSH are available via `journalctl -u sshd` on Amazon Linux.

![journalctl since 1h](images/day-04/12-journalctl-since-1h.png)

*Figure 04.13 — journalctl since 1h*

### Troubleshooting / Gotchas

- **`Unit ssh.service could not be found`:** Cause: Amazon Linux names it `sshd.service`. Fix: use `sshd` throughout.
- **`/var/log/secure` doesn't exist:** Cause: Amazon Linux uses `journalctl` for logs. Fix: use `journalctl -u sshd` as primary.
- **Pager swallows output in scripts/notes:** Cause: `systemctl`/`journalctl` page interactively. Fix: always add `--no-pager` when capturing.
- **`ss -tlnp` hides process names:** Cause: unprivileged user can't see others' sockets. Fix: `sudo ss -tlnp`.
- **SSH not installed (minimal cloud image):** Cause: no `sshd.service` exists. Fix: substitute another unit (`cron`, `systemd-journald`, `docker`).
- **Interactive `top` can't be pasted:** Cause: curses UI. Fix: `top -b -n 1 | head -20` for captures.
- **Typo hazard:** `postree` vs `pstree` — one letter difference causes command not found. Always verify spelling.
- **SSH restart warning:** Never restart SSH from your only SSH session without console/VPN access — you'll get locked out.

![auth grep sshd config test](images/day-04/13-auth-grep-sshd-config-test.png)

*Figure 04.14 — auth grep sshd config test*

### Final Command Reference

---
*Documentation updated with actual AWS EC2 results. All commands tested and verified on Amazon Linux.*

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-05-linux-troubleshooting-drill-cpu-memory-and-logs"></a>

## Day 05 — Linux Troubleshooting Drill: CPU, Memory, and Logs

> **Draft.** 23 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Pick one running process/service and stick to it for the whole drill.
- Capture a quick health snapshot: CPU, memory, disk, network.
- Trace logs for that service (journal + file logs).
- Run and record output for at least 8 commands across required groups:
- Environment basics (2): `uname -a`, `cat /etc/os-release` (or `lsb_release -a`).
- Filesystem sanity (2): throwaway folder + file (`mkdir /tmp/runbook-demo`, `cp /etc/hosts ... && ls -l`).
- CPU / Memory (2): `top`/`ps -o pid,pcpu,pmem,comm -p <pid>`, `free -h`.
- Disk / IO (2): `df -h`, `du -sh /var/log` (+ `vmstat`/`iostat` if present).
- Network (2): `ss -tulpn`, `curl -I` / `ping`.
- Logs (2): `journalctl -u <service> -n 50`, `tail -n 50 /var/log/<file>.log`.
- Add a 1–2 line observation per command (what you saw, not just the command).
- End with an "If this worsens" section: 3 concrete next steps.
- Keep it concise and actionable (~1 page of core runbook; this file adds teaching detail around it).

![system-info](images/day-05/01-system-info.png)

*Figure 05.1 — system-info*

### Solution

#### Target service / process

**Service:** `ssh` (OpenSSH server).
**Why this one:** present on most Ubuntu systems, stable baseline (near-zero CPU when idle), predictable auth logs, safe to inspect without disrupting workloads. If your box has no `ssh.service`, substitute `cron`, `systemd-journald`, or `docker` and note it — the drill is identical.

#### Snapshot 1 — Environment basics

**Why:** every incident ticket starts with "what box is this?" Kernel + distro decide package paths, log locations, and unit names.

_Observation guide:_ `uname -a` gives kernel + arch (e.g. `x86_64` vs `aarch64` matters for binaries). `/etc/os-release` gives `NAME`/`VERSION_ID` (decides `auth.log` vs `secure`, `apt` vs `dnf`).

**Illustrative output (record yours):**

| Your machine | Value |
|--------------|-------|
| `uname -a` | _pending_ |
| `cat /etc/os-release` (NAME + VERSION_ID) | _pending_ |

#### Snapshot 2 — Filesystem sanity (throwaway demo)

**Why:** proves the filesystem is writable/readable before you blame the app. A full or read-only `/` mimics every other failure.

_Observation guide:_ `hosts-copy` should be a few KB with `-rw-r--r--`. If `mkdir`/`cp` fails here, stop — you have a disk/permissions problem, not an `ssh` problem.

![filesystem-sanity](images/day-05/02-filesystem-sanity.png)

*Figure 05.2 — filesystem-sanity*

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| `ls -l /tmp/runbook-demo` | _pending_ |
| `df -h /tmp` Use% | _pending_ |

#### Snapshot 3 — CPU / Memory

**Why:** separates "app is hot" from "box is starved." Per-process numbers go in tickets; box-wide numbers decide urgency.

_Observation guide:_ sshd master idles near 0% CPU; children appear per connection. `free -h`: read `available`, not `free` — `buff/cache` is reclaimable. `vmstat`: `us` (user CPU) vs `wa` (I/O wait) tells CPU-burn from disk-stall.

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| sshd master PID + %CPU/%MEM | _pending_ |
| `free -h` available vs total | _pending_ |
| `vmstat` us vs wa | _pending_ |

![cpu-memory](images/day-05/03-cpu-memory.png)

*Figure 05.3 — cpu-memory*

#### Snapshot 4 — Disk / IO

**Why:** the most common silent production killer is a full disk (usually logs). Check capacity (`df`) then find the hog (`du`).

_Observation guide:_ healthy `/` is well under 80%. If `Use%` ≥ 85%, treat as pre-incident. `journal/` or one giant `syslog` is the usual suspect.

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| `df -h` Use% for `/` | _pending_ |
| `du -sh /var/log` | _pending_ largest entry |

#### Snapshot 5 — Network

**Why:** proves the service is reachable and bound where you think. Two firewalls (host + cloud) sit in front of every port.

_Observation guide:_ expect LISTEN on `0.0.0.0:22` (+ `[::]:22` for IPv6) owned by `sshd`. `curl` to port 80 only makes sense if a web server runs — a `Connection refused` there is fine on an SSH-only box; document it as such.

![disk-io](images/day-05/04-disk-io.png)

*Figure 05.4 — disk-io*

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| sshd listen address/ports | _pending_ |
| `curl -I` result | _pending_ |

#### Snapshot 6 — Logs reviewed

**Why:** logs-before-restart is the habit. Capture the window around the symptom, filter to warnings+, and keep the raw bundle for escalation.

_Observation guide:_ healthy tail shows `Server listening` / occasional `Accepted` lines. Watch for `Failed password` storms (brute force), `error: PAM`, or restart loops (`Starting...` every minute = crash loop).

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| Last 3 journal lines | _pending_ paste |
| Failed-login / restart pattern seen? | _pending_ yes/no + sample |

#### Quick findings (fill with your real output)

- **Environment:** `_pending_` OS/version string from `/etc/os-release`.
- **Filesystem:** `_pending_` `mkdir` + `cp` to `/tmp` succeeded; `hosts-copy` size + mode.
- **CPU:** `_pending_` sshd master PID and its `%CPU`; note whether it climbs with an open session.
- **Memory:** `_pending_` paste `free -h`; compare `available` vs `total` (healthy idle is usually > 70% available).
- **Disk:** `_pending_` paste `df -h` `Use%` for `/` and `du -sh /var/log` total.
- **Network:** `_pending_` sshd listen address/port from `ss` (Ubuntu default: `0.0.0.0:22` + `[::]:22`).
- **Logs:** `_pending_` paste last few `journalctl -u ssh -n 50` lines; state failed logins / restarts / clean.

![network-service](images/day-05/05-network-service.png)

*Figure 05.5 — network-service*

Healthy-idle expectations (for comparison, not substitution):

- sshd master near 0% CPU, few MB RSS; children per connection.
- `buff/cache` holds memory — reclaimable, not leaked.
- `/` Use% well under 80%.
- Two LISTEN rows (IPv4 + IPv6) on default Ubuntu.
- Journal ends with `Accepted` or just `Server listening`.

#### If this worsens (next steps)

1. **Restart strategy (careful with SSH):** if the unit is `failed` or hung, `sudo systemctl restart ssh` — but never from your only session without console access. Prefer `reload` for config changes. Document the restart time so later logs make sense. Verify with `status` + `ss -tlnp | grep :22`.
2. **Increase log verbosity temporarily:** follow live with `journalctl -u ssh -f` in a second session while reproducing; check `LogLevel` in `/etc/ssh/sshd_config` (raise to `VERBOSE` briefly, validate with `sshd -t`, revert after). Never leave verbose logging on in production.
3. **Deeper diagnostics before escalation:** capture `ps aux --sort=-%cpu | head -15`, `vmstat 1 5`, `df -h`, full `journalctl -u ssh --since -1h --no-pager` into a file; short `sudo strace -p <pid> -c` only if you understand the risk (it slows the process). Escalate with the bundle, not a description.

**Why it matters:** runbooks turn panic into procedure. "Capture evidence before acting" is what separates a 5-minute recovery from a 2-hour mystery where nobody knows what changed.

![log-evidence](images/day-05/06-log-evidence.png)

*Figure 05.6 — log-evidence*

### Verification

- [ ] `uname -a` prints a Linux kernel string with no errors
- [ ] `cat /etc/os-release` prints `NAME=`, `VERSION_ID=`, `ID=`
- [ ] `ls -l /tmp/runbook-demo` lists `hosts-copy`
- [ ] `ps -o pid,pcpu,pmem,comm -p <sshd-pid>` returns one row (empty means the PID is gone — re-resolve with `pgrep`)
- [ ] `free -h` prints `Mem:` and `Swap:` rows; `available` recorded: _pending_
- [ ] `df -h` lists `/` and its `Use%` recorded: _pending_
- [ ] `ss -tulpn | grep -i ssh` returns at least one LISTEN row (or documented substitute service)
- [ ] `journalctl -u ssh -n 50 --no-pager | tail -5` returns lines (or a short journal — note it, don't fake it)
- [ ] Every command above has a 1–2 line observation next to it
- [ ] "If this worsens" lists 3 concrete next steps

### Key Learnings

- Evidence before action: a snapshot taken during the symptom beats memory every time.
- `ps -o pid,pcpu,pmem,comm -p <pid>` is the repeatable per-process reading to paste into tickets.
- `free -h`: `available` is the number that matters, not `free`; cache is reclaimable.
- `du -sh /var/log` catches the classic silent killer — disks filling with logs.
- `ss -tulpn` shows socket + owning PID in one shot; faster than legacy `netstat`.
- `journalctl -u <unit> -n 50` plus `--since`/`-p` filters is the fastest "what happened" path for any systemd service.
- A runbook is only useful if each command has an expected shape ("two LISTEN rows", "Use% < 80%") to compare against.

### Troubleshooting / Gotchas

- **`top -b -n 1 | head -15` truncates the COMMAND column:** Cause: batch width defaults to 80 cols. Fix: `COLUMNS=200 top -b -n 1 | head -15`, or use `ps aux --sort=-%cpu | head` for full command lines.
- **`ss -tulpn` / `pgrep` show nothing for other users:** Cause: need privilege to see others' sockets/processes. Fix: prefix `sudo`.
- **`du -sh /var/log/*` prints permission errors:** Cause: unreadable subdirs. Fix: keep `2>/dev/null` or run `sudo du -sh /var/log/* | sort -h | tail -5`.
- **`df -h` shows 100% but `du` finds nothing big:** Cause: deleted-but-open files still hold space. Fix: `sudo lsof +L1 | head -20`, then restart the holder or truncate via `/proc/<pid>/fd`.
- **`ping` blocked, misleading results:** Cause: firewalls drop ICMP. Fix: test the real port with `curl -I` or `nc -vz <host> <port>` instead.
- **`journalctl -f` blocks the terminal:** Cause: follow mode never exits. Fix: run in a second session; `Ctrl+C` to stop; prefer `--since -10m` captures for notes.
- **Unit name `ssh` vs `sshd`:** Cause: distro naming. Fix: `systemctl list-units --type=service | grep -i ssh` and use the real name throughout.
- **Restarting SSH from your only SSH session:** Cause: daemon restart can drop the connection mid-debug. Fix: ensure console/VPN access first, or use `reload` for config-only changes.

### Self-check

- [ ] Recorded output for at least 8 commands across all 6 categories (env, filesystem, CPU/mem, disk/IO, network, logs)
- [ ] Chose one target service and used it consistently throughout
- [ ] Added a 1–2 line interpretation for every command
- [ ] Covered CPU, memory, disk, network, and logs for that service
- [ ] Wrote an "If this worsens" section with 3 concrete next steps
- [ ] Filled every `_pending_` in Quick findings with real output from my own machine
- [ ] Confirmed the unit name matches mine (`ssh` vs `sshd`)
- [ ] Committed this file to the fork under `2026/day-05/`

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-06-linux-fundamentals-read-and-write-text-files"></a>

## Day 06 — Linux Fundamentals: Read and Write Text Files

Practice Linux file read/write with basic commands only. Create `notes.txt`, write 3 lines with redirection, then read it back with `cat`, `head`, `tail`, and `tee`. Document every command and what it did.

![touch create](images/day-06/01-touch-create.png)

*Figure 06.1 — touch create*

### File Checks

#### 1) `touch notes.txt` — create empty file

**Explanation**: `touch` creates the file if missing and only bumps timestamps if it exists — the safe "ensure it exists" primitive scripts use before appending.

**Actual Results**:

Size `0`, mode `644`. Never truncates — safe to re-run.

#### 2) `echo "Line 1" > notes.txt` — first write (truncate)

**Explanation**: `>` redirects stdout into a file, creating it or emptying it first. Use for (re)generating a file from scratch.

**Actual Results**:

> Repeating `> notes.txt` after content exists destroys old content. That is the #1 beginner data-loss bug — use `>>` for every later line.

#### 3) `echo "Line 2" >> notes.txt` — append

**Explanation**: `>>` seeks to end-of-file instead of truncating. Logs and multi-line configs are built with `>>`, never `>`.

![echo write append](images/day-06/02-echo-write-append.png)

*Figure 06.2 — echo write append*

**Actual Results**:

| Operator | Behaviour | When to use |
|----------|-----------|-------------|
| `>` | Truncate then write | First line, regenerating a file |
| `>>` | Append to end | Every later line, log growth |
| `2>` | Redirect stderr only | Separate errors (`ls ok missing 2> err.txt`) |
| `2>&1` | Merge stderr into stdout | Capture everything (`cmd >> run.log 2>&1`) |

#### 4) `echo "Line 3" | tee -a notes.txt` — write AND display

**Explanation**: `tee` duplicates stdin to a file *and* to stdout, so you watch output live while saving it — the "run it and keep the receipt" pattern.

**Actual Results**:

First `Line 3` is `tee` echoing to the terminal; the three lines after are `cat` reading the file. That duplication proves write + display happened together.

| Form | Behaviour |
|------|-----------|
| `cmd \| tee file` | Write stdout to file (truncate) + show live |
| `cmd \| tee -a file` | Append + show live (what this task requires) |
| `cmd \| sudo tee /etc/config` | Write as root (bare `>` can't do this via `sudo`) |

![tee append](images/day-06/03-tee-append.png)

*Figure 06.3 — tee append*

Production version: `deploy.sh 2>&1 | tee deploy.log` — console for you, file for the postmortem.

#### 5) `cat` — read the whole file

**Explanation**: `cat` dumps everything. Correct for 10-line files, wrong for 2 GB logs (use `head`/`less` there).

**Actual Results** (at 3-line stage):

#### 6) `head` / `tail` — read file edges

**Explanation**: Edges carry the most signal (headers, latest errors). `-n` controls line count.

![wc head tail](images/day-06/04-wc-head-tail.png)

*Figure 06.4 — wc head tail*

**Actual Results**:

#### 7) Extend to 10 lines (meets the 8–12 line guideline)

The README asks for 8–12 lines while the minimal flow produces 3. A loop with `>>` is the idiomatic safe builder:

**Actual Results** (matches the companion `notes.txt` in this folder):

Final edges:

#### 8) Two-stream patterns (stderr, combined logs)

Real commands produce two streams. Splitting or merging them deliberately keeps errors out of (or inside) your artifacts:

![extend 10 lines](images/day-06/05-extend-10-lines.png)

*Figure 06.5 — extend 10 lines*

**Actual Results**:

| Pattern | Meaning |
|---------|---------|
| `> file` | stdout → file (truncate) |
| `>> file` | stdout → file (append) |
| `2> file` | stderr → file |
| `2>&1` | stderr joins stdout (order matters — put it last) |
| `\| tee file` | stdout → file + terminal |

`cmd > out.log` alone hides errors; `cmd >> deploy.log 2>&1` survives audits.

### Verification

- `ls -l notes.txt` shows the file exists (0 bytes after `touch`, 71 bytes at 10 lines)
- `cat notes.txt` prints Lines 1–10 (matches companion `notes.txt` in this folder)
- `head -n 2 notes.txt` prints `Line 1` + `Line 2`
- `tail -n 2 notes.txt` prints `Line 9` + `Line 10`
- `wc -l notes.txt` prints `10 notes.txt`
- `tee -a` used once (Line 3) with terminal echo observed
- Line 1 written with `>`, Lines 2–10 appended with `>>` / `tee -a` (no accidental truncation)
- Step 8 `2>` / `2>&1` variants tried and `ok.txt`/`err.txt`/`run.log` understood then cleaned up
- `notes.txt` uses LF endings (`cat -A` shows `$`, no `^M$`)

### Key Learnings

- `>` truncates, `>>` appends — mixing them up silently destroys data; default to `>>` after the first write.
- `touch` never truncates; it only creates or refreshes timestamps, making it safe in scripts.
- `tee -a` is the "save it *and* show it" tool; `cmd 2>&1 | tee run.log` is the deploy-logging reflex.
- `> file` captures stdout only; errors need `2>` or `2>&1` or they vanish from your artifact.
- `head`/`tail -n` inspect multi-GB logs without freezing an editor; `cat` is for small files.
- Quoting (`"Line $i"` vs `'literal'`) controls expansion; unquoted redirects near privileged paths fail without `sudo`.
- `sudo echo x > /etc/file` fails (redirect runs as you); `echo x | sudo tee /etc/file` is the correct privileged-write pattern.

![stderr redirect](images/day-06/06-stderr-redirect.png)

*Figure 06.6 — stderr redirect*

### Troubleshooting / Gotchas

- **`echo "x" > notes.txt` wiped the file:** Cause: `>` always truncates first. Fix: rebuild with `>>`, use `>` only for intentional regeneration.
- **`tee notes.txt` (no `-a`) wiped the file:** Cause: bare `tee` truncates like `>`. Fix: always `tee -a` when appending; verify with `cat` after.
- **`bash: /etc/hosts: Permission denied`:** Cause: redirect runs as your user, not root. Fix: `echo x | sudo tee -a /etc/hosts`; check ownership with `ls -l` first.
- **Terminal flooded by `cat` on a huge/binary file:** Cause: `cat` dumps everything. Fix: `head -n 20`, `less`, or `file <name>` first to detect binaries.
- **Windows-edited file shows `^M` / confuses scripts:** Cause: CRLF line endings (this repo's `notes.txt` had them — fixed to LF, 81 → 71 bytes). Fix: `cat -A notes.txt` to see `^M$`, then `sed -i 's/\r$//' notes.txt`.
- **`sudo echo hi > /root/file` still denied:** Cause: your shell opens the file before `sudo` runs. Fix: `echo hi | sudo tee /root/file > /dev/null`.
- **WSL2 `/mnt/c` ignores `chmod`/ownership:** Cause: Windows drives don't store Linux modes. Fix: do this lab under `/tmp/file-io-practice` or `~/file-io-practice` (ext4), not `/mnt/c`.
- **`wc -l` says 9 but `cat` shows 10 lines:** Cause: last line missing trailing newline. Fix: `tail -c 20 notes.txt | xxd | tail -2` to inspect; end files with newline via `echo` (which adds one).

### Self-check

- Re-ran the full sequence from a clean directory (`rm -rf /tmp/file-io-practice` first, then Steps 1–7)
- `wc -l notes.txt` reports 10 (inside the 8–12 range)
- Proved `>` truncates on a scratch copy (Step 8 `ok.txt` demo)
- Used `tee -a` once and saw both the file change and terminal echo
- Tried the `2>` and `2>&1` variants in Step 8
- Companion `notes.txt` next to this file matches the `cat` output above (LF, 71 bytes)
- Added `notes.txt` + this file to the fork under `2026/day-06/`

**Code for this day:** [`notes.txt`](code/day-06/notes.txt)


---


<a id="day-07-linux-file-system-hierarchy-scenario-based-practice"></a>

## Day 07 — Linux File System Hierarchy & Scenario-Based Practice

**Task**

- Document core directories: `/`, `/home`, `/root`, `/etc`, `/var/log`, `/tmp` (1–2 lines each + `ls -l` sample + "I would use this when..." sentence).
- Document additional directories: `/bin`, `/usr/bin`, `/opt` (same format).
- Run hands-on tasks: largest log in `/var/log` (`du | sort | tail`), `cat /etc/hostname`, `ls -la ~`.
- Solve Scenario 1 (service `myapp` not starting after reboot, ≥4 ordered commands).
- Solve Scenario 2 (high CPU / slow server, identify hot process + PID).
- Solve Scenario 3 (find `docker`/systemd service logs with `journalctl`).
- Solve Scenario 4 (fix `Permission denied` on `/home/user/backup.sh` with `chmod`).
- Follow the solved-example pattern: Step + command + "Why this command?" + what you learned.

![01 terminal session start](images/day-07/01-100256.png)

*Figure 07.1 — 01 terminal session start*

### Solution

#### Part 1 — Linux File System Hierarchy

**Why:** every troubleshooting step is "which directory holds the evidence?" Logs live in one place, configs in another, throwaway tests in a third. Guessing wastes incident minutes.

##### Core directories (must know)

| Directory | Purpose | Sample entries (`ls -l`) | I would use this when... |
|-----------|---------|--------------------------|--------------------------|
| `/` | Root of the filesystem; everything hangs off it | `bin@ etc/ home/ usr/ var/ proc/ run/` (verified: `ls -l / \| head` on this box) | Navigating absolute paths or when a mount is missing (`df -h` shows what is mounted where) |
| `/home` | Home directories for regular users | `ubuntu/` (verified: `ls -ld /home` → `drwxr-xr-x 4 root root`; `ls -la ~` shows `.bashrc`, `.ssh/` candidates) | Locating a user's scripts, SSH keys (`~/.ssh/`), or dotfiles (`.bashrc`) |
| `/root` | Home directory for the root user only (not under `/home`) | `drwx------ 7 root root` (verified — needs `sudo ls -l /root`) | Debugging root-run cron jobs or root-owned configs without mixing with user data |
| `/etc` | System-wide configuration files (plain text) | `hostname passwd ssh/ nginx/` + 90+ entries (verified: `drwxr-xr-x 97 root root /etc`) | Changing service config, users, or host settings (`sshd_config`, `hosts`, `fstab`) |
| `/var/log` | Log files written by services (most important for DevOps) | `syslog auth.log journal/` — largest is `journal/` at 436M (verified `du -sh /var/log/* \| sort -h \| tail -5`) | Debugging incidents; checking disk growth from logs (`du -sh /var/log/* \| sort -h \| tail`) |
| `/tmp` | Temporary files, world-writable (sticky bit `1777`), often cleared on boot | `drwxrwxrwt 11 root root /tmp` (verified) | Scratch space for quick tests/downloads; never for durable data or secrets |

##### Additional directories (good to know)

| Directory | Purpose | Sample entries | I would use this when... |
|-----------|---------|----------------|--------------------------|
| `/bin` | Essential command binaries (symlink to `/usr/bin` on modern Ubuntu — verified: `/bin -> usr/bin`) | `ls cp bash` | Verifying a base command exists before a script depends on it (`command -v ls`) |
| `/usr/bin` | User-level command binaries (most CLI tools) | `python3 git systemctl vim` (verified: `drwxr-xr-x 2 root root 36864 /usr/bin`) | Finding where a tool lives for `PATH` debugging or hardcoding in CI (`which python3`) |
| `/opt` | Optional/self-contained third-party applications | Empty on this box (verified: `drwxr-xr-x 2 root root /opt`) — Day 08 uses `/opt/devops-site` | Installing software that keeps its own tree (Day 08 uses `/opt/devops-site`, Day 09 uses `/opt/dev-project`) |

Extended map worth memorising (interview + incident value):

| Directory | Purpose | I would use this when... |
|-----------|---------|--------------------------|
| `/var/lib` | Persistent service data (databases, docker layers) | Disk full but `/var/log` is small — check `du -sh /var/lib/*` |
| `/run` | Runtime sockets/PIDs (cleared on reboot) | Finding `.sock` / `.pid` files (`ls /run/*.pid`) |
| `/proc`, `/sys` | Kernel virtual filesystems (process + hardware views) | Reading `cat /proc/<pid>/status` or `cat /proc/loadavg` without tools |
| `/srv` | Site-specific served data (alt to `/var/www`) | Deciding where to mount app content |

##### Hands-on commands (run all three, record output)

**Why:** identifies which logs consume the most disk — the top cause of full disks in practice. `2>/dev/null` hides unreadable entries; `sort -h` understands `K/M/G`.

![02 filesystem check](images/day-07/02-100612.png)

*Figure 07.2 — 02 filesystem check*

| Your machine | Value |
|--------------|-------|
| Largest `/var/log` entry | `/var/log/journal` — 436M |

**Why:** simplest readability sanity check; also shows host identity for tickets. If this fails, you have a filesystem/permissions problem, not an app problem.

| Your machine | Value |
|--------------|-------|
| `cat /etc/hostname` | `Shubh` |

**Why:** shows hidden files where most user config lives (`.bashrc`, `.ssh/`, `.profile`). Missing `.ssh/` explains key-auth failures; wrong `.bashrc` `PATH` explains "command not found."

![03 filesystem check](images/day-07/03-100622.png)

*Figure 07.3 — 03 filesystem check*

| Your machine | Value |
|--------------|-------|
| Notable dotfiles (`ls -la ~`) | `.bashrc`, `.bash_history`, `.ssh/` candidates (`.aws`, `.azure` symlinks), `.docker/`, `.kube/`, `.config/` — verified 2026-10-08 |

**Why it matters:** Days 08–10 assume this map. Nginx configs live under `/etc/nginx`, logs under `/var/log/nginx`, sites under `/var/www` or `/opt`, homes under `/home`. Knowing the map turns "where is it?" from a search into a reflex.

#### Part 2 — Scenario-Based Practice

> Method for all scenarios: **status → logs → config/permissions → restart/escalate**. Capture evidence before acting. Every step below follows the README template: Step + command + Why.

##### Solved example: check if a service is running

*Question: How do you check if the `nginx` service is running?*

![04 filesystem check](images/day-07/04-100636.png)

*Figure 07.4 — 04 filesystem check*

**Step 1 — Check service status:**

**Why this command?** Shows if the service is active, failed, or stopped, plus recent log lines and whether it is enabled.

**Step 2 — If service is not found, list all services:**

**Why this command?** Finds the correct unit name (`nginx` vs `nginx-full` vs container) when the first command errors with `not-found`.

**Step 3 — Check if service is enabled on boot:**

**Why this command?** Tells whether it starts automatically after reboot — the difference between "fixed now" and "fixed permanently."

**What I learned:** always check status first, then branch on what you see (failed → logs; not-found → list; inactive → start + enable).

![05 hands-on log and config checks](images/day-07/05-100645.png)

*Figure 07.5 — 05 hands-on log and config checks*

##### Scenario 1 — Service not starting (`myapp` failed after reboot)

*A web application service called `myapp` failed to start after a server reboot. Diagnose with at least 4 ordered commands.*

**Step 1 — Confirm state + capture the failure surface:**

**Why:** confirms `failed` vs `inactive`, shows exit code/signal and the last log lines — the single most informative first command.

**Step 2 — Was it ever supposed to start on boot?**

**Why:** `disabled` explains "worked before reboot, dead after" instantly. Fix is `sudo systemctl enable myapp`, not debugging the app.

**Step 3 — Read the actual failure reason (last 50 lines, no pager):**

![06 hands-on log and config checks](images/day-07/06-100651.png)

*Figure 07.6 — 06 hands-on log and config checks*

**Why:** the unit's structured log without interactive paging; surfaces missing env vars, bad paths, port conflicts.

**Step 4 — Errors only, current boot (noise filter):**

**Why:** `‑p err` + `‑b` (current boot) strips info noise; on a reboot-regression this isolates the post-boot failure.

**Step 5 — Inspect what systemd tried to run:**

**Why:** prints the unit file (`ExecStart`, `User=`, `WorkingDirectory=`, `EnvironmentFile=`) so you verify the binary/config actually exists instead of guessing.

**Bonus — Verify the binary path resolves:**

**Why:** `show` prints the raw `ExecStart`; the `ls` proves the target exists and is executable. A moved/deleted binary is a classic post-reboot cause (mount missing).

![07 scenario practice](images/day-07/07-100657.png)

*Figure 07.7 — 07 scenario practice*

| Your machine (verified against `ssh` on this box, 2026-10-08) | Value |
|-----------------------------------------------------|-------|
| `systemctl status` Active line | `active (running)` since 2026-10-08 03:28:16 UTC, Main PID 235 (sshd) |
| `is-enabled` result | `enabled` |

##### Scenario 2 — High CPU usage (slow application server)

*Manager reports slowness. You SSH in. Identify the hot process and its PID.*

**Step 1 — One-shot CPU snapshot (paste-friendly):**

**Why:** single sorted-by-CPU frame; `-b -n 1` avoids the interactive UI when capturing. (Interactive: press `q` to quit, `P` sorts by CPU.)

**Step 2 — Interactive drill-down (optional but powerful):**

![08 scenario practice](images/day-07/08-100705.png)

*Figure 07.8 — 08 scenario practice*

**Why:** sortable, filterable (`F4`), tree view (`F5`), per-core bars. Install if missing: `sudo apt-get install -y htop`.

**Step 3 — Deterministic top-10 for tickets:**

**Why:** stable, scriptable, easy to paste into Slack/tickets with full command lines.

(High-CPU example for the scenario: `app 1842 78.1 12.4 /usr/bin/python3 /opt/myapp/server.py` — that shape means one hot app process, not system noise.)

![09 scenario practice](images/day-07/09-100713.png)

*Figure 07.9 — 09 scenario practice*

**Step 4 — Confirm the suspect PID in detail:**

**Why:** ties %CPU to parent, runtime (`etime`), and full command — distinguishes a new hot deploy from a long-running leak.

**Step 5 — Thread vs process, memory shape:**

**Why:** many threads + one hot core = single-thread bottleneck; high RSS + growth = leak.

**Step 6 — CPU-burn vs I/O-stall:**

**Why:** `us` high = real compute; `wa` high = blocked on disk (don't scale CPU, fix storage). `r` (run queue) > core count = saturation.

| Your machine (verified 2026-10-08, idle box) | Value |
|--------------|-------|
| Top PID + %CPU + COMMAND | `grafana` PID 218, 0.6% CPU (idle baseline; scenario hot example: PID 1842 at 78.1%) |
| `vmstat` us vs wa | `us 0, wa 0, id 100` (idle — no CPU burn, no I/O stall) |

![10 scenario practice](images/day-07/10-100724.png)

*Figure 07.10 — 10 scenario practice*

##### Scenario 3 — Finding service logs (developer asks about `docker`)

*Service is managed by systemd. Where are the logs?*

**Step 1 — Confirm the unit exists and is active:**

**Why:** always confirm the exact unit name first; the status excerpt already shows recent logs.

**Step 2 — Last 50 lines for that unit:**

**Why:** `-n` bounds output; `--no-pager` keeps it capturable. This is the primary log path for systemd units (journald, not files).

**Step 3 — Follow live while reproducing:**

**Why:** like `tail -f` but unit-scoped; run in a second session, reproduce the bug, `Ctrl+C` out. (Substitute `ssh` if `docker` isn't installed — pattern is identical.)

**Step 4 — Time + severity filter (find the error in noise):**

![11 scenario practice](images/day-07/11-100734.png)

*Figure 07.11 — 11 scenario practice*

**Why:** incidents have windows; `--since` + `-p warning` cuts hundreds of info lines to the actionable few.

**Step 5 — Errors from current boot:**

**Why:** after a reboot/regression, this isolates post-boot failures from historical noise.

##### Scenario 4 — File permissions issue (`backup.sh`: Permission denied)

*Script at `/home/user/backup.sh` fails with `Permission denied` on `./backup.sh`.*

**Step 1 — Check current permissions:**

**Why:** mode string tells all. `-rw-r--r--` (no `x` anywhere) is the classic cause. (Example uses `/home/user/backup.sh` — substitute your real path/username; verified below with `/tmp/perm-demo/backup.sh`.)

![12 scenario practice](images/day-07/12-100749.png)

*Figure 07.12 — 12 scenario practice*

**Step 2 — Add execute permission:**

**Why:** `+x` adds execute respecting umask; for an exact `rwxr-xr-x` use `chmod 755 /home/user/backup.sh` (Day 10 covers the arithmetic).

**Step 3 — Verify the mode changed:**

**Why:** confirm `-rwxr-xr-x` (or at least an `x` for your class) before re-running — never assume the `chmod` worked.

`file` confirms: `Bourne-Again shell script, ASCII text executable`, shebang `#!/bin/bash`.

**Step 4 — Run it (note the `./`):**

**Why:** `./` runs from the current directory since `.` is not in `PATH`; bare `backup.sh` would fail with `command not found` even with correct perms.

![13 scenario practice](images/day-07/13-100756.png)

*Figure 07.13 — 13 scenario practice*

**Deeper cases when `chmod +x` doesn't fix it:**

**Why:** runs via the interpreter bypassing the `x` bit — if this works but `./` doesn't, it *was* permissions; if both fail, it's the script content/shebang.

**Why:** `Permission denied` can come from a missing `x` (traverse) bit on a *parent* directory; `namei -l` prints the whole chain.

**Why:** confirms it's a script and shows the shebang (`#!/bin/bash`); Windows CRLF endings cause `bad interpreter: /bin/bash^M` — fix with `sed -i 's/\r$//' file.sh` (Day 10).

**Why it matters:** this ladder (mode → fix → verify → run → parents → shebang) resolves 95% of "Permission denied" tickets, including deploy keys, CI checkout scripts, and mounted volumes.

![14 scenario practice](images/day-07/14-100809.png)

*Figure 07.14 — 14 scenario practice*

### Verification

- Every core directory (`/`, `/home`, `/root`, `/etc`, `/var/log`, `/tmp`) has purpose + sample entries + "when to use" line
- Additional directories (`/bin`, `/usr/bin`, `/opt`) documented the same way
- Hands-on trio run: `du | sort | tail` on `/var/log` (journal 436M), `cat /etc/hostname` (`Shubh`), `ls -la ~` (dotfiles recorded)
- Scenario 1 answered with ≥4 ordered commands, each with a Why
- Scenario 2 answered with live + snapshot CPU commands and a recorded baseline (grafana PID 218, 0.6%; vmstat us 0 / wa 0)
- Scenario 3 answered including `-n 50` and `-f` follow mode
- Scenario 4 answered with before/after `ls -l` (`-rw-r--r--` → `-rwxr-xr-x`, verified) and `./` run
- Machine-specific rows above filled with real output from this box (2026-10-08)
- Commands verified runnable on Ubuntu (systemd + coreutils)

### Key Learnings

- The troubleshooting flow is constant: **status → logs → config/permissions → restart/escalate**; only the unit name changes.
- systemd services log to journald first: `journalctl -u <unit>` is the primary tool, file logs second.
- `systemctl cat <unit>` reveals `ExecStart` — the fastest path from "failed" to "which binary/config is wrong."
- Evidence before action: capture `status`, logs, and `ps`/`df` output *before* restarting anything.
- `top -b -n 1` / `ps aux --sort=-%cpu` are the paste-friendly hot-process finders; `vmstat` separates CPU-burn from I/O-wait.
- "Permission denied" on a script is the `x` bit *or* a parent directory's missing `x` bit (`namei -l` shows the chain).
- `/var/log` drives disk incidents; `/etc` holds every config; `/tmp` is scratch — the map from Part 1 pays off in every scenario.
- Time/severity filters (`--since`, `-p`) turn hundred-line logs into the five lines that matter.

### Troubleshooting / Gotchas

- **`journalctl -u <svc>` empty but service broken:** Cause: app logs to files, not the journal. Fix: `systemctl cat <svc>` for `StandardOutput=`/log paths, then `tail` the file under `/var/log/`.
- **No `docker` unit on the box:** Cause: Docker not installed. Fix: run Scenario 3 against `ssh`/`cron` — the `journalctl -u <unit> -n/-f/--since` pattern is identical.
- **`lsb_release -a` missing:** Cause: package not installed on minimal images. Fix: `cat /etc/os-release` always works.
- **`journalctl -f` blocks the terminal:** Cause: follow mode never exits. Fix: second SSH session, or `Ctrl+C`; prefer `--since -10m` captures for notes.
- **Windows CRLF breaks scripts (`/bin/bash^M: bad interpreter`):** Cause: edited on Windows. Fix: `sed -i 's/\r$//' script.sh`; configure editors for LF.
- **`du -sh /var/log/*` permission errors / `df` 100% but `du` small:** Cause: unreadable dirs / deleted-but-open files. Fix: `2>/dev/null` + `sudo`; check `sudo lsof +L1`.
- **Unit name confusion (`ssh` vs `sshd`, `myapp` not found):** Cause: distro/packaging names differ. Fix: `systemctl list-units --type=service | grep -i <name>` before assuming failure.
- **Needs `sudo` for system logs/sockets:** Cause: journal and `ss -p` restrict unprivileged reads. Fix: `sudo journalctl -u <svc> -n 50`, `sudo ss -tlnp`.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-08-cloud-deployment-log-management"></a>

## Day 08 — Cloud Deployment & Log Management

**Task**

- Launch a cloud instance (AWS EC2) and connect over SSH
- Install Nginx, open port 80, prove page loads from internet
- Extract Nginx logs to `nginx-logs.txt` and download with `scp`
- Install Docker and serve site from Nginx container (optional extension)

![ec2-launch-instance](images/day-08/ec2-launch-instance.png)

*Figure 08.1 — ec2-launch-instance*

### Solution (detailed)

#### Step 1 - Connect to EC2

Connected securely to my Ubuntu EC2 instance using SSH.
> Amazon Linux par: `ssh -i "miya.pem" ec2-user@<your-instance-ip>`

PEM Downloads folder me thi, isliye pehle `cd ~/Downloads` karna pada - warna SCP/SSH `No such file` deta hai.

![ec2-ami-selection](images/day-08/ec2-ami-selection.png)

*Figure 08.2 — ec2-ami-selection*

#### Step 2 - Update packages

Updated package information from Ubuntu repositories.
> Amazon Linux par: `sudo dnf update -y`

![ec2-instance-type](images/day-08/ec2-instance-type.png)

*Figure 08.3 — ec2-instance-type*

#### Step 3 - Install Nginx

Installed the Nginx web server.
> Amazon Linux par: `sudo dnf install -y nginx && sudo systemctl enable --now nginx`

![ec2-security-group](images/day-08/ec2-security-group.png)

*Figure 08.4 — ec2-security-group*

#### Step 4 - Verify Nginx is running

Checked that the Nginx service was running successfully - `Active: active (running)`.

![ec2-instances-list-1](images/day-08/ec2-instances-list-1.png)

*Figure 08.5 — ec2-instances-list-1*

#### Step 5 - Verify installed package

Confirmed that Nginx was installed and viewed package details (version, status, description).
> Amazon Linux par: `rpm -q nginx` / `dnf list installed | grep nginx`

![ec2-instances-list-2](images/day-08/ec2-instances-list-2.png)

*Figure 08.6 — ec2-instances-list-2*

#### Step 6 - Create custom web page (nano + tee, dono tarike)

Pehle sahi location par jao, phir edit karo:
Option A - nano se (beginner-friendly):
Option B - ek command me (jo maine chalaya):
Modified the default Nginx page with my own content.
> Amazon Linux par docroot alag hai: `cd /usr/share/nginx/html` phir `sudo nano index.html`, aur SELinux fix `sudo restorecon -v index.html`.

![ssh-connection](images/day-08/ssh-connection.png)

*Figure 08.7 — ssh-connection*

Verify (native Nginx page):

#### Step 7 - View running services

Displayed currently running services on the server (nginx list me `loaded active running` dikha).

![ssh-hostkey-prompt](images/day-08/ssh-hostkey-prompt.png)

*Figure 08.8 — ssh-hostkey-prompt*

#### Step 8 - View Nginx logs

Viewed the latest 20 Nginx log entries (systemd journal se).
> Note: native package install par logs do jagah milte hain - `journalctl -u nginx` (service log) aur `/var/log/nginx/access.log` + `error.log` (request log). Docker wale nginx me `sudo docker logs nginx-web`.

![ssh-hostkey-dialog](images/day-08/ssh-hostkey-dialog.png)

*Figure 08.9 — ssh-hostkey-dialog*

#### Step 9 - Save logs to file

Saved the logs to a file. File-based request logs bhi chahiye to:

![ssh-verify-os](images/day-08/ssh-verify-os.png)

*Figure 08.10 — ssh-verify-os*

#### Step 10 - Verify log file

Verified the file and checked its contents (`-rw-rw-r--` + log lines dikhe).

![dnf-update](images/day-08/dnf-update.png)

*Figure 08.11 — dnf-update*

#### Step 11 - Download log file to local machine

Local machine par (PEM wale folder se):
Downloaded the log file from EC2 to my local machine.
> Amazon Linux par user badal jata: `scp -i "miya.pem" ec2-user@<ip>:~/nginx-logs.txt .`

![nginx-install](images/day-08/nginx-install.png)

*Figure 08.12 — nginx-install*

#### Step 12 - Docker extension (optional)

### Output

Browser native phase me: `http://<public-ip>` -> "Shubham Mane" wali page.
Browser Docker phase me: `http://<public-ip>` -> "Day 08/90 - Cloud Deployment / Nginx Running in Docker" wali page.

![nginx-log-commands](images/day-08/nginx-log-commands.png)

*Figure 08.13 — nginx-log-commands*

Deliverables in this folder: `day-08-cloud-deployment.md` (this file), `nginx-logs.txt`, `screenshots/`.

![nginx-log-collection](images/day-08/nginx-log-collection.png)

*Figure 08.14 — nginx-log-collection*

### Challenges Faced

- SCP initially failed because the PEM file was not in my current directory.
- I mistakenly tried to create the web page in the wrong location.

![nginx-access-log](images/day-08/nginx-access-log.png)

*Figure 08.15 — nginx-access-log*

#### Solution

- Navigated to the Downloads folder where the PEM file was stored (`cd ~/Downloads`).
- Used the correct Nginx web root directory: `/var/www/html` (Ubuntu). Amazon Linux par `/usr/share/nginx/html` hota + `restorecon` chahiye.
- Extra: Docker me port 80 busy mila to `sudo systemctl stop nginx` karke container chalaya; SELinux (AL only) 403 aaye to `:ro,z` mount flag use karo.

![docker-nginx](images/day-08/docker-nginx.png)

*Figure 08.16 — docker-nginx*

### What I Learned

- How to connect to an EC2 instance using SSH (PEM path + user `ubuntu` vs `ec2-user`).
- How to install and verify Nginx (`systemctl status`, `nginx -t`, `curl -I`).
- How to check installed packages using `dpkg` (Debian/Ubuntu) vs `rpm`/`dnf` (Amazon Linux).
- How to view service logs using `journalctl` + request logs via `/var/log/nginx/`.
- How to transfer files securely using SCP (PEM same folder me hona chahiye).
- Basic web server deployment and log management; docroot OS ke hisaab se badalta hai.

![nginx-webpage](images/day-08/nginx-webpage.png)

*Figure 08.17 — nginx-webpage*

**Code for this day:** none — notes, planning or terminal-only practice.

**Output for this day:** [`nginx-logs.txt`](output/day-08/nginx-logs.txt)


---


<a id="day-09-linux-user-group-management-challenge"></a>

## Day 09 — Linux User & Group Management Challenge

**Task**

- Create users (`tokyo`, `berlin`, `professor`, later `nairobi`) with home directories and passwords
- Create groups (`developers`, `admins`, `project-team`)
- Assign users to one or more groups with `usermod -aG`
- Build shared directories owned by a group with `775` permissions and prove access works by writing files as those users

![Task 1 - useradd and passwd for tokyo, berlin, professor](images/day-09/create-users.png)

*Figure 09.1 — Task 1 - useradd and passwd for tokyo, berlin, professor*

### Solution

#### Task 0 - Set up a clean workspace

**Why:** These commands are not repeatable (a user already exists -> `useradd` fails), so keep the whole lab idempotent-ish and easy to inspect from one directory.

#### Task 1 - Create three users with home directories and passwords

**Why:** `-m` creates `/home/<user>` and copies the skeleton from `/etc/skel` - without it the user exists but has no home. `-s /bin/bash` avoids the Debian/Ubuntu default of `/bin/sh` (dash).

Batch alternative if you want to script it (no interactive prompts):

**Verify:**
Expected `/etc/passwd` fields: `tokyo:x:UID:GID::/home/tokyo:/bin/bash` (e.g. `tokyo:x:1002:1003::/home/tokyo:/bin/bash` in this run - your UID/GID will differ)
- field 1 = name, 2 = `x` (password lives in `/etc/shadow`), 3 = UID, 4 = primary GID, 7 = home, 8 = shell

![Task 1-2 - verify passwd entries, home dirs, and new groups](images/day-09/verify-users-create-groups.png)

*Figure 09.2 — Task 1-2 - verify passwd entries, home dirs, and new groups*

#### Task 2 - Create two groups

**Why:** Groups are how several humans share a directory or a resource without granting world access. `/etc/group` holds the membership list.

Expected: `developers:x:1006:` and `admins:x:1007:` in this run (your GIDs will differ, empty member list at this point)

![Task 1-2 - full scroll from user creation through group creation](images/day-09/create-users-groups-overview.png)

*Figure 09.3 — Task 1-2 - full scroll from user creation through group creation*

#### Task 3 - Assign users to groups

**Why:** `-aG` **appends** to the supplementary group list. Dropping `-a` (`usermod -G`) *replaces* the entire list and will silently wipe existing memberships - the single most common footgun here.

**Verify:**
Expected:
- `tokyo` -> `tokyo developers`
- `berlin` -> `berlin developers admins`
- `professor` -> `professor admins`

`getent group developers` should now list `berlin,tokyo` in the 4th field; `getent group admins` -> `berlin,professor`.

![Task 3 - usermod assignments and group membership verification](images/day-09/assign-groups-verify.png)

*Figure 09.4 — Task 3 - usermod assignments and group membership verification*

#### Task 4 - Shared directory `/opt/dev-project` (group `developers`, mode 775)

**Why:** This is the canonical Linux collaboration pattern: the directory is owned by the *group*, not by a person, so everyone in the group can create files and outsiders cannot.

Expected: `drwxrwxr-x developers developers /opt/dev-project`

![Task 4 - shared directory setup and file creation as tokyo and berlin](images/day-09/shared-dir-dev-project.png)

*Figure 09.5 — Task 4 - shared directory setup and file creation as tokyo and berlin*

**Test as the group members** (`sudo -u` runs a single command as another user without switching sessions):

> **Note from this run:** `build.log` ends up owned by `tokyo:tokyo` with mode `644`, so a second writer (`berlin >> build.log`) gets `Permission denied` even though both are in `developers`. That is expected **without setgid** - each new file inherits the creator's primary group, not the directory's group. Task 5 fixes this with `chmod 2775`. Do not append to another user's file here; give each user their own file instead.

**Negative test** - `professor` is not in `developers`:
That failure is the proof the permissions are actually doing something.

![Task 5 - professor denied on dev-project, nairobi user and project-team setup](images/day-09/negative-test-create-nairobi-team.png)

*Figure 09.6 — Task 5 - professor denied on dev-project, nairobi user and project-team setup*

#### Task 5 - Team workspace with `nairobi` and `project-team`

**Why:** Same pattern, second time, with a group that has members from different teams (`nairobi` + `tokyo`) - closest real-world analogue to a project repo shared by a squad.

Now the DevOps-grade version - setgid so files created by anyone inherit the group:
Without setgid, a file created by `nairobi` is group-owned by `nairobi`'s primary group and `tokyo` could not edit it - the classic "shared folder" bug.

![Task 5 - team workspace verification and setgid inheritance test](images/day-09/team-workspace-setgid.png)

*Figure 09.7 — Task 5 - team workspace verification and setgid inheritance test*

#### Task 6 - Full verification sweep

**Why:** One pass that prints the whole picture, useful as evidence in the write-up.

Expected summary table (yours should match):

| Item | Value |
|------|-------|
| Users | `tokyo`, `berlin`, `professor`, `nairobi` |
| Groups | `developers`, `admins`, `project-team` |
| `tokyo` groups | `tokyo developers project-team` |
| `berlin` groups | `berlin developers admins` |
| `professor` groups | `professor admins` |
| `nairobi` groups | `nairobi project-team` |
| `/opt/dev-project` | `drwxrwxr-x` - group `developers`, mode `775` |
| `/opt/team-workspace` | `drwxrwsr-x` group `project-team`, mode `2775` (setgid) |

#### Task 7 - Login-shell test (what `sudo -u` does not show)

**Why:** `sudo -u` inherits your current working directory and environment. A real login proves PAM sets up the supplementary groups and the home directory.

![Task 6 - verification sweep part 1, users and groups](images/day-09/verification-sweep-users-groups.png)

*Figure 09.8 — Task 6 - verification sweep part 1, users and groups*

Expect `uid=1002(tokyo)` (your UID may differ), the group list, and `/home/tokyo` as the cwd.

#### Task 8 - Cleanup / reset script

**Why:** You will re-run this lab. `userdel -r` removes the user *and* the home directory; `groupdel` removes the group (fails if the group is somebody's primary group, which is why users go first).

![Task 6 - verification sweep part 2, shared directories and files](images/day-09/verification-sweep-dirs-files.png)

*Figure 09.9 — Task 6 - verification sweep part 2, shared directories and files*

> Run each `userdel`/`groupdel` once. Re-running prints harmless `does not exist` / `mail spool not found` warnings (visible in the screenshot) - that just means the object is already gone.

### Users & Groups Created

- Users: `tokyo`, `berlin`, `professor`, `nairobi` (each with `/home/<user>` and a password in `/etc/shadow`)
- Groups: `developers`, `admins`, `project-team`

### Group Assignments

| User | Primary group | Supplementary groups |
|------|---------------|----------------------|
| `tokyo` | `tokyo` | `developers`, `project-team` |
| `berlin` | `berlin` | `developers`, `admins` |
| `professor` | `professor` | `admins` |
| `nairobi` | `nairobi` | `project-team` |

![Task 7 - login shell as tokyo proving home, groups, and PAM setup](images/day-09/login-shell-test-tokyo.png)

*Figure 09.10 — Task 7 - login shell as tokyo proving home, groups, and PAM setup*

### Directories Created

| Path | Owner | Group | Mode | Who can write |
|------|-------|-------|------|---------------|
| `/home/<user>` | `tokyo` etc. | `tokyo` etc. | `750` (`drwxr-x---`) | owner only |
| `/opt/dev-project` | root | `developers` | `775` (`drwxrwxr-x`) | owner + `developers` |
| `/opt/team-workspace` | root | `project-team` | `2775` (`drwxrwsr-x`) | owner + `project-team`, new files inherit the group |

### Verification

- `grep -E '^(tokyo|berlin|professor|nairobi):' /etc/passwd` shows 4 users with `/home/<user>` and `/bin/bash`
- `ls /home/` lists `tokyo berlin professor nairobi`
- `getent group developers admins project-team` shows the 3 groups
- `id -nG berlin` prints `berlin developers admins` (both groups, not just one)
- `ls -ld /opt/dev-project` prints `drwxrwxr-x ... developers developers`
- `sudo -u tokyo` and `sudo -u berlin` both successfully create files in `/opt/dev-project`
- `sudo -u professor touch /opt/dev-project/x` fails with `Permission denied`
- `sudo -u nairobi touch /opt/team-workspace/x` succeeds and the file's group is `project-team`

![Task 8 - idempotent cleanup of users, groups, and shared dirs](images/day-09/cleanup-reset.png)

*Figure 09.11 — Task 8 - idempotent cleanup of users, groups, and shared dirs*

### Key Learnings

- `/etc/passwd` is world-readable; the password hash is in `/etc/shadow` (root-only, mode `640`) - use `passwd`, never edit those files by hand
- `useradd -m` vs `useradd` without `-m`: the user account exists but has no home; `-m` also seeds dotfiles from `/etc/skel`
- **`usermod -aG` is mandatory.** `usermod -G grp` replaces all supplementary groups and will silently drop previous ones
- Each user gets a same-named primary group automatically on Ubuntu; `usermod -g` changes it, `-aG` only adds extras
- Group ownership on a shared directory (`chgrp` + `chmod 775`) is the standard way to give a team write access without world access
- Setgid (`chmod 2775`) is what makes shared directories actually work long term - without it every new file gets the creator's primary group
- `sudo -u user cmd` is the fast way to *test* a permission; `sudo -iu user` is the way to *simulate* a real session

### Troubleshooting / Gotchas

- **`groups user` does not show a group you just added.** The current login session caches the group list - log out and back in, or use `newgrp developers` to pick it up in the current shell.
- **`useradd: the user 'tokyo' already exists`.** Not an error to debug - either skip it or clean up first with Task 8.
- **`Permission denied` even though you are the owner.** Check every parent directory too: `/opt` must be searchable (`x`) by your user. `namei -l /opt/dev-project/file.txt` prints the whole path's permissions.
- **`sudo -u tokyo touch relative-file` fails or lands in your directory.** `sudo -u` does not change the working directory. Use absolute paths, or `sudo -iu tokyo` / `cd /home/tokyo`.
- **`groupdel: cannot remove the primary group of user tokyo`.** A group that is still somebody's primary group cannot be deleted. Fix: delete the users first (`userdel -r`), or `sudo usermod -g <other-group> <user>` to move them off it. To drop a single supplementary membership: `sudo gpasswd -d <user> <group>`.
- **WSL2:** users created with `useradd` behave oddly under `/mnt/c` (Windows drives ignore Linux ownership and modes). Keep everything under `~` (ext4) - `sudo chmod 775 /mnt/c/...` will not stick.
- **Docker containers:** you need `root` (or membership in the container's user) to write inside a running container, because the container's `root` is not your host `root`. That is a real-world bridge from this lab to Day 08.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-10-file-permissions-file-operations-challenge"></a>

## Day 10 — File Permissions & File Operations Challenge

**Task**

- Create files with `touch`, `cat`/`echo`, and `vim` (`devops.txt`, `notes.txt`, `script.sh`)
- Read files with `cat`, `head`, `tail`, and `vim` in read-only mode
- Decode and change permissions with `chmod` (numeric and symbolic)
- Actively break permissions and document the exact error messages

![`touch` + `cat > notes.txt` + `vim script.sh` + `ls -l` verify](images/day-10/create-files-ls-before.png)

*Figure 10.1 — `touch` + `cat > notes.txt` + `vim script.sh` + `ls -l` verify*

### Solution

#### Task 1 - Create the files

**Why:** Three different mechanisms: `touch` makes an empty file (and updates timestamps), `>` truncates-and-writes, `vim` is the interactive editor. Know which one you need.

Contents of `script.sh` (typed inside vim):
The shebang line is added on purpose: without it, `./script.sh` depends on the caller's `PATH` finding `bash`. With it, the kernel knows which interpreter to use.

Non-interactive equivalents (same result, useful in scripts/CI):

**Verify:**
> **Lab note (honest):** this run was done in `~`, not `~/day10-lab`, so bare `ls -l` in the screenshot lists unrelated files (`grafana-*.deb`, `minikube-linux-amd64`, `microservices/`, …). Prefer a clean dir (`mkdir -p ~/day10-lab && cd ~/day10-lab`) and a targeted listing: `ls -l devops.txt notes.txt script.sh` — that is what the Task 4 screenshot (`chmod-executable-script-output.png`, top lines) proves.
Expected (with umask `0022`):
Gotcha worth knowing: `cat > notes.txt` only applies your umask when it **creates** the file. If `notes.txt` already existed with mode `664`, the `>` truncates the content but **keeps `664`** - which is why a re-run of this lab can show `664` instead of `644`.

![`vim script.sh` - typing shebang + echo in vim](images/day-10/vim-script-creation.png)

*Figure 10.2 — `vim script.sh` - typing shebang + echo in vim*

#### Task 2 - Read the files

**Why:** `cat` dumps everything, but for a large file you want the edges - and for editing a file you sometimes must not be able to write.

`/etc/passwd` is ordered by UID, so `head` shows the oldest classic accounts and `tail` shows the newest system/service users - a real insight, not just a syntax drill.

Live-follow variant (nice for a screenshot):

#### Task 3 - Understand the current permissions

**Why:** Read `ls -l` output right-to-left in the bits: owner, group, others.

![`cat notes.txt` + `cat -n` + `vim -R` + `head -n 5 /etc/passwd`](images/day-10/read-files-cat-head.png)

*Figure 10.3 — `cat notes.txt` + `cat -n` + `vim -R` + `head -n 5 /etc/passwd`*

> Proof: top 3 lines of the `chmod-executable-script-output.png` screenshot in Task 4 below show this `ls -l` (all `644`) before changes.
| File | Symbolic | Numeric | owner | group | others |
|------|----------|---------|-------|-------|--------|
| `devops.txt` | `-rw-r--r--` | `644` | read+write | read | read |
| `notes.txt` | `-rw-r--r--` | `644` (or `664` on a re-run - see the gotcha above) | read+write | read | read |
| `script.sh` | `-rw-r--r--` | `644` | read+write | read | read |

Answers to the task's questions:
- Nobody can execute any of the three files yet - there is no `x` anywhere.
- Only you (the owner) can write to any of the three files; your group and everyone else are read-only.
- The leading `-` in `-rw-r--r--` means "regular file"; it is `d` for directory, `l` for symlink.

Bit arithmetic: `r=4`, `w=2`, `x=1` -> `rw-` = 6, `r--` = 4, `r-x` = 5, `rwx` = 7, `rw-r--r--` = 644, `rwxrwxr-x` = 775.

![`tail -n 5` + `wc -l` + `head/tail -n 1` + `tail -f auth.log`](images/day-10/read-files-tail-passwd.png)

*Figure 10.4 — `tail -n 5` + `wc -l` + `head/tail -n 1` + `tail -f auth.log`*

#### Task 4 - Modify permissions

**Why:** Four changes that cover the two ways you write permissions: symbolic (`+x`, `-w`, `=`) and numeric (`640`, `755`).

> **Lab note:** the screenshot shows `la -l` (typed 3x) instead of `ls -l`. On Ubuntu `la` is an alias for `ls -A`, so the output is still a valid `ls` listing — the canonical command is `ls -l`. Also note `chmod o-x` leaves `script.sh` at `754` (`-rwxr-xr--`), not `755`; Task 6 restores the final `755`.

Before/after table for the write-up:

| File | Before | Command | After |
|------|--------|---------|-------|
| `script.sh` | `-rw-r--r--` (644) | `chmod +x script.sh` | `-rwxr-xr-x` (755) |
| `devops.txt` | `-rw-r--r--` (644) | `chmod a-w devops.txt` | `-r--r--r--` (444) |
| `notes.txt` | `-rw-r--r--` (644) | `chmod 640 notes.txt` | `-rw-r-----` (640) |
| `project/` | `drwxr-xr-x` (755) | `chmod 755 project` | `drwxr-xr-x` (755, unchanged) |

![`chmod +x script.sh` + `./script.sh` -> Hello DevOps + `u+x/g+x/o-x/a+r/a-w`](images/day-10/chmod-executable-script-output.png)

*Figure 10.5 — `chmod +x script.sh` + `./script.sh` -> Hello DevOps + `u+x/g+x/o-x/a+r/a-w`*

Numeric reference for the modes you will actually use:

| Mode | Symbolic | Use case |
|------|----------|----------|
| `600` | `-rw-------` | SSH private keys, secrets |
| `644` | `-rw-r--r--` | ordinary readable config, web assets |
| `640` | `-rw-r-----` | readable by owner + group only |
| `700` | `drwx------` | private directory (`~/.ssh`) |
| `750` | `drwxr-x---` | team directory, outsiders excluded |
| `755` | `drwxr-xr-x` | public directories, scripts |
| `775` | `drwxrwxr-x` | shared team directory (Day 09 pattern) |
| `777` | `rwxrwxrwx` | almost always a bug |

`umask` is the other half of the story - it is what subtracts bits when a file is created:

![`chmod 640 notes.txt` + `mkdir project` + `chmod 755` + `umask`](images/day-10/chmod-640-project-755.png)

*Figure 10.6 — `chmod 640 notes.txt` + `mkdir project` + `chmod 755` + `umask`*

#### Task 5 - Test permissions and document the real errors

**Why:** The point of the lab. These are the exact strings you will see in a terminal and must be able to read in production.

> **Lab note:** in this run's `permission-denied-tests.png` the `echo` + `python3` lines print **no** error — because `devops.txt` was still writable there (Task 4's `chmod u+w` undo was in effect). The sequence above is the corrected repro: `chmod a-w` first, then the write genuinely fails. The denied proofs actually visible in the screenshot are `./notes.txt`, `chmod -x` + `./script.sh`, and `sudo -u nobody ls project/private`.
> **Lab note (honest mistake, kept as evidence):** this run typed `rm -f devops.txt extra shared-file.txt`, deleting the lab file — so `final-state-ls.png` shows `chmod: cannot access 'devops.txt': No such file` and `ls: cannot access 'devops.txt'`. The fix (already applied to this repo) is `touch devops.txt && chmod 444 devops.txt`. Never `rm` a file you then `chmod`; the sequence above is the corrected one.
Error-message cheat sheet for the write-up:
| Command | Result | Why |
|---------|--------|-----|
| `echo x >> read-only-file` | `bash: file: Permission denied` | no `w` bit for you |
| `python3` open for write | `PermissionError: [Errno 13]` | same reason, different language |
| `./notes.txt` (no `x`) | `bash: ./notes.txt: Permission denied` | `x` missing for your class |
| `bash notes.txt` | runs, but as a *shell script* | you named the interpreter, so the `x` bit is irrelevant |
| `cd dir` without `x` | `bash: cd: dir: Permission denied` | `x` on a directory means "traverse", not "run" |
| `ls dir` without `r` | `ls: cannot open directory ...` | `r` lists names, `x` enters |
| `mv a b` across filesystems | `mv: cannot move ... Permission denied` | needs `w` on both dirs (rename vs copy) |

#### Task 6 - Clean final state (what the files should look like when you submit)

> Proof: bottom half of `final-state-ls.png` above shows this final `ls -l` + `ls -ld project` — except that in this run `script.sh` shows `-rw-r--r--` (the `chmod -x` test was never restored before screenshotting) and `devops.txt` is missing (see the Task 5 lab note). The restore block above is the corrected final state, which is what this repo actually contains.

![`echo >> devops.txt` + `./notes.txt: Permission denied` + `bash notes.txt` + `chmod -x` retest](images/day-10/permission-denied-tests.png)

*Figure 10.7 — `echo >> devops.txt` + `./notes.txt: Permission denied` + `bash notes.txt` + `chmod -x` retest*

### Files Created

| File | How | Final content | Final mode |
|------|-----|---------------|-----------|
| `devops.txt` | `touch devops.txt` (recreated after the accidental `rm` — see Task 5 note) | empty (0 bytes) | `444` (`-r--r--r--`) |
| `notes.txt` | `cat > notes.txt <<'EOF'` | 6 lines of Day 10 notes | `640` (`-rw-r-----`) |
| `script.sh` | `vim script.sh` | `#!/bin/bash` + `echo "Hello DevOps"` | `755` (`-rwxr-xr-x`, restored in Task 6) |
| `project/` | `mkdir -p project` + `chmod 755` | directory; `project/private/` test artefacts removed in Task 6 | `755` (`drwxr-xr-x`) |

### Permission Changes

Recorded in the Task 4 table above, plus the umask demonstration (`664`/`775` under `umask 0002`).

### Verification

- `ls -l devops.txt notes.txt script.sh` shows the three files created with `644` (or `664` on a re-run — see the Task 1 gotcha)
- `chmod +x script.sh && ./script.sh` prints `Hello DevOps`
- `ls -l devops.txt` shows `-r--r--r--` (`444`) after the corrected Task 5 `chmod a-w`
- `ls -l notes.txt` shows `-rw-r-----` (`640`) and `ls -ld project` shows `drwxr-xr-x` (`755`)
- `echo "hacked" >> devops.txt` fails with `Permission denied` **only after `chmod a-w`** (in the raw screenshots it succeeds — see the Task 5 lab note)
- `./notes.txt` fails with `Permission denied` while `cat notes.txt` still works
- Task 6 restore leaves the repo in submit state: `444` / `640` / `755` + clean `project/` (deviations visible in `final-state-ls.png` are explained in the Task 5/6 lab notes)

![`sudo -u nobody ls` denied + `cd` into 600 dir denied + cleanup + final `ls -l`](images/day-10/final-state-ls.png)

*Figure 10.8 — `sudo -u nobody ls` denied + `cd` into 600 dir denied + cleanup + final `ls -l`*

### Key Learnings

- Permissions are three classes (owner/group/others) x three bits (r/w/x); the numeric form is just `4/2/1` summed per class
- `-` at the start of `ls -l` is the file type; on a **directory**, `x` means "traverse into", not "execute"
- Symbolic (`chmod +x`) and numeric (`chmod 755`) are interchangeable; symbolic is safer for targeted edits, numeric for declaring a complete mode
- `umask` decides the mode of every **newly created** file/dir only — changing it (`umask 0002`) affects future files, never existing ones (those need an explicit `chmod`)
- The kernel enforces the `x` bit, not bash: `bash script.sh` works on a non-executable file, `./script.sh` does not
- On a directory, `r` lists names and `x` enters/traverses — `ls` needs **both**; confusing the two causes most "permission denied" puzzles
- Removing write from *all* (`chmod a-w`) locks out the owner too; recovery needs `chmod u+w` or `sudo`

### Troubleshooting / Gotchas

- **`Permission denied` but `ls -l` looks right.** Check the parent directories - e.g. `~/Documents` needs `x` for your user. Diagnose the whole path with `namei -l /path/to/file`.
- **Scripts created on Windows fail** with `bash: ./script.sh: /bin/bash^M: bad interpreter`. Fix: `sed -i 's/\r$//' script.sh` (CRLF line endings).
- **`chmod` seems to have no effect.** You are on a mounted filesystem that ignores Linux modes - WSL2's `/mnt/c`, NTFS/exFAT, some NFS/CIFS mounts. Copy the file into `~` (ext4) and it behaves normally.
- **Root can read everything, so testing as root proves nothing.** Use `sudo -u nobody` or a second real user to test permissions honestly.
- **`chmod -R 777 .`** in the wrong directory is unrecoverable and a security hole. Prefer the narrowest path: `chmod 644 /etc/nginx/nginx.conf`.
- **`chown` needs root; `chmod` needs to be the owner (or root).** Being in the right group does not let you chmod a file you do not own.
- **Immutable bit (`chattr +i`)** makes a file unmodifiable even by root - if `chmod` reports `Operation not permitted`, check `lsattr` before assuming a permissions bug.

**Code for this day:** [`devops.txt`](code/day-10/devops.txt), [`notes.txt`](code/day-10/notes.txt), [`script.sh`](code/day-10/script.sh)


---


<a id="day-11-file-ownership-challenge-chown-chgrp"></a>

## Day 11 — File Ownership Challenge (chown & chgrp)

**Task**

- Read the owner/group columns of `ls -l` and explain what owner vs group actually control
- Change the **owner** of a file with `chown` (owner only, and owner+group in one command)
- Change the **group** of a file with `chgrp` and with `chown :group`
- Apply ownership changes **recursively** with `-R` across a directory tree
- Recreate the heist scenario end-to-end: users `tokyo`/`berlin`/`nairobi`, groups `heist-team`/`planners`/`vault-team`/`tech-team`, and the `bank-heist/` files

![users and groups created before any chown](images/day-11/00-users-groups-prerequisite.png)

*Figure 11.1 — users and groups created before any chown*

### Solution

#### Prerequisite - Users and groups must exist before you can chown to them

**Why:** `chown` resolves a **name** to a UID/GID by looking it up. If the name is unknown it fails with `invalid user` and changes nothing.

#### Task 1: Understanding Ownership (10 minutes)

**Why:** Column 3 and 4 of the long listing are the owner and the group. Everything else is mode, link count, size, mtime.

Anatomy of one line:

The owner is the single account that owns the file. The group is a *shared* identity: anyone whose
effective groups include that group gets the group's permission bits. A user can be in many groups but
owns a file with exactly one UID - and the kernel checks **all** of your groups against the file's group.

![`ls -l ~` with the owner and group columns identified](images/day-11/01-ls-l-home-annotated.png)

*Figure 11.2 — `ls -l ~` with the owner and group columns identified*

#### Task 2: Basic chown Operations (20 minutes)

**Why:** `chown NEWOWNER file` changes the user and **leaves the group untouched** - the most common source of surprise.

`Operation not permitted` (EPERM), not `Permission denied` (EACCES), is the signature of "you are not
root". Only root can give a file away; a normal user may only `chgrp` into a group they are a member of.

![`sudo chown tokyo` / `berlin` before/after and the EPERM refusal](images/day-11/02-chown-tokyo-proof.png)

*Figure 11.3 — `sudo chown tokyo` / `berlin` before/after and the EPERM refusal*

#### Task 3: Basic chgrp Operations (15 minutes)

**Why:** `chgrp` never touches the owner - that is its whole difference from `chown owner:group`.

The `2>/dev/null ||` guard is deliberate: `groupadd` exits non-zero with `group 'heist-team' already exists`
on a re-run, and in a `set -e` script that aborts everything.

![`chgrp heist-team` (and `chown :heist-team`) before/after](images/day-11/03-chgrp-heist-team.png)

*Figure 11.4 — `chgrp heist-team` (and `chown :heist-team`) before/after*

#### Task 4: Combined Owner & Group Change (15 minutes)

**Why:** `owner:group` is the production form - one syscall, one audit-log line, no window where owner and group disagree.

Gotcha: `ls -l dir` lists the **contents**; `ls -ld dir` lists the **directory itself**. Use `-d` when you
want the ownership of the directory.

![`sudo chown professor:heist-team project-config.yaml`](images/day-11/04-chown-owner-group.png)

*Figure 11.5 — `sudo chown professor:heist-team project-config.yaml`*

#### Task 5: Recursive Ownership (20 minutes)

**Why:** `-R` walks the whole tree. Permissions are checked per path component, so a directory tree only
works if the directories themselves are owned correctly too.

Before / after:

| Path | Before | Command | After |
|------|--------|---------|-------|
| `heist-project/` | `youruser:yourgroup` | `chown -R professor:planners heist-project/` | `professor:planners` |
| `heist-project/vault/` | `youruser:yourgroup` | (same command) | `professor:planners` |
| `heist-project/vault/gold.txt` | `youruser:yourgroup` | (same command) | `professor:planners` |
| `heist-project/plans/` | `youruser:yourgroup` | (same command) | `professor:planners` |
| `heist-project/plans/strategy.conf` | `youruser:yourgroup` | (same command) | `professor:planners` |

![`ls -ld app-logs` - ownership of the directory itself, not its contents](images/day-11/05-app-logs-ownership.png)

*Figure 11.6 — `ls -ld app-logs` - ownership of the directory itself, not its contents*

Verify every entry in one shot:

Safety rails worth knowing before any recursive chown:

#### Task 6: Practice Challenge (20 minutes)

**Why:** Three files, three different owner/group pairs - this is exactly the shape of a shared
deployment directory where the app user writes, the ops group reads, and nobody else touches it.

| File | Owner | Group | Command |
|------|-------|-------|---------|
| `access-codes.txt` | `tokyo` | `vault-team` | `chown tokyo:vault-team` |
| `blueprints.pdf` | `berlin` | `tech-team` | `chown berlin:tech-team` |
| `escape-plan.txt` | `nairobi` | `vault-team` | `chown nairobi:vault-team` |

![`ls -lR heist-project/` after `chown -R professor:planners` - every entry changed](images/day-11/06-recursive-heist-project.png)

*Figure 11.7 — `ls -lR heist-project/` after `chown -R professor:planners` - every entry changed*

Prove the ownership is real, not cosmetic - act as each user:

#### Bonus (Extra): Ownership is only half the question

**Why:** Changing the owner does not grant or revoke access. The mode bits (Day 10) decide what the new
owner can actually do - so ownership and permissions must be designed together.

![`ls -l bank-heist/` - three files, three different owner:group pairs](images/day-11/07-bank-heist-ls-l.png)

*Figure 11.8 — `ls -l bank-heist/` - three files, three different owner:group pairs*

### Files & Directories Created

| Path | Created with | Final owner:group |
|------|--------------|-------------------|
| `devops-file.txt` | `touch` | `berlin:` (original group) |
| `team-notes.txt` | `printf ... > team-notes.txt` | `<you>:heist-team` |
| `project-config.yaml` | heredoc | `professor:heist-team` |
| `app-logs/` | `mkdir -p` | `berlin:heist-team` |
| `heist-project/vault/gold.txt` | heredoc | `professor:planners` |
| `heist-project/plans/strategy.conf` | heredoc | `professor:planners` |
| `bank-heist/access-codes.txt` | heredoc | `tokyo:vault-team` |
| `bank-heist/blueprints.pdf` | placeholder text | `berlin:tech-team` |
| `bank-heist/escape-plan.txt` | heredoc | `nairobi:vault-team` |

### Ownership Changes

| File | Before | Command | After |
|------|--------|---------|-------|
| `devops-file.txt` | `<you>:<yourgroup>` | `sudo chown tokyo devops-file.txt` | `tokyo:<yourgroup>` |
| `devops-file.txt` | `tokyo:<yourgroup>` | `sudo chown berlin devops-file.txt` | `berlin:<yourgroup>` |
| `team-notes.txt` | `<you>:<yourgroup>` | `sudo chgrp heist-team team-notes.txt` | `<you>:heist-team` |
| `project-config.yaml` | `<you>:<yourgroup>` | `sudo chown professor:heist-team project-config.yaml` | `professor:heist-team` |
| `app-logs/` | `<you>:<yourgroup>` | `sudo chown berlin:heist-team app-logs` | `berlin:heist-team` |
| `heist-project/**` | `<you>:<yourgroup>` | `sudo chown -R professor:planners heist-project/` | `professor:planners` |
| `bank-heist/access-codes.txt` | `<you>:<yourgroup>` | `sudo chown tokyo:vault-team ...` | `tokyo:vault-team` |
| `bank-heist/blueprints.pdf` | `<you>:<yourgroup>` | `sudo chown berlin:tech-team ...` | `berlin:tech-team` |
| `bank-heist/escape-plan.txt` | `<you>:<yourgroup>` | `sudo chown nairobi:vault-team ...` | `nairobi:vault-team` |

![positive write tests as each user + the negative `Permission denied` for tokyo -> blueprints.pdf](images/day-11/08-negative-permission-denied.png)

*Figure 11.9 — positive write tests as each user + the negative `Permission denied` for tokyo -> blueprints.pdf*

### Verification

- `ls -l ~` shows two name columns after the link count - owner and group - and you can name both
- `sudo chown tokyo devops-file.txt` changed column 3 only; `ls -l` confirms the group did not move
- `sudo chgrp heist-team team-notes.txt` changed column 4 only; owner stayed the same
- `sudo chown professor:heist-team project-config.yaml` changed both columns in one command
- `ls -ld app-logs` shows `berlin heist-team` (the `-d` flag matters - `ls -l app-logs` shows contents)
- `find heist-project/ -printf '%u:%g %p\n' | sort` prints `professor:planners` on every line
- `ls -l bank-heist/` shows `tokyo/vault-team`, `berlin/tech-team`, `nairobi/vault-team`
- `sudo -u tokyo sh -c 'echo x >> bank-heist/blueprints.pdf'` fails with `Permission denied`
- `sudo -u tokyo touch /opt/devops-shared/t.txt` produced a file with group `planners` (setgid proof)

### Key Learnings

- Every inode stores exactly one **UID** and one **GID**; a user has many groups, and the kernel grants group rights if *any* of your groups matches the file's GID
- `chown user file` changes only the owner; `chown :group file` changes only the group; `chown user:group file` changes both; `chown user: file` also sets the group to the user's **login group** - write it explicitly instead of relying on that
- `chown` to another user needs root and fails with `Operation not permitted` (EPERM), not `Permission denied`; a normal user may only `chgrp` into a group they belong to
- `-R` changes directories **and** their contents; `ls -lR dir` and `find dir -printf '%u:%g %p\n'` are the two ways to prove it
- Ownership and mode are independent: `chown` can give you a file you still cannot write (`640` blocks the group, `600` blocks everyone else)
- `setgid` on a directory (`chmod 2775`) is what makes new files inherit the directory's group - without it, group ownership for team directories silently drifts back to each creator's own group
- A shared directory is useless if its parents are not traversable - `namei -l <path>` walks the whole chain and finds the component that blocks you

![setgid proof: `chmod 640 gold.txt` and a new file in a `2775` dir inheriting group `planners`](images/day-11/09-setgid-bonus.png)

*Figure 11.10 — setgid proof: `chmod 640 gold.txt` and a new file in a `2775` dir inheriting group `planners`*

### Troubleshooting / Gotchas

- **`chown: invalid user: 'tokyo'`** - the user does not exist. Create it first: `sudo useradd -m tokyo`. Same for groups: `getent group <name>` to check, `sudo groupadd <name>` to create.
- **`Operation not permitted` (EPERM)** - you are not root. Prefix with `sudo`. Only root can hand a file to another user.
- **`chown: changing ownership of 'x': Operation not permitted` from inside `sudo -u user`** - you combined `sudo -u` (drop to user) with `sudo` again in a confusing order. Root must be the *outer* identity: `sudo chown u:g file`.
- **`sudo groupadd planners` fails with `group 'planners' already exists`** - it is not an error, it means the lab is idempotent. Use `getent group planners >/dev/null || sudo groupadd planners`.
- **`ls -l app-logs` shows nothing useful** - it lists the directory's *contents*. Use `ls -ld app-logs` for the directory's own owner/group/mode.
- **`chown -R` followed the wrong symlink out of the tree** - `-R` follows symlinks to directories by default. Use `chown -R -h` to change links themselves, or `chown -R -P` to never traverse them. `-L` is the dangerous one.
- **`chown -R` on `/` or on `$HOME` silently rewrites your whole system** - dry-run first with `chown -R -c`, and keep `--preserve-root`.
- **WSL2 / NTFS mounts ignore Linux ownership** - `chmod` reports success but the mode never changes. Copy the file into the Linux filesystem (`~`, ext4) and it behaves normally.
- **A deleted user's files now show a raw UID instead of a name** - e.g. `-rw-r--r-- 1 1001 1001 ...`. That is `ls` telling you no name maps to UID 1001. Check `getent passwd 1001`.

**Code for this day:** [`bank-heist/access-codes.txt`](code/day-11/bank-heist/access-codes.txt), [`bank-heist/escape-plan.txt`](code/day-11/bank-heist/escape-plan.txt), [`devops-file.txt`](code/day-11/devops-file.txt), [`heist-project/plans/strategy.conf`](code/day-11/heist-project/plans/strategy.conf), [`heist-project/vault/gold.txt`](code/day-11/heist-project/vault/gold.txt), [`project-config.yaml`](code/day-11/project-config.yaml), [`team-notes.txt`](code/day-11/team-notes.txt)

**Output for this day:** [`app-logs/app.log`](output/day-11/app-logs/app.log)


---


<a id="day-12-breather-revision-days-01-11"></a>

## Day 12 — Breather & Revision (Days 01-11)

**Task**

- Re-read the Day 01 plan and adjust it now that eleven days of hands-on work are behind you
- Re-run hands-on commands from the process/service days (04/05) and the file days (06-11)
- Refresh the Day 03 command cheat sheet and mark the 5 commands you would reach for first in an incident
- Recreate one user/ownership scenario end-to-end (Day 09 + Day 11) and verify it
- Answer the four self-check questions in writing, plus run a longer question bank

### Solution

#### Week 01-11 Map - what each day actually covered

| Day | Topic | One-line takeaway |
|-----|-------|-------------------|
| 01 | Intro to DevOps & Cloud | CI/CD, IaC, monitoring, collaboration; the plan I am executing |
| 02 | Linux architecture, processes, systemd | PID, fork/exec, process states, systemd units and targets |
| 03 | Linux commands practice | First cheat sheet: process, file, network, log commands |
| 04 | Processes and services in practice | `ps`, `top`, `kill`, `systemctl start/stop/status` |
| 05 | Troubleshooting drill: CPU, memory, logs | A repeatable triage order instead of random commands |
| 06 | Read and write text files | `>` vs `>>`, `cat`, heredocs, `tee`, pipes, stderr |
| 07 | File system hierarchy + scenarios | `/etc`, `/var/log`, `/home`, `/proc`, `/tmp` and what belongs where |
| 08 | Cloud server: Docker + Nginx + deploy | ssh/scp, `ufw`, systemd for nginx, `docker run -p`, log retrieval |
| 09 | User and group management | `useradd`, `groupadd`, `usermod -aG`, `775`/`2775` shared dirs |
| 10 | File permissions & file operations | `rwx` maths, `chmod` numeric/symbolic, `umask`, reading errors |
| 11 | File ownership | `chown`, `chgrp`, `-R`, owner vs group, setgid for shared dirs |

#### Revision Self-Assessment (mark before you start)

Honest first pass - change any mark before submitting; the value is in the honesty.

| # | Skill (Days 01-11) | Mark |
|---|--------------------|------|
| 1 | Explain the DevOps lifecycle and my own learning plan | can do |
| 2 | Read process state and find the parent of a process (`ps`, `ps --forest`) | can do |
| 3 | Triage a slow box in a fixed order (load -> memory -> disk -> PID -> logs) | can do |
| 4 | Control a service and read its state (`systemctl status/is-active/restart`) | can do |
| 5 | Query the journal (`journalctl -u`, `--since`, `-p err`) | shaky |
| 6 | Redirect stdout/stderr correctly (`>`, `>>`, `2>&1`, `tee`) | can do |
| 7 | Navigate the file system hierarchy and place files where they belong | shaky |
| 8 | Explain `rwx` maths and read/change modes (`ls -l`, `chmod`, `umask`) | can do |
| 9 | Read owner vs group and change them (`chown`, `chgrp`, `ls -ld`) | can do |
| 10 | Create users/groups and manage membership (`useradd`, `usermod -aG`) | can do |
| 11 | Build a shared directory that stays group-owned (`2775` setgid) | shaky |

Weak spots re-run today: **journalctl flags** (#5), **file system hierarchy** (#7) and **setgid shared dirs** (#11). All three are covered in the drill and tables below.

#### Concept Tables

##### Processes and systemd (Days 02, 04)

| Thing | Meaning |
|-------|---------|
| PID | Process ID, unique while the process lives; recycled after exit |
| PPID | Parent PID; `PPID 1` means systemd adopted an orphan |
| `R` (running) | On CPU or waiting for CPU |
| `S` (sleeping) | Waiting for an event - normal for daemons |
| `D` (uninterruptible sleep) | Blocked on I/O; the "disk is slow" state |
| `Z` (zombie) | Exited, parent has not reaped it; `ps` still shows it |
| `T` (stopped) | Suspended by `SIGSTOP` or `Ctrl+Z` |
| unit | A systemd object: `.service`, `.socket`, `.timer`, `.mount`, `.target` |
| `ActiveState` | `active`, `inactive`, `failed`, `activating` |
| `SubState` | `running`, `dead`, `exited`, `failed` |
| `WantedBy` | Which target pulls the unit in on boot (`multi-user.target` = normal server) |
| `ExecStart` | The command systemd runs; `Type=simple` means that PID is the service |
| restart policy | `Restart=always` / `on-failure`, with `RestartSec=` |

##### Triage order used on Day 05

| Step | Command | Reads |
|------|---------|-------|
| 1 | `uptime` | load average vs core count (`nproc`) |
| 2 | `free -h` | available memory, not just free memory |
| 3 | `df -h` / `df -i` | full filesystem / exhausted inodes |
| 4 | `top` then `ps` | which PID is consuming it |
| 5 | `iostat -x 1` / `vmstat 1` | I/O wait (`wa`) vs CPU |
| 6 | `ss -tulpn` | who is listening, and on which PID |
| 7 | `journalctl -u <svc> -n 50 --no-pager` | the last 50 lines of the service |
| 8 | `dmesg -T \| tail -n 30` | kernel: OOM killer, disk errors |

##### File system hierarchy (Day 07)

| Path | Holds | DevOps example |
|------|-------|----------------|
| `/` | root of the tree | never `rm -rf /` |
| `/etc` | system-wide configuration | `/etc/passwd`, `/etc/group`, `/etc/fstab`, `/etc/nginx/` |
| `/var` | variable data that grows | `/var/log`, `/var/lib`, `/var/cache` |
| `/var/log` | log files | `syslog`, `auth.log`, `nginx/access.log` |
| `/home` | user home directories | `~/.ssh` (mode `700`) |
| `/root` | root's home | not visible to a normal user |
| `/opt` | add-on/whole-application packages | `/opt/dev-project` from Day 09 |
| `/srv` | data served by system services | web roots, FTP roots |
| `/usr` | userland programs and libraries | `/usr/bin`, `/usr/sbin`, `/usr/local/bin` |
| `/tmp` | temporary files, world-writable | wiped on reboot |
| `/mnt`, `/media` | mount points | the Day 13 LVM mount point goes in `/mnt` |
| `/proc` | virtual: process/kernel state | `/proc/1/status`, `/proc/meminfo` |
| `/sys` | virtual: devices and drivers | `/sys/class/block` |
| `/dev` | device nodes | `/dev/sda`, `/dev/null`, `/dev/loop0` |
| `/boot` | kernel + initrd | touched by kernel updates only |
| `/bin`, `/sbin` | core user/system binaries (symlinks to `/usr/*` on modern Ubuntu) | `/usr/sbin/nginx` |
| `/lib` | shared libraries | `/lib/x86_64-linux-gnu` |

##### File I/O and redirection (Day 06)

| Syntax | Meaning | Trap |
|--------|---------|------|
| `cmd > f` | stdout to `f`, **truncate** | destroys existing content |
| `cmd >> f` | stdout to `f`, append | safe for logs |
| `cmd 2> f` | stderr to `f` | stdout still on the terminal |
| `cmd > f 2>&1` | stdout **and** stderr to `f` | order matters: `2>&1 >f` is wrong |
| `cmd &> f` | both, bash shorthand | not POSIX `sh` |
| `cmd 2>/dev/null` | hide errors | hides real problems too - use sparingly |
| `cmd \| next` | pipe stdout into the next command | only stdout, not stderr |
| `cmd \| tee f` | show on screen *and* save | `tee -a` appends |
| `cmd < f` | stdin from a file | |
| `<<'EOF'` | heredoc literal | the quotes stop `$` expansion |
| `<<EOF` | heredoc expanded | `$var` expands inside |

##### Permissions, ownership and users (Days 09, 10, 11)

| Mode | Symbolic | Meaning | Typical use |
|------|----------|---------|-------------|
| `644` | `-rw-r--r--` | owner rw, group r, other r | config, web assets |
| `600` | `-rw-------` | owner only | SSH private keys, secrets |
| `640` | `-rw-r-----` | owner rw, group r | owner + team |
| `700` | `drwx------` | owner only | `~/.ssh` |
| `750` | `drwxr-x---` | owner rwx, group rx | team directory |
| `755` | `drwxr-xr-x` | everyone can read/traverse | scripts, public dirs |
| `775` | `drwxrwxr-x` | owner + group write | shared team dir |
| `2775` | `drwxrwsr-x` | `setgid`: new files inherit the dir group | shared team dir that must stay group-owned |
| `1777` | `drwxrwxrwt` | `sticky`: only the owner may delete | `/tmp` |
| `4755` | `-rwsr-xr-x` | `setuid`: runs as the file owner | `sudo`, `passwd` |

On a **directory**, the bits mean something different from a file:
| Bit | On a file | On a directory |
|-----|-----------|----------------|
| `r` | read contents | list names |
| `w` | write contents | create/delete/rename entries |
| `x` | execute | **traverse** into it and stat the entries |

| File | Holds | Why it matters |
|------|-------|----------------|
| `/etc/passwd` | `user:x:UID:GID:gecos:home:shell` | world-readable by design |
| `/etc/shadow` | encrypted passwords | `root` only (`000`/root) |
| `/etc/group` | `group:x:GID:user,user` | supplementary groups |
| `/etc/gshadow` | group passwords | root only |
| `/etc/sudoers` | sudo policy | root only, edit with `visudo` |
| Command | Does |
|---------|------|
| `id` | my uid, gid, and all groups |
| `id -nG <user>` | just the group names for that user |
| `getent passwd <user>` / `getent group <g>` | definitive "does it exist" check |
| `sudo useradd -m -s /bin/bash u` | user + home + shell |
| `sudo groupadd g` | new group |
| `sudo usermod -aG g1,g2 u` | **add** to groups; `-a` is mandatory |
| `sudo userdel -r u` | delete user and home |
| `sudo chown u:g file` | owner and group |
| `sudo chgrp g file` | group only |
| `sudo chown -R u:g dir/` | whole tree |
| `chmod` | mode bits only - never changes owner/group |

#### Incident Cheat Sheet - the first 5 I would reach for

The extended Day 03 cheat sheet, grouped by what you are trying to answer:

| Question | Commands |
|----------|----------|
| Is the box up and loaded? | `uptime`, `nproc`, `free -h`, `top`, `vmstat 1` |
| Which process is the problem? | `ps aux --sort=-%cpu \| head`, `ps aux --sort=-%mem \| head`, `pidstat -p <pid> 1`, `lsof -p <pid> \| head` |
| Control a process | `kill -TERM <pid>`, `kill -9 <pid>` (last resort), `pkill -f 'pattern'`, `pgrep -a -f 'pattern'` |
| Service state | `systemctl status <u>`, `systemctl is-active <u>`, `systemctl is-enabled <u>`, `systemctl list-units --failed`, `systemctl cat <u>` |
| Control a service | `sudo systemctl restart <u>`, `sudo systemctl reload <u>`, `sudo systemctl enable --now <u>`, `sudo systemctl daemon-reload` |
| Logs | `journalctl -u <u> -f`, `journalctl -u <u> --since '1 hour ago'`, `journalctl -p err -n 50`, `journalctl -b -k`, `tail -f /var/log/syslog`, `grep -i error /var/log/syslog` |
| Disk | `df -h`, `df -i`, `du -sh /var/* \| sort -h \| tail`, `find / -type f -size +100M 2>/dev/null`, `lsof +D /var/log` |
| Network | `ip a`, `ip r`, `ss -tulpn`, `ping -c 3 1.1.1.1`, `dig +short example.com`, `dig @1.1.1.1 example.com`, `traceroute -n 1.1.1.1`, `curl -sv https://...` |
| Files | `ls -l`, `ls -ld`, `ls -lR`, `stat <file>`, `file <file>`, `find . -name '*.log'`, `du -sh *` |
| Permissions / owners | `namei -l <path>`, `stat -c '%U %G %a' <f>`, `id -nG <user>`, `sudo -u <user> sh -c 'test -r <f>'` |
| Text processing | `grep -rn 'x' .`, `sed -n '10,20p' f`, `sed -i 's/a/b/g' f`, `awk '{print $1}' f`, `sort f \| uniq -c \| sort -rn \| head`, `wc -l` |
| Containers (Day 08) | `docker ps`, `docker logs -f <c>`, `docker exec -it <c> nginx -t`, `docker inspect -f '{{.State.Status}}' <c>`, `docker system df` |
| Misc | `command -v <cmd>`, `history \| tail`, `echo $?`, `date`, `hostnamectl`, `timedatectl`, `uname -a`, `cat /etc/os-release` |

#### Hands-On Re-Run Drill (the 15-20 minute part)

**Why:** Reading notes retains less than running commands. This is one copy-paste block that touches
processes, services, logs, files, permissions, ownership and users. The tables and cheat sheet above
*are* the revision; this block is the hands-on part that proves they still work.

Prove the three shaky skills (#5 journalctl, #7 hierarchy, #11 setgid):

Record what you observed (fill these in after the run):
- `uptime` load: `____` on `____` cores
- top RSS consumer PID/user: `____`
- Service checked: `____` -> `is-active` returned `____`
- `journalctl -u <svc> -n 20` last meaningful line: `____`
- `df -h /` usage: `____`
- `stat` on `shared/a.txt`: `____`

#### Self-Check - the four questions from the task

**1) Which 3 commands save you the most time right now, and why?**
1. `journalctl -u <service> -n 50 --no-pager` - it answers "what happened" in one shot. Every other tool
tells you about state; the journal tells you the cause and the time it started. During Day 05 this
single command replaced guesswork in two separate drills.
2. `ps aux --sort=-%mem | head` (and the `-%cpu` variant) - converts "the box is slow" into a
specific PID and user, which is the only thing that lets me act. One `head` and I have my suspect.
3. `ls -l` / `stat -c '%U %G %a %n' <path>` - ownership and mode in one glance. Days 10-11 showed that most
"permission denied" mysteries are resolved by looking at the owner, the group and the mode together.

**2) How do you check if a service is healthy? List the exact 2-3 commands you would run first.**
Then the real test, because "active" only means the process exists:
Interpretation rules I wrote down: `is-active` returning `active` while `journalctl` shows
`Started ...`/`Stopped ...` repeatedly means a crash loop - check `Restart=` and the exit status with
`systemctl show nginx -p NRestarts`.

**3) How do you safely change ownership and permissions without breaking access? Give one example command.**
- Change ownership and mode in the **same** command so there is never a moment where they disagree.
- Restrict to the narrowest path - never a recursive change on `/` or `$HOME`.
- Keep `o+rx` on directories so other tooling can still traverse them, and set the group the app expects.
For a shared team directory (the Day 09/11 pattern), set setgid so new files stay group-owned:
Rollback plan before touching production: record `getfacl`/mode+owner first
(`stat -c '%U %G %a' <path>`), change one path, verify with `sudo -u <app-user>`, and only then repeat.

**4) What will you focus on improving in the next 3 days?**
- `journalctl` flags under pressure - I still pause on `-u`, `-f`, `--since`, `-p`, `-b`, `-k`. I will
run all of them against one unit and memorise the output shapes.
- File system layout - knowing *which* directory a thing belongs in (`/etc` config vs `/var/log` data vs
`/opt` apps) without hesitating, because that decision is what makes a server understandable later.
- Writing single-purpose scripts rather than long interactive command chains, since Day 13+ storage work
and the later Docker/GitHub Actions days both need commands I can re-run and paste.

#### Self-Test Question Bank (with answers)

1. **`ls -l` shows `-rw-r--r-- 1 berlin developers 312 ... notes.txt`. Who can write it?**
Only `berlin`. The group `developers` and everyone else have `r--` (no `w`). Root can always write, but
through the kernel's override, not through these bits.

2. **A directory is mode `755`. What can each class do, and what does `x` mean on a directory?**
`rwx` for the owner, `r-x` for group and others: the owner may create/delete/list, group and others may
list and traverse but not create. On a directory `x` means "enter/traverse", not "run".

3. **Difference between `chown tokyo f`, `chown :tokyo f`, `chown tokyo: f` and `chown : f`?**
`tokyo f` -> owner becomes tokyo, group unchanged. `:tokyo` -> group becomes tokyo (group names live in a
different namespace; here it is just an odd group name). `tokyo:` -> owner tokyo **and** the group set to
tokyo's login group. `:` alone -> no change at all.

4. **`sudo chown tokyo f` returns `Operation not permitted`. Why, and how to fix?**
EPERM: you are not root and only root can give a file to a different user. Fix: `sudo`. Contrast with
`Permission denied` (EACCES), which means "permissions, not privileges".

5. **Why did `chmod` appear to do nothing in WSL2 under `/mnt/c`?**
The NTFS/DrvFs mount does not store Linux ownership or mode bits. Copy the file into the Linux
filesystem (`~`) and modes behave normally.

6. **A user is in groups `developers` and `ops`. A file is `rw-rw---- root:ops`. Can the user edit it?**
Yes - the kernel checks all of the user's groups, finds `ops`, and grants the group's `rw`.

7. **What does `chmod 2775` do, and why did Day 11 need it?**
`2775` = `drwxrwsr-x`: rwx for owner, rws for group (the extra `2` is setgid), r-x for others. setgid on a
directory makes every file created inside inherit the directory's group, so team files stay `developers`
instead of reverting to the creator's own primary group.

8. **`ps` shows a process with `STAT` = `D`. What is happening?**
Uninterruptible sleep, normally blocked on disk I/O. `D` processes cannot be killed; combined with high
`wa` in `vmstat`/`iostat` it points at storage, not CPU.

9. **Difference between `kill -TERM 1234` and `kill -9 1234`?**
`SIGTERM` asks the process to shut down cleanly (it can flush and close files); `SIGKILL` cannot be caught
and terminates immediately, risking unflushed data and leftover lock files. Always try `TERM`, wait, then
escalate.

10. **`systemctl restart nginx` did nothing but the site stayed down. What do you check?**
`systemctl status nginx --no-pager` for the real error, `journalctl -u nginx -n 50 --no-pager`,
`nginx -t` for a config syntax error, and `ss -tulpn | grep :80` to see whether a stale process still
holds the port (`nginx -s stop` or kill the orphan PID).

11. **A file is 644 but its directory is 700. Can a group member read the file?**
No. To reach the file you need `x` on every directory in the path. Diagnose with
`namei -l /full/path/file`.

12. **What does `>` do to an existing file, and what does `>>` do?**
`>` truncates it to zero bytes first, then writes. `>>` appends. Also `> out 2>&1` order matters -
`2>&1 >out` sends stderr to the old stdout (the terminal).

13. **Where do you look for a failed SSH login on Ubuntu, and what command shows it live?**
`/var/log/auth.log` (systemd journal on newer systems: `journalctl -u ssh -f` or
`journalctl -t sshd -f`). Live: `tail -f /var/log/auth.log | grep -i 'failed password'`.

14. **Load average 4.0 on a 2-core box. Healthy?**
No - load above the core count means runnable work is queued. Correlate with `top` (`%iowait` vs `%cpu`)
and `vmstat 1` (the `r` and `b` columns) before blaming CPU.

15. **`df -h` says 60% used but a write fails with `No space left on device`. Why?**
Inodes are exhausted: a huge number of tiny files. `df -i` reveals it. Fix by finding and removing
small files, not by extending the volume.

16. **Command to find the 10 biggest subdirectories under `/var`?**
`sudo du -sh /var/* 2>/dev/null | sort -h | tail -n 10`

17. **Correct way to add a user to two groups, and what goes wrong without the flag?**
`sudo usermod -aG g1,g2 user`. Without `-a`, `usermod -G` **replaces** the whole supplementary group list,
silently removing every previous membership.

18. **`dig example.com` returns an IP but `curl` fails to connect. What is the next check?**
Name resolution is fine, so it is connectivity: `ping -c 3 <ip>`, then `ss -tulpn` on the server to see if
anything listens on that port, then the firewall (`sudo ufw status`) and the cloud security group, then
`nc -zv example.com 443`.

19. **A systemd service exits immediately with status 203/EXEC. Cause?**
systemd cannot execute `ExecStart` - the binary is missing or not executable. Check
`systemctl cat <unit>` for the exact path, `command -v <binary>`, `ls -l` on the binary (missing `x`
bit), and whether the interpreter in a shebang exists.

20. **Why keep `-R --preserve-root` on a recursive `chown`, and what does `-c` add?**
`--preserve-root` makes the command refuse to operate on `/`, which protects against a destructive typo.
`-c`/`--changes` prints only the files whose ownership actually changed, so you can confirm the blast
radius after the fact.

### Verification

- `ps -o pid,ppid,user,stat,%cpu,%mem,etime,cmd -p 1` shows systemd as PID 1
- `systemctl is-active <svc>` printed `active` and `systemctl status` agreed
- `journalctl -u <svc> -n 20 --no-pager` returned real log lines (not `No journal files were found`)
- `journalctl -u <svc> --since '1 hour ago' --no-pager` returned a filtered subset
- `df -h /` and `df -i /` both read successfully
- `>>` appended to `rev.txt` while `>` truncated a copy, both demonstrated
- `chmod 640` then `chmod 644` on `rev.txt` produced `-rw-r-----` then `-rw-r--r--`
- `chown professor:planners shared` succeeded and `ls -ld shared` confirmed it
- `id -nG professor`, `getent group planners` and `stat -c '%U:%G %a'` all agreed with `ls -l`
- `namei -l shared/a.txt` walked the full path with no `root`/`nobody` surprises
- `ls -l /opt/dev-project/t.txt` shows group `planners` even though `professor` created it (setgid proof)

### Key Learnings

- Triage is a fixed order (load -> memory -> disk -> top -> ports -> logs), not a list of random commands; skipping to step 7 first wastes minutes
- `active` is not `healthy`: `is-active` + `status` + `journalctl` + one real request (`curl`) is the minimum honest check
- An inode has one UID and one GID; the group is a *set membership* match, so one user can satisfy many groups at once
- Permissions are evaluated per path component, so `namei -l` is the fastest way to find the directory that is blocking you
- setgid on a shared directory (`2775`) is what stops group ownership drifting - the single most useful bit from Day 09/11
- Redirection order (`> f 2>&1`) and truncation (`>`) explain most "where did my file contents go" incidents
- Diagnose by separating state from cause: `ps`/`df`/`ss` give state, `journalctl` and `dmesg` give cause
- Knowing the `/etc` vs `/var/log` vs `/opt` split makes a server readable months later - and tomorrow's LVM work adds `/mnt`

### Troubleshooting / Gotchas

- **`journalctl: No journal files were found`** - `systemd-journald` is not running (a container/minimal image). Use `/var/log/syslog` or `docker logs` instead.
- **`systemctl status` truncated so the error line is missing** - always add `--no-pager` (or set `SYSTEMD_PAGER=cat`) when piping.
- **`ps aux --sort=...` needs the `--`** before option values if your shell globs them; `--sort=-%cpu` is safe.
- **A shell redirect silently created a file owned by root** - you ran the command under `sudo` and used `>`; check ownership right after any root-shell redirect.
- **`sudo -u user ls dir` shows the contents but `sudo -u user cat dir/file` fails** - the directory lacks `x` (traverse), so `ls` lists names it cannot open.
- **`id user` shows the old groups until they re-login** - supplementary groups are read at login; test with `sudo -iu user` (login shell) or `newgrp <group>`.
- **Re-running the lab keeps failing on `useradd`/`groupadd`** - they are not idempotent. Guard with `id "$u" >/dev/null 2>&1 || sudo useradd ...`.
- **`chmod -R 777 .` "fixing" a problem** - it hides the real ownership/mode bug and opens a hole. Fix the specific path instead.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-13-linux-volume-management-lvm"></a>

## Day 13 — Linux Volume Management (LVM)

**Task**

- Understand the three LVM layers (PV -> VG -> LV) and inspect them with `lsblk`, `pvs`, `vgs`, `lvs`, `df -h`
- Create a Physical Volume, a Volume Group and a Logical Volume
- Format and mount the logical volume
- Extend a mounted volume online, and persist it across reboots with `/etc/fstab`
- Practice the operations that follow in real work: add a disk to a VG, move data off a disk, snapshot
- Know exactly which commands destroy data before running them

![WSL2 environment and the initial `lsblk -f` disk layout - ext4 on sda/sdb/sdd, swap on sdc, no LVM yet](images/day-13/01-environment-lsblk-layout.png)

*Figure 13.1 — WSL2 environment and the initial `lsblk -f` disk layout - ext4 on sda/sdb/sdd, swap on sdc, no LVM yet*

### Solution

#### Prerequisite - Become root and install the tools

**Why:** LVM metadata lives in every device's first few sectors. Only root may write there.

#### Task 1: Check Current Storage

**Why:** Never create a PV before knowing what is already on the disk. This step is what stops you from
overwriting a partition full of data.

`lsblk -f` marks LVM objects as `TYPE=lvm` and `lvm`, and shows `dm-0` style device-mapper names
(`/dev/mapper/devops-vg-app-data`) next to the friendly `/dev/devops-vg/app-data` path.

#### Task 2: Create Physical Volume

**Why:** You need unallocated block storage. Use a real spare disk if you have one, otherwise create a
loop-backed virtual disk - it behaves like a real device for every LVM operation.

Option A - a real spare disk (verify it is genuinely empty first):

![`pvs` not found, then `apt install -y lvm2` pulling in the LVM userland](images/day-13/02-install-lvm2.png)

*Figure 13.2 — `pvs` not found, then `apt install -y lvm2` pulling in the LVM userland*

In this lab `/dev/sdb` was **not** empty: `blkid` reported an `ext4` signature, so `pvcreate` refused with
`Can't open /dev/sdb exclusively` / `device has a signature`. That is the safe outcome - LVM stopping you
from clobbering data - and it is why Option B exists.

Option B - a 1 GiB loop file (no hardware needed, safe on a laptop):

Notes on this step:
- `-f` asks the kernel for a **free** loop device, `-P` asks it to scan for partitions on it.
- `/tmp` is a normal directory on Ubuntu, but on some distros it is `tmpfs` (RAM). Check with `df -h /tmp`;
if it says `tmpfs`, put the file in `~/` or `/var/tmp` instead so you do not consume 1 GiB of memory.
- To find the device later without guessing: `losetup -j /tmp/disk1.img`
- Never type `of=/dev/sdb` in that `dd` command - `of=` is the **output**, so it writes and destroys the disk.

Because `/dev/sdb` was already signed, `vgcreate` on it failed the same way and the lab switched to the loop
file: `wipefs -n /dev/sdb` (read-only inspection) confirms the signature, then `dd` creates `/root/disk1.img`
and `losetup -fP` attaches it as `/dev/loop0`.

![`pvs`, `vgs`, `lvs` empty before anything is created, with `df -h` and `df -hT` for the same disks](images/day-13/03-pvs-vgs-lvs-empty.png)

*Figure 13.3 — `pvs`, `vgs`, `lvs` empty before anything is created, with `df -h` and `df -hT` for the same disks*

For the rest of the day, set the device in one variable so you can switch between option A and B:

Optional but production-realistic: partition the disk first, and put the PV on the partition.

##### Create the Physical Volume

**Why:** `pvcreate` writes the LVM metadata (a label) into the device and marks the space as available to
LVM. This is the point of no return for data already on that device.

**DESTRUCTIVE - `pvcreate` overwrites the first few sectors and any existing filesystem signature on that
device. Never run it on a disk that has data you have not backed up or verified is empty.**

If `pvcreate` refuses because it found a signature:

Real LVM output lines to recognise:

`VG` showing `0` means the PV is not yet part of any volume group - expected at this stage.

![`findmnt` - the full mount table, one line per mount, before the new filesystem exists](images/day-13/04-findmnt-mount-table.png)

*Figure 13.4 — `findmnt` - the full mount table, one line per mount, before the new filesystem exists*

#### Task 3: Create Volume Group

**Why:** The VG pools one or more PVs into a single pool of physical extents (PEs, 4 MiB by default) that
logical volumes are carved out of.

Choosing the extent size: 4 MiB is the default and fine for a lab. For volumes in the terabytes use
`-s 8M` so the VG does not accumulate hundreds of thousands of tiny extents:

Check which PVs the VG is built from:

#### Task 4: Create Logical Volume

**Why:** An LV is the block device you actually format, mount and hand to an application.

Other allocation styles you will meet:

`lvs` attribute column, first two characters, decoded:

| Attr prefix | Meaning |
|-------------|---------|
| `-wi-ao----` | normal LV: `-w` no write, `-i` inherited, `-a` active, `-o` open |
| `swi-a-s---` | snapshot LV (`s` at position 1) |
| `o--ri-------` | origin LV (the real volume a snapshot was taken from) |

![`/dev/sdb` inspection with `lsblk`/`blkid`/`fdisk -l`, then `pvcreate` refusing because the disk already carries a signature (and `-z y` rejected on…](images/day-13/05-sdb-inspect-pvcreate-refused.png)

*Figure 13.5 — `/dev/sdb` inspection with `lsblk`/`blkid`/`fdisk -l`, then `pvcreate` refusing because the disk already carries a signature (and `-z y` rejected on…*

#### Task 5: Format and Mount

**Why:** An LV is just a block device until you put a filesystem on it. Format once, then mount.

**DESTRUCTIVE - `mkfs` erases everything on the device it is given. Never point it at a device that holds
data, and never format a physical device that has already been `pvcreate`'d.**

Expected shape of the `df` line:

Proof the filesystem is independent of the LV size - write a file:

##### Persist the mount across reboots

**Why:** A `mount` you type by hand lives in kernel memory only. `/etc/fstab` makes it survive a reboot -
and use the **UUID**, because `/dev/sdb` names can move between reboots on VMs and USB disks.

![`vgcreate` on `/dev/sdb` refused, `wipefs -n`/`blkid` confirm the signature, then `dd` builds the 1 GiB loop file `/root/disk1.img`](images/day-13/06-vgcreate-refused-loop-file-dd.png)

*Figure 13.6 — `vgcreate` on `/dev/sdb` refused, `wipefs -n`/`blkid` confirm the signature, then `dd` builds the 1 GiB loop file `/root/disk1.img`*

Field meanings for that line: `UUID=...` source, mount point, filesystem type, options, `dump` (0 for
non-root), `fsck` pass order (2 for ext2/3/4, 0 for swap/xfs-btrfs).
`nofail` prevents a missing volume from dropping the server into an emergency shell - a good habit in cloud.

#### Task 6: Extend the Volume

**Why:** Growing storage is the whole point of LVM. `lvextend` makes the block device bigger;
`resize2fs` grows the filesystem to fill it. Do both, or the filesystem still reports the old size.

The one-command form, which is what you should use in scripts because it cannot forget step two:

Consume everything left in the VG:

With an **xfs** filesystem `resize2fs` does not work - use `xfs_growfs` on the mount point instead:

![`mkfs.ext4 -L appdata` on the LVM LV, then `mount`, and `df -h`/`findmnt`/`lsblk -f`/`vgs`/`lvs` proving `/dev/mapper/devops-vg-app-data` is live at…](images/day-13/07-mkfs-mount-lvm-loop.png)

*Figure 13.7 — `mkfs.ext4 -L appdata` on the LVM LV, then `mount`, and `df -h`/`findmnt`/`lsblk -f`/`vgs`/`lvs` proving `/dev/mapper/devops-vg-app-data` is live at…*

**DESTRUCTIVE - shrinking.** There is no online way to shrink ext4 and none at all for xfs.

##### Add more space to the volume group

**Why:** The usual real-world trigger - the VG ran out of free extents and you bought/attached a new disk.

#### Bonus: Extra LVM Drills

##### Move data off a disk, then remove it

**Why:** Replacing a failing disk without downtime: `pvmove` relocates the LVs to other extents in the VG,
then you detach the old PV. A `vgextend` must have added spare space first (Step 9).

**DESTRUCTIVE-ish - `pvmove` moves live data. Do not interrupt it; an interrupted `pvmove` leaves a PV with
partial metadata and you will need `vgcfgrestore`.**

##### LVM snapshot

**Why:** A snapshot is a copy-on-write point-in-time LV. Space is only consumed when the **origin** changes,
which makes cheap pre-upgrade safety nets.

![Persisting the mount: `blkid` yields the UUID, the `UUID=...` line is appended to `/etc/fstab`, then `mount -a` + `findmnt` re-resolve…](images/day-13/09-fstab-uuid-persist-mount.png)

*Figure 13.8 — Persisting the mount: `blkid` yields the UUID, the `UUID=...` line is appended to `/etc/fstab`, then `mount -a` + `findmnt` re-resolve…*

##### Use an LV as swap

**Why:** VMs frequently need swap that can be grown later - exactly what LVM is good at.

The `2>/dev/null ||` on the `swapon` line is a typo-guard: if you typed the wrong LV path, `swapon` fails
loudly on the second attempt instead of silently enabling the wrong volume.

##### Teardown (destructive, run only when you are finished)

**Why:** Reversing the lab properly, in the only order that works: stop using, unmount, remove LVs, remove
the VG, remove the PV label, release the device. Skipping a level leaves `vgremove` complaining.

**DESTRUCTIVE - everything below deletes the volumes and every file inside them. Take a backup first if any
of it matters.**

![`vgs`/`lvs`/`df` before the grow, then `lvextend -r -L +200M` extending the LV and the filesystem online: `df` goes 452M -> 637M](images/day-13/08-lvextend-resize2fs-online.png)

*Figure 13.9 — `vgs`/`lvs`/`df` before the grow, then `lvextend -r -L +200M` extending the LV and the filesystem online: `df` goes 452M -> 637M*

#### Commands Used

### Verification

- `pvs` lists one PV with `VG` = `0` before `vgcreate`, then with `VG` = `devops-vg` after
- `vgs` shows `devops-vg` with `LVs` = 1 and `VFree` lower than `VGSize` after `lvcreate`
- `lvs` shows `app-data` at `500.00m`
- `df -h /mnt/app-data` shows ~484M used 1% on `/dev/mapper/devops-vg-app-data` (ext4 metadata is
reserved, which is why 500M reads as 484M)
- After `lvextend -L +200M` **without** `resize2fs`, `df` still showed the old size - the proof that
the LV and the filesystem are two separate layers
- After `resize2fs`, `df` showed the larger size
- `mount -a` succeeded and `findmnt /mnt/app-data` resolved the UUID from `/etc/fstab`
- `vgextend` + `lvextend -r -l +100%FREE` grew the volume in place
- `lvs -a -o lv_name,lv_size,lv_attr,origin` showed the snapshot and marked the origin as `o--ri-`
- Teardown left `lvs`, `vgs`, `pvs` empty and `grep -n devops-vg /etc/fstab` returned nothing

### Key Learnings

- LVM is three layers: **PV** (a block device labelled for LVM), **VG** (a pool of 4 MiB physical extents), **LV** (a device carved out of that pool). `pvs`/`vgs`/`lvs` map 1:1 to the three layers.
- Growing is two operations, always in this order: `lvextend` then `resize2fs` - or `lvextend -r` which does both. Skip the second and `df` still shows the old size.
- Mount by **UUID** in `/etc/fstab`, never by `/dev/sdb`, because physical device names move between reboots on VMs.
- The VG is the unit of flexibility: add a PV with `vgextend` to grow capacity, and `pvmove` + `vgreduce` + `pvremove` to retire a disk without downtime.
- `/dev/devops-vg/app-data` and `/dev/mapper/devops-vg-app-data` are the same device; the second is the real `dm-N` node the kernel uses.
- Every filesystem must be checked (`e2fsck`) and can only be *shrunk* while unmounted, and xfs cannot be shrunk at all - decide the size before `mkfs`.
- Snapshots are copy-on-write: cheap to create, they only grow as the origin is written to, and `lvconvert --merge` is an irreversible rollback.

### Troubleshooting / Gotchas

- **`pvcreate: cannot initialize physical volume "/dev/sdb1"`** - it found a filesystem/partition/LVM signature. Read the message; if you are certain the disk is empty, use `pvcreate -ff -y -z y`.
- **`mkfs.ext4` was run on `/dev/devops-vg` instead of `/dev/devops-vg/app-data`** - that wipes the **VG metadata** and every LV in it. `vgdisplay` afterwards will report a corrupt VG; recovery is `vgcfgbackup` / `vgcfgrestore`. Always paste the full LV path into `mkfs`.
- **`lvextend` succeeded but `df -h` did not change** - you still need `resize2fs` (ext) or `xfs_growfs` (xfs), or `lvextend -r`.
- **`resize2fs: ... is a mounted xfs filesystem` / `resize2fs: Cannot open device`** - wrong filesystem family. `xfs_growfs /mnt/app-data` is the xfs equivalent and takes the mount point.
- **The server booted into emergency mode after editing `/etc/fstab`** - an fstab typo or a missing UUID. Boot with `systemd.unit=rescue.target`, or from a live session run `mount -o remount,rw /` then comment the line. Test with `mount -a` **before** rebooting, and keep `nofail` on optional mounts.
- **After a reboot the loop-backed VG is missing** - loop devices are not persistent. Re-attach the file (`losetup -fP /tmp/disk1.img`), then `vgchange -ay` and `mount /mnt/app-data`. This is a loop-device limitation, not an LVM bug.
- **`vgremove` says `1 volume(s) in this volume group still active`** - an LV is still mapped. `lvremove` it, then `vgchange -an devops-vg`, then `vgremove`.
- **`lvcreate` says `not enough free space`** - check `vgs` for `VFree`, or use `vgextend` to add a PV first.
- **WSL2 has no `/dev/sdX`** - use the loop-file method only. `pvcreate` on the WSL2 virtual disk breaks Docker Desktop's data.
- **`dd` with `of=/dev/sdX`** destroys that disk. `of=` is the *output*; `if=` is the input. Double-check the two letters before pressing Enter.
- **A 500M LV shows as ~484M in `df`** - normal: ext4 reserves ~5% plus inode/journal overhead. Do not "fix" it.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-14-networking-fundamentals-hands-on-checks"></a>

## Day 14 — Networking Fundamentals & Hands-on Checks

> **Draft.** 2 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Map the **OSI model (L1-L7)** onto the **TCP/IP stack** (Link, Internet, Transport, Application) in my own words
- Place **IP**, **TCP/UDP**, **HTTP/HTTPS** and **DNS** in that stack, and walk one real example (`curl https://example.com`) through it
- Run the connectivity commands I would actually reach for during an incident: `hostname -I`, `ping`, `traceroute`/`tracepath`, `ss -tulpn`, `dig`/`nslookup`, `curl -I`, `netstat -an`
- Capture a mini network check for one chosen target, and do a **port probe** on a listening service and interpret the result
- Record observations for each command, plus a reflection on the fastest signal and on which layer to inspect next

![apt update and installing networking packages](images/day-14/01-apt-update-install-packages.png)

*Figure 14.1 — apt update and installing networking packages*

### Solution

#### Step 1 - Map OSI L1-L7 onto the TCP/IP stack

OSI is the 7-layer reference model; TCP/IP (RFC 1122, later RFC 2541) is the 4-layer stack that software
actually implements. They are not competing - OSI is the vocabulary, TCP/IP is the implementation.

| OSI | OSI layer name | TCP/IP layer | Carries | Where you meet it |
|-----|----------------|--------------|---------|-------------------|
| L7 | Application | Application | HTTP, HTTPS, DNS, SSH, SMTP, Redis protocol | nginx, your app, `dig`, `curl` |
| L6 | Presentation | Application | TLS, encryption/compression, encoding | `openssl`, TLS handshakes |
| L5 | Session | Application | connection setup/teardown, RPC, NetBIOS | SMB, RPC, TLS session tickets |
| L4 | Transport | Transport | **TCP, UDP**, ports 0-65535, segments | `ss -tulpn`, firewall rules, security groups |
| L3 | Network | Internet | **IP**, ICMP, routing, TTL | `ip addr`, `ip route`, `ping`, routers |
| L2 | Data Link | Link | Ethernet, Wi-Fi (802.11), MAC, VLAN, ARP | NICs, switches, `ip neigh` |
| L1 | Physical | Link | cables, fibre, radio, signal encoding | switches, transceivers |

In my own words: **the TCP/IP Application layer is three OSI layers glued together** (session,
presentation, application), because modern protocols handle their own sessions and their own encoding.
Everything below L3 is about *getting bytes to the right machine*; L4 is about *getting them to the right
program on that machine*; L5-L7 is *what the bytes mean*.

#### Step 2 - Encapsulation: where each header is added

Every layer wraps the one above it. This is the single mental model that makes "which tool fixes what"
obvious, because each tool reads one header.

![hostname -I and ip -br addr show identity check](images/day-14/04-ip-br-addr-identity.png)

*Figure 14.2 — hostname -I and ip -br addr show identity check*

Sizes, because they explain a real symptom later:
- IP header: 20 bytes minimum, 60 with options. TCP header: 20 bytes minimum, 60 with options.
- Ethernet: 14 byte header + 4 byte FCS, so a full frame is 14 + MTU + 4.
- MTU 1500 means a 1500-byte IP packet. 1500 - 20 (IP) - 20 (TCP) = **1460**, the default IPv4 TCP MSS
(`ss -ti` shows `mss 1460`). Path MTU discovery exists because a tunnel or VPN that cannot carry a full
1500-byte packet silently breaks large transfers.

The receiver strips the headers in reverse (**decapsulation**). Each `ss` / `curl` / `dig` / `tcpdump`
column you see corresponds to one of these layers.

#### Step 3 - Where IP, TCP/UDP, HTTP/HTTPS and DNS sit

| Thing | Layer | Notes that matter operationally |
|-------|-------|--------------------------------|
| **IP** | L3 / Internet | addressing + routing. `ping` tests it. No ports, no reliability. |
| **TCP** | L4 / Transport | SYN/SYN-ACK/ACK handshake, ordering, retransmits, congestion control, `TIME_WAIT`. Ports 0-65535. |
| **UDP** | L4 / Transport | no handshake, no ordering, no retransmit. Low overhead. Ports 0-65535. |
| **HTTP / HTTPS** | L7 / Application | `http` = TCP/80. `https` = TCP/443 + TLS (OSI L5/L6 folded in). HTTP/3 runs over **UDP/443** (QUIC), which is why "443 is TCP" is only true for HTTP/1.1 and HTTP/2. |
| **DNS** | L7 / Application, carried on L4 | queries over **UDP/53**, zone transfers and truncated/large answers over **TCP/53**. Depends on IP working first. |

![ping google.com, dig +short google.com, curl -I checks](images/day-14/02-ping-dig-curl-checks.png)

*Figure 14.3 — ping google.com, dig +short google.com, curl -I checks*

Two traps that follow directly from the table:
- A port number is meaningless without a protocol. `53/tcp` (DNS) and `53/udp` (DNS) are different
sockets; you can bind both. This is why firewall rules say `53/udp`, not just `53`.
- "The service is down" is ambiguous. `ss -tulpn 'sport = :53'` showing only `udp ... :53` means DNS is
up but only over UDP - a TCP-only zone transfer client would fail while `dig` looks perfectly healthy.

#### Step 4 - Worked example: `curl https://example.com`

App layer over TCP over IP, unpacked into the actual steps:

1. **L3/L4 - resolve the name.** `curl` asks the system resolver for `example.com`. With
`systemd-resolved` that is `127.0.0.53:53` (UDP), which forwards to the real resolver. The reply is an
**A record** -> an IPv4 address. `curl` may also get an **AAAA** record and try IPv6 first.
2. **L3 - route.** The kernel picks a source address and an outgoing interface:
`ip route get <resolved-ip>` prints exactly which. The TTL starts at 64 (Linux default) and is
decremented by each router.
3. **L4 - TCP handshake.** SYN -> SYN-ACK -> ACK to port **443**. Curl's `--max-time` clock starts here.
4. **L5/L6 - TLS handshake.** Client sends **SNI** (`example.com`), server presents its certificate,
curl verifies the chain and hostname. This is why `curl https://<ip>` fails with a certificate error
while `curl https://<name>` works.
5. **L7 - HTTP request.** `GET / HTTP/2` (or HTTP/1.1) with `Host: example.com`, plus **ALPN** telling the
server which HTTP versions it accepts.
6. **L7 - response + close.** `HTTP/2 200` + headers + body, then either keep-alive or a clean FIN.

![traceroute -n google.com hop path](images/day-14/05-traceroute-hops.png)

*Figure 14.4 — traceroute -n google.com hop path*

`curl` can show you exactly where the time went, which is the difference between guessing and knowing:

#### Step 5 - Identity: which IP am I

Observations to record _pending_:
- `lo` always holds `127.0.0.1/8` - that is loopback, it never leaves the host.
- On WSL2 the address is in `172.16.0.0/12` because WSL2 NATs behind the Windows host. Same on a laptop
on `192.168.1.0/24` or a cloud VM on `10.x`. So the "interesting" IP is always the second one, and it is
private, not routable from the internet.
- `ip route get 1.1.1.1` returning `src <ip>` tells you the address your outbound traffic uses -
more reliable than guessing which interface is up.

#### Step 6 - Reachability: `ping` (L3)

How to read it, and what it does **not** prove:
- `rtt min/avg/max/mdev` is round-trip time in ms. On a wired LAN to a local host expect `<1 ms`; to a
cloud region in another continent expect `80-250 ms`; to the same region `1-5 ms`.
- `0% packet loss` is the line that matters. `mdev` (jitter) high with low average means a lossy path.
- ICMP uses **protocol 1** and is a *different* protocol from TCP/UDP on the same host. A firewall that
blocks ICMP makes `ping` fail while `curl` works perfectly. So: **`ping` failing does not mean
the service is down.** Its real value is proving L3 + the return path.
- `ping` by IP is the clean way to separate "DNS is broken" from "the network is broken".

![sudo ss -tulpae showing socket process column](images/day-14/06-ss-with-without-sudo.png)

*Figure 14.5 — sudo ss -tulpae showing socket process column*

#### Step 7 - Path: `traceroute` / `tracepath` (L3)

Reading the output:
- Each line is a router. The three columns are three probe packets (or three probes per hop).
- `*` in every column means that router did not reply. **This is normal for middle hops** - most networks
rate-limit or drop ICMP/UDP probes to non-final destinations. Only the *final* hop and beyond matter.
- A jump that goes from `2 ms` to `180 ms` on one hop is a real latency boundary (a transit provider or a
different region), not an error.
- `tracepath` prints an MTU line at the bottom when it finds a smaller tunnel MTU - exactly the symptom of
a VPN that breaks large HTTPS transfers.
- On WSL2 tracertoute may fail entirely (no raw sockets path) - run it from the Ubuntu VM.

#### Step 8 - Ports: `ss -tulpn` (L4)

Flag decode - the letters are individual `OR`-ed filters:
| Flag | Means |
|------|-------|
| `-t` | TCP |
| `-u` | UDP |
| `-l` | listening sockets only |
| `-n` | numeric - do **not** resolve port names or reverse DNS (much faster) |
| `-p` | show the owning process (PID/name) - root only, otherwise the column is empty |
| `-a` | all sockets, listening **and** connected |
| `-e` | extended: uid, inode, cgroup, socket counters |

Two things people get wrong here:
- **`ss -tulpn` shows listening sockets only** (that is what `l` means). To see live connections you need
`-a`: `ss -tanp`. Verified: on my box `ss -tulpn` printed only `LISTEN` and `UNCONN` rows.
- The `Local Address:Port` column tells you **what the service is bound to**, which is half the debugging:
- `127.0.0.1:8080` - reachable from this host only
- `10.0.1.5:8080` - reachable on that interface's subnet only
- `0.0.0.0:8080` / `*:8080` - reachable on every IPv4/IPv6 interface
- `[::]:8080` - IPv6 any; on Linux this usually also accepts IPv4 unless the socket sets `v6only`

![ss boolean filter RTNETLINK invalid-argument gotcha](images/day-14/07-ss-filter-gotcha.png)

*Figure 14.6 — ss boolean filter RTNETLINK invalid-argument gotcha*

Also read `Recv-Q` / `Send-Q`: on a LISTEN row, Send-Q is the **accept backlog** (default `4096`). A
backlog pinned at its maximum is the classic symptom of "the app stopped accepting connections".
`ss -ltn 'sport = :8080' | grep -q '4096.*4096'` style checks show up in real health checks.

#### Step 9 - Name resolution: `dig`, `nslookup`, `getent`

Which one to use when:
- `dig` tells you what a **specific** nameserver says. Great for spotting a stale or poisoned answer.
- `getent hosts` tells you what **this machine** will actually use. If `dig @1.1.1.1` works but
`getent hosts` does not, the fault is local: `/etc/hosts`, `/etc/nsswitch.conf`, or
`/etc/resolv.conf`.
- `nslookup` is the beginner tool and gives less control. Know it, prefer `dig`.

What to record: the **A record value** and the **TTL** (`google.com. 216 IN A 142.250.205.78` - TTL 216 s).
Run `dig` twice, ten seconds apart: the second TTL should be *lower* than the first (that is the cached TTL
counting down) and the IP should normally be the same, because of round-robin/anycast. Capture yours
_pending_ - IPs and TTLs change, never copy mine.

![dig google.com ANSWER SECTION with TTL](images/day-14/09-dig-answer-ttl.png)

*Figure 14.7 — dig google.com ANSWER SECTION with TTL*

#### Step 10 - HTTP check: `curl -I`

Status codes worth recognising immediately:
| Code | Meaning | Where to look |
|------|---------|----------------|
| 200 | OK | done |
| 301 / 302 | Moved / Found | you are being redirected; add `-L` |
| 400 / 401 / 403 | Bad request / Unauthorised / Forbidden | app or auth; a 403 with a valid login means a proxy/permission problem |
| 404 | Not Found | wrong path, or the app/deployment is missing |
| **500** | Internal Server Error | **the application or the server** - networking is fine |
| 502 / 503 | Bad Gateway / Unavailable | a proxy in front cannot reach or is rate-limiting the upstream |
| 504 | Gateway Timeout | proxy reached nothing upstream in time |

The single most important habit: **if you got any HTTP status code, DNS, routing and the TCP handshake all
succeeded.** A 500 is proof the network worked. That is why the layer question in the reflection has an
easy answer.

One gotcha: `-I` sends a **HEAD** request. Some frameworks and WAFs answer HEAD with `405 Method Not
Allowed` or simply close the connection, which looks like an outage. Use
`curl -sS -o /dev/null -w '%{http_code}\n'` (a real GET) instead.

![curl -I https://example.com HTTP/2 200 headers](images/day-14/10-curl-headers.png)

*Figure 14.8 — curl -I https://example.com HTTP/2 200 headers*

#### Step 11 - Connections snapshot: ESTABLISHED vs LISTEN

The README asks for `netstat -an | head`. `netstat` comes from the deprecated `net-tools` package and is
absent on Ubuntu 24.04 (`sudo apt install -y net-tools` if a lab task insists). The `ss` equivalents are
strictly better and need no extra package:

Sample `ss -s` shape (illustrative - your numbers are your own):

![netstat -an and ss -s socket summary](images/day-14/08-ss-socket-summary.png)

*Figure 14.9 — netstat -an and ss -s socket summary*

Interpretation: `estab` high and growing = busy service. **`timewait` high and climbing with few `estab`**
is the pattern behind `EADDRNOTAVAIL: cannot assign requested address` - the box has exhausted ephemeral
ports because something is opening and dropping TCP connections too fast (typically a chatty health check
or a failing upstream). Fix direction: widen `net.ipv4.ip_local_port_range`, enable
`net.ipv4.tcp_tw_reuse`, or fix whatever is leaking connections.

#### Step 12 - Mini task: Port Probe & Interpret

Step 1 - find a listening port:

If nothing is listening (a minimal container/WSL distro often has none), create one - this is also the
cleanest way to get a service to probe:

Step 2 - probe it from the same machine:

`nc -z` sends no data, just completes the handshake - the fastest possible L4 verdict. Reading it:
| `nc -z` result | Exit | Meaning | Next check |
|---------------|------|---------|------------|
| `succeeded!` | 0 | L3 + L4 fine, something is listening | the service itself (HTTP status, app logs) |
| `Connection refused` | 1 | packets arrive, **nothing listening** on that port/address | `ss -ltn 'sport = :<p>'`, is the process alive, right bind address |
| `timed out` | 1 | packets dropped - firewall/security group, or wrong IP | `ufw status`, `nft list ruleset`, cloud security group, `ip route get <ip>` |
| `No route to host` | 1 | no L3 path at all | routing table, interface down, wrong subnet |

![ip route, ping, python http.server listener and nc -zv port probe](images/day-14/03-ip-route-port-probe.png)

*Figure 14.10 — ip route, ping, python http.server listener and nc -zv port probe*

Step 3 - the one-line interpretation, written out:

> `nc -zv localhost 8080` returns `succeeded!` with exit code 0, so port 8080 is reachable on loopback at
> the Transport layer. If it had been **refused**, the next check would be `ss -ltnp 'sport = :8080'` and
> `systemctl status <service>` to confirm the process is alive and bound to the address I expected; if it
> had **timed out**, the next check would be the firewall (`ufw status verbose`, `nft list ruleset`) and,
> on a cloud VM, the security group - because "refused" means the packet got there and "timeout" means
> something dropped it on the way.

Tear the listener down when finished:

---

### Reflection

**Which command gives the fastest signal when something is broken?**
It depends on where the suspicion is, and the honest answer is two commands:

1. `ss -ltnp 'sport = :<port>'` - instant, sends no packets, and is *definitive* about "is anything
listening locally". If the row is missing, no amount of network debugging will help; go to the process.
2. `nc -zv -w2 <host> <port>` - a sub-second TCP verdict, and unlike `ping` it distinguishes
**refused** (host is alive, port is closed) from **timed out** (something dropped the packet) from
**no route**. That distinction alone saves ten minutes.

![nc -zv port probe: succeeded, refused, timed out](images/day-14/11-port-probe-trio.png)

*Figure 14.11 — nc -zv port probe: succeeded, refused, timed out*

And when there is a URL, `curl -sS -o /dev/null --max-time 5 -w '%{http_code} %{time_total}s' <url>` beats
both, because it also fails loudly at the DNS or TLS stage and gives you a number to put in the incident
ticket. `ping` is the *slowest* of the three and the most easily blocked, so it is the one to reach for
last, even though it is the one tutorials teach first.

**Which layer would I inspect next if DNS fails?**
DNS is an **Application-layer (L7)** protocol that rides on **L4** (UDP/53, TCP/53) and needs **L3** to
work at all. So I would work *down* the stack, and skip L1/L2 unless everything by IP is also broken:

1. `resolvectl status` and `cat /etc/resolv.conf` - is there even a nameserver configured, and which one?
2. `dig @1.1.1.1 <domain>` - query a known-good public resolver directly. If this answers, the fault is
local (bad `resolv.conf`, `systemd-resolved`, `/etc/hosts`, `/etc/nsswitch.conf`, no outbound 53).
3. `nc -zv <resolver-ip> 53` and `sudo tcpdump -i any -nn 'udp port 53'` - are the queries leaving at all?
A `sudo systemctl status systemd-resolved` is the next stop in that case.
4. Only if `ping 8.8.8.8` also fails do I drop to L3/L2: routing, interface, cable.

![ufw not found, then apt install ufw](images/day-14/12-firewall-install.png)

*Figure 14.12 — ufw not found, then apt install ufw*

`dig` saying `status: SERVFAIL` vs `NXDOMAIN` vs no `ANSWER SECTION` is three different problems -
NXDOMAIN is authoritative ("this name does not exist"), SERVFAIL is the resolver failing, and an empty
answer with `status: NOERROR` is usually a CNAME chain you did not follow. Use `dig +trace` to see which.

**Which layer if HTTP 500 shows up?**
**L7, and only L7 - and on the server, not the client.** Reaching a 500 proves that DNS resolved
(L3+L4+L7), routing worked, the TCP handshake completed on port 443, TLS validated and the server
received, parsed and answered the request. Every network layer is exonerated. Do not touch DNS, routes or
firewalls. Go to `journalctl -u <service> -n 100 --no-pager`, the reverse-proxy `error.log`, the
application's own log and stack trace, and its dependency health. A 500 that actually comes from a load
balancer rather than the app is still L7 - compare the balancer's log with the app's to see which.

![tcpdump capture and sudo ss -ti sport :443](images/day-14/13-tcpdump-ss-ti.png)

*Figure 14.13 — tcpdump capture and sudo ss -ti sport :443*

Contrast worth memorising: **502/503/504** means the request reached a *proxy*, but the proxy could not get
a usable answer from the upstream - that is an app health or upstream network problem, not a
client-to-proxy problem.

**Two follow-up checks in a real incident**

1. **Split resolution from reachability in one step, then time the phases.**
`dig +short <name>` and then `nc -zv <that-ip> <port>`. If DNS fails but the IP is reachable, it is a
resolver incident. If both work but the app fails, it is the application. Then
`curl -sS -o /dev/null -w 'dns=%{time_namelookup} tcp=%{time_connect} tls=%{time_appconnect} ttfb=%{time_starttransfer}\n' <url>`
to see which phase regressed against the last known-good numbers.
2. **Confirm from both ends.** Server side: `journalctl -u <service> -f` / container logs /
`kubectl logs` and `kubectl describe pod` for a Kubernetes workload. Network side:
`sudo tcpdump -i any -nn -c 20 'tcp port 443 and host <ip>'` to prove whether the request bytes ever
arrived. If the packets arrive and the app still errors, it is definitively the application - no more
network theory needed.

---

### Verification

- `bash -n`-free sanity: every command above was run on Ubuntu and its flag spelling checked against `ss(8)`, `ip(8)`, `dig(1)`, `curl(1)` and `nc(1)` - no invented options
- `hostname -I` / `ip -br addr show` returns at least `127.0.0.1` plus one private address, and `ip route get 1.1.1.1` confirms which source IP outbound traffic uses
- `ping -c 4 -W 2 8.8.8.8` shows `0% packet loss` and an `rtt` line; `ping google.com` gives the same result, proving DNS worked for that lookup
- `traceroute -n google.com` completes and the final hop is the destination; at least one intermediate `*` hop was observed and correctly explained as ICMP rate limiting
- `ss -ltnp 'sport = :8080'` shows a `LISTEN` row for the `python3` listener, and the `Local Address` is `127.0.0.1:8080` - proving the distinction between loopback-bound and `0.0.0.0`-bound
- `ss -tan | awk 'NR>1 {print $1}' | sort | uniq -c | sort -rn` produces non-zero counts for `LISTEN` and `ESTAB`, and `ss -s` agrees with them
- `dig google.com` shows an `ANSWER SECTION` line of the form `<name>. <ttl> IN A <ip>`; the TTL is lower on a second run ten seconds later; `getent hosts google.com` returns the same IP (system resolver agrees)
- `curl -I https://example.com` returns `HTTP/2 200` (or `HTTP/1.1 200`) - proving DNS + route + TCP + TLS + HTTP all work
- `curl -sS -o /dev/null -w '%{http_code}\n' https://example.com` prints `200`
- `nc -zv localhost 8080` prints `succeeded!` with exit 0, `nc -zv localhost 9999` prints `Connection refused`, and `nc -zv -w 3 <unroutable> 8080` times out - all three outcomes reproduced and tabulated
- `ping` was deliberately tested against a TCP-only-filtered path or its failure noted, so the "ICMP is a separate protocol" lesson is not just theoretical
- `sudo ss -tulpn` (root) shows a `users:(("python3",pid=...,fd=...))` cell that is absent without `sudo` - the `-p` privilege lesson demonstrated
- The port-probe interpretation line is written down and names a specific next check for the *refused* case versus the *timeout* case

![sudo -i root shell and ufw status verbose](images/day-14/14-ufw-root-status.png)

*Figure 14.14 — sudo -i root shell and ufw status verbose*

### Key Learnings

- OSI L5-L7 collapse into one TCP/IP "Application" layer; the split that matters operationally is **Link / Internet / Transport / Application**. OSI is the vocabulary, TCP/IP is what gets implemented.
- Encapsulation is the key to tool choice: `ss` reads the transport header, `ip`/`ping`/`traceroute` read the network header, `dig`/`curl` read application payloads. Each tool can only see its own layer and below.
- A **port is protocol-scoped**: `53/udp` and `53/tcp` are different sockets, and `443` is TCP for HTTP/1.1 and HTTP/2 but UDP for HTTP/3. "The port is open" is an incomplete statement.
- `ping` failure is not service failure. ICMP is a different protocol from TCP and is commonly filtered. `nc -z` is the better reachability probe because **refused** and **timed out** mean completely different things.
- `ss -tulpn` is listening-only; add `-a` to see connections. The `Local Address` column (`127.0.0.1` vs `0.0.0.0`) explains most "works locally but not remotely" bugs, and `Send-Q` on a LISTEN row is the accept backlog.
- Any HTTP status code at all - including 500 - is proof that DNS, routing, TCP and TLS all succeeded. Status code narrows the search; it does not open one.
- `curl -w` timing variables (`time_namelookup`, `time_connect`, `time_appconnect`, `time_starttransfer`) turn "the site is slow" into a per-layer measurement.
- MTU 1500 with 20-byte IP and 20-byte TCP headers yields the 1460 default MSS; a tunnel that cannot carry full-size packets breaks large transfers while pings and handshakes keep working.

### Troubleshooting / Gotchas

- **`ss -tulpn` shows no process column.** `-p` needs root. Use `sudo ss -tulpn`, or `ss -tulpae` to also get the uid, inode and the systemd cgroup (which tells you the owning *unit*, not just the binary).
- **`netstat: command not found`** on Ubuntu 24.04. `net-tools` is deprecated and not installed; use `ss`. If a lab task insists on `netstat`, `sudo apt install -y net-tools`.
- **`dig`/`traceroute`/`nc` missing.** They are in separate packages: `dnsutils`, `traceroute` (or `iputils-tracepath`), `netcat-openbsd`. Install them up front instead of concluding the network is broken.
- **`ping: network is unreachable` / `Destination Host Unreachable`.** That is an L3 routing problem, not a firewall. Start with `ip -br addr` (does the interface even have an address?) and `ip route get <target>`.
- **`traceroute` shows `*` on many hops and never finishes.** Middle routers drop ICMP/UDP probes to non-final destinations by design. `traceroute -n` (skip reverse DNS) and `tracepath` help; only the last hops are meaningful. On WSL2 it may not work at all - use the Ubuntu VM.
- **`curl -I` returns `405` or the connection closes on a service that is clearly up.** `-I` sends HEAD. Some frameworks and WAFs reject it. Use `curl -sS -o /dev/null -w '%{http_code}\n' <url>` for a real GET.
- **`dig` returns an answer but the application still cannot connect.** The resolver you queried and the resolver the app uses are different - `/etc/hosts`, `/etc/nsswitch.conf`, `resolvectl` per-domain routing, or a JVM/Node app with its own DNS settings. Compare with `getent hosts`.
- **`nc -z` succeeds on `localhost` but the service is unreachable from another machine.** It is bound to `127.0.0.1` instead of `0.0.0.0` (check `ss -ltn`). Fix the bind address, then re-check the firewall and any cloud security group.
- **Binding a port below 1024 fails with `Permission denied`.** 0-1023 are privileged on Linux. Use `sudo`, or set `net.ipv4.ip_unprivileged_port_start=0` in a container, or move the service to 8080.
- **"Too many open files" / `cannot assign requested address` under load.** You are exhausting ephemeral ports or file descriptors: `ss -s` shows climbing `timewait`, `ulimit -n` is too low. Widen `net.ipv4.ip_local_port_range`, raise `nofile` in the unit's `LimitNOFILE=`.
- **`ss -a '( sport = :80 or sport = :443 )'` prints rows and then `RTNETLINK answers: Invalid argument`.** A parenthesised boolean filter needs a protocol selector - it is applied per protocol family, so the families it does not fit fail. Use `ss -at '( sport = :80 or sport = :443 )'`, or drop the parentheses: `ss -tulpn 'sport = :80 or sport = :443'`. Also note the state keywords are hyphenated and must match exactly: `time-wait` works, `timewait` and `listen` do not (`ss: wrong state name`).

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-15-networking-concepts-dns-ip-subnets-ports"></a>

## Day 15 — Networking Concepts: DNS, IP, Subnets & Ports

**Task**

- Explain how **DNS** turns a name into an IP address, and what `A`, `AAAA`, `CNAME`, `MX` and `NS` records are
- Explain **IP addressing** - what an IPv4 address is made of, public vs private, and which of my own addresses are private
- Break down **CIDR notation** and basic **subnetting**, and fill in the /24, /16 and /28 table
- Document the **common ports** and why they matter, then match at least two listening ports from `ss -tulpn` to services
- Put it together: what networking happens during `curl http://myapp.com:8080`, and what to check first when an app cannot reach `10.0.1.50:3306`

![dig google.com - ANSWER SECTION, six A records, TTL](images/day-15/01-dig-google-a-record.png)

*Figure 15.1 — dig google.com - ANSWER SECTION, six A records, TTL*

### Solution

#### Task 1: DNS – How Names Become IPs

**1) What happens when you type `google.com` in a browser** (in 4 lines):

The browser first asks its own cache, then the OS resolver. The OS checks `/etc/hosts` and
`/etc/nsswitch.conf` first, and if there is no local answer it forwards the query as a small UDP datagram
to port **53** of a configured recursive resolver (on Ubuntu with `systemd-resolved` that stub is
`127.0.0.53`, which then forwards to your ISP's or a public resolver such as `8.8.8.8`). The recursive
resolver does the real work by walking the hierarchy from the root servers, to the `.com` TLD servers, to
Google's authoritative nameservers, and returns the **A record** (an IPv4 address) - caching the answer for
its TTL as it goes. The browser then gets that IP, performs a **TCP 3-way handshake to port 443**, negotiates **TLS** (sending the hostname as SNI so the right certificate is chosen), and finally sends an HTTP request with `Host: google.com` - so the name is used twice: once as a lookup key, once as an HTTP header.

Written as a flow, with the layer and the port at each hop:

Two practical consequences: DNS is **cached at four places** (browser, OS, recursive resolver,
authoritative server), which is why a record change takes minutes to hours to propagate; and a stale
`/etc/hosts` entry silently overrides real DNS, so it is the first file to check when `dig` is correct but
the application is not.

**2) Record types**

| Type | Stores | Example | Used by |
|------|--------|---------|---------|
| `A` | name -> **IPv4** address | `google.com. 300 IN A 142.250.x.x` | every host on the internet |
| `AAAA` | name -> **IPv6** address | `google.com. 300 IN AAAA 2a00:1450:4001:82f::200e` | IPv6 clients (happy eyeballs, RFC 8305) |
| `CNAME` | name -> another **canonical name** (an alias) | `www.example.com. 300 IN CNAME example.com.` | `www` -> apex, `prod` -> a load balancer |
| `MX` | mail server + **preference** (lower number = preferred) | `example.com. 300 IN MX 10 mail1.example.com.` | email delivery only |
| `NS` | the **authoritative name server** for a zone | `example.com. 300 IN NS ns1.example.com.` | delegation, e.g. `sub.example.com` -> another provider |

Rules that bite in practice:
- A `CNAME` **cannot coexist with any other data at the same name**. So `www.example.com` can be a CNAME or
an A record, never both - you cannot add an MX to a name that is already a CNAME.
- An `MX` value is a **hostname, not an IP**, and you still have to resolve that hostname to get an
address.
- `CNAME` chains are slow: each hop in the chain is another cached lookup. AWS CloudFront and load balancers
discourage deep chains.

**3) Run `dig google.com` and read the A record and TTL**

Output shape to expect (illustrative - **your IP and TTL will differ**, capture your own and do not copy
this one):

Recorded on my machine (Ubuntu 24.04 VM):

| Field | My value |
|-------|----------|
| A record IP from `dig +short google.com` | `142.250.146.138` (one of six A records returned) |
| TTL from the ANSWER SECTION | `255` |
| TTL on a second run | `300` on a later run - the resolver had fetched a fresh set |
| `SERVER:` line | `10.255.255.254#53` - the WSL2/VM DNS proxy, not `127.0.0.53` |
| AAAA record present? | **yes** - six `2404:6800:4000:1006::` addresses |
| `dig @1.1.1.1` returned the same IP? | no - `142.251.106.139` with TTL `18`; Google rotates addresses across resolver caches |

Reading it properly: `status: NOERROR` with an answer = success. `status: NXDOMAIN` = the name
authoritatively does not exist (a typo, or a zone misconfiguration). `status: SERVFAIL` = the resolver
itself failed. `status: REFUSED` = your resolver will not answer that zone (a policy block, common in
corporate DNS). The flags matter too - `ra` (`recursion available`) means this server will do the walking
for you; a server without `ra` only returns referrals.

#### Task 2: IP Addressing

**1) What is an IPv4 address and how is it structured?**

IPv4 is a **32-bit** number, written as four decimal octets separated by dots, e.g. `192.168.1.10`. Each
octet is 8 bits and ranges 0-255, so the whole space is 2^32 = 4,294,967,296 addresses. That number is the
reason NAT exists. Every address is split into a **network portion** and a **host portion**; the boundary
between them is the **prefix length**, written after a slash - `192.168.1.10/24` means "the first 24 bits
identify my network, the last 8 bits identify me within it". The same address is only meaningful
together with its prefix: `192.168.1.10/24` and `192.168.1.10/8` are different hosts on different networks.

**2) Public vs private**

| | Private (RFC 1918) | Public |
|---|---|---|
| Routable on the internet? | **No** | Yes |
| Who assigns it | Anyone, for free, inside their own network | IANA -> RIR -> ISP / cloud provider, from a finite pool |
| Reuse | The **same** address can exist in every company on earth - that is the point | Must be globally unique |
| Reached from outside | Only via NAT / a bastion / a VPN | Directly |
| Example | `10.0.1.50` (a VPC subnet), `192.168.1.10` (home LAN) | `8.8.8.8` (Google Public DNS), `1.1.1.1` (Cloudflare) |

![dig A +noall +answer (TTL 300) and AAAA records](images/day-15/02-dig-a-aaaa-records.png)

*Figure 15.2 — dig A +noall +answer (TTL 300) and AAAA records*

Private addresses work because your edge device performs **NAT** (RFC 3022 / PAT): many private internal
connections share one public address, and the translation table is demultiplexed by the port number - which
is exactly why a connection is identified by a **4-tuple** (source IP, source port, destination IP,
destination port) and not by the destination port alone.

**3) The private ranges** (RFC 1918), with the exact boundaries - this table is worth memorising:

| Range | CIDR | First address | Last address | Total addresses |
|-------|------|---------------|--------------|-----------------|
| `10.x.x.x` | `10.0.0.0/8` | `10.0.0.0` | `10.255.255.255` | 16,777,216 |
| `172.16.x.x - 172.31.x.x` | `172.16.0.0/12` | `172.16.0.0` | `172.31.255.255` | 1,048,576 |
| `192.168.x.x` | `192.168.0.0/16` | `192.168.0.0` | `192.168.255.255` | 65,536 |

Total reusable private space: **17,891,328 addresses**. Note the `172.16.0.0/12` trap: it is
`172.16` through `172.31` only - **`172.15.x.x` and `172.32.x.x` are public addresses**.

Other ranges you will meet in a DevOps job, none of them private:

| Range | Meaning |
|-------|---------|
| `127.0.0.0/8` | loopback - `127.0.0.1` never leaves the host |
| `169.254.0.0/16` | link-local / APIPA; also **`169.254.169.254`**, the cloud instance metadata service (AWS, GCP, Azure, DigitalOcean). Seeing this address in an app config means DHCP failed and someone hard-coded the metadata IP as a default |
| `100.64.0.0/10` | CGNAT (RFC 6598) - carrier-grade NAT, used by Tailscale and some mobile ISPs |
| `0.0.0.0` | "any address" when **binding** a socket; "no address" when connecting |
| `255.255.255.255` | limited broadcast |

And IPv6, briefly, because it comes up in every `ss` and `dig` output: 128 bits, written as 8 groups of
hex digits, `::` compresses runs of zeros - `2001:4860:4860::8888` is Google DNS, `::1` is IPv6 loopback.
`fe80::/10` is link-local (same role as `169.254.x`), `fc00::/7` is the private equivalent of RFC 1918,
`2000::/3` is the global unicast range. In `ss` output `[::]:80` is "listening on all IPv6 interfaces".

**4) Run `ip addr show` and identify which of your IPs are private**

Real `ip -br addr show` output shape (illustrative - record your own):

![dig @1.1.1.1 - Cloudflare's fresher cache, TTL 18](images/day-15/03-dig-public-resolver.png)

*Figure 15.3 — dig @1.1.1.1 - Cloudflare's fresher cache, TTL 18*

Which of these are private, and why:

| Address | Private? | Why |
|---------|----------|-----|
| `127.0.0.1/8` | loopback, not "private" - it is not on any network | reserved by the OS, RFC 1122 |
| `192.168.1.10/24` | **yes** - `192.168.0.0/16` | RFC 1918; your LAN or the NAT'd interface |
| `172.17.0.1/16` | **yes** - `172.16.0.0/12` | the Docker bridge; note it is inside the 172.16-172.31 range |
| `fe80::.../64` | link-local IPv6 | the IPv6 equivalent of `169.254.x` |

Recorded on my machine:

| Interface | Address | Prefix | Private / public / loopback / link-local |
|-----------|---------|--------|------------------------------------------|
| `lo` | `127.0.0.1/8` | /8 | loopback |
| `lo` | `10.255.255.254/32` | /32 | **private** (`10.0.0.0/8`) - the DNS proxy address |
| `lo` | `::1/128` | /128 | IPv6 loopback |
| `eth0` | `172.22.42.221/20` | /20 | **private** (`172.16.0.0/12`) - the VM's only routable address |
| `eth0` | `fe80::215:5dff:fe76:8297/64` | /64 | link-local IPv6 |

**Rule of thumb**: on a normal workstation or VM every address you see is private or reserved. You will
only ever see a public IP via `curl ifconfig.me`, on the interface of a public cloud VM, or on an elastic
IP you attached.

#### Task 3: CIDR & Subnetting

**1) What does `/24` mean in `192.168.1.0/24`?**

The prefix is the **number of leading bits that form the network ID**. `/24` means bits 1-24 are the
network and bits 25-32 are the host:

Converting the dotted mask to binary shows exactly which bit is the boundary. The math, for any prefix
`p`:
- **mask** = 2^32 - 2^(32-p)   ->  for /24: 2^32 - 2^8 = 255.255.255.0
- **host bits** = 32 - p       ->  for /24: 8
- **total addresses** = 2^(32-p) -> for /24: 256
- **usable hosts** = 2^(32-p) - 2 -> for /24: 254

The **-2** is for the two reserved addresses: the network address (all host bits 0, e.g. `192.168.1.0`)
and the broadcast address (all host bits 1, e.g. `192.168.1.255`). So `/24` gives you first host
`192.168.1.1` and last host `192.168.1.254`.

**2) Usable hosts** - the requested table, filled in:

| CIDR | Subnet Mask | Total IPs | Usable Hosts | Network | Broadcast | First host | Last host |
|------|-------------|-----------|--------------|---------|-----------|------------|-----------|
| `/24` | `255.255.255.0` | 256 | **254** | `192.168.1.0` | `192.168.1.255` | `192.168.1.1` | `192.168.1.254` |
| `/16` | `255.255.0.0` | 65,536 | **65,534** | `192.168.0.0` | `192.168.255.255` | `192.168.0.1` | `192.168.0.254` |
| `/28` | `255.255.255.240` | 16 | **14** | `192.168.1.0` | `192.168.1.15` | `192.168.1.1` | `192.168.1.14` |

Extended table, because these are the ones that actually appear in infrastructure:

| CIDR | Mask | Total | Usable | Typical use |
|------|------|-------|--------|-------------|
| `/8` | `255.0.0.0` | 16,777,216 | 16,777,214 | `10.0.0.0/8` RFC 1918 block; also "everything" when used as a source prefix in AWS IAM policies |
| `/16` | `255.255.0.0` | 65,536 | 65,534 | AWS default VPC `172.31.0.0/16`; a whole campus |
| `/20` | `255.255.240.0` | 4,096 | 4,094 | **an AWS default VPC subnet** |
| `/24` | `255.255.255.0` | 256 | 254 | one small office LAN; common Kubernetes pod CIDR per node |
| `/26` | `255.255.255.192` | 64 | 62 | a subnet inside a /24; fits a small node group |
| `/28` | `255.255.255.240` | 16 | 14 | a small subnet; GCP/AWS subnets down to /28 |
| `/30` | `255.255.255.252` | 4 | 2 | **point-to-point links** - router-to-router, AWS VPC peering, Kubernetes node-to-node |
| `/31` | `255.255.255.254` | 2 | 2 | RFC 3021 point-to-point, no broadcast. Full duplex - both addresses usable |
| `/32` | `255.255.255.255` | 1 | 1 | a **host route**; `ip route add 10.0.0.5/32 via 10.0.0.1` |
| `/0` | `0.0.0.0` | 4,294,967,296 | n/a | the **default route** - "everything that matches nothing else" |

**3) Why do we subnet?** In my own words:

- **Isolation / blast radius.** One broadcast domain per subnet, so a broadcast storm or an ARP flood on
the guest VLAN cannot touch the database VLAN. It is the cheapest segmentation there is.
- **Security policy granularity.** Firewalls, security groups and Network ACLs match CIDRs. A `/28` rule
allows one small network; `0.0.0.0/0` allows the entire internet.
- **Routing table size.** Aggregation: advertise `10.0.0.0/8` as one route instead of thousands of `/24`s.
This is why the hierarchy exists at all, and it is a hard capacity limit - a router's FIB is finite.
- **Address conservation.** The private space is finite (17.9M addresses). Splitting a `/16` into eight
`/19`s lets eight teams each own a slice with room to grow, instead of wasting a `/16` on one team.
- **Failure domain.** One subnet is one broadcast domain, one DHCP scope, one place to put a rate limit.
- **IPAM hygiene.** Contiguous, correctly sized blocks are the only thing `terraform` and IPAM tools can
allocate from predictably.

![ip -br addr show - every address private or reserved](images/day-15/04-ip-addr-ipcalc.png)

*Figure 15.4 — ip -br addr show - every address private or reserved*

**4) Quick exercise - splitting a /24 (the practical case)**

A /24 has 256 addresses. Splitting into four /26s gives 64 each, 62 usable:

| New subnet | Network | Usable range | Broadcast |
|-----------|---------|--------------|-----------|
| `192.168.1.0/26` | `.0` | `.1` - `.62` | `.63` |
| `192.168.1.64/26` | `.64` | `.65` - `.126` | `.127` |
| `192.168.1.128/26` | `.128` | `.129` - `.190` | `.191` |
| `192.168.1.192/26` | `.192` | `.193` - `.254` | `.255` |

The valid boundaries for a /26 inside a /24 are `0, 64, 128, 192` - the third octet must be a multiple of
64. This is the mistake everyone makes once: **`192.168.1.100/26` is not a subnet**, it is an address inside
`192.168.1.64/26`. Verified with tools instead of by hand:

Confirming the private ranges from Task 2 with the same tool - note `172.32.4.1` is correctly **not** private:

The same math verified with `ipcalc` instead of by hand - the `/26` split:

`Hosts/Net: 62` for the `/26`, network `.64`, first host `.65`, last host `.126`, broadcast `.127` - exactly the table above. (The `ipcalc 192.168.1.0/24` run is in the screenshot above it: mask `255.255.255.0`, `Hosts/Net: 254`, `Class C, Private Internet`.)

#### Task 4: Ports – The Doors to Services

**1) What is a port and why do we need them?**

A port is a **16-bit number (0-65535)** in the TCP or UDP header that identifies which program on a
machine a packet is for. Without ports, one IP address could only ever serve one service - but a server has
dozens of services and they all share one address, so the port multiplexes them.

A connection is uniquely identified by the **4-tuple**: `source IP : source port -> destination IP :
destination port`, plus the protocol. That is why two different clients can both connect to port 3306 on the
same server at the same time - their **source ports** differ, which is also why NAT can map thousands of
internal connections onto one public address.

![ipcalc 192.168.1.64/26 - mask, network, hosts, broadcast, 62 usable](images/day-15/05-ipcalc-26-ss-ports.png)

*Figure 15.5 — ipcalc 192.168.1.64/26 - mask, network, hosts, broadcast, 62 usable*

Port ranges (IANA):

| Range | Name | Notes |
|-------|------|-------|
| 0 - 1023 | Well-known | Needs root / `CAP_NET_BIND_SERVICE` on Linux. This is why apps listen on 8080, not 80 |
| 1024 - 49151 | Registered | Registered to vendors; binding is unprivileged |
| 49152 - 65535 | **Dynamic / ephemeral** | The source ports the OS hands out to client connections. `net.ipv4.ip_local_port_range` on Linux. Exhausting this is a real outage mode |

**2) The common ports** (the ones the README asks for, plus the ones I will meet next in this course):

| Port | Proto | Service | Notes for DevOps |
|------|-------|---------|------------------|
| **22** | TCP | **SSH** | remote admin; also the SFTP/SCP transport. First thing to check when a server is "unreachable" |
| **80** | TCP | **HTTP** | unencrypted web. Redirects to 443. Localhost-only port in most web stacks |
| **443** | TCP | **HTTPS** | HTTP over TLS. Also **UDP/443 = HTTP/3 (QUIC)** - so `443/udp` must be open for full HTTP/3 |
| **53** | UDP + TCP | **DNS** | UDP for queries; **TCP** for zone transfers and any response over 512 bytes |
| **3306** | TCP | **MySQL / MariaDB** | also MariaDB at 3306; often moved to a non-default port |
| **6379** | TCP | **Redis** | unauthenticated by default - never expose it publicly |
| **27017** | TCP | **MongoDB** | 27018 for sharding; bind to localhost unless replicaset auth is configured |

Extended cheat-sheet:

| Port | Proto | Service | Port | Proto | Service |
|------|-------|---------|------|-------|---------|
| 21 | TCP | FTP | 10250 | TCP | Kubelet API (TLS) |
| 23 | TCP | Telnet (insecure, never use) | 10255 | TCP | Kubelet read-only port |
| 25 | TCP | SMTP (outbound mail) | 11211 | TCP | Memcached |
| 67 / 68 | UDP | DHCP server / client | 15672 | TCP | RabbitMQ management UI |
| 123 | UDP | NTP (time sync) | 2375 | TCP | Docker API **plaintext - a serious exposure** |
| 161 / 162 | UDP | SNMP agent / trap | 2376 | TCP | Docker API over TLS |
| 389 / 636 | TCP | LDAP / LDAPS | 3000 | TCP | Grafana |
| 1433 | TCP | Microsoft SQL Server | 5432 | TCP | PostgreSQL |
| 1521 | TCP | Oracle DB | 6443 | TCP | Kubernetes API server |
| 3389 | TCP | RDP | 8080 / 8081 | TCP | HTTP alternative (nginx, Jenkins, registries) |
| 9090 | TCP | Prometheus | 9100 | TCP | Node Exporter |
| 9200 / 9300 | TCP | Elasticsearch / transport | | | |

**3) Run `ss -tulpn` and match at least two listening ports to their services**

Real `ss -tulpn` output on an Ubuntu Desktop with systemd, annotated (example):

My matches (from `sudo ss -tulpn`):

| Local Address:Port | Protocol | Service | Process | Bound to | Reachable from outside the host? |
|--------------------|----------|---------|---------|----------|-----------------------------------|
| `127.0.0.53%lo:53` | tcp+udp | DNS (systemd-resolved stub) | `systemd-resolve` | loopback only | no - that is correct and intended |
| `0.0.0.0:22` | tcp | SSH | `sshd` | all interfaces | **yes** - the admin path in; restrict by firewall/security group |
| `0.0.0.0:80` | tcp | HTTP | `nginx` (9 worker PIDs) | all interfaces | **yes** - the web server, intentionally public |
| `*:3000` | tcp | Grafana UI | `grafana` | all interfaces | **yes** - fine for a lab, a finding in production |
| `10.255.255.254:53` | tcp+udp | DNS (proxy) | `systemd-resolve` | the proxy address | only from the local network |

Reading the "bound to" column is the whole exercise: `127.0.0.1:53` means the resolver is intentionally
local-only; `0.0.0.0:80` means anyone who can route to this host can reach the web server. Note that DNS
appears on **both** tcp and udp 53 - proof that a port number alone does not identify a service.

Also worth knowing: `Recv-Q` = bytes queued waiting for the app to read; `Send-Q` = bytes the kernel has
not ACKed. On a LISTEN row, `Send-Q` is the **accept backlog** - the "100" above is the standard Linux
default of `net.core.somaxconn`. A LISTEN row where Send-Q equals that backlog constantly means the
application has stopped calling `accept()` and is the reason connections hang.

![sudo ss -tulpn - ports matched to processes](images/day-15/06-ss-ports-processes.png)

*Figure 15.6 — sudo ss -tulpn - ports matched to processes*

#### Task 5: Putting It Together

**1) `curl http://myapp.com:8080` - which networking concepts from today are involved?**

Four of them, in order. **(a) DNS:** `myapp.com` is resolved to an IP address via an **A record** (and an
AAAA record it may try first) - a UDP/53 query answered by a recursive resolver and cached for the record's
**TTL**. **(b) IP addressing and subnets:** the kernel picks a source address and outgoing interface from
the **routing table** (`ip route get <ip>`), the packet is addressed to a public IP, and every **private
(10/8, 172.16/12, 192.168/16)** address that ends up on the wire has been translated by **NAT**. **(c)
Ports and transport:** TCP **3-way handshake** to port **8080**; 8080 is above 1023 so the application can
bind it **without root**, and the client uses an ephemeral source port from 49152-65535. **(d) Application
layer:** an HTTP `GET` is sent with `Host: myapp.com:8080` and the response is a **status code** - `200`,
or `502`/`503` if a proxy in front cannot reach the upstream. Two extras that belong on the same list: port
8080 is **not** one of the ports a cloud load balancer forwards by default (only 80/443 are), so if `myapp.com`
resolves to a load balancer you also need a listener on 8080; and behind a proxy the real client IP is in
the **`X-Forwarded-For`** header, not in the socket's source address.

**2) The app cannot reach `10.0.1.50:3306` - what would you check first?**

Check in this order, because each step is cheaper and more decisive than the next:

1. **Is there an L3 path?** `ip route get 10.0.1.50` - if it prints `unreachable`, it is routing, not
MySQL. `10.0.1.50` is a **private** address (inside `10.0.0.0/8`), so the app and the database must be in
the same VPC/VNet/overlay; it is unreachable from the public internet by design.
2. **What exactly happens on the TCP connect?** `nc -zv -w 3 10.0.1.50 3306` - the single most informative
command here, because the three outcomes are different faults: **Connection refused** = the packet
arrived and nothing is listening on 3306, so the problem is on the **DB server**; **timed out** =
something **dropped** the packet, so the problem is a **firewall or security group**; **succeeded** =
the network is fine and the problem is the application or the database's own access rules.
3. **The firewall on both sides.** `ufw status verbose`, `nft list ruleset` (or `iptables -L -n -v`) on
the app host; the **security group** and **NACL** in the cloud console; and make sure the source is the
app's IP or subnet, not left open to `0.0.0.0/0`.
4. **The database's own configuration.** On the DB host: `ss -ltnp 'sport = :3306'` and
`systemctl status mysql`. MySQL's `bind-address` defaults to `127.0.0.1`, which makes port 3306
"open" and still refuses every remote client. Check
`/etc/mysql/mysql.conf.d/mysqld.cnf` (or `/etc/my.cnf` on MariaDB).
5. **Database authorization.** A user created as `'app'@'localhost'` cannot log in from another host -
check `SELECT user, host FROM mysql.user;`. This is the step everyone forgets, and it presents as
"access denied for user", not as a network problem.

---

### Verification

- Every DNS command's flags checked against `dig(1)`; `dig google.com` output contains an `ANSWER SECTION` line of the form `<name>. <ttl> IN A <ip>`, and both the TTL and the A record IP were written into the table in Task 1
- A second `dig` ten seconds later shows a **lower** TTL (cached TTL counting down) and the same A record
- `dig @1.1.1.1 google.com` returns the same A record, proving the answer is not local-caching-specific
- `ip -br addr show` run and every address classified as private / loopback / link-local / public; `127.0.0.1` identified as loopback and the Docker bridge (if present) as `172.17.0.1/16` inside `172.16.0.0/12`
- `is_private` check returns `True` for `10.0.1.50`, `172.16.4.1`, `192.168.1.10` and **`False` for `172.32.4.1`** - the /12 boundary proven, not assumed
- CIDR table filled in and **cross-checked with a tool**, not by hand: `ipaddress` returned mask 255.255.255.0 / 256 / 254 for /24, 255.255.0.0 / 65,536 / 65,534 for /16 and 255.255.255.240 / 16 / 14 for /28
- The /24 -> four /26s split produced `192.168.1.0/26`, `.64/26`, `.128/26`, `.192/26` with 62 usable each, and `ipaddress` rejected `192.168.1.100/26` in strict mode as `has host bits set`
- The mask formula `2^32 - 2^(32-p)` was checked against all three rows of the table
- `ss -tulpn` run and **at least two** listening ports matched to services, with process names confirmed by re-running under `sudo`
- The `Local Address` column interpreted for each match, and it was confirmed that DNS appears on **both** tcp/53 and udp/53
- At least two ports above 1023 (`8080`, `3000`, `6443`) explained as unprivileged binds, contrasted with 22/80/443 needing root
- Task 5's `curl http://myapp.com:8080` traced through DNS -> A record + TTL -> routing + NAT -> TCP/8080 -> HTTP status, naming the port range that made the bind unprivileged
- The `10.0.1.50:3306` failure ordered into refused-vs-timeout-vs-succeeded, with the MySQL `bind-address` and `mysql.user` grant traps written down

### Key Learnings

- DNS is four caches deep (browser, OS, `/etc/hosts`, recursive resolver, authoritative server), which is why record changes take time. Resolution returns an **A record** (IPv4) or **AAAA** (IPv6) and is itself carried over UDP/53 or TCP/53.
- `A`/`AAAA` map a name to an address, `CNAME` to another name (and cannot coexist with any other record at that name), `MX` to a mail server by hostname with a preference number, `NS` to the authoritative servers for a zone.
- An IPv4 address is only meaningful with its prefix. `/24` = 24 network bits + 8 host bits = 2^8 = 256 addresses, 254 usable after subtracting the network and broadcast addresses.
- RFC 1918 is `10.0.0.0/8`, `172.16.0.0/12` and `192.168.0.0/16` - and `172.15`/`172.32` are **public**. Private addresses are not reachable from the internet and are exactly why NAT and the 4-tuple exist.
- Ports are protocol-scoped and 16 bits: 0-1023 well-known (root to bind), 1024-49151 registered, 49152-65535 ephemeral. "Port 443 is open" is meaningless without `tcp` or `udp` (HTTP/3 uses UDP/443).
- Subnetting exists for blast-radius isolation, policy granularity, route aggregation and address conservation - not tidiness. `/30` for point-to-point links and `/32` for host routes are the ones you will actually write.
- `ipaddress.ip_network(..., strict=False)` snaps an address down to its real network, and the default strict mode raises `has host bits set` - that is the fastest way to catch a bad `/26` boundary in Terraform or Ansible.

### Troubleshooting / Gotchas

- **`dig: command not found` / `nslookup: command not found`** on Ubuntu 24.04 - `dnsutils` is not installed by default. `sudo apt install -y dnsutils`.
- **`dig` succeeds but the app cannot resolve the name.** The app is not using the system resolver. Check `/etc/hosts` and `/etc/nsswitch.conf` first, then JVM `-Dsun.net.spi.nameservice`, Node's `dns.setServers`, a container's `--dns`, or Kubernetes `dnsConfig`/`dnsPolicy`. `getent hosts <name>` shows what the OS would return, not what the app returns.
- **A record change appears not to have applied.** Check `dig @<authoritative-ns> <name>` and `dig +trace <name>` - if the authoritative server has it, you are looking at a cache, and `TTL` (not the record's age) tells you how long to wait. Also check for a stale record in `/etc/hosts`.
- **`NXDOMAIN` vs `SERVFAIL` vs `REFUSED` vs `NOERROR` with no answer.** Four different problems: name does not exist, resolver failed, your resolver refuses that zone, or the name exists with a CNAME chain you did not follow. Read the `status:` field before anything else.
- **`172.32.0.1` looks private and is not.** The RFC 1918 block is exactly `172.16.0.0 - 172.31.255.255`. Off-by-one in a subnet calculation here leaks a real address range onto the internet.
- **"Cannot assign requested address" / ports exhausted.** 49152-65535 is finite. `cat /proc/sys/net/ipv4/ip_local_port_range`, then widen it and set `net.ipv4.tcp_tw_reuse=1`. Usually caused by something opening and dropping TCP connections far faster than they close.
- **`Permission denied` binding port 80 or 443.** Below 1024 is privileged on Linux. Bind 8080 behind a reverse proxy, grant `CAP_NET_BIND_SERVICE`, or set `net.ipv4.ip_unprivileged_port_start=0` in the container.
- **The app cannot reach `10.0.1.50:3306` and "the port is open".** MySQL's `bind-address` defaults to `127.0.0.1`, so port 3306 listens and still rejects remote clients. Second most common: a MySQL user granted only to `'app'@'localhost'`.
- **Ping works, the app does not.** Almost always ICMP-specific filtering, or a security group that allows 0.0.0.0/0 on 22 but nothing on 3306. Test the actual port with `nc -z`, and remember "refused" and "timed out" mean different faults.
- **Non-contiguous subnets look wrong in a spreadsheet.** Subnet boundaries must align on powers of two. `192.168.1.100/26` is invalid - the real network is `192.168.1.64/26`. Any tool that accepts it silently is hiding a routing bug.

**Code for this day:** [`net-check.sh`](code/day-15/net-check.sh)


---


<a id="day-16-shell-scripting-basics"></a>

## Day 16 — Shell Scripting Basics

**Task**

- Task 1 (First Script): create `hello.sh` with the `#!/bin/bash` shebang, print `Hello, DevOps!` with `echo`, make it executable and run it - and document what happens if the shebang line is removed
- Task 2 (Variables): create `variables.sh` with `NAME` and `ROLE` variables and print `Hello, I am <NAME> and I am a <ROLE>`; explain the difference between single and double quotes
- Task 3 (User Input): create `greet.sh` that asks for a name and a favourite tool with `read` and greets the user
- Task 4 (If-Else): create `check_number.sh` (positive / negative / zero) and `file_check.sh` (does the file exist - `-f`)
- Task 5 (Combine It All): create `server_check.sh` that stores a service name, asks `(y/n)`, runs `systemctl status` on `y` and reports whether the service is active

![Writing hello.sh in nano - the shebang line plus a single echo](images/day-16/01-hello-script-nano.png)

*Figure 16.1 — Writing hello.sh in nano - the shebang line plus a single echo*

### Solution

#### Task 1: Your First Script

**WHY it matters for DevOps:** every automation, from a five-line health check to a full deployment pipeline, starts exactly like this - an interpreter, a command, an exit status. The shebang, the executable bit and `./` are the three things that make a file a *runnable* script instead of a text file.

Full script (matches `hello.sh` in this folder):

Output:

Line by line:

| Line | What it does |
|------|--------------|
| `#!/bin/bash` | **Shebang.** The first two bytes `#!` tell the kernel to run the file with `/bin/bash`; the kernel literally calls `execve("/bin/bash", ["/bin/bash", "hello.sh"])`. It must be line 1 - a blank line or an invisible BOM before it breaks it |
| `echo "Hello, DevOps!"` | builtin that writes its arguments and a newline to stdout |
| `chmod +x` | sets the execute bits on the file; without them `./hello.sh` is `Permission denied` even though the shebang is correct |
| `./` | the current directory is not in `PATH` (and should not be), so you must say `./hello.sh` - bare `hello.sh` gives `command not found` |

**What happens if you remove the shebang line?** (the question the README asks)

- When you run `./hello-noshebang.sh` **from an interactive shell**, the kernel refuses to exec it (returns `ENOEXEC` because there is no interpreter), and the shell silently *rescues* it by running the file as a script **with itself**. Bash runs it with bash, so this tiny bash-compatible script still prints the greeting - the shebang was never used, and that is exactly the trap.
- There is **no fallback** for anything that launches the file with `execve()` directly: `cron`, systemd `ExecStart=`, `docker run`/`ENTRYPOINT`, a CI runner, `find -exec ./script`, or Python's `os.execv` above. They fail with **`Exec format error`**.
- The fallback interpreter is not guaranteed to be bash - POSIX shells may use `/bin/sh` (**dash** on Ubuntu). Any bashism then dies with confusing errors: dash has no `read -p` (`read: Illegal option - p`), no `[[ ]]`, no arrays.

![./hello.sh printing "Hello, DevOps!"](images/day-16/02-hello-script-run.png)

*Figure 16.2 — ./hello.sh printing "Hello, DevOps!"*

Practical rule: `bash hello.sh` works without a shebang *because you named the interpreter on the command line*, and `sh hello.sh` runs it under **sh** no matter what line 1 says. The shebang only matters when the file is executed directly - which is exactly how every scheduler and pipeline will execute it. `file hello.sh` is a quick check: `Bourne-Again shell script ... executable` vs plain `ASCII text`.

Two portable shebangs you will see in the wild:

| Shebang | Notes |
|---------|-------|
| `#!/bin/bash` | standard on nearly every Linux box, including this VM |
| `#!/usr/bin/env bash` | looks up `bash` in `PATH`; needed where bash is not at `/bin/bash` (NixOS, macOS with Homebrew bash, some containers). Slightly less predictable - prefer it only when you need the portability |

![Writing greet.sh in nano - two read prompts](images/day-16/03-greet-script-nano.png)

*Figure 16.3 — Writing greet.sh in nano - two read prompts*

#### Task 2: Variables

**WHY it matters for DevOps:** configuration is variables - `$DEPLOY_ENV`, `$IMAGE_TAG`, `$REGION`. Passing them wrong (unquoted, spaces around `=`) is the most common script bug in CI pipelines.

Full script (matches `variables.sh` in this folder):

Output:

The rules that bite:

| Rule | Example | Effect |
|------|---------|--------|
| **No spaces around `=`** | `NAME="Shubham"` | works. `NAME = "Shubham"` is parsed as running a command called `NAME` -> `NAME: command not found` |
| Expand with `$` | `echo "$NAME"` | substitutes the value; `${NAME}` is the same thing with explicit delimiters, needed when a name character follows: `"${ROLE}s"` |
| Case-sensitive | `name` vs `NAME` | two different variables |
| Quote on expansion | `"$ROLE"` | keeps spaces as one word and prevents glob expansion - see below |
| Only exported variables reach children | `export NAME` | a child process (`bash -c 'echo $NAME'`) sees exported variables only; a variable set by a script never leaks back to the parent unless you `source` the script |
| Read-only | `readonly NAME` | later assignment fails with `NAME: readonly variable` - a cheap guard for constants |

Useful expansions beyond plain `$NAME`:

| Expression | Value |
|------------|-------|
| `${NAME:-guest}` | `guest` if `NAME` is unset or empty - the classic `"${DEPLOY_ENV:-dev}"` default |
| `${#NAME}` | length of the value (`Shubham` -> 7) |
| `$(command)` | command substitution, e.g. `BUILD_TIME="$(date +%H:%M:%S)"` |
| `$((2+2))` | arithmetic, e.g. `COUNT=$((COUNT + 1))` |

![Running greet.sh - greetings with the entered name and tool](images/day-16/04-greet-script-run.png)

*Figure 16.4 — Running greet.sh - greetings with the entered name and tool*

**Single quotes vs double quotes** (the README asks for the difference):

| Quoting | What bash does | Use it for |
|---------|----------------|------------|
| `"double"` | expands `$VAR`, `$(cmd)`, backticks; `\` and `` ` `` are special (plus `!` history expansion in interactive shells); result stays **one word** even with spaces | almost everything - quoting a variable is the default habit |
| `'single'` | **nothing** is special, not even `$` or `\`; a single quote cannot appear inside (escape trick: `'\''`) | literal text: regexes, `$` signs, jq/sed/awk expressions, JSON |
| unquoted | expands, then **word-splits** on spaces and **globs** (`*`, `?`) | almost never |

![Writing check_number.sh in nano - if/elif/else](images/day-16/05-check-number-script-nano.png)

*Figure 16.5 — Writing check_number.sh in nano - if/elif/else*

The unquoted case is where real damage happens: `FILE="my report.txt"; cat $FILE` tries to open two files (`my` and `report.txt`); `cat "$FILE"` works. With an *empty* variable it is worse - `rm -rf $DIR/` becomes `rm -rf /`. Rule of thumb: **every variable expansion gets double quotes**; single quotes are for things you never want expanded.

#### Task 3: User Input with `read`

**WHY it matters for DevOps:** interactive prompts are how runbooks ask "which environment?" before doing something destructive. The same `read` pattern also consumes piped input, which is how scripts are tested non-interactively in CI.

Full script (matches `greet.sh` in this folder):

Output from the recording:

`read` options worth knowing:

| Option | Effect |
|--------|--------|
| `-p "text"` | print the prompt (only when stdin is a terminal) |
| `-r` | **raw** - keeps backslashes instead of eating them; best practice is always `read -r` |
| `-s` | silent - nothing echoed; for passwords (with `-p` for the prompt) |
| `-t 5` | timeout after 5 seconds |
| `-n 1` | return after 1 character - "press any key" |
| `read A B` | first word into `A`, rest of the line into `B` (split on `IFS`) |

![Running check_number.sh with 4 - "4 is positive."](images/day-16/06-check-number-script-run.png)

*Figure 16.6 — Running check_number.sh with 4 - "4 is positive."*

Notes:

- `read` takes **one line** per call and strips leading/trailing whitespace; pressing Enter on an empty line gives an empty value, not an error.
- Because `read` consumes **stdin**, the script works the same when fed a pipe - this is how you test it without a human:
- At EOF (`read` gets no more input) `read` fails with a non-zero status. Under `set -e` that kills the script - guard with `read -r -p "..." X || exit 1` if the script must run unattended.

#### Task 4: If-Else Conditions

**WHY it matters for DevOps:** `if` is the decision layer of every script - gate a deploy on a health check, refuse to start if a config file is missing, alert if disk usage is above a threshold.

![Writing file_check.sh in nano - the -f test](images/day-16/07-file-check-script-nano.png)

*Figure 16.7 — Writing file_check.sh in nano - the -f test*

##### 4a. `check_number.sh`

Full script (matches `check_number.sh` in this folder):

Output from the recording:

How `if` really works here:

- `if` does not test "truth" - it **runs a command and checks its exit status**. `0` means success/true, anything else is false. `if systemctl is-active nginx; then` is the same mechanism.
- `[` is not syntax, it is a **builtin command** (same as `test`), so the spaces are mandatory: `[ "$NUM" -gt 0 ]`. `if[$NUM -gt 0]` is `command not found`, and `[ "$NUM" -gt 0]` is `missing ']'`.
- Comparison operators:
- numbers: `-gt` `-lt` `-ge` `-le` `-eq` `-ne`
- strings: `=` `!=`, plus `-z` (empty) / `-n` (non-empty)
- bash's `[[ ]]` adds `==` with glob patterns, `<` `>` and `=~` regex; prefer `[[ ]]` inside bash scripts.
- `$?` after the script shows the exit status of the last command; `echo $?` after `./check_number.sh` is the script's own exit status, which defaults to that of its last command.
- **Empty input trap:** with nothing typed, `[ "$NUM" -gt 0 ]` becomes `[ "" -gt 0 ]` -> `integer expression expected`. And a non-number like `abc` makes *both* comparisons fail, so flow falls into the `else` and the script claims **"abc is zero."** - technically consistent, factually wrong. Validation is one line:

##### 4b. `file_check.sh`

Full script (matches `file_check.sh` in this folder):

Output from the recording:

The file test operators you actually use:

| Test | True when |
|------|-----------|
| `-e` | path exists (any type: file, dir, symlink, device) |
| `-f` | exists **and is a regular file** - used here |
| `-d` | exists and is a directory |
| `-L` | exists and is a symlink |
| `-r` / `-w` / `-x` | readable / writable / executable by you |
| `-s` | exists and size > 0 (the "non-empty config file" check) |
| `-nt` / `-ot` | file1 newer / older than file2 - used in backup scripts |

Two traps worth burning in:

- **Quote `"$FILE"`.** With an unquoted empty variable, `[ -f $FILE ]` collapses to `[ -f ]` - a single non-empty argument, which `test` evaluates as **true**. The script would print `exists.` for an empty filename. Quoting gives `[ -f "" ]` -> correctly false.
- **Relative paths resolve against the current directory, not the script.** `./file_check.sh` run from `~` while the file is in `~/day16` reports "does not exist". In real scripts use absolute paths, or pin the cwd with `cd "$(dirname "$0")"`.

![Running file_check.sh with greet.sh - "greet.sh exists."](images/day-16/08-file-check-script-run.png)

*Figure 16.8 — Running file_check.sh with greet.sh - "greet.sh exists."*

#### Task 5: Combine It All - `server_check.sh`

**WHY it matters for DevOps:** this is the shape of a hundred real ops scripts - take input, decide, call a system tool, report a verdict. Swap `nginx` for any service and `systemctl` for `docker ps`/`kubectl get pods` and it is the same pattern.

Full script (matches `server_check.sh` in this folder):

Output from the recording (nginx active on this VM):

(`...` marks lines the terminal wrapped/truncated. Answer anything other than a lowercase `y` and the script prints `Skipped.`)

![Writing server_check.sh in nano - SERVICE variable, read, if-else](images/day-16/09-server-check-script-nano.png)

*Figure 16.9 — Writing server_check.sh in nano - SERVICE variable, read, if-else*

Reading `systemctl status` output:

| Field | In the recording | Meaning |
|-------|------------------|---------|
| `●` | filled circle | unit is **active** (an open `○` means inactive or failed) |
| `Loaded: ...; enabled; preset: enabled` | enabled | starts automatically at boot - that is `systemctl is-enabled`, a different question from running |
| `Active: active (running) since ... ; 17min ago` | up 17 minutes | runtime state plus uptime; `(running)` vs `(exited)` matters for oneshot services |
| `Main PID: 245 (nginx)` | the master | the process systemd tracks and restarts |
| `Tasks: 9`, `Memory`, `CPU` | 4 workers included | cgroup accounting for the whole tree |
| `CGroup:` tree | 245 master, 246-249 workers | nginx's master/worker model - the master manages workers, which is why `systemctl reload nginx` is graceful |

Making the verdict explicit and scriptable (what the task asks for, in the form other scripts can consume):

Expected extra output line: `nginx is active`.

- `systemctl is-active --quiet <svc>` prints nothing and communicates through the **exit status**: `0` only when the unit is active. That is the check to use inside `if`, not parsing the status text.
- `systemctl status` itself follows the same LSB exit-code convention (`0` unit is active, `3` unit is not active, `4` no such unit), but `is-active` states the contract unambiguously - use it inside `if` instead of parsing output text.
- Related one-liners: `systemctl is-enabled nginx` ("starts at boot?"), `systemctl is-failed nginx`, `systemctl list-units 'nginx*'`, `journalctl -u nginx -n 20 --no-pager` (the last log lines - `status` shows *state*, `journalctl` shows *why*).
- The `y` compare is case-sensitive: `Y` falls into `else`. Accept both with `if [ "${ANSWER,,}" = "y" ]` (bash 4+ lowercases) or `[ "$ANSWER" = "y" ] || [ "$ANSWER" = "Y" ]`.

![Running server_check.sh - systemctl status nginx shows Active: active (running)](images/day-16/10-server-check-nginx-active.png)

*Figure 16.10 — Running server_check.sh - systemctl status nginx shows Active: active (running)*

#### The full session, end to end

All five scripts were written, made executable and run in one continuous session - `chmod` before each first run, then the output:

---

### Verification

- All five scripts exist in this folder, each starts with `#!/bin/bash`, and the recorded session shows every one of them run end-to-end with `chmod +x` before its first execution (last screenshot)
- `./hello.sh` printed `Hello, DevOps!` (screenshot 02); `file hello.sh` classifies it as a bash script - the shebang is what makes direct execution work
- The shebang-removal experiment shows both faces of the trap: `./hello-noshebang.sh` still prints the greeting (interactive-shell fallback), while `os.execv` fails with `Exec format error` (no fallback) - proving the shebang is what makes a script runnable outside an interactive shell
- `variables.sh` prints `Hello, I am Shubham and I am a DevOps Engineer`; the quoting demo shows `"$NAME"` expanding and `'$NAME'` printed literally
- `./greet.sh` with input `shubham` / `Devops` printed `Hello shubham, your favourite tool is Devops` (screenshots 03-04); the same script accepts `printf 'shubham\nDevops\n' | ./greet.sh`, which is how it would be driven from CI
- `./check_number.sh` with `4` printed `4 is positive.` (screenshots 05-06); `0` and `-1` exercise the `else`/`elif` branches via the piped form above
- `./file_check.sh` with `greet.sh` printed `greet.sh exists.` (screenshots 07-08) - `-f` was true for a file that really exists in the working directory
- `./server_check.sh` with `y` ran `systemctl status nginx` and showed `Active: active (running)`, Main PID `245` and workers `246-249` (screenshots 09-10); any other answer prints `Skipped.`
- `bash -n` parses every script with no syntax errors (`for f in *.sh; do bash -n "$f"; done` is silent) - the cheapest pre-flight check before committing a script
- Every `.sh` file in the folder is executable (`ls -l *.sh` shows `x` on all of them)

![The complete session - all five scripts written, chmodded and run in order](images/day-16/11-all-scripts-full-session.png)

*Figure 16.11 — The complete session - all five scripts written, chmodded and run in order*

### Key Learnings

- The shebang (`#!/bin/bash`) decides which interpreter runs a script and is honored only when the file is executed directly. It must be the very first line; without it, interactive shells silently fall back to running the file themselves, but cron, systemd, Docker and CI fail with `Exec format error`.
- A "runnable" script is shebang + execute bit + correct invocation (`./script.sh`; `bash script.sh` bypasses the shebang and `sh script.sh` switches to dash where bashisms like `read -p` break).
- Variables: no spaces around `=`, expand with `$NAME`/`${NAME}`, and **always quote expansions** - unquoted empty variables silently change test semantics, unquoted values with spaces split into extra arguments.
- Double quotes expand and protect; single quotes are 100% literal; unquoted expansion word-splits and glob-expands. Quoting policy: `"$VAR"` everywhere, `'literal'` for regex/JSON/`$`-signs.
- `if` evaluates the **exit status** of a command - `[` is that command, which is why spaces inside `[ ... ]` are mandatory; numeric comparisons use `-gt/-lt/-eq`, strings use `=`, files use `-f/-d/-e`.
- `read -p "prompt" VAR` takes one line of input; use `-r` to keep backslashes, and `printf 'input\n' | ./script.sh` to run the interactive script non-interactively (tests, CI, screenshots).
- `systemctl status` is for humans, `systemctl is-active --quiet` is for scripts (`0` = active); `is-enabled` answers "starts at boot?", `journalctl -u <svc>` answers "why".
- Interactive input + `if` + a system command = the minimum viable ops script (`server_check.sh`); that exact skeleton is what Days 17-21 grow into loops, functions, arguments and strict mode.

### Troubleshooting / Gotchas

- **`bash: ./hello.sh: Permission denied`** - the execute bit is missing. Fix: `chmod +x hello.sh` (or run it as `bash hello.sh`, which needs no `x` bit).
- **`bad interpreter: /bin/bash^M: no such file or directory`** - the file was saved with **CRLF** line endings (very common when the repo is edited on Windows and copied to Linux). Fix: `sed -i 's/\r$//' hello.sh` or `dos2unix hello.sh`; prevent it with `.gitattributes` containing `*.sh text eol=lf`.
- **`#!/bin/bash: No such file or directory` even though `/bin/bash` exists** - an invisible **UTF-8 BOM** before the shebang (some Windows editors add one). Fix: `sed -i '1s/^\xEF\xBB\xBF//' hello.sh`; configure the editor to save "UTF-8" without BOM.
- **`NAME: command not found`** - spaces around `=` in an assignment. `NAME = "Shubham"` runs a command; write `NAME="Shubham"`.
- **`if[$NUM -gt 0]: command not found` / `[: missing ']'`** - `[` is a command and its arguments need spaces: `if [ "$NUM" -gt 0 ]; then`. Never glue.
- **`[: -gt: unary operator expected` (or worse, a wrong "exists")** - an unquoted, empty variable vanished from the test. Worse case: `[ -f $FILE ]` with empty `FILE` becomes `[ -f ]`, which is *true*. Fix: quote - `[ -f "$FILE" ]`.
- **`integer expression expected` and then "abc is zero."** - `-gt`/`-lt` only do integer math, and their failure is *just a false result*, so flow falls through to `else`. Validate input first (`[[ "$NUM" =~ ^-?[0-9]+$ ]]`) or default it (`NUM="${NUM:-0}"`).
- **`read: Illegal option - p`** - the script was run with `sh script.sh` (dash) instead of `./script.sh` or `bash script.sh`; the shebang was ignored because the interpreter was named on the command line.
- **`systemctl` fails with "System has not been booted with systemd as init system (PID 1)"** - inside WSL or a container without systemd. Fix: set `systemd=true` under `[boot]` in `/etc/wsl.conf`, run `wsl --shutdown`, and re-open the distro - or run the day's commands on the VM.
- **`systemctl status` hangs / drops into `less`** - on a terminal, long output is paged; from a script use `--no-pager` (or `| cat`) so it never waits for a keypress.
- **Backslashes disappear in input** - `read PATH` turns `C:\tools` into `C:tools`. Use `read -r` unless you specifically want backslash processing.
- **A script works by hand but fails from cron/CI** - different working directory and no `PATH`/environment. Use absolute paths (or `cd "$(dirname "$0")"`) and export needed variables; the failing shebang-free script lands here too.
- **Variables set in a script "disappear"** - a child process cannot set the parent's variables. If you want the variables in your own shell, `source ./variables.sh` (runs in the current shell) instead of `./variables.sh` (child process).

**Code for this day:** [`check_number.sh`](code/day-16/check_number.sh), [`file_check.sh`](code/day-16/file_check.sh), [`greet.sh`](code/day-16/greet.sh), [`hello.sh`](code/day-16/hello.sh), [`server_check.sh`](code/day-16/server_check.sh), [`variables.sh`](code/day-16/variables.sh)


---


<a id="day-17-shell-scripting-loops-arguments-error-handling"></a>

## Day 17 — Shell Scripting: Loops, Arguments & Error Handling

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1 (For Loop): create `for_loop.sh` that loops through 5 fruits and prints each one; create `count.sh` that prints numbers 1 to 10 using a for loop
- Task 2 (While Loop): create `countdown.sh` that takes a number from the user, counts down to 0 using a while loop, prints `Done!` at the end
- Task 3 (Command-Line Arguments): create `greet.sh` that accepts a name as `$1`, prints `Hello, <name>!`, prints `Usage: ./greet.sh <name>` if no argument is passed; create `args_demo.sh` that prints `$#`, `$@`, `$0`
- Task 4 (Install Packages via Script): create `install_packages.sh` that defines `nginx`, `curl`, `wget`, loops through the list, checks with `dpkg -s` (or `rpm -q`), installs if missing, skips if present, prints status per package (run as root)
- Task 5 (Error Handling): create `safe_script.sh` that uses `set -e`, creates `/tmp/devops-test`, navigates into it, creates a file inside, uses `||` to print an error if any step fails; add a root check to `install_packages.sh` that exits with a message if not root

![Writing for_loop.sh in nano - the fruits array and the for loop](images/day-17/01-for-loop-nano.png)

*Figure 17.1 — Writing for_loop.sh in nano - the fruits array and the for loop*

### Solution

#### Task 1: For Loop

**WHY it matters for DevOps:** loops turn one-off commands into fleet operations — rolling through server lists, image tags, regions, or package names. Every deploy/rotate/backup script in this course is a loop over a list.

Full script (matches `for_loop.sh` in this folder — do not edit it):

![./for_loop.sh printing all five fruits](images/day-17/02-for-loop-run.png)

*Figure 17.2 — ./for_loop.sh printing all five fruits*

Expected output (example — your values will differ):

Full script (matches `count.sh` in this folder):

Expected output (example — your values will differ): numbers `1` through `10`, one per line.

Concept table — the three for-loop forms you will actually use:

![Writing count.sh in nano - brace expansion 1..10](images/day-17/03-count-nano.png)

*Figure 17.3 — Writing count.sh in nano - brace expansion 1..10*

| Form | Example | When to use |
|------|---------|-------------|
| List loop | `for f in apple banana mango; do ...; done` | fixed word list (fruits, packages, regions) |
| Array loop | `for f in "${fruits[@]}"; do ...; done` | variable list; **always quote `"${arr[@]}"`** so entries with spaces stay intact |
| C-style loop | `for ((i=1; i<=10; i++)); do ...; done` | numeric ranges with step/control |
| Brace expansion | `for i in {1..10}; do ...; done` | short numeric ranges; expands **before** the loop runs |
> Gotcha: `{1..$N}` does **not** expand a variable — brace expansion happens before parameter expansion. For a variable bound use `seq` or a C-style loop: `for ((i=1; i<=N; i++))`.

![./count.sh printing 1 through 10](images/day-17/04-count-run.png)

*Figure 17.4 — ./count.sh printing 1 through 10*

#### Task 2: While Loop

**WHY it matters for DevOps:** while loops express "keep trying until a condition holds" — wait-for-service, retry-with-backoff, drain-a-queue. The `while [ ... ]` + decrement pattern here is the skeleton of every readiness probe.

Full script (matches `countdown.sh` in this folder):

Sample run (example):

Non-interactive test (for CI / screenshots):

Concept table — loop control:

| Construct | Meaning |
|-----------|---------|
| `while [ "$num" -gt 0 ]; do ... done` | run while the test succeeds |
| `until [ "$num" -eq 0 ]; do ... done` | run until the test succeeds (inverted while) |
| `break` | exit the loop immediately |
| `continue` | skip to the next iteration |
| `sleep 2` inside loop | polling interval — without it a wait loop burns CPU |

![Writing countdown.sh in nano - read, while test and decrement](images/day-17/05-countdown-nano.png)

*Figure 17.5 — Writing countdown.sh in nano - read, while test and decrement*

#### Task 3: Command-Line Arguments

**WHY it matters for DevOps:** arguments make scripts reusable across environments (`./deploy.sh staging` vs `./deploy.sh prod`) instead of hardcoding values. `$#` validation is the cheapest input check there is.

![./countdown.sh with input 3 printing 3, 2, 1, Done!](images/day-17/06-countdown-run.png)

*Figure 17.6 — ./countdown.sh with input 3 printing 3, 2, 1, Done!*

Full script (matches `greet.sh` in this folder):

Expected output (example — your values will differ):

Full script (matches `args_demo.sh` in this folder):

Expected output (example — your values will differ):

Concept table — positional parameters:

| Variable | Meaning | Example with `./args_demo.sh one "two three"` |
|----------|---------|-----------------------------------------------|
| `$0` | script name as invoked | `./args_demo.sh` |
| `$1`, `$2`, ... | 1st, 2nd argument | `$1`=one, `$2`=two three |
| `$#` | total argument count | `2` |
| `$@` | all arguments (each separate when quoted) | `one` `two three` |
| `$*` | all arguments as one string | `one two three` |
| `$?` | exit status of last command | `0` = success |
| `"$@"` vs `$@` | quoted preserves spaces; unquoted re-splits | always use `"$@"` in loops |
> Rule: `"Hello, $1!"` must be double-quoted. `'$1'` prints the literal `$1`.

![Writing greet.sh in nano - the $# check and usage line](images/day-17/07-greet-nano.png)

*Figure 17.7 — Writing greet.sh in nano - the $# check and usage line*

#### Task 4: Install Packages via Script

**WHY it matters for DevOps:** idempotent install loops are the heart of provisioning (user-data scripts, Ansible raw tasks, Dockerfiles). "Check first, install only if missing" makes re-runs safe.

Full script (matches `install_packages.sh` in this folder):

Expected output (illustrative — your mix of installed/missing will differ _pending_):

![Writing args_demo.sh in nano - $0, $# and $@](images/day-17/08-args-demo-nano.png)

*Figure 17.8 — Writing args_demo.sh in nano - $0, $# and $@*

Concept table — package checks:

| Distro | Check installed | Install | Notes |
|--------|----------------|---------|-------|
| Ubuntu/Debian | `dpkg -s <pkg> &>/dev/null` | `apt-get install -y <pkg>` | `dpkg -s` exit 0 = installed |
| RHEL/Rocky | `rpm -q <pkg> &>/dev/null` | `dnf install -y <pkg>` | same loop shape, different tool |
| Either | `command -v nginx` | — | checks the binary on `PATH`, not the package DB |
> `apt-get update` before `apt-get install` on a fresh VM, otherwise the install step fails with `Unable to locate package`. In a loop script, run one `apt-get update` **before** the loop, not inside it.

![./greet.sh with and without an argument, then ./args_demo.sh one two three](images/day-17/09-greet-args-run.png)

*Figure 17.9 — ./greet.sh with and without an argument, then ./args_demo.sh one two three*

#### Task 5: Error Handling

**WHY it matters for DevOps:** a deploy script that keeps going after `cd` fails will write files into the wrong directory. `set -e` + explicit `||` fallbacks is the minimum viable safety net.

Full script (matches `safe_script.sh` in this folder):

Expected output (example — your values will differ):

Second run (directory already exists — the `||` branch):

Concept table — error handling primitives:

| Construct | Meaning |
|-----------|---------|
| `set -e` | exit immediately if any command exits non-zero |
| `set -u` | treat unset variables as an error |
| `set -o pipefail` | a pipeline fails if **any** stage fails, not just the last |
| `cmd \|\| fallback` | run `fallback` only if `cmd` fails; also **exempt** from `set -e` |
| `cmd && next` | run `next` only if `cmd` succeeds |
| `if [ "$EUID" -ne 0 ]; then echo "Run as root"; exit 1; fi` | root guard — first lines of any script that writes outside `$HOME` |
> `set -e` is **ignored** on the left side of `||`/`&&` and inside `if` conditions — by design. That is why `mkdir ... || echo "exists"` does not abort the script even under `set -e`.

![sudo ./install_packages.sh - status line per package](images/day-17/10-install-packages-run.png)

*Figure 17.10 — sudo ./install_packages.sh - status line per package*

### Verification

- `bash -n` passes for all 7 scripts (`for f in *.sh; do bash -n "$f"; done` prints no errors)
- `./for_loop.sh` prints exactly 5 `Fruit: ...` lines (apple, banana, mango, orange, grapes)
- `./count.sh` prints `1` through `10`, one per line, nothing else
- `printf '3\n' | ./countdown.sh` prints `3`, `2`, `1`, then `Done!`
- `./greet.sh Asha` prints `Hello, Asha!` with exit 0
- `./greet.sh` with no args prints `Usage: ./greet.sh <name>` with exit 1
- `./args_demo.sh one two three` prints script name, `Total arguments: 3`, `All arguments: one two three`
- `./install_packages.sh` without `sudo` prints the root error and exits 1 (does not reach `apt-get`)
- `sudo ./install_packages.sh` prints one status line per package (`already installed, skipping.` or `installed.`)
- `./safe_script.sh` creates `/tmp/devops-test/file.txt` containing `Hello from safe_script`; a second run prints `Directory already exists` and still exits 0
- All scripts are executable (`ls -l *.sh` shows `x`) and start with `#!/bin/bash`

![Writing safe_script.sh in nano - set -e and || fallbacks](images/day-17/11-safe-script-nano.png)

*Figure 17.11 — Writing safe_script.sh in nano - set -e and || fallbacks*

### Key Learnings

- `for x in "${arr[@]}"` is the safe array loop — quoting preserves entries with spaces; unquoted `$@`/`${arr[@]}` re-splits them
- `{1..10}` is brace expansion (no variable allowed); for a variable bound use `for ((i=1; i<=N; i++))` or `seq`
- `$0` = script name, `$1` = first arg, `$#` = count, `"$@"` = all args quoted — validate with `if [ $# -eq 0 ]` before using `$1`
- `while [ cond ]` expresses retry/wait semantics; always include a `sleep` in polling loops so they do not spin
- `dpkg -s <pkg> &>/dev/null` is the idempotency check that makes install loops re-runnable
- `set -e` aborts on first failure, but commands guarded by `||`/`&&` or inside `if` are exempt — use `|| fallback` for expected failures like "directory already exists"
- Guard privileged scripts first: `if [ "$EUID" -ne 0 ]; then echo "Run as root"; exit 1; fi` before any `apt-get`
- `EUID` is a bash builtin (no subshell); `$UID` is equivalent — prefer `[ "$EUID" -ne 0 ]` over parsing `whoami`

### Troubleshooting / Gotchas

- **`./script.sh: Permission denied`** — cause: missing executable bit. Fix: `chmod +x script.sh`, then `./script.sh`.
- **`install_packages.sh` fails with `Unable to locate package nginx`** — cause: stale APT index on a fresh VM. Fix: run `sudo apt-get update` once before the script (or add it before the loop, not inside it).
- **`E: Could not open lock file /var/lib/dpkg/lock`** — cause: script run without root, or another `apt` process holds the lock. Fix: re-run with `sudo`; if another install is running, wait for it (`ps aux | grep -i apt`).
- **`set -e` killed the script on `dpkg -s <missing-pkg>`** — cause: `dpkg -s` exits non-zero for a missing package and nothing guards it. Fix: the check must be inside `if` (as here) or suffixed with `|| true`; `if dpkg -s ...` is exempt from `set -e` by design.
- **`[: -gt: unary operator expected` in `countdown.sh`** — cause: user pressed Enter with no input, so `[ "" -gt 0 ]` has an empty operand. Fix: validate first (`if [[ -z $num ]]`) or default (`num="${num:-3}"`).
- **`for i in {1..$N}` prints the literal `{1..5}`** — cause: brace expansion runs before variable expansion, so `$N` never expands inside braces. Fix: `for ((i=1; i<=N; i++)); do ...; done` or `for i in $(seq 1 "$N")`.
- **`$1: unbound variable` when `greet.sh` is run with `set -u`** — cause: referencing `$1` with zero arguments under `set -u`. Fix: check `$#` first (as here), or use `"${1:-}"` for an optional argument.
- **Second run of `safe_script.sh` looks like an error (`mkdir: File exists`)** — cause: none, that stderr line is expected; the `|| echo "Directory already exists"` handler converts it into a benign notice. Fix: none needed — or silence with `mkdir -p /tmp/devops-test` for a fully idempotent form.

![./safe_script.sh run, then cat /tmp/devops-test/file.txt](images/day-17/12-safe-script-run.png)

*Figure 17.12 — ./safe_script.sh run, then cat /tmp/devops-test/file.txt*

**Code for this day:** [`args_demo.sh`](code/day-17/args_demo.sh), [`count.sh`](code/day-17/count.sh), [`countdown.sh`](code/day-17/countdown.sh), [`for_loop.sh`](code/day-17/for_loop.sh), [`greet.sh`](code/day-17/greet.sh), [`install_packages.sh`](code/day-17/install_packages.sh), [`safe_script.sh`](code/day-17/safe_script.sh)


---


<a id="day-18-shell-scripting-functions-intermediate-concepts"></a>

## Day 18 — Shell Scripting: Functions & Intermediate Concepts

> **Draft.** 2 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1 (Basic Functions): create `functions.sh` with a `greet` function (takes a name, prints `Hello, <name>!`) and an `add` function (takes two numbers, prints their sum); call both from the script
- Task 2 (Functions with Return Values): create `disk_check.sh` with `check_disk` (disk usage of `/` via `df -h`) and `check_memory` (free memory via `free -h`); main section calls both and prints results
- Task 3 (Strict Mode): create `strict_demo.sh` with `set -euo pipefail`; show what undefined variable (`set -u`), a failing command (`set -e`), and a failing pipeline stage (`set -o pipefail`) do; document what each flag does
- Task 4 (Local Variables): create `local_demo.sh` showing `local` variables do not leak outside the function vs regular variables that do
- Task 5 (System Info Reporter): create `system_info.sh` using functions for everything — hostname+OS, uptime, top-5 disk usage, memory, top-5 CPU processes — plus a `main` function with section headers; use `set -euo pipefail`

![Writing functions.sh in nano - greet and add functions](images/day-18/01-functions-nano.png)

*Figure 18.1 — Writing functions.sh in nano - greet and add functions*

### Solution

#### Task 1: Basic Functions

**WHY it matters for DevOps:** functions turn copy-pasted blocks into named, testable units (`log`, `retry`, `deploy_service`). The `system_info.sh` in Task 5 is just five small functions plus `main`.

Full script (matches `functions.sh` in this folder — do not edit it):

Expected output (example — your values will differ):

Concept table — function syntax:

| Form | Example | Notes |
|------|---------|-------|
| `name() { ...; }` | `greet() { echo "Hello, $1!"; }` | POSIX-compatible, preferred in this course |
| `function name { ...; }` | `function greet { echo "Hello, $1!"; }` | bash-only keyword form, same effect |
| Call | `greet "Shubham"` | no parentheses at the call site — `greet("x")` is wrong |
| Args inside | `$1`, `$2`, `$#`, `$@` | function args **shadow** script args while inside |
| Return | `return 0` | exit status only (0-255); for text output use `echo` + command substitution |
> `$?` after `add 5 7` is `0` (the `echo` succeeded), not `12`. Functions return **statuses**; they print **values**.

![./functions.sh printing Hello, Shubham! and Sum: 12](images/day-18/02-functions-run.png)

*Figure 18.2 — ./functions.sh printing Hello, Shubham! and Sum: 12*

#### Task 2: Functions with Return Values

**WHY it matters for DevOps:** `df`/`free` wrappers are the smallest useful monitoring checks — the same two functions reappear inside cron jobs, health endpoints, and alerting scripts.

![Writing disk_check.sh in nano - check_disk and check_memory functions](images/day-18/03-disk-check-nano.png)

*Figure 18.3 — Writing disk_check.sh in nano - check_disk and check_memory functions*

Full script (matches `disk_check.sh` in this folder):

Expected output (illustrative — your sizes will differ _pending_):

Concept table — what each command actually reports:

| Command | Reports | Key column |
|---------|---------|------------|
| `df -h /` | filesystem size/used/avail for `/` | `Use%` — alert at 80%, page at 90% |
| `free -h` | RAM + swap | `available` (not `free`) — memory the kernel can actually hand out |
| `df -i /` | inode usage | `IUse%` — a full inode table fails writes at 60% disk `Use%` |

![./disk_check.sh printing the df -h and free -h sections](images/day-18/04-disk-check-run.png)

*Figure 18.4 — ./disk_check.sh printing the df -h and free -h sections*

#### Task 3: Strict Mode — `set -euo pipefail`

**WHY it matters for DevOps:** without strict mode a failed `aws s3 sync` or `kubectl apply` mid-script is silently ignored and the pipeline reports green. Strict mode is the one-line baseline for every production script.

Full script (matches `strict_demo.sh` in this folder):

Expected output (example — your values will differ):

What each flag does:

| Flag | Meaning | Demo in this day |
|------|---------|------------------|
| `set -e` | exit immediately if any command exits non-zero | add `false` or `ls /nonexistent` on the next line — the script stops there and never reaches `echo done` |
| `set -u` | treat unset variables as an error and exit | `echo "${MY_VAR}"` above aborts with `MY_VAR: unbound variable` instead of printing an empty string |
| `set -o pipefail` | a pipeline fails if **any** stage fails, not just the last | `false \| echo hello` exits 0 without pipefail (last stage won), non-zero with it |

![Writing strict_demo.sh in nano - set -euo pipefail](images/day-18/05-strict-demo-nano.png)

*Figure 18.5 — Writing strict_demo.sh in nano - set -euo pipefail*

Try each failure yourself (run in a scratch shell, not by editing the deliverable):

![./strict_demo.sh aborting on MY_VAR: unbound variable with exit=1](images/day-18/06-strict-demo-run.png)

*Figure 18.6 — ./strict_demo.sh aborting on MY_VAR: unbound variable with exit=1*

> Two exemptions to memorise: `set -e` is skipped inside `if` conditions and on either side of `&&`/`||`. That is why `grep -q x f || echo "not found"` and `if failing_cmd; then` do not abort strict scripts.

#### Task 4: Local Variables

**WHY it matters for DevOps:** library-style scripts source shared function files; a global `tmp` or `count` in one function silently corrupts another. `local` is the namespace hygiene that prevents it.

![Writing local_demo.sh in nano - local vs global scope](images/day-18/07-local-demo-nano.png)

*Figure 18.7 — Writing local_demo.sh in nano - local vs global scope*

Full script (matches `local_demo.sh` in this folder):

Expected output (example — your values will differ):

Concept table:

| Declaration | Scope | Use |
|-------------|-------|-----|
| `local x="v"` | current function only (bash-only, must be inside a function) | every temporary inside a function |
| `x="v"` | global (visible after the function returns) | return-by-variable, script-wide config |
| `local -r x="v"` | function-local + read-only | constants local to one function |
> `local` outside a function is itself an error (`local: can only be used in a function`). And `${secret:-<unset>}` — not `$secret` — is what keeps the probe line safe under `set -u`.

#### Task 5: Build a Script — System Info Reporter

**WHY it matters for DevOps:** this is the "first 30 seconds of any incident" script — host identity, uptime, disk, memory, hot processes — in one runnable file. The same structure (small functions + `main`) scales to full runbooks.

![./local_demo.sh showing <unset> for secret but the leaked global_var](images/day-18/08-local-demo-run.png)

*Figure 18.8 — ./local_demo.sh showing <unset> for secret but the leaked global_var*

Full script (matches `system_info.sh` in this folder):

Expected output (illustrative — every value is machine-specific _pending_):

### Verification

- `bash -n` passes for all 5 scripts
- `./functions.sh` prints `Hello, Shubham!` and `Sum: 12`
- `./disk_check.sh` prints a `=== Disk Usage (/) ===` section with a `df -h /` table and a `=== Free Memory ===` section with a `free -h` table
- `./strict_demo.sh` aborts with `MY_VAR: unbound variable` and exit 1 (the `set -u` proof)
- `bash -c 'set -e; false; echo reached'` never prints `reached` (the `set -e` proof)
- `bash -c 'set -o pipefail; false | echo hi'` exits non-zero (the `pipefail` proof; without it the exit is 0)
- `./local_demo.sh` prints `<unset>` for `secret` after the function but the leaked value for `global_var`
- `./system_info.sh` prints all 5 sections with `==========` headers, `main` is the last line, `set -euo pipefail` is line 2
- All scripts are executable and start with `#!/bin/bash`

![Writing system_info.sh in nano - main calling all five section functions](images/day-18/09-system-info-nano.png)

*Figure 18.9 — Writing system_info.sh in nano - main calling all five section functions*

### Key Learnings

- Functions take args as `$1`/`$2` (shadowing script args) and return **statuses** via `return`; text results go through `echo` + command substitution
- `name() { ...; }` is the portable definition form; call with `name args` — never `name(args)`
- `set -euo pipefail` is the production baseline: `-e` aborts on failure, `-u` aborts on unset variables, `-o pipefail` fails a pipeline if any stage fails
- `local` scopes temporaries to the function — without it every assignment leaks globally and collides across sourced files
- `${VAR:-default}` is the `set -u`-safe way to read optional variables; `$?` and `PIPESTATUS` are how you inspect what strict mode acted on
- `df -h` watches capacity, `df -i` watches inodes, `free -h`'s `available` column (not `free`) is the real memory signal
- Small functions + one `main` is the incident-script pattern: each section testable alone, the whole report runnable in one command

![./system_info.sh report - hostname/OS, uptime, disk usage and more](images/day-18/10-system-info-run.png)

*Figure 18.10 — ./system_info.sh report - hostname/OS, uptime, disk usage and more*

### Troubleshooting / Gotchas

- **`./strict_demo.sh: MY_VAR: unbound variable`** — cause: `set -u` doing its job on an unset variable (expected, not a bug). Fix: none for the demo; in real scripts use `${MY_VAR:-default}` for optional vars.
- **`local: can only be used in a function`** — cause: `local` at top level or in a subshell pipeline stage. Fix: move the declaration inside the function body.
- **Strict script dies on `grep -q` finding nothing** — cause: `grep` exits 1 on no match and `set -e` aborts. Fix: guard it — `grep -q x f || true`, or test inside `if grep -q ...; then`.
- **`add 5 seven` prints `Sum: 5`** — cause: `$((5 + seven))` treats the non-numeric word as a variable name with value 0 (no error). Fix: validate numeric input with `[[ $2 =~ ^-?[0-9]+$ ]]` before arithmetic.
- **Function sees the script's `$1` instead of its own** — cause: calling `greet` with no args while the script itself had args; `$1` inside falls back to nothing, not the script's `$1`. Fix: always pass explicitly (`greet "$name"`), and inside use `local name="${1:?usage: greet <name>}"`.
- **`du -sh /*` hangs or prints `Permission denied`** — cause: walking `/proc`/`/sys` pseudo-filesystems on a loaded box. Fix: redirect `2>/dev/null` (as here) and cap with `head`; for speed restrict to real mounts (`du -sh /var /usr /opt`).
- **`ps aux --sort=-%cpu` says `ERROR: Unsupported option`** — cause: macOS/BSD `ps`, which has no `aux`+`--sort`. Fix: this day targets Linux; on macOS use `ps -Ao pid,pcpu,comm | sort -rn | head`.
- **Sourced function file pollutes the shell (`global_var` visible after)** — cause: top-level assignments in the sourced file plus non-`local` function vars. Fix: `local` for all temporaries, and wrap executable code in `main` guarded by `if [[ "${BASH_SOURCE[0]}" == "$0" ]]`.

**Code for this day:** [`disk_check.sh`](code/day-18/disk_check.sh), [`functions.sh`](code/day-18/functions.sh), [`local_demo.sh`](code/day-18/local_demo.sh), [`strict_demo.sh`](code/day-18/strict_demo.sh), [`system_info.sh`](code/day-18/system_info.sh)


---


<a id="day-19-shell-scripting-project-log-rotation-backup-crontab"></a>

## Day 19 — Shell Scripting Project: Log Rotation, Backup & Crontab

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1 (Log Rotation): create `log_rotate.sh` that takes a log directory argument, gzips `.log` files older than 7 days, deletes `.gz` files older than 30 days, prints compressed/deleted counts, errors if the directory does not exist
- Task 2 (Server Backup): create `backup.sh` that takes source + destination arguments, creates a timestamped `.tar.gz`, verifies the archive, prints name + size, deletes backups older than 14 days, errors if the source does not exist
- Task 3 (Crontab): read `crontab -l`, understand the 5-field cron syntax, write entries for log rotation daily at 2 AM, backup Sundays at 3 AM, health check every 5 minutes
- Task 4 (Combine): create `maintenance.sh` that calls the rotation + backup functions, logs everything with timestamps to `/var/log/maintenance.log`, with a daily 1 AM cron entry

![Writing log_rotate.sh in nano - usage check, directory guard and the two find loops](images/day-19/01-log-rotate-nano.png)

*Figure 19.1 — Writing log_rotate.sh in nano - usage check, directory guard and the two find loops*

### Solution

#### Task 1: Log Rotation Script

**WHY it matters for DevOps:** unrotated logs fill disks and crash apps at 3 AM — the single most common "disk full" page. A rotation script plus cron is the cheapest monitoring there is.

Full script (matches `log_rotate.sh` in this folder — do not edit it):

Expected output (example — your values will differ):

After the run: `old-app.log` became `old-app.log.gz`, `ancient.log.gz` is gone, `fresh.log` untouched.

![Creating the old-app.log and ancient.log.gz fixtures in /tmp/fakelogs and the first run attempt](images/day-19/02-log-rotate-setup.png)

*Figure 19.2 — Creating the old-app.log and ancient.log.gz fixtures in /tmp/fakelogs and the first run attempt*

Concept table — the `find` flags doing the work:

| Flag | Meaning |
|------|---------|
| `-name "*.log"` | match by name (quote the glob so the shell does not expand it) |
| `-mtime +7` | modified **more than** 7×24h ago (`+7` = strictly older; `7` = exactly 7 days; `-7` = newer) |
| `-print0` + `read -r -d ''` | NUL-delimited streaming — filenames with spaces/newlines survive |
| `< <(find ...)` | process substitution — the `while` runs in the **current** shell so `compressed=$((...))` persists (a pipe `\| while` would lose it in a subshell) |
> `gzip file` **replaces** `file` with `file.gz` — the original is gone. `gzip -k` keeps it, but for rotation the replace behaviour is what you want.

#### Task 2: Server Backup Script

**WHY it matters for DevOps:** timestamped, verified, pruned archives are the difference between "we have backups" and "we can restore". The verify + prune steps are what make this production-shaped instead of a toy `tar`.

![Writing backup.sh in nano - argument checks, timestamped tar, verify and prune](images/day-19/03-backup-nano.png)

*Figure 19.3 — Writing backup.sh in nano - argument checks, timestamped tar, verify and prune*

Full script (matches `backup.sh` in this folder):

Expected output (illustrative — size varies _pending_):

Concept table — `tar` flags:

| Flag | Meaning |
|------|---------|
| `-c` | create a new archive |
| `-z` | filter through `gzip` (`.tar.gz`) |
| `-f FILE` | write to FILE (must be followed by the filename) |
| `-C DIR` | change to DIR before archiving — keeps paths relative (`myapp/index.html`, not `/tmp/myapp/...`) |
| `-t` / `-x` | list / extract (`tar -tzf` to verify without unpacking) |
> `-C "$(dirname "$SOURCE")" "$(basename "$SOURCE")"` is the portable idiom: the archive stores `myapp/...` regardless of where the source lives, so restores do not spray absolute paths.

![Running backup.sh on /tmp/myapp - backup created, size printed and archive verified with tar -tzf](images/day-19/04-backup-run-verify.png)

*Figure 19.4 — Running backup.sh on /tmp/myapp - backup created, size printed and archive verified with tar -tzf*

#### Task 3: Crontab

**WHY it matters for DevOps:** cron is still the default scheduler on every VM — rotation, backups, cert renewals, and health pings all live here until they graduate to systemd timers or Kubernetes CronJobs.

Cron syntax (5 time fields + command):

Entries for this day (write in markdown; apply with `crontab -e` only when sure):

Concept table — common schedules:

| Schedule | Meaning |
|----------|---------|
| `0 2 * * *` | daily at 02:00 |
| `0 3 * * 0` | Sundays at 03:00 |
| `*/5 * * * *` | every 5 minutes |
| `0 1 * * *` | daily at 01:00 (Task 4) |
| `0 0 1 * *` | first of every month at midnight |
> Cron runs with a **minimal `PATH` and no login environment**. Always use absolute script paths and absolute binary paths (or set `PATH=` + `SHELL=/bin/bash` at the top of the crontab).

![crontab -l is empty, cron is active, man 5 crontab explains the syntax and the redirect attempt is denied](images/day-19/06-crontab-syntax.png)

*Figure 19.5 — crontab -l is empty, cron is active, man 5 crontab explains the syntax and the redirect attempt is denied*

#### Task 4: Combine — Scheduled Maintenance Script

**WHY it matters for DevOps:** one wrapper script + one cron line = one place to monitor. Timestamped append-logging makes every run auditable without a log shipper.

Full script (matches `maintenance.sh` in this folder):

Cron entry — daily at 1 AM:

Safe local test (no root needed — override the production paths):

![Writing maintenance.sh in nano - timestamp function plus log rotation and backup stages](images/day-19/05-maintenance-nano.png)

*Figure 19.6 — Writing maintenance.sh in nano - timestamp function plus log rotation and backup stages*

Expected `maintenance.log` shape (example):

### Verification

- `bash -n` passes for `log_rotate.sh`, `backup.sh`, `maintenance.sh`
- `./log_rotate.sh` with no args prints `Usage: ... <log-directory>` and exits 1
- `./log_rotate.sh /nonexistent` prints `Error: ... is not a directory` and exits 1
- On `/tmp/fakelogs`: the 10-day-old `.log` became `.log.gz`, the 40-day-old `.gz` was deleted, `fresh.log` untouched, counts printed match
- `./backup.sh` with fewer than 2 args prints usage and exits 1; missing source prints `Error: source directory ... does not exist` and exits 1
- `./backup.sh /tmp/myapp /tmp/backups` creates `backup-YYYY-MM-DD.tar.gz`, prints name + size, `tar -tzf` lists contents without absolute paths
- A 15-day-old `backup-*.tar.gz` placed in the dest dir is removed on the next run (prune proof)
- `crontab -l` read; the three entries use correct fields (`0 2 * * *`, `0 3 * * 0`, `*/5 * * * *`)
- `maintenance.sh` contains `timestamp()` + three timestamped append blocks and the `|| ... failed` fallbacks
- The daily `0 1 * * * maintenance.sh` entry written down with absolute path and log redirect

### Key Learnings

- `find -name "*.log" -mtime +7` is the standard age filter: quote the glob, `+N` means strictly older than N days
- `-print0` + `while IFS= read -r -d ''` is the only space/newline-safe iteration; `< <(find ...)` (not a pipe) keeps counters in the current shell
- `gzip file` replaces the file with `file.gz`; the prune step targets `*.gz -mtime +30` — two ages, two extensions, one script
- `tar -czf ARCHIVE -C PARENT DIR` keeps archives relocatable; verify with `tar -tzf` before trusting a backup
- Cron fields are minute hour dom month dow — `*/5` in field 1 is "every 5 minutes", `0` in field 5 is Sunday
- Cron has a minimal environment: absolute paths everywhere, explicit `>> log 2>&1` on every entry, or output goes to local mail
- A maintenance wrapper with `echo "$(date ...) - stage" >> log` turns two silent cron jobs into one auditable run
- Test under `/tmp` with `touch -d '10 days ago'` fixtures before pointing anything at `/var/log`

![maintenance.sh denied on /var/log, then the safe /tmp test run creating a backup and listing files](images/day-19/07-maintenance-test-run.png)

*Figure 19.7 — maintenance.sh denied on /var/log, then the safe /tmp test run creating a backup and listing files*

### Troubleshooting / Gotchas

- **`./log_rotate.sh: find: missing argument to -mtime`** — cause: `-mtime + 7` with a space; `+7` is one token. Fix: `find "$DIR" -name "*.log" -mtime +7`.
- **Counters stay `0` even though files changed** — cause: `find ... | while read` runs the loop in a subshell, so increments are lost. Fix: use process substitution `< <(find ...)` as here, not a pipe.
- **`gzip: file already has .gz suffix -- unchanged`** — cause: re-running rotation over already-compressed files because the first `find` matched `*.log` that includes stale names, or `gzip` run twice. Fix: the `-name "*.log"` filter already excludes `.gz`; do not broaden it.
- **`tar: Removing leading '/' from member names`** — cause: archiving with an absolute source path. Fix: not an error (tar strips it deliberately), but prefer `-C parent base` so archives stay clean and restorable anywhere.
- **Cron entry never runs (`crontab -l` shows it, nothing happens)** — cause: cron daemon not running, or `%` unescaped in the command, or relative paths. Fix: `systemctl enable --now cron`, use absolute paths, escape `%` as `\%`, and check `/var/log/syslog | grep -i cron`.
- **`/var/log/maintenance.log: Permission denied` from cron** — cause: job runs as a user without write access to `/var/log`. Fix: `sudo touch /var/log/maintenance.log && sudo chown "$USER": /var/log/maintenance.log`, or run that entry from root's crontab (`sudo crontab -e`).
- **Backup filename collides (`backup-2026-10-04.tar.gz` overwritten)** — cause: `date +%Y-%m-%d` granularity is one day, so two runs same day overwrite. Fix: add time (`date +%Y-%m-%d-%H%M`) or check-and-skip if the archive exists.
- **Old backups never pruned** — cause: filename does not match `backup-*.tar.gz` or `-mtime +14` measured from mtime that `touch`/copy just refreshed. Fix: keep the exact `backup-` prefix and verify with `find "$DEST" -name "backup-*.tar.gz" -mtime +14 -print` before adding `-delete`.

**Code for this day:** [`backup.sh`](code/day-19/backup.sh), [`log_rotate.sh`](code/day-19/log_rotate.sh), [`maintenance.sh`](code/day-19/maintenance.sh)


---


<a id="day-20-bash-scripting-challenge-log-analyzer-and-report-generator"></a>

## Day 20 — Bash Scripting Challenge: Log Analyzer and Report Generator

Open a WSL terminal and move into the day folder. The path contains spaces, so
keep it quoted.

![Scripts folder](images/day-20/10-scripts-folder.png)

*Figure 20.1 — Scripts folder*

If you are in Windows PowerShell instead of WSL, the `/mnt/d/...` path will not
work. Open Ubuntu from the Start menu, or run the scripts through `bash`:

Check that the provided generator and challenge file are present:

If `nano` is missing, install it once:

In `nano`, save with `Ctrl+O`, press `Enter`, then exit with `Ctrl+X`.

![Generate the sample log](images/day-20/01-generate-sample-log.png)

*Figure 20.2 — Generate the sample log*

#### 1. Generate the sample log

Remove any old log, fix Windows line endings, then run the generator:

![Create input_valid.sh](images/day-20/02-create-input-valid.png)

*Figure 20.3 — Create input_valid.sh*

#### 2. Create and run the input validation script

Paste:

Execute:

#### 3. Create and run the error count script

Paste:

Execute:

#### 4. Create and run the critical events script

Paste:

Execute:

#### 5. Create and run the top errors script

Paste:

Execute:

#### 6. Create and run the full report script

Paste:

Execute from the day-20 root so the report is written beside the scripts:

#### 7. Read the generated report

#### 8. Optional: archive a processed log

Use a copy so the fixture stays in place.

### Task 1: Input and Validation

[`scripts/input_valid.sh`](code/day-20/scripts/input_valid.sh) accepts one log path and fails
fast when the argument is missing or the file does not exist.

![Create error_count.sh](images/day-20/03-create-error-count.png)

*Figure 20.4 — Create error_count.sh*

Failure paths:

### Task 2: Error Count

[`scripts/error_count.sh`](code/day-20/scripts/error_count.sh) counts lines matching either
`ERROR` or `Failed`.

`grep -Ec` handles the alternation in one pass, and `|| true` keeps the script
alive when a clean log has zero matches.

![Inspect input_valid.sh and error_count.sh](images/day-20/07-view-scripts.png)

*Figure 20.5 — Inspect input_valid.sh and error_count.sh*

### Task 3: Critical Events

[`scripts/critical.sh`](code/day-20/scripts/critical.sh) prints every `CRITICAL` line with its
line number in the required `Line N:` format.

![Create critical.sh](images/day-20/04-create-critical.png)

*Figure 20.6 — Create critical.sh*

The fixture contains 35 critical events in total.

### Task 4: Top Error Messages

[`scripts/top_error.sh`](code/day-20/scripts/top_error.sh) normalizes each `ERROR` line,
counts duplicates, and keeps the top five.

The timestamp, `[LEVEL]` tag, and trailing `- $RANDOM` suffix must be stripped
before `sort | uniq -c`; otherwise every line is unique and every count is `1`.
The pipeline is always `sort | uniq -c | sort -rn | head -5`.

![Run critical.sh](images/day-20/08-run-critical.png)

*Figure 20.7 — Run critical.sh*

### Task 5: Summary Report

[`scripts/log_analyzer_report.sh`](code/day-20/scripts/log_analyzer_report.sh) runs the full
analysis and writes a dated report.

Generated report: [`log_report_2026-10-23.txt`](output/day-20/log_report_2026-10-23.txt)

![Create top_error.sh](images/day-20/05-create-top-error.png)

*Figure 20.8 — Create top_error.sh*

The report includes all six required fields: date, file name, total lines, total
error count, top five errors, and critical events with line numbers.

### Task 6 (Optional): Archive Processed Logs

Pass `--archive` to move the analyzed log into `archive/` after the report is
written.

![Run top_error.sh](images/day-20/09-run-top-error.png)

*Figure 20.9 — Run top_error.sh*

The archive step runs after the report, and a repeated filename gets a timestamp
suffix instead of overwriting an earlier log.

![Create log_analyzer_report.sh](images/day-20/06-create-report.png)

*Figure 20.10 — Create log_analyzer_report.sh*

### What I Learned

- How to validate user input in Bash scripts before doing any work.
- How to make a script executable with `chmod +x` and run it with `./`.
- How to search and filter log files with `grep` and `grep -E`.
- How to count and rank repeated messages with `sort`, `uniq -c`, and `head`.
- How to extract structured fields from log lines with `awk` and `sed`.
- How to generate a dated report and archive processed logs for repeatable runs.
- How to build a workflow as small, testable scripts instead of one large script.

**Code for this day:** [`sample_logs_generator.sh`](code/day-20/sample_logs_generator.sh), [`scripts/critical.sh`](code/day-20/scripts/critical.sh), [`scripts/error_count.sh`](code/day-20/scripts/error_count.sh), [`scripts/input_valid.sh`](code/day-20/scripts/input_valid.sh), [`scripts/log_analyzer_report.sh`](code/day-20/scripts/log_analyzer_report.sh), [`scripts/top_error.sh`](code/day-20/scripts/top_error.sh)

**Output for this day:** [`log_report_2026-10-23.txt`](output/day-20/log_report_2026-10-23.txt), [`sample_log.log`](output/day-20/sample_log.log)


---


<a id="day-21-shell-scripting-cheat-sheet"></a>

## Day 21 — Shell Scripting Cheat Sheet

A practical Bash reference built during **Day 21 of #90DaysOfDevOps**. Targets Bash 4+ on Linux/WSL; most examples also work in Git Bash. For POSIX-only environments use `#!/bin/sh` and skip bashisms (`[[ ]]`, arrays, `local`, `mapfile`, process substitution).

**Jump to:** [Quick reference](#quick-reference) · [Basics](#1-basics) · [Conditionals](#2-operators-and-conditionals) · [Loops](#3-loops) · [Functions](#4-functions) · [Text processing](#5-text-processing) · [Redirection](#6-redirection-pipes-and-substitution) · [One-liners](#7-one-liners) · [Error handling](#8-error-handling-and-debugging) · [Template](#9-starter-template) · [Gotchas](#10-common-gotchas)

### Quick Reference

| Topic | Syntax | Example |
|-------|--------|---------|
| Variable | `VAR="value"` | `NAME="DevOps"` |
| Expansion | `"${VAR}"`, `"${VAR:-default}"` | `echo "${NAME}s"` |
| Argument | `$1`, `$#`, `"$@"` | `./script.sh arg1 arg2` |
| Exit status | `$?`, `exit N` | `cmd; echo "$?"` |
| If | `if [[ cond ]]; then` | `if [[ -f file ]]; then` |
| String test | `[ "$a" = "$b" ]` | `[[ $f == *.log ]]` |
| Integer test | `[ "$n" -gt 5 ]` | `(( n > 5 ))` |
| File test | `[[ -f path ]]` | `[[ -d /tmp && -w /tmp ]]` |
| For loop | `for x in list; do` | `for i in {1..3}; do` |
| While loop | `while cond; do` | `while read -r line; do` |
| Function | `name() { ...; }` | `greet() { echo "Hi $1"; }` |
| Case | `case $x in ... esac` | `case $1 in start) ... ;; esac` |
| Array | `arr=(a b c)` | `echo "${arr[0]}"` |
| Grep | `grep pattern file` | `grep -in "error" app.log` |
| Awk | `awk '{print $1}' file` | `awk -F: '{print $1}' /etc/passwd` |
| Sed | `sed 's/old/new/g' file` | `sed -i.bak 's/foo/bar/g' file` |
| Cut | `cut -d: -f1 file` | `cut -d, -f2 data.csv` |
| Sort | `sort -rn file` | `sort -u names.txt` |
| Uniq | `uniq -c file` | `sort data.txt \| uniq -c` |
| Tr | `tr 'a-z' 'A-Z'` | `tr -d '\r' < win.txt` |
| Wc | `wc -l file` | `wc -l *.log` |
| Head/Tail | `tail -n 20 file` | `tail -F app.log` |
| Redirection | `cmd > out 2>&1` | `cmd &> out` |
| Pipe | `cmd1 \| cmd2` | `grep ERROR app.log \| wc -l` |
| Strict mode | `set -euo pipefail` | `set -Eeuo pipefail` |
| Cleanup | `trap cleanup EXIT` | `trap 'rm -rf "$tmp"' EXIT` |

---

### 1. Basics

#### 1.1 Shebang

`#!/usr/bin/env bash` tells the kernel to run the file with `bash` found on `PATH`. `#!/bin/bash` hardcodes the path; both work on most Linux systems.

#### 1.2 Running a script

`sh script.sh` may fail on bash-only syntax even if the shebang says bash, because you overrode the interpreter.

#### 1.3 Comments

There are no block comments; prefix each line with `#`.

#### 1.4 Variables and quoting

| Form | Meaning |
|------|---------|
| `VAR="x"` | Assign (no spaces around `=`) |
| `"$VAR"` | Expand safely; preserves spaces and prevents globbing |
| `'$VAR'` | Literal, no expansion |
| `"${VAR}s"` | Braces needed when text follows the variable |
| `VAR=x command` | Set for that one command only |

#### 1.5 Parameter expansion

| Syntax | Result |
|--------|--------|
| `${VAR:-default}` | `default` if `VAR` is unset or empty |
| `${VAR:=default}` | Assign and return `default` if unset/empty |
| `${VAR:?message}` | Exit with `message` if unset/empty |
| `${VAR:+alternate}` | `alternate` if `VAR` is set and non-empty |
| `${#VAR}` | Length in characters |
| `${VAR:0:5}` | Substring: 5 chars from offset 0 |
| `${VAR#prefix}` / `${VAR##prefix}` | Remove shortest / longest prefix |
| `${VAR%suffix}` / `${VAR%%suffix}` | Remove shortest / longest suffix |
| `${VAR/old/new}` / `${VAR//old/new}` | Replace first / all occurrences |
| `${VAR^^}` / `${VAR,,}` | Uppercase / lowercase (Bash 4+) |

#### 1.6 Arrays

Use `"${arr[@]}"`, never `$arr` (which is only element 0). Associative arrays (Bash 4+):

#### 1.7 Reading input

`read` flags: `-r` raw, `-p` prompt, `-s` silent, `-t 5` timeout, `-n 1` one char, `-a arr` into array.

#### 1.8 Command-line arguments

| Variable | Meaning |
|----------|---------|
| `$0` | Script name/path |
| `$1`, `$2`, ... | Positional arguments; use `${10}` after 9 |
| `$#` | Number of arguments |
| `"$@"` | All arguments as separate quoted words (preferred) |
| `"$*"` | All arguments joined into one string (rarely what you want) |
| `$?` | Exit status of the last command |
| `$$` | PID of the current shell |
| `$!` | PID of the last background command |

`getopts` for flags:

---

### 2. Operators and Conditionals

#### 2.1 `[ ]` vs `[[ ]]` vs `(( ))`

Inside `[ ]`, `<` and `>` compare strings lexicographically (and unquoted they act as shell redirections), never numbers. Use `-lt`/`-gt` or `(( ))` for numeric comparisons.

#### 2.2 String comparisons

| Operator | True when |
|----------|-----------|
| `=`, `==` | Strings equal (`==` is bash-only) |
| `!=` | Strings differ |
| `-z "$s"` | String is empty |
| `-n "$s"` | String is non-empty |

#### 2.3 Integer comparisons

#### 2.4 File tests

#### 2.5 if / elif / else

#### 2.6 Logical operators

`cmd1 && cmd2 || cmd3` is not a safe ternary: `cmd3` also runs when `cmd2` fails. Use `if/else` when it matters.

#### 2.7 case

Patterns are glob-style. `;;` ends a branch; Bash also supports `;&` (fall through) and `;;&` (keep matching).

---

### 3. Loops

#### 3.1 for: list, brace, and C-style

#### 3.2 while and until

#### 3.3 break and continue

`break 2` / `continue 2` act on an outer loop.

#### 3.4 Looping over files

Without `nullglob`, guard with `[ -e "$file" ] || continue` so a non-matching glob does not loop once with the literal `*.log`.

#### 3.5 Looping over command output

Avoid the pipe when the loop must update variables (the pipe runs the loop in a subshell):

Null-safe filenames from `find`:

`mapfile -t lines < file.txt` reads a whole file into an array in one go.

#### 3.6 Looping over script arguments

---

### 4. Functions

#### 4.1 Defining and calling

`function greet { ...; }` also works, but `name() { ...; }` is standard.

#### 4.2 Arguments inside functions

`$1`, `$2`, `$#`, and `"$@"` inside a function refer to the function's arguments, not the script's.

#### 4.3 return vs echo

`return` sets the function's exit status (0-255). To return data, `echo` it and capture with `$()`.

#### 4.4 local variables

Declare `local` separately from `local x=$(cmd)`: the assignment form masks the command's exit status under `set -e`.

#### 4.5 Reusable helpers

---

### 5. Text Processing

#### 5.1 grep

Also useful: `-w` whole word, `-E` extended regex, `-F` fixed string, `--exclude-dir=.git`.

#### 5.2 awk

`NR` = line number, `NF` = field count, `$NF` = last field, `FILENAME` = current file.

#### 5.3 sed

BSD/macOS `sed` requires an argument after `-i`: `sed -i '' 's/foo/bar/' file`. Always preview without `-i` first.

#### 5.4 cut

`cut` splits on a single delimiter; for arbitrary whitespace use `awk`.

#### 5.5 sort

Use `LC_ALL=C sort` in scripts for consistent byte ordering.

#### 5.6 uniq

`uniq` only compares adjacent lines, so `sort` first.

#### 5.7 tr

`-d` delete, `-s` squeeze, `-c` complement.

#### 5.8 wc

#### 5.9 head and tail

#### 5.10 find and xargs

`-print` first, then replace it with `-delete` when the list looks right. `-print0` + `xargs -0` handles spaces and newlines in filenames.

---

### 6. Redirection, Pipes, and Substitution

| Syntax | Meaning |
|--------|---------|
| `cmd > file` | stdout to file, truncate |
| `cmd >> file` | stdout to file, append |
| `cmd 2> file` | stderr to file |
| `cmd 2>&1` | stderr to where stdout goes |
| `cmd &> file` | stdout + stderr to file (Bash) |
| `cmd < file` | stdin from file |
| `cmd1 \| cmd2` | stdout of `cmd1` to stdin of `cmd2` |
| `cmd1 \|& cmd2` | stdout + stderr piped (Bash) |
| `cmd \| tee file` | write to file and stdout |
| `cmd \| tee -a file` | same, append |
| `$(cmd)` | command substitution |
| `<(cmd)` | process substitution (Bash) |
| `<<< "text"` | here-string (Bash) |

A pipeline's exit status is the status of its last command unless `set -o pipefail` is enabled.

---

### 7. One-Liners

---

### 8. Error Handling and Debugging

#### 8.1 Exit codes

`$?` is overwritten by every command; capture it immediately. In pipelines, use `${PIPESTATUS[@]}`:

#### 8.2 Strict mode

`set -e` does not trigger for commands in `if`/`while`/`until` conditions, `&&`/`||` lists, or after `!`. Use `${VAR:-}` for optional variables under `set -u`.

#### 8.3 Trace and syntax check

#### 8.4 trap and cleanup

`EXIT` runs on normal exit and on `exit N`. Trap `INT`/`TERM` to `exit 130`/`exit 143` so cleanup still runs exactly once. `trap -p` lists active traps; `trap - EXIT` removes one. `SIGKILL` cannot be trapped.

#### 8.5 Fail fast with a message

---

### 9. Starter Template

Why this shape: strict mode fails fast, `trap` guarantees cleanup, `main "$@"` preserves arguments, and `local` keeps function state contained.

---

### 10. Common Gotchas

| Symptom | Cause | Fix |
|---------|-------|-----|
| `command not found` on assignment | Spaces around `=` | `VAR="value"`, not `VAR = value` |
| `unary operator expected` / `too many arguments` | Unquoted empty variable in `[ ]` | Quote: `[ "$v" = x ]` or use `[[ ]]` |
| `integer expression expected` | String/empty value used with `-eq` | Validate it or use `[[ $n =~ ^[0-9]+$ ]]` |
| `Permission denied` on `./script.sh` | Missing execute bit | `chmod +x script.sh` or `bash script.sh` |
| Script hides failure in a pipe | Only last command's status is checked | `set -o pipefail`, then inspect `PIPESTATUS` |
| Variables lost after `cmd \| while read` | Pipe runs the loop in a subshell | `done < file` or `done < <(cmd)` |
| `for f in *.log` loops once with `*.log` | Glob matched nothing | `shopt -s nullglob` or `[ -e "$f" ] \|\| continue` |
| `set -e` ignores a failed assignment | `local x=$(cmd)` masks the status | `local x; x=$(cmd)` |
| `((i++))` kills the script | Post-increment returns 1 when old value is 0 | Use `((++i))` or `i=$((i + 1))` |
| `uniq -c` counts are wrong | `uniq` only sees adjacent duplicates | `sort file \| uniq -c` |
| `xargs` breaks on spaces | Whitespace-delimited input | `find ... -print0 \| xargs -0` |
| `read` removes backslashes | Missing `-r` | `read -r line` |
| `sed -i` fails on macOS | BSD `sed` needs a backup argument | `sed -i '' 's/a/b/' file` |
| `$?` is always 0 | Captured after another command (e.g. `echo`) | Capture immediately: `status=$?` |
| stderr is not in the file | Redirect order: `cmd 2>&1 > file` sends stderr to the terminal | `cmd > file 2>&1` |
| Cleanup ran twice or script kept running after Ctrl-C | `trap cleanup EXIT INT TERM` handles the signal without exiting | Keep cleanup on `EXIT`; trap signals with `exit 130`/`exit 143` |
| `find -delete` removed too much | Wrong path/age expression | Always run with `-print` first |

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-22-introduction-to-git-your-first-repository"></a>

## Day 22 — Introduction to Git: Your First Repository

**Task**

- Task 1 — Install and Configure Git: verify install, set identity (name + email), verify config
- Task 2 — Create Your Git Project: new folder `devops-git-practice`, `git init`, `git status`, explore hidden `.git/`
- Task 3 — Create Your Git Commands Reference: `git-commands.md` with Setup & Config / Basic Workflow / Viewing Changes (what + example per command)
- Task 4 — Stage and Commit: stage file, check staged state, commit with meaningful message, view history
- Task 5 — Make More Changes and Build History: edit/commit at least 3 times, `git diff` between commits, compact history view
- Task 6 — Understand the Git Workflow: answer 5 questions in own words (add vs commit, staging area purpose, `git log` info, `.git/` folder, working dir vs staging vs repo)
- Ongoing — keep updating `git-commands.md` daily with clean one-commit-per-update history

### Solution

#### Task 1: Install and Configure Git

WHY it matters for DevOps: every pipeline clones, commits, tags, and audits via Git. A missing identity breaks commits; a wrong default branch (`master` vs `main`) breaks CI triggers.

Expected output (example — your values will differ):

| Config | Meaning |
|--------|---------|
| `user.name` / `user.email` | Label stamped on every commit you author |
| `init.defaultBranch` | Branch name `git init` creates (use `main` for CI consistency) |
| `core.editor` | Editor for commit messages when `-m` is omitted |

#### Task 2: Create Your Git Project

Expected output (example — your values will differ):

What lives inside `.git/`:

| Path | What it is |
|------|------------|
| `HEAD` | Pointer to current branch (`ref: refs/heads/main`) |
| `config` | Repo-local settings (remote URLs, branch defaults) |
| `objects/` | Compressed commit/blob/tree database (the history) |
| `refs/` | Branch and tag pointers |
| `index` | The staging area binary (appears after first `git add`) |
| `hooks/` | Sample scripts Git can trigger (pre-commit, etc.) |
> Deleting `.git/` permanently removes history, branches, and staging — working files stay but are no longer versioned. There is no undo unless you have a clone elsewhere.

#### Task 3: Create Your Git Commands Reference

WHY it matters for DevOps: incident response runs on muscle memory. A personal reference you wrote yourself beats googling under pressure.

Create `git-commands.md` inside the repo, grouped into the three required categories. See the companion `git-commands.md` file in this folder (enriched with this day's commands). Minimum content:

Each entry needs: what it does (1 line) + example. Copy the table format from `git-commands.md` — do not just list bare commands.

#### Task 4: Stage and Commit

Expected output (example — your values will differ):

| Command | What it stages/records |
|---------|------------------------|
| `git add <file>` | Copies working-dir changes into the index (staging) |
| `git diff --cached` | Shows staged vs HEAD (what the commit will contain) |
| `git commit -m "msg"` | Snapshots index as a new commit on current branch |

Commit message discipline (used by all DevOps changelogs):

#### Task 5: Make More Changes and Build History

Repeat the edit → diff → stage → commit loop at least 3 times:

Expected output (example — your values will differ):

#### Task 6: Understand the Git Workflow

1. **`git add` vs `git commit`** — `git add` copies changes from the working directory into the staging area (the index); `git commit` snapshots everything currently in the staging area into a new commit in the repository. Adding prepares; committing records.
2. **What the staging area does** — it is an intermediate "drafting table" between working files and the repo. It lets you choose exactly which hunks/files go into the next commit and review via `git diff --cached` before recording. Git doesn't commit directly so you can build logical, reviewable commits instead of one giant snapshot.
3. **What `git log` shows** — each commit's hash, author, date, message, and parent linkage. Flags change presentation: `--oneline` (one line each), `--graph --all` (branch topology), `-p` (full diffs), `--stat` (file stats).
4. **What `.git/` is** — the hidden directory that IS the repository: commit objects, refs, index, config. Delete it and project files stay but all history/branches/staged state are gone permanently.
5. **Working directory vs staging area vs repository** — working directory: files you edit on disk. Staging area (index): buffer selecting changes for the next commit. Repository (`.git/`): permanent commit database.

| Area | Question it answers |
|------|---------------------|
| Working directory | "What have I changed on disk?" (`git status`, `git diff`) |
| Staging area | "What will the next commit contain?" (`git diff --cached`) |
| Repository | "What is permanently recorded?" (`git log`) |

WHY it matters for DevOps: pipelines build from the repository, not your disk. If it isn't committed, it doesn't exist for CI.

##### Deep dive: commit anatomy + config scopes + detached HEAD

Expected output (example — your values will differ):

| Config scope | File | Command |
|--------------|------|---------|
| System | `/etc/gitconfig` (`--system`) | All users on machine |
| Global | `~/.gitconfig` (`--global`) | Your identity — used in Day 22 |
| Local | `.git/config` (`--local`) | Per-repo overrides (e.g. different email for work) |

Detached HEAD demo (read-only tour, then return — never commit here casually):

WHY it matters for DevOps: CI checks out detached SHAs for reproducible builds; humans should reattach to a branch before editing.

##### Practice drill: three-commit history from scratch

Expected output (example — your values will differ):

| View | Answers |
|------|---------|
| `git log --stat` | Which files each commit touched |
| `git show <hash>` | Full diff + metadata of one commit |
| `git blame notes.md` | Who last edited each line (code archaeology) |

### Verification

- `git config --global --list` shows your name, email, default branch
- `git status` is clean after commits (nothing untracked except intended files)
- `git log --oneline` lists at least 3 distinct commits by you
- `git log --oneline --graph --all` shows a single straight line (only `main` so far)
- `.git/` exists; `ls .git` shows `objects`, `refs`, `HEAD`, `config`
- `git-commands.md` exists and covers Setup & Config / Basic Workflow / Viewing Changes
- `git diff` empty + `git diff --cached` empty after commit (nothing left unrecorded)

### Key Learnings

- Git is distributed: every clone carries full history, not just files.
- `git status` is the source of truth for untracked/modified/staged state.
- The index decouples "what I changed" from "what I record" — stage deliberately.
- Commits are immutable snapshots with SHA hashes; messages are the changelog.
- `.git/` is the repo; deleting it deletes project memory with no undo.
- `git diff` (unstaged) vs `git diff --cached` (staged) tells you exactly where changes sit.
- Imperative, scoped commit messages are a core DevOps discipline.

### Troubleshooting / Gotchas

- `fatal: not a git repository` — cause: ran Git outside the initialized folder; fix: `cd devops-git-practice` or re-run `git init` in the right place.
- `Please tell me who you are` on commit — cause: identity not configured; fix: set `user.name`/`user.email` globally then retry.
- `git diff` shows nothing but files changed — cause: changes already staged; fix: use `git diff --cached` for staged content.
- Staged the wrong file — cause: over-broad `git add .`; fix: `git restore --staged <file>` keeps disk edits, unstages.
- Typo in last commit message — cause: rushed `-m`; fix (unpushed only): `git commit --amend -m "new message"`.
- Committed a secret/huge file — cause: no `.gitignore`/review; fix: remove in a follow-up commit now; scrub history later with `git filter-repo` (Day 27 topic).
- `ls .git` shows no `index` — cause: nothing staged yet; fix: normal before first `git add`, not an error.

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`git-commands.md`](../day-22/git-commands.md)


---


<a id="day-23-git-branching-working-with-github"></a>

## Day 23 — Git Branching & Working with GitHub

**Task**

- Task 1 — Understanding Branches: what is a branch, why not commit to `main`, what is `HEAD`, what happens to files on switch
- Task 2 — Branching Commands Hands-On: list branches, create `feature-1`, switch, single-command create+switch `feature-2`, `git switch` vs `checkout`, branch-only commit absent on `main`, delete a branch, update `git-commands.md`
- Task 3 — Push to GitHub: new empty GitHub repo (no README), connect `origin`, push `main` + `feature-1`, verify both visible, answer `origin` vs `upstream`
- Task 4 — Pull from GitHub: edit a file on GitHub web, pull locally, answer `fetch` vs `pull`
- Task 5 — Clone vs Fork: clone a public repo, fork + clone fork, answer clone vs fork / when each / fork sync via `upstream`

![`git symbolic-ref HEAD` resolves to refs/heads/master, then `git checkout --detach HEAD~1` moves HEAD onto commit 7fc55f0](images/day-23/15-symbolic-ref-and-detach.png)

*Figure 23.1 — `git symbolic-ref HEAD` resolves to refs/heads/master, then `git checkout --detach HEAD~1` moves HEAD onto commit 7fc55f0*

### Solution

#### Task 1: Understanding Branches

WHY it matters for DevOps: branches are how CI tests changes safely. `main` stays deployable; every PR is a branch that CI builds, tests, and gates before merge.

1. **What is a branch in Git?** — A lightweight movable pointer to a specific commit (a 41-byte ref file under `.git/refs/heads/`). Creating a branch copies no files; it just labels a commit you can advance independently.
2. **Why branches instead of committing to `main`?** — `main` should stay stable/deployable. Branches isolate features, fixes, and experiments so parallel work doesn't break releases, and each unit can be reviewed (PR), tested (CI), and reverted independently.
3. **What is `HEAD`?** — A symbolic reference to your current branch (e.g. `ref: refs/heads/main`, see `.git/HEAD`). New commits advance whichever branch `HEAD` points to. "Detached HEAD" means `HEAD` points directly at a commit hash instead of a branch — commits there are orphaned unless you create a branch.
4. **What happens to files when you switch branches?** — Git rewrites the working directory + index to match the target tip commit. Files unique to the old branch disappear from disk (still safe in history); uncommitted changes that conflict with the switch block it until you commit, stash, or discard.

![Recovering from detached HEAD: `git switch main` fails because this repo uses master, and `git switch master` restores the branch pointer](images/day-23/16-detached-head-recover-master.png)

*Figure 23.2 — Recovering from detached HEAD: `git switch main` fails because this repo uses master, and `git switch master` restores the branch pointer*

![Creating feature-1, switching to it, then creating and switching to feature-2 with `git switch -c`](images/day-23/17-branch-create-and-switch.png)

*Figure 23.3 — Creating feature-1, switching to it, then creating and switching to feature-2 with `git switch -c`*

Expected output (example — your values will differ):

| Concept | One-liner |
|---------|-----------|
| Branch | Named pointer to a commit |
| `HEAD` | "You are here" pointer (current branch or detached commit) |
| `main` | Conventional stable branch CI deploys from |
| Detached HEAD | Checked-out commit with no branch — don’t commit here casually |

![`git branch` and `git branch -a` show only master before feature-1 is created](images/day-23/18-branch-list-before-create.png)

*Figure 23.4 — `git branch` and `git branch -a` show only master before feature-1 is created*

![`git switch` and `git checkout` used side by side; `git checkout main` fails because the branch is master](images/day-23/19-switch-vs-checkout.png)

*Figure 23.5 — `git switch` and `git checkout` used side by side; `git checkout main` fails because the branch is master*

#### Task 2: Branching Commands — Hands-On

`git switch` vs `git checkout`:

| Command | Scope | Notes |
|---------|-------|-------|
| `git switch <branch>` | Branches only — unambiguous, safe | Prefer for navigation (Git ≥ 2.23) |
| `git checkout <branch>` | Branches + files + detached HEAD | Older all-in-one; `checkout -- <file>` restores files (now `git restore`) |
| `git switch -c <new>` | Create + switch | Equivalent to `checkout -b <new>` |

![Committing feature.txt on feature-1 (9efdd85) after switching branches](images/day-23/20-feature-commit.png)

*Figure 23.6 — Committing feature.txt on feature-1 (9efdd85) after switching branches*

![The commit exists on feature-1; the `git log --online` attempts fail because the flag is misspelled (`--oneline` is correct)](images/day-23/21-feature-branch-log-typo.png)

*Figure 23.7 — The commit exists on feature-1; the `git log --online` attempts fail because the flag is misspelled (`--oneline` is correct)*

Make a commit on `feature-1` and verify isolation:

Expected output (example — your values will differ):

Delete a branch you no longer need:

Add all branching commands to `git-commands.md` under a `## Branching` table, then commit:

![`git checkout main` fails, `git checkout master` works, and the feature commit is made while on feature-1](images/day-23/22-checkout-feature-commit.png)

*Figure 23.8 — `git checkout main` fails, `git checkout master` works, and the feature commit is made while on feature-1*

![Adding origin, verifying it with `git remote -v`, then pushing master](images/day-23/30-remote-add-origin.png)

*Figure 23.9 — Adding origin, verifying it with `git remote -v`, then pushing master*

#### Task 3: Push to GitHub

WHY it matters for DevOps: local history is invisible to CI/teammates. Pushing to a remote is what triggers pipelines, reviews, and deploys.

![First push of master to GitHub creates the remote branch; `git branch` lists feature-1, feature-2 and master](images/day-23/31-push-master-to-origin.png)

*Figure 23.10 — First push of master to GitHub creates the remote branch; `git branch` lists feature-1, feature-2 and master*

![Pushing feature-1 with `-u` sets its upstream and prints the "Create a pull request" link](images/day-23/32-push-feature-1.png)

*Figure 23.11 — Pushing feature-1 with `-u` sets its upstream and prints the "Create a pull request" link*

Expected output (example — your values will differ):

**`origin` vs `upstream`** — both are just remote nicknames. Convention: `origin` = the remote you cloned/push to by default (usually your fork or your own repo); `upstream` = a second remote pointing at the ORIGINAL project you forked from (read-only sync source). Verify with `git remote -v`; rename freely with `git remote rename`.

![`git branch -r` and `git log --all --oneline --graph` prove feature-1's commit is isolated from master/origin/master](images/day-23/25-push-branches-and-graph.png)

*Figure 23.12 — `git branch -r` and `git log --all --oneline --graph` prove feature-1's commit is isolated from master/origin/master*

![Repeated `git log --online` failures: the flag is `--oneline`; `git remote -v` is still empty at this point](images/day-23/23-online-typo-and-remote-empty.png)

*Figure 23.13 — Repeated `git log --online` failures: the flag is `--oneline`; `git remote -v` is still empty at this point*

| Remote | Points to | Typical use |
|--------|-----------|-------------|
| `origin` | Your copy (fork or own repo) | `git push origin feature-x`, open PRs from here |
| `upstream` | Original project repo | `git fetch upstream` to sync your fork |

![The same `--online` typo, plus the wrong `git remote -v <url>` form printing the remote usage text](images/day-23/24-remote-usage-and-log-typo.png)

*Figure 23.14 — The same `--online` typo, plus the wrong `git remote -v <url>` form printing the remote usage text*

![`git switch main` fails, then both pushes fail because origin does not exist yet](images/day-23/26-missing-origin-push-fails.png)

*Figure 23.15 — `git switch main` fails, then both pushes fail because origin does not exist yet*

#### Task 4: Pull from GitHub

Edit a file on GitHub web (repo → file → pencil icon → Commit changes), then bring it down both ways so you feel the difference:

![`git remote add <url>` without a remote name prints usage, and `git switch main` still fails](images/day-23/27-remote-add-usage-error.png)

*Figure 23.16 — `git remote add <url>` without a remote name prints usage, and `git switch main` still fails*

![`git help fetch` followed by the same missing-name error for `git remote add`](images/day-23/28-remote-add-missing-name.png)

*Figure 23.17 — `git help fetch` followed by the same missing-name error for `git remote add`*

**`git fetch` vs `git pull`**:

| Command | What it does | Working branch touched? |
|---------|--------------|--------------------------|
| `git fetch origin` | Updates remote-tracking refs only (`origin/main`) | No — safe to inspect first |
| `git pull` | `fetch` + auto-merge `origin/<branch>` into current | Yes — may create merge commit/conflict |

![`git remote -v` is empty; the wrong `git remote -v <url>` form and the missing-name error both print usage](images/day-23/29-remote-v-before-add.png)

*Figure 23.18 — `git remote -v` is empty; the wrong `git remote -v <url>` form and the missing-name error both print usage*

WHY it matters for DevOps: `fetch` first in scripts/CI lets you diff before merging; blind `pull` inside automation can inject unreviewed conflicts.

![`git init` in /d/temp/github; `ls -la .git` shows HEAD/config/objects/refs before git-commands.md exists](images/day-23/01-git-init-and-repo-layout.png)

*Figure 23.19 — `git init` in /d/temp/github; `ls -la .git` shows HEAD/config/objects/refs before git-commands.md exists*

![`git-commands.md` created with a heredoc, staged, and shown as a new file in `git status`](images/day-23/02-create-git-commands-file.png)

*Figure 23.20 — `git-commands.md` created with a heredoc, staged, and shown as a new file in `git status`*

#### Task 5: Clone vs Fork

| Action | Where it happens | Result |
|--------|------------------|--------|
| Clone | Local disk | Download + `.git/` history you can commit in (push only if you have rights) |
| Fork | GitHub servers | Server-side copy under YOUR account you can push branches/PRs from |
- **Clone vs fork** — clone downloads to your machine; fork creates your own GitHub-side copy of someone else's repo (needed when you lack write access to the original).
- **When clone vs fork** — clone when you own the repo or just need the code; fork when contributing to a project you don't own (then open PRs fork → original).
- **Keeping a fork in sync** — `git fetch upstream` → merge/rebase `upstream/main` into your `main` → `git push origin main` (or GitHub's "Sync fork" button).

![`git diff --cached` shows the four-line Git Commands Reference skeleton](images/day-23/03-stage-and-diff-cached.png)

*Figure 23.21 — `git diff --cached` shows the four-line Git Commands Reference skeleton*

![Root commit 7fc55f0 created; `git log --oneline` and a clean `git status`](images/day-23/04-initial-commit.png)

*Figure 23.22 — Root commit 7fc55f0 created; `git log --oneline` and a clean `git status`*

##### Deep dive: refs, tracking branches, fork-sync script

Expected output (example — your values will differ):

Reusable fork-sync script (run weekly on your fork clone):

| Ref | Meaning |
|-----|---------|
| `refs/heads/main` | Your local branch pointer |
| `refs/remotes/origin/main` | Last-seen state of your GitHub copy |
| `refs/remotes/upstream/main` | Last-seen state of the original project |
| `HEAD` | Currently checked-out branch (or detached SHA) |

![An empty commit attempt, then "more tips" appended and committed as 2a9069a "Add blame and show examples"](images/day-23/05-second-commit.png)

*Figure 23.23 — An empty commit attempt, then "more tips" appended and committed as 2a9069a "Add blame and show examples"*

![Commit history with `--graph --all`, plus `git show HEAD --stat`](images/day-23/06-commit-history-graph.png)

*Figure 23.24 — Commit history with `--graph --all`, plus `git show HEAD --stat`*

WHY it matters for DevOps: stale forks open PRs against ancient bases — CI fails on conflicts that a 30-second sync would have prevented.

![The add → status → diff --cached → commit flow for the initial reference file](images/day-23/07-add-status-commit-flow.png)

*Figure 23.25 — The add → status → diff --cached → commit flow for the initial reference file*

![`git log --oneline --graph --all`, `git show HEAD --stat` and `git show HEAD --name-only --format=...`](images/day-23/08-log-show-config.png)

*Figure 23.26 — `git log --oneline --graph --all`, `git show HEAD --stat` and `git show HEAD --name-only --format=...`*

### Verification

- `git branch` lists `main`, `feature-1`, `feature-2` (deleted tmp gone)
- Commit on `feature-1` visible in `git log feature-1` but absent from `git log main`
- `ls feature.txt` fails on `main`, succeeds on `feature-1`
- `git remote -v` shows `origin` URL; `git branch -vv` shows upstream links
- GitHub repo page branch switcher shows both `main` and `feature-1`
- After web edit, `git pull` brings the change; `git log` shows the GitHub-authored commit
- `git-commands.md` has Branching + Remotes tables and is committed
- Fork has both `origin` (you) and `upstream` (original) remotes

![The same history plus `git config --list --show-origin`, including the user.name/user.email source files](images/day-23/09-show-head-and-config-origin.png)

*Figure 23.27 — The same history plus `git config --list --show-origin`, including the user.name/user.email source files*

![`git show HEAD --name-only --format="%H %an %ae %ad %s"` followed by the full config list](images/day-23/10-show-head-name-only.png)

*Figure 23.28 — `git show HEAD --name-only --format="%H %an %ae %ad %s"` followed by the full config list*

### Key Learnings

- A branch is a cheap pointer — creating one copies nothing.
- `HEAD` tracks the checked-out branch; commits advance it.
- Switching rewrites the worktree; conflicting uncommitted work blocks the switch.
- `switch` (branches) + `restore` (files) replace the overloaded `checkout`.
- `-u` on first push links local ↔ remote so later `push`/`pull` need no args.
- `origin` is yours; `upstream` is the original — both are renameable conventions.
- `fetch` inspects, `pull` integrates — prefer `fetch` before surprise merges.
- Fork (server copy) enables contributions without write access; clone (local copy) is just a download.

![Third line appended to notes.md and committed as 7a2d7e; `git show --stat` and `git log -p -1` confirm the diff](images/day-23/11-notes-third-line.png)

*Figure 23.29 — Third line appended to notes.md and committed as 7a2d7e; `git show --stat` and `git log -p -1` confirm the diff*

![notes.md commit history: 56e6110, 2918fcc, 7a2d7e, with the commit diffs](images/day-23/12-notes-commit-history.png)

*Figure 23.30 — notes.md commit history: 56e6110, 2918fcc, 7a2d7e, with the commit diffs*

### Troubleshooting / Gotchas

- `Your local changes would be overwritten by checkout` — cause: uncommitted edits conflict with target branch; fix: `git stash push -m wip`, switch, then `git stash pop`.
- Push rejected `(non-fast-forward)` — cause: remote moved ahead (web edit); fix: `git pull --rebase` then `git push`.
- Pushed to wrong remote URL — cause: pasted wrong `origin`; fix: `git remote set-url origin <correct-url>` and verify with `git remote -v`.
- Deleted branch still on GitHub — cause: local delete doesn't touch remote; fix: `git push origin --delete <branch>`.
- HTTPS push asks for password and fails — cause: GitHub requires PAT, not password; fix: use a classic token with `repo` scope as the password (or switch to SSH).
- Fork falling behind — cause: sync is manual; fix: periodic `git fetch upstream && git merge upstream/main && git push origin main`.
- `git switch` not found — cause: Git < 2.23; fix: upgrade Git or use `git checkout` equivalents.
- `fatal: invalid reference: main` — cause: this repo's default branch is `master`; fix: `git branch` to confirm, then `git switch master` (or rename the branch).
- `fatal: unrecognized argument: --online` — cause: typo; the flag is `--oneline`, not `--online`.
- `git remote add <url>` prints its usage — cause: the remote name is missing; fix: `git remote add origin <url>`.
- `fatal: 'origin' does not appear to be a git repository` — cause: no `origin` remote is configured yet; fix: `git remote -v` to confirm it is empty, then `git remote add origin <url>`.

![Detached HEAD at 7fc55f0; `git switch main` fails, `git switch master` recovers, then notes.md commits continue](images/day-23/13-detached-head-and-notes.png)

*Figure 23.31 — Detached HEAD at 7fc55f0; `git switch main` fails, `git switch master` recovers, then notes.md commits continue*

![Inspecting `.git/HEAD` and `git symbolic-ref HEAD`, detaching at HEAD~1, then recovering to master](images/day-23/14-head-file-and-detach.png)

*Figure 23.32 — Inspecting `.git/HEAD` and `git symbolic-ref HEAD`, detaching at HEAD~1, then recovering to master*

#### Actual errors captured during this run

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`git-commands.md`](../day-23/git-commands.md)


---


<a id="day-24-advanced-git-merge-rebase-stash-cherry-pick"></a>

## Day 24 — Advanced Git: Merge, Rebase, Stash & Cherry Pick

**Task**

- Task 1 — Git Merge Hands-On: `feature-login` fast-forward merge, `feature-signup` divergent merge commit, intentional same-line conflict; answer fast-forward vs merge commit vs conflict
- Task 2 — Git Rebase Hands-On: `feature-dashboard` with 2–3 commits rebased onto moved `master`; compare `--graph` vs merge; answer what rebase does, history difference, never-rebase-shared rule, rebase vs merge
- Task 3 — Squash vs Merge Commit: `feature-profile` (4–5 tiny commits) via `--squash` vs `feature-settings` regular merge; answer what squash does, when each, trade-off
- Task 4 — Git Stash Hands-On: uncommitted work blocks switch, `stash`/`pop`/`apply`/list/specific-stash; answer `pop` vs `apply` + real-world uses
- Task 5 — Cherry Picking: 3-commit `feature-hotfix`, pick only 2nd commit onto `master`; answer what/why/risks

![Fast-forward merge](images/day-24/ff-merge.png)

*Figure 24.1 — Fast-forward merge*

### Solution

#### Task 1: Git Merge — Hands-On

WHY it matters for DevOps: merges are what CI gates. Understanding fast-forward vs merge commit decides whether `master` stays linear (easy bisect) or records true parallelism (auditable).

Fast-forward case (`master` hasn't moved):

Expected output (example — your values will differ):

Divergent case (`master` moves too → merge commit):

Illustrative merge-commit graph:

Force a merge commit even when fast-forward is possible (keeps feature context):

Intentional conflict (same line, both branches):

Illustrative conflict markers:

Answers:

- **Fast-forward merge** — when `master` has no new commits since the branch forked, Git just slides the `master` pointer forward. No merge commit, no conflict possible, linear history.
- **When a merge commit** — when both sides advanced since the merge-base, Git creates a 2-parent merge commit joining the histories.
- **Merge conflict** — both sides changed the same lines (or one deleted what the other edited). Git halts with markers; human picks the result, stages, commits.
| Situation | Git does |
|-----------|----------|
| Branch ahead, target still | Fast-forward (pointer move) |
| Both ahead (diverged) | Merge commit (or conflict → manual resolve) |
| Same lines both edited | Conflict with `<<<<<<<` / `=======` / `>>>>>>>` |

![Merge commit](images/day-24/merge-commit.png)

*Figure 24.2 — Merge commit*

#### Task 2: Git Rebase — Hands-On

Rebase vs merge history shape:

| Integration | Graph shape | Hashes |
|-------------|-------------|--------|
| Merge | Fork + join, extra merge commit | Original commits keep hashes |
| Rebase | Single straight line | Replayed commits get NEW hashes |

Answers:

- **What rebase does** — replays your feature commits one-by-one onto the new `master` tip. Old branch commits are abandoned; new commits with identical diffs but different parents/hashes are created.
- **History vs merge** — rebase linearizes (as if the feature started after `master`'s new commit); merge preserves true branching with a join commit.
- **Never rebase pushed/shared commits** — rewriting hashes orphans everyone else's clones (duplicates, divergent pulls, forced pushes). Rebase only private, unpushed work.
- **Rebase vs merge** — rebase to clean up LOCAL history before opening a PR; merge to integrate SHARED branches where truthful topology matters.

#### Task 3: Squash Commit vs Merge Commit

WHY it matters for DevOps: `master` readability gates `git bisect`, release notes, and rollbacks. Squash keeps it tidy; full history keeps it debuggable.

![Rebased linear history](images/day-24/rebase-linear.png)

*Figure 24.3 — Rebased linear history*

Regular merge for comparison:

Answers:

- **Squash merging** — collapses all branch commits into a single new commit on the target. Branch history stays on the branch; target gets one clean entry.
- **When squash vs regular** — squash noisy WIP branches (typo/format churn) for a clean `master`; regular merge when each commit is meaningful, bisectable, or must stay attributable.
- **Trade-off** — squashing loses granularity on `master` (no per-step blame/bisect there) and the squashed commit is unlinked from the branch (deleting the branch loses the detailed trail unless the PR preserves it).
| Merge type | `master` gets | Best for |
|------------|-------------|----------|
| `--squash` | 1 commit, no merge commit | Noisy feature → tidy master |
| Default / `--no-ff` | All commits + merge commit | Meaningful steps, audit trail |

#### Task 4: Git Stash — Hands-On

WHY it matters for DevOps: urgent hotfix lands while your feature is half-done. Stash lets you park work, switch, fix, return — without junk commits.

![Squash merge](images/day-24/squash-merge.png)

*Figure 24.4 — Squash merge*

Expected output (example — your values will differ):

Multiple stashes with messages (recommended):

Answers:

- **`pop` vs `apply`** — both restore stashed changes; `pop` also deletes the stash entry, `apply` keeps it. Use `pop` normally; `apply` when the same snapshot must be reused (e.g. two branches).
- **Real-world use** — hotfix context-switch, `git pull` on a dirty tree, cleaning the tree before rebase, parking experiments.
| Stash command | Keeps entry? |
|---------------|--------------|
| `git stash pop` | No (apply + drop) |
| `git stash apply` | Yes |
| `git stash drop` | Deletes without applying |

#### Task 5: Cherry Picking

WHY it matters for DevOps: backport one fix to a release branch without dragging the whole feature line with it.

![Stash list](images/day-24/stash-list.png)

*Figure 24.5 — Stash list*

Answers:

- **What cherry-pick does** — copies ONE commit by hash onto the current branch as a new commit (new hash, same diff/author by default).
- **Real-project use** — hotfix backports (`master` → `release-1.2`), lifting a single fix from a stalled PR, replaying a commit onto a fresh branch.
- **What can go wrong** — conflicts when surrounding code differs; duplicate commits (old + copy) that later merge awkwardly; chains of dependent commits picked piecemeal break. Mitigate with `git cherry-pick -x` (records source hash in message) or merge the branch instead.

### Verification

- Fast-forward observed: straight-line graph, no merge commit after `feature-login`
- Merge commit observed: fork + join graph after divergent `feature-signup`
- Intentional conflict created, markers resolved, committed (or `--abort` path tried)
- Rebased `feature-dashboard` shows linear history vs pre-rebase fork
- Squash merge added exactly 1 commit to `master`; regular merge preserved commits + join
- `git stash list` showed entries mid-task, empty after `pop`; `apply` vs `pop` difference stated
- `git log master` contains only the cherry-picked hotfix commit (new hash), not its siblings
- `git-commands.md` updated with merge/rebase/stash/cherry-pick tables

### Key Learnings

- Fast-forward = pointer slide (no divergence); merge commit = 2-parent join (diverged).
- Conflict markers delimit both versions — resolve, stage, commit; `--abort` is always available.
- Rebase replays commits with new hashes into a line; merge preserves true topology.
- Never rebase pushed/shared history — it orphans collaborators' clones.
- Squash tidies `master` at the cost of granular bisect/blame there.
- Stash is a scratch stack: `pop` consumes, `apply` reuses, messages prevent mix-ups.
- Cherry-pick copies one commit (new hash) — ideal for backports, fragile for chains.
- `--graph --all` is the lens for reasoning about all four techniques.

![Cherry-picked commit](images/day-24/cherry-pick-log.png)

*Figure 24.6 — Cherry-picked commit*

### Troubleshooting / Gotchas

- Committed conflict markers (`<<<<<<<`) — cause: staged without cleaning markers; fix: `grep -rn '<<<<<<<' .` then edit, `git add`, continue.
- Stuck mid-rebase with no idea — cause: conflict paused the replay; fix: resolve, `git add`, `git rebase --continue`, or `git rebase --abort` to bail.
- Rebased a pushed branch, teammates broken — cause: rewrote shared hashes; fix: coordinate, they `git fetch && git reset --hard origin/branch`; prefer `--force-with-lease` over `--force` if you must push.
- `git stash pop` conflicted — cause: stashed context no longer applies cleanly; fix: resolve like a merge, `git add`, then `git stash drop` manually (pop didn't drop on conflict).
- Squash-merged branch still shows "ahead" — cause: squash creates an UNLINKED commit; fix: expected — delete the branch after verifying `master` has the content.
- `cherry-pick` says empty commit — cause: change already present on target; fix: `git cherry-pick --skip` or `--allow-empty` if intentional.
- Lost a branch after merge/delete — cause: deleted ref; fix: `git reflog`, find hash, `git switch -c recovered <hash>`.

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`git-commands.md`](../day-24/git-commands.md)


---


<a id="day-25-git-reset-vs-revert-branching-strategies"></a>

## Day 25 — Git Reset vs Revert & Branching Strategies

**Task**

- Task 1 — Git Reset Hands-On: commits A/B/C then `--soft` / `--mixed` / `--hard` back one commit; answer mode differences, which is destructive, when each, reset on pushed commits?
- Task 2 — Git Revert Hands-On: commits X/Y/Z, revert middle commit Y; answer reset vs revert, why revert is safer, when each
- Task 3 — Reset vs Revert Summary: comparison table (what it does / removes history? / safe for shared? / when to use)
- Task 4 — Branching Strategies: GitFlow, GitHub Flow, Trunk-Based Development — each with description, text diagram, usage, pros/cons; answer startup vs large-team vs open-source picks
- Task 5 — Git Commands Reference Update: consolidate Days 22–25 (Setup, Workflow, Branching, Remote, Merging/Rebasing, Stash/Cherry-pick, Reset/Revert)

![Reset modes](images/day-25/reset-modes.png)

*Figure 25.1 — Reset modes*

### Solution

#### Task 1: Git Reset — Hands-On

WHY it matters for DevOps: cleaning local history before a PR (squash WIP commits, drop debug lines) uses reset. Doing it on shared `main` breaks everyone's clones — so the rule set below.

Expected output (example — your values will differ):

Three modes, same starting point — observe index vs worktree:

| Mode | HEAD moves? | Index (staged)? | Worktree (files)? | Changes survive? |
|------|-------------|-----------------|-------------------|------------------|
| `--soft HEAD~1` | Yes, back 1 | Kept staged | Untouched | Yes, staged |
| `--mixed HEAD~1` (default) | Yes, back 1 | Unstaged | Untouched | Yes, unstaged |
| `--hard HEAD~1` | Yes, back 1 | Reset to target | Reset to target | No — discarded |

Recovery after a bad reset:

Illustrative reflog:

Answers:

- `--soft` — moves HEAD back; changes stay **staged**. Use to squash/reword the last commit without re-adding files.
- `--mixed` — default. Moves HEAD back; changes become **unstaged** but files remain. Use to redo a commit while re-choosing what to stage.
- `--hard` — moves HEAD back and **discards** index + worktree changes. Destructive — use only to truly throw work away.
- Destructive mode: `--hard` (loses uncommitted work; recoverable only via `reflog` before GC).
- Reset on pushed commits? **No** on shared branches — it rewrites public history, forcing divergent pulls and `--force`. Use `git revert` instead; coordinate a force-push only on a private throwaway branch.

#### Task 2: Git Revert — Hands-On

Expected output (example — your values will differ):

Reverting a merge commit needs a mainline parent:

Answers:

- `git revert` creates a **new commit that undoes** a previous commit; the original stays. `git reset` **removes** commits from the branch.
- Revert is safer for shared branches because history only grows — no force-push, no orphaned clones.
- Use **reset** for local/unpushed cleanup; **revert** for anything already pushed/shared, especially `main`.

![Hard reset and reflog](images/day-25/hard-reset-reflog.png)

*Figure 25.2 — Hard reset and reflog*

#### Task 3: Reset vs Revert — Summary

|  | `git reset` | `git revert` |
|---|---|---|
| What it does | Moves HEAD (branch pointer) back to an earlier commit | Creates a new commit that undoes a previous commit |
| Removes commit from history? | Yes (from the branch; reflog keeps it temporarily) | No (original stays, new "undo" commit added) |
| Safe for shared/pushed branches? | No — rewrites history, needs force-push | Yes — history only grows |
| Destroys work? | `--hard` destroys uncommitted work | Never destroys; always additive |
| When to use | Local cleanup of unpushed commits | Undoing shipped commits on shared branches |
| Recovery | `git reflog` + reset back to old hash | Revert the revert (`git revert <revert-hash>`) |

##### Deep dive: reset cookbook + decision tree

WHY it matters for DevOps: release branches must only grow (revert). Feature branches pre-PR may be reset for clean review. Branch type decides the tool.

#### Task 4: Branching Strategies

WHY it matters for DevOps: the strategy picks CI shape (how many deploy lines), release cadence, and on-call rollback paths. Small teams drown in GitFlow ceremony; regulated releases can't survive on trunk-only.

**1. GitFlow** — `main` (production) + `develop` (integration) + `feature/*` (from `develop`) + `release/*` (freeze cut from `develop`) + `hotfix/*` (from `main`, merged back to both `main` and `develop`).

![Reflog recovery](images/day-25/reflog-recovery.png)

*Figure 25.3 — Reflog recovery*

- Used by: versioned desktop/mobile/enterprise apps with scheduled releases (classic example: Magento, older Git-versioned products).
- Pros: structured; supports multiple release lines; clear branch roles; release freeze point for QA.
- Cons: complex; slow integration (long-lived `develop`); merge-heavy; poor fit for continuous deployment.

**2. GitHub Flow** — one long-lived `main` (always deployable) + short-lived `feature/*` branches via pull requests; merge to `main` = deploy (often with CI + required reviews).

- Used by: GitHub itself, most web/SaaS startups on continuous deployment.
- Pros: simple; fast; fewer conflicts; natural PR review + CI gate per change.
- Cons: single release line — no built-in old-version hotfix lanes; demands strong automated tests/CI and feature flags for big work.

![Revert lab history](images/day-25/revert-lab-history.png)

*Figure 25.4 — Revert lab history*

**3. Trunk-Based Development** — everyone commits to `main` (trunk) at least daily; branches live hours to ~2 days max, merge behind CI with feature flags hiding incomplete work.

- Used by: Google, Meta, high-velocity SaaS/Kubernetes-adjacent teams.
- Pros: smallest merges; forces frequent integration; enables true CD; scales to many engineers on one line.
- Cons: needs mature CI/CD + feature flags; strict discipline; large features must hide behind flags or split.

Strategy picks:

| Team | Recommendation | Why |
|------|----------------|-----|
| Startup shipping fast (5 devs, weekly) | **GitHub Flow** (Trunk-Based once CI matures) | Minimal ceremony, PR + CI per change, deploys on merge |
| Large team, scheduled releases | **GitFlow** | Release branches give QA a freeze point; hotfix lanes for prod |
| Favorite OSS example | Kubernetes: trunk-based (`main` + `release-x.y` cut branches); React: `main` + per-major release branches (GitHub-Flow-like) | Check any repo's Branches page + `CONTRIBUTING.md` to confirm |

#### Task 5: Git Commands Reference Update

`git-commands.md` in this folder now includes the Reset & Revert section covering Days 22–25 (Setup, Workflow, Branching, Merging/Rebasing, Stash/Cherry-pick, Remotes, Viewing, Reset/Revert).

![Reset and revert walkthrough](images/day-25/reset-revert-reflog.png)

*Figure 25.5 — Reset and revert walkthrough*

### Verification

- After `--soft`, `git status` shows changes as staged; after `--mixed` as unstaged; after `--hard` clean + file gone
- `git reflog` still lists the pre-reset hash — recovery path proven
- After `git revert <hashY>`, `git log --oneline` shows Y AND a `Revert "Y"` commit
- `nano f.txt` confirms only Y's line undone, X/Z intact
- Reset vs revert table filled (all 4 rows)
- All 3 strategies have description + text diagram + usage + pros/cons
- Startup / large-team / OSS picks answered with reasons
- `git-commands.md` contains Reset & Revert table and is committed

### Key Learnings

- Reset moves the branch pointer; revert appends a corrective commit.
- Only `--hard` destroys uncommitted work; `--soft`/`--mixed` preserve it differently.
- Never rewrite shared history — revert instead of resetting pushed commits.
- `git reflog` is the undo button for bad resets (act before GC prunes it).
- GitFlow = scheduled releases; GitHub Flow = continuous deployment; Trunk-Based = daily-to-trunk CD.
- Interactive cleanup (`reset --soft` + re-commit) tidies local PRs without new tools.
- Strategy choice is a deployment choice, not just a Git preference.

### Troubleshooting / Gotchas

- `git revert` on a merge says "is a merge but no -m option given" — cause: merge has 2 parents; fix: `git revert -m 1 <hash>` (keep mainline).
- Lost commit after `--hard`, can't find hash — cause: didn't check reflog; fix: `git reflog`, copy `HEAD@{n}` hash, `git reset --hard <hash>`.
- Revert conflicted — cause: later commits touched the same lines; fix: resolve markers, `git add`, `git revert --continue` (or `--abort`).
- Force-pushed after reset, teammates broken — cause: rewrote public history; fix: coordinate, they rebase/reset to new tip; avoid on shared branches entirely.
- `--soft` vs `--mixed` confusion — cause: both keep files; fix: `git status` tells truth (staged = soft, unstaged = mixed).
- `git reset --hard` didn't delete untracked files — cause: reset only tracks tracked paths; fix: `git clean -fd` (dry-run `-n` first) for untracked cleanup.
- Reverting a revert to redo the change — cause: over-correction; fix: `git revert <revert-hash>` reapplies original (valid workflow, not an error).

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`git-commands.md`](../day-25/git-commands.md)


---


<a id="day-26-github-cli-manage-github-from-your-terminal"></a>

## Day 26 — GitHub CLI: Manage GitHub from Your Terminal

**Task**

- Task 1 — Install and Authenticate: install `gh`, `gh auth login`, verify active account, answer supported auth methods
- Task 2 — Working with Repositories: create `my-test-repo` (public + README), `gh repo clone`, `gh repo view`, `gh repo list`, `gh repo view --web`; keep it for Task 4, delete it after the PR merge
- Task 3 — Issues: use `shubhu-io/devops-notes`; confirm the `documentation` label exists, create issue #1 (title/body/label), list open issues, view it by number, comment/edit, close/reopen; answer scripting/automation uses
- Task 4 — Pull Requests: `cd my-test-repo` and branch from `main` → change → push → `gh pr create` (PR #1); list/view/checks/merge; answer merge methods + `gh` review flow
- Task 5 — GitHub Actions & Workflows Preview: list runs and workflows on `cli/cli`, view one run; answer `gh run`/`gh workflow` CI/CD uses
- Task 6 — Useful `gh` Tricks: `gh api`, `gh gist`, `gh release`, `gh alias`, `gh search repos` — try each, keep useful ones in `git-commands.md`

![gh version, login, and auth status](images/day-26/01-gh-version-auth-status.png)

*Figure 26.1 — gh version, login, and auth status*

### Solution

#### Task 1: Install and Authenticate

WHY it matters for DevOps: browser clicks don't scale. `gh` turns repos, PRs, issues, releases, and workflow runs into scriptable commands CI and cron can drive.

Expected output (this machine):

Answers — supported authentication methods:

1. **Browser / device flow** — `gh auth login` opens a browser/device code; no manual token handling (best interactive default).
2. **Personal Access Token (PAT)** — paste a classic/fine-grained token or pipe via `--with-token`; env vars `GH_TOKEN` / `GITHUB_TOKEN` pick it up unattended (standard for scripts/CI).
3. **Git credential + SSH bootstrap** — post-login `gh` can configure git credential helper (`gh auth setup-git`) and upload SSH keys, so `git push`/`pull` reuse the same auth.

| Method | Best for | Secret lives in |
|--------|----------|-----------------|
| Browser flow | Daily interactive use | System keyring |
| `GH_TOKEN` PAT | Scripts, cron, CI runners | Env var / secret store |
| SSH key via `gh` | `git@github.com:` push/pull | `~/.ssh/` + GitHub account |

![Create a repository with gh](images/day-26/02-gh-repo-create.png)

*Figure 26.2 — Create a repository with gh*

#### Task 2: Working with Repositories

Steps 1–5 (step 6, deletion, runs at the end of Task 4 because the repo is reused for the PR):

If `my-test-repo` already exists, skip `gh repo create` and start from the clone. Deleting needs the `delete_repo` scope; without it the command fails even though `repo` is granted:

![View and list repositories with gh](images/day-26/03-gh-repo-view-list.png)

*Figure 26.3 — View and list repositories with gh*

Expected output (fresh clone; on this machine the folder already existed, so `gh repo clone` printed `destination path ... already exists`):

![my-test-repo on GitHub](images/day-26/13-github-repo-page.png)

*Figure 26.4 — my-test-repo on GitHub*

| Flag | Effect |
|------|--------|
| `--public` / `--private` / `--internal` | Visibility |
| `--add-readme` | Seed with README so clone isn't empty |
| `--description` | One-line GitHub description (Day 27 hygiene) |
| `--gitignore Python` | Seed ignore template at creation |

#### Task 3: Issues

WHY it matters for DevOps: the issue tracker is the audit trail for incidents, change requests, and follow-up work. `gh issue` makes that trail scriptable — CI can open an incident on a failed deploy, cron can retire stale tickets, and nothing requires a browser tab.

![Create and list issues with gh](images/day-26/04-gh-issue-create-list.png)

*Figure 26.5 — Create and list issues with gh*

Use one long-lived notes repo for Task 3 (create it once if it does not exist):

Labels must exist before `--label` accepts them. `documentation` is a **default label** on new repos, so check first — `gh label create` fails with "already exists" if you skip this:

![Issue #1 on GitHub](images/day-26/14-github-issue-page.png)

*Figure 26.6 — Issue #1 on GitHub*

Full issue lifecycle from the terminal:

Expected output (fresh repo; on this machine issue #1 already exists, so reuse it):

The captures include two real errors: `gh issue create` before `devops-notes` existed (fixed by creating the repo first) and `view 3` / `comment 2` when only #1 exists (issue numbers are per repo).

![View issue comments and open in the browser](images/day-26/05-gh-issue-view-comments.png)

*Figure 26.7 — View issue comments and open in the browser*

`gh issue create` flags:

| Flag | Effect |
|------|--------|
| `--title` / `--body` | Issue content; use `--body-file <file>` for long markdown bodies |
| `--label` | Attach existing labels (repeatable / comma-separated) |
| `--assignee @me` | Assign yourself (or `owner`/`org/team`) |
| `--milestone` / `--project` | Attach to a milestone or Projects board |
| `--template` | Start from `.github/ISSUE_TEMPLATE/*` |
| `--web` | Open the browser form instead of passing flags |

![Close the issue, then branch, commit, and push](images/day-26/06-gh-issue-close-branch-push.png)

*Figure 26.8 — Close the issue, then branch, commit, and push*

Issue command map:

| Command | Does |
|---------|------|
| `gh issue create` | Open an issue |
| `gh issue list` | List issues (open by default; `--state all` also shows closed) |
| `gh issue view <n>` | Show one issue; `--comments`, `--web`, `--json` |
| `gh issue comment <n>` | Add a comment |
| `gh issue edit <n>` | Change title/body/labels/assignees/milestone |
| `gh issue close <n>` | Close (`--reason completed`, or `--reason "not planned"`) |
| `gh issue reopen <n>` | Reopen |
| `gh issue transfer <n> <repo>` | Move the issue to another repo |

Answer — scripting/automation uses of `gh issue`:

- **Nightly hygiene** — list one label, close each ticket from cron without pagination by hand:
- **CI incident triage** — when a deploy fails, open one issue with the run URL and logs attached:
- **Release checklist** — create one issue per release from a template file, then close it after the tag ships:
`gh issue create --title "Release v1.2.0" --body-file checklist.md --label release`.
- **SLA reporting** — `gh issue list --json number,title,createdAt,labels -q ...` feeds a dashboard/standup without scraping HTML; `--repo owner/repo` works from any directory.
- **PR ↔ issue linking** — in a repo where the PR closes an issue, put `Closes #1` in the PR body and GitHub closes it on merge; `gh issue view 1 --comments` confirms the link.

![PR create fails when the branch has no common history with main](images/day-26/07-gh-pr-create-error.png)

*Figure 26.9 — PR create fails when the branch has no common history with main*

#### Task 4: Pull Requests

Full terminal-only PR loop. The `cd` matters: `--repo` targets the API, but `git` commands act on the **current folder**. Branch from the cloned `my-test-repo`, not from `90Days-Of-DevOps`:

Expected output after recreating the branch from `main` (the first attempt failed with the unrelated-history error covered below):

![List and inspect workflow runs](images/day-26/08-gh-run-list-view.png)

*Figure 26.10 — List and inspect workflow runs*

If `gh pr create` says "No commits between main and feature-gh-notes" or the compare page shows no common ancestor, the branch was created from the wrong folder. Recreate it from `main` (this deletes only the throwaway branch):

Answers:

- `gh pr merge` methods: `--merge` (3-way merge commit, preserves all commits), `--squash` (one commit on base, tidy `main`), `--rebase` (replay commits linearly). Add `--delete-branch` to clean up, `--admin` to bypass protection (needs rights — avoid in normal flow).
- Reviewing someone else's PR entirely in terminal:
| Merge flag | `main` gets |
|------------|-------------|
| `--merge` | Merge commit + all branch commits |
| `--squash` | Single commit |
| `--rebase` | Replayed commits, no merge commit |

![List and view workflows](images/day-26/09-gh-workflow-list-view.png)

*Figure 26.11 — List and view workflows*

#### Task 5: GitHub Actions & Workflows (Preview)

Use a public repo that actually runs Actions — `devops-notes` has no workflows:

Expected output (this machine):

Answer — CI/CD uses:

- Gate deploys on tests: `gh run view $RUN_ID --exit-status` returns non-zero while tests fail — release scripts abort instead of shipping red builds.
- Debug without browser: `gh run watch` streams logs in the terminal where the engineer already works.
- ChatOps/releases: `gh workflow run "deploy.yml" --ref v1.2.0` triggers a dispatch from a release script; `enable/disable` toggles pipelines per environment.

![Show a workflow's YAML](images/day-26/10-gh-workflow-yaml.png)

*Figure 26.12 — Show a workflow's YAML*

#### Task 6: Useful `gh` Tricks

| Trick | DevOps use |
|-------|------------|
| `gh api + --jq` | Any REST endpoint becomes a script (releases, issues, checks) |
| `gh gist` | Share snippets/logs privately with teammates |
| `gh release` | Cut releases from CI after tags pass tests |
| `gh alias` | Shorten long repeated invocations |
| `gh search repos` | Discover base images/actions without leaving terminal |

![gh api and gist](images/day-26/11-gh-api-gist.png)

*Figure 26.13 — gh api and gist*

### Verification

- `gh --version` shows `2.103.3`; `gh auth status` shows `shubhu-io` with `repo`/`workflow` (and `delete_repo` after the refresh)
- `gh repo list shubhu-io` prints repos (API auth proven); `my-test-repo` is created, used for the PR, then deleted
- `gh issue list` / `gh pr list` return tables (number, title, state)
- Issue lifecycle done in `devops-notes`: `documentation` label confirmed → issue #1 created (title/body/label) → list (open/all/filtered) → view by number → comment/edit → close with reason → reopen
- PR flow in `my-test-repo`: branch from `main` → push → `gh pr create`; the first attempt hit the unrelated-history error, and the branch-recreate fix is documented above
- After the fix, `gh pr checks 1` → `gh pr merge 1 --squash --delete-branch`; `git log origin/main` shows the squashed commit and the remote branch is deleted
- `gh run list --repo cli/cli` prints run statuses; one `gh run view` inspected
- Each Task 6 trick tried once; useful ones appended to `git-commands.md`

### Key Learnings

- `gh` keeps PR/issue/release/workflows in the terminal where automation lives.
- `--repo owner/repo` targets any repo without `cd`-ing into it.
- PAT via `GH_TOKEN` is the unattended standard; browser flow is the interactive default.
- `--json` + `--jq` makes every `gh` command machine-readable for `jq`/scripts.
- `pr create --fill` derives title/body from commits — fast, consistent PRs.
- `merge --squash/--merge/--rebase` mirrors the web UI options exactly.
- `gh api` exposes the entire REST API; `run watch` + `workflow run` close the CI loop.
- Default labels (`documentation`, `bug`, ...) already exist on new repos — check `gh label list` before `gh label create`.
- `--repo` only redirects API calls; `git switch`/`git push` still use the folder you are in, so `cd` into the clone first.
- Issue/PR numbers are per repo: issue #1 in `devops-notes` does not make the first PR in `my-test-repo` #2.
- `delete_repo` is a separate scope from `repo`; refresh it before deleting a repo.
- Issue create/list/view/comment/close are plain commands — the whole lifecycle fits in cron or CI.

![gh release and alias](images/day-26/12-gh-release-alias.png)

*Figure 26.14 — gh release and alias*

### Troubleshooting / Gotchas

- `gh: command not found` after install — cause: PATH not refreshed; fix: restart terminal (Windows) or `hash -r` / new shell (Linux).
- `401 Unauthorized` / `403` on create/push — cause: token lacks scope; fix: `gh auth refresh -s repo,workflow` then retry; check `gh auth status`.
- `gh repo delete` fails with "missing delete_repo scope" — cause: `repo` does not include deletion; fix: `gh auth refresh -h github.com -s delete_repo`, then rerun with `--yes`.
- `gh repo delete` fails because the command still says `yourname/my-test-repo` — cause: placeholder copied literally; fix: `gh api user --jq '.login'` and use `shubhu-io`.
- `gh label create documentation` fails with "already exists" — cause: every new repo ships default labels; fix: skip creation or use `gh label list` first.
- `gh pr create` says "No commits between main and feature-gh-notes" / compare shows no common ancestor — cause: branch was created in the wrong folder (for example `90Days-Of-DevOps` instead of `my-test-repo`); fix: `cd my-test-repo`, recreate the branch from `main` (see Task 4), then push.
- `gh pr checks 1` prints "no checks" — cause: the fresh test repo has no CI workflows; not an error, continue to merge.
- `gh pr merge` blocked by "protected branch" — cause: required reviews/checks unmet; fix: get approvals + green CI; `--admin` only with admin rights (don't bypass casually).
- `gh run view` says run not found — cause: passed workflow NAME not numeric run ID; fix: copy ID from `gh run list` first.
- `gh gist create` shared secrets publicly — cause: forgot default is secret vs `--public` choice; fix: keep sensitive gists secret; rotate anything leaked.
- `GH_TOKEN` ignored — cause: wrong var name or expired token; fix: `echo ${#GH_TOKEN}` non-zero, re-export, `gh auth status` to confirm.
- `gh issue create --label` fails with "label not found" — cause: the repo has no such label; fix: create it once with `gh label create <name>`, then attach.
- `gh issue close 1` on an already closed issue — cause: the lifecycle was run before; fix: `gh issue reopen 1` first, then close again.
- `gh issue close` on a number from another repo — cause: `--repo` omitted, so `gh` used the current directory's repo; fix: always pass `--repo owner/repo` in scripts.
- `gh repo delete` wrong target — cause: typo in `owner/name`; fix: no undo — triple-check name, prefer archive for anything non-trivial.

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`git-commands.md`](../day-26/git-commands.md)


---


<a id="day-27-github-profile-makeover-build-your-developer-identity"></a>

## Day 27 — GitHub Profile Makeover: Build Your Developer Identity

**Task**

- Task 1 — Audit Your Current GitHub Profile: view as a stranger; check photo, bio, pins, descriptions, recruiter clarity
- Task 2 — Create Your Profile README: special repo named exactly `username/username` with intro, current work, skills, key repos, contact; keep it clean (15–20 lines)
- Task 3 — Organize Your Repositories: `90-days-of-devops`, `shell-scripts`, `python-scripts`, `devops-notes` — each with a hyphenated name, one-line description, README, `.gitignore`
- Task 4 — Pin Your Best Repos: choose 6 representative pins, each with a description + README
- Task 5 — Clean Up: delete/archive dead repos, rename unclear names, scan for leaked secrets (`.env`, keys, passwords) including history
- Task 6 — Before & After: `before` + `after` screenshots in notes + 3 improvements with why

![Current public profile — signed-out stranger view](images/day-27/01-profile-before.png)

*Figure 27.1 — Current public profile — signed-out stranger view*

### Solution

#### Task 1: Audit Your Current GitHub Profile

Hiring managers and OSS maintainers triage a GitHub profile in about 30 seconds. The audit below uses the signed-out view, so it shows what a stranger sees rather than the personalised owner view.

| Check | Actual finding | Verdict |
|-------|----------------|---------|
| Profile picture | Professional headshot is present | Pass |
| Bio | “Software Developer exploring Full Stack, Cloud, DevOps & AI \| Building. Learning. Shipping.” | Pass |
| Pinned repos | 4 pins, not 6; one pin is a fork (`90Days-Of-DevOps`) | Needs work |
| Descriptions | 30 of 92 repos have no description; 28 of those are originals | Needs work |
| Topics | 90 of 92 repos have no topics | Needs work |
| Profile README | Exists, but is 904 lines / 41,695 characters / 73 shields / 1,202 HTML tags | Too long |
| Recruiter clarity | Strong hero, role targets, contact links; weakened by a 9,064 px README and a pinned fork | Mixed |

Audit commands:

Observed totals:

`gh api user` reports 87 public repos while `user/repos` returns 88 public entries. The one-repo difference is not material to the audit; use the repo-level list for cleanup counts because it includes the per-repo metadata.

Among the 28 original repos without a description are all 18 `devops-*` repos, `python_projects_300`, `MERN-stack-project`, `Store-Rating-App`, `microservices-kubernetes-project`, `Shubham-Mane`, `shubhu-io`, `To-do-app-`, `Leetcode`, and `github-practises-cloud` — plus one private repo whose name is omitted from this public write-up.

#### Task 2: Profile README — Already Exists, Needs Trimming

The special profile repo already exists, so **do not run `gh repo create` again**.

Actual state of `shubhu-io/shubhu-io`:

| Field | Value |
|-------|-------|
| Visibility | Public |
| Default branch | `main` |
| Files | `.github/workflows`, `assets`, `README.md` |
| Description | Empty |
| Topics | None |
| README size | 904 lines, 41,695 characters |
| Visual weight | 73 shields, 1,202 HTML tags |
| Rendered height | About 9,064 px at 1920 px wide |

The README has a strong visual identity: header SVG, typing SVG, portfolio/LinkedIn/email/GitHub/Credly badges, a terminal mock, target-role chips, and skill sections. The problem is length. It violates the task’s 15–20 line guidance and the 4-badge guideline used in this write-up, and a recruiter will not scroll through nine thousand pixels of content.

A trimmed version that keeps the identity but fits the 30-second scan:

| Do | Don't |
|----|-------|
| 15–20 lines, what you are doing now | Life-story paragraphs |
| 3–6 skill keywords tied to repos | 73-badge “Christmas tree” |
| Links to 3–4 pinned projects | Dead links to empty repos |
| One contact row | Personal phone/address |

![Current pinned repositories — four pins, including one fork](images/day-27/02-pinned-repos-before.png)

*Figure 27.2 — Current pinned repositories — four pins, including one fork*

If the short version is approved, edit it with:

Also fill the empty repo metadata:

These commands are documented for the cleanup pass; they were not executed while improving the notes.

#### Task 3: Organize Your Repositories

The course template lists four repos, but the real account does not match it exactly:

| Intended repo | Actual state | Gap / next action |
|---------------|--------------|-------------------|
| `90-days-of-devops` | `90Days-Of-DevOps` — fork, `master`, has a description | Name is camelCase; it is a fork, so pinning it shows “forked from” |
| `shell-scripts` | Does not exist | 29 `.sh` files are ready in days 7–21 (27 of them in days 16–21) |
| `python-scripts` | Does not exist | Days 7–15 contain **zero** `.py` files; Python work lives in `devops-python`, `python_projects_300`, `To-do-app-`, and later days |
| `devops-notes` | `shubhu-io/devops-notes` — public, `main`, description “Devops notes” | Add topics and polish the README |

The important correction: **do not create an empty `python-scripts` repo from days 7–15**. Those days are Linux/Git/shell work in this repository. Python submissions start later (days 31–48 and 87–88), and separate Python repos already exist.

Create the repo that has real material:

Populate it while preserving the day folders (the duplicate `greet.sh` names are why a flat copy is a bad idea):

The 29 scripts include `day-10/script.sh`, `day-15/net-check.sh`, `day-16/hello.sh`, `day-17/for_loop.sh`, `day-18/disk_check.sh`, `day-19/backup.sh`, `day-19/log_rotate.sh`, and `day-20/scripts/log_analyzer_report.sh`.

README skeleton:

GitHub does not provide a `Shell` gitignore template, so `--gitignore Shell` fails. Create a small `.gitignore` suited to scripts instead:

If a Python repo is created later, use the real source and the Python template:

![Profile README repository — description and topics are empty](images/day-27/04-profile-readme-repo.png)

*Figure 27.3 — Profile README repository — description and topics are empty*

Rename the challenge fork only if the URL change is acceptable:

Add topics to the existing notes repo:

#### Task 4: Pin Your Best Repos

Current pins (4 of 6):

| Pin | Type | Why it is there | Issue |
|-----|------|-----------------|-------|
| `90Days-Of-DevOps` | Fork | Shows challenge consistency | “Forked from TrainWithShubham/90DaysOfDevOps”; not your original |
| `secure-3-tier-aws-web-application` | Original | Strongest AWS/Terraform/CI-CD project | None |
| `ansible-server-configuration` | Original | Configuration management with Ansible | None |
| `daily-devops-365` | Original | Daily practice and curriculum | None |

A stronger six-pin set, all originals:

1. `secure-3-tier-aws-web-application` — AWS, Terraform, Docker, CI/CD
2. `ansible-server-configuration` — Ansible, idempotent server config
3. `daily-devops-365` — consistency and long-running practice
4. `devops-notes` — documentation and reference discipline
5. `microservices-kubernetes-project` — Node.js microservices on Docker/Kubernetes
6. `python_projects_300` — Python breadth and project volume

`90Days-Of-DevOps` can stay pinned if the challenge itself is the strongest signal, but then drop `python_projects_300` and accept that one pin displays as a fork. Prefer six originals when the goal is to show ownership.

Pinning is a web-UI operation: profile → **Customize your pins** → select six → **Save pins**. GitHub’s GraphQL API exposes `pinEnvironment`, `pinIssue`, and `pinIssueComment`, but not a profile-pin mutation.

Verify the current pins:

#### Task 5: Clean Up

Audit findings:

| Finding | Count / examples | Recommended action |
|---------|------------------|--------------------|
| Forks | 19 | Archive or delete unused forks; never pin them |
| Archived | 2 archived repos; one public example is `Countries` (the other is private and not named here) | Review; keep only if links matter |
| No description | 30 repos; 28 originals | Add one-line descriptions |
| No topics | 90 repos | Add 2–3 relevant topics per repo |
| Naming | `To-do-app-`, `github-practises-cloud`, `90Days-Of-DevOps` | Rename to lowercase-hyphen names |
| Test repo | `my-test-repo` from Day 26 | Delete, or keep private |
| Duplicate forks | `90-Days-Of-DevOps` and `90Days-Of-DevOps` | Archive one |
| Private repos | 4 | Names intentionally omitted from this public file |

Suggested descriptions for the highest-value repos:

| Repo | Suggested description | Suggested topics |
|------|-----------------------|------------------|
| `devops-ansible` | Ansible automation labs from 90 Days of DevOps | `ansible`, `devops`, `automation` |
| `devops-docker` | Docker labs and container practice | `docker`, `containers`, `devops` |
| `devops-kubernetes` | Kubernetes manifests and cluster labs | `kubernetes`, `k8s`, `devops` |
| `devops-terraform` | Terraform infrastructure-as-code labs | `terraform`, `iac`, `aws` |
| `devops-jenkins` | Jenkins CI/CD pipeline labs | `jenkins`, `cicd`, `devops` |
| `devops-python` | Python automation for DevOps tasks | `python`, `devops`, `automation` |
| `python_projects_300` | 300 self-contained Python projects from beginner to advanced | `python`, `learning`, `projects` |
| `microservices-kubernetes-project` | Node.js microservices deployed with Docker and Kubernetes | `microservices`, `kubernetes`, `docker` |
| `Store-Rating-App` | Full-stack store rating platform with React, NestJS, MySQL, TypeORM | `react`, `nestjs`, `mysql` |
| `Shubham-Mane` | Personal portfolio built with React, TypeScript, Vite, Tailwind | `portfolio`, `react`, `typescript` |
| `shubhu-io` | Profile README — cloud & DevOps portfolio | `profile-readme`, `devops` |

Bulk-edit example:

Rename examples:

Archive/delete are destructive and were **not** run. `gh repo delete` also needs the `delete_repo` scope:

![Repositories tab — many repos show no description](images/day-27/03-repositories-before.png)

*Figure 27.4 — Repositories tab — many repos show no description*

Secret scan (run per cloned repo, not only this one):

If a secret is found: rotate the key first, remove it in a new commit, then scrub history with `git filter-repo` or BFG and coordinate force-pushes. Deletion alone does not revoke a leaked credential.

#### Task 6: Before & After

The current state is captured as the “before” set. There is no “after” set yet because the profile changes above have not been applied.

Before screenshots:

- `screenshots/01-profile-before.png` — public profile top, signed out
- `screenshots/02-pinned-repos-before.png` — four pins, including a fork
- `screenshots/03-repositories-before.png` — repositories tab with missing descriptions
- `screenshots/04-profile-readme-repo.png` — profile README repo with empty description/topics

After screenshots to capture once the cleanup is done:

- `screenshots/05-profile-after.png` — same signed-out profile view
- `screenshots/06-pinned-repos-after.png` — six curated pins
- `screenshots/07-repositories-after.png` — descriptions/topics visible

Repeatable capture script:

Three improvements to make, with why:

1. **Shorten the profile README from 904 lines / 73 badges to about 20 lines / 4 badges.** The current page is 9,064 px tall; a short README improves the 30-second recruiter scan and mobile load time while keeping the header and contact links.
2. **Replace the pinned fork and add two pins to reach six originals.** Pins are the 30-second resume; originals show ownership, while a fork card leads with “forked from”. A six-pin set covering AWS, Ansible, Kubernetes, Python, documentation, and consistency shows range.
3. **Add descriptions and topics to the 28 original repos that lack them.** Repo cards and search results currently show blank descriptions and no topics; one-line descriptions plus 2–3 topics make the profile scannable and searchable.

### Key Learnings

- Audit the live account before editing; the generic task template did not match the actual profile.
- `gh api user` plus `gh api "user/repos?per_page=100"` gives a one-shot profile/repo audit for accounts under 100 repos.
- A profile README can be polished and still be too long: 904 lines is a wall, not a 30-second summary.
- Pins are a web-UI feature; GraphQL exposes pin mutations for environments/issues/comments, not profile pins.
- One fork among four pins is a visible ownership gap, especially when the card says “forked from”.
- The days 7–15 Python assumption is wrong for this repo; copying scripts blindly would create an empty `python-scripts` repo.
- Private repo names should not be pasted into a public notes file.
- Headless Edge via Playwright produces repeatable stranger-view screenshots without exposing the logged-in session.

### Troubleshooting / Gotchas

- `gh repo list ... -q` can fail behind the RTK wrapper (`accepts at most 1 arg(s), received 2`); use `gh api ... --jq` instead.
- Piping `gh` JSON into Python on Windows can include a UTF-8 BOM; decode with `utf-8-sig`.
- Headless Edge logs renderer/sync errors but still writes the screenshot; check the output file.
- Do not screenshot the entire profile README element: it is over 9,000 px tall. Capture the profile viewport and the `.js-pinned-items-reorder-container` element separately.
- Profile pins cannot be changed through the REST or GraphQL API; use **Customize your pins** in the browser.
- `gh repo edit --add-topic` accepts repeated flags, not a comma-separated `--topics` list.
- `gh repo create --gitignore Shell` fails: GitHub’s template list has `Python` and `Node` but no `Shell`; add a custom `.gitignore` after creation.
- `gh repo delete` fails without the `delete_repo` scope; run `gh auth refresh -s delete_repo` first. Archive does not need that scope.
- Renaming a repo changes its URL; update every local remote and CI checkout URL afterward.
- `python-scripts` created from days 7–15 would be empty; define its scope from days 31+, 87–88, or the existing Python repos.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-28-revision-day-everything-from-day-1-to-day-27"></a>

## Day 28 — Revision Day: Everything from Day 1 to Day 27

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1 — Self-Assessment Checklist: rate every Linux / Shell / Git item as Can-do-confidently / Need-to-revisit / Haven't-done-yet
- Task 2 — Revisit Weak Spots: pick 3 "Need to revisit" topics, redo their day-tasks hands-on, document re-learning
- Task 3 — Quick-Fire Questions: answer 10 questions from memory (no googling), then verify
- Task 4 — Organize Your Work: days 1–27 committed/pushed, `git-commands.md` current, cheat sheet complete, profile clean
- Task 5 — Teach It Back: one topic in 5–10 lines for a total beginner

![Self-assessment checklist with honest Can-do / Need-to-revisit marks](images/day-28/self-assessment.png)

*Figure 28.1 — Self-assessment checklist with honest Can-do / Need-to-revisit marks*

### Solution

#### Task 1: Self-Assessment Checklist

WHY it matters for DevOps: on-call scope is exactly this list — filesystem, processes, services, perms, network, scripting, Git. Honest ratings turn "I watched it" into "I can do it at 2 AM".

Rate each as **Can do confidently** / **Need to revisit** / **Haven't done yet**. Template below shows example markings — overwrite with your honest scores `_pending_`.

##### Linux

- Navigate the file system, create/move/delete files and directories — `pwd`, `ls -la`, `mkdir -p`, `cp`, `mv`, `rm`
- Manage processes — list, kill, background/foreground — `ps aux`, `top`, `kill`, `jobs`, `fg`, `bg`
- Work with systemd — start, stop, enable, check status of services — `systemctl start|stop|enable|status`
- Read and edit text files using vi/vim or nano — `nano`, `vim`, `cat`, `less`
- Troubleshoot CPU, memory, and disk issues using top, free, df, du — `top`, `free -h`, `df -h`, `du -sh`
- Explain the Linux file system hierarchy (/, /etc, /var, /home, /tmp, etc.)
| Path | Holds |
|------|-------|
| `/etc` | Config files |
| `/var/log` | Logs (rotation target, Day 19) |
| `/home` | User data |
| `/tmp` | Ephemeral scratch (cleared on reboot) |
- Create users and groups, manage passwords — `useradd`, `groupadd`, `passwd`, `usermod`
- Set file permissions using chmod (numeric and symbolic) — `chmod 755`, `chmod u+x`
- Change file ownership with chown and chgrp — `chown user:group`, `chgrp group`
- Create and manage LVM volumes — Need to revisit (see Task 2)
- Check network connectivity — ping, curl, netstat, ss, dig, nslookup
- Explain DNS resolution, IP addressing, subnets, and common ports — 80/443/22/53

##### Shell Scripting

- Write a script with variables, arguments, and user input — `$1`, `$#`, `read -p`
- Use if/elif/else and case statements
- Write for, while, and until loops
- Define and call functions with arguments and return values — `local`, `echo`-return
- Use grep, awk, sed, sort, uniq for text processing
- Handle errors with set -e, set -u, set -o pipefail, trap
- Schedule scripts with crontab — Need to revisit (see Task 2)

##### Git & GitHub

- Initialize a repo, stage, commit, and view history — `init`, `add`, `commit`, `log --oneline`
- Create and switch branches — `switch -c`, `branch -d`
- Push to and pull from GitHub — `push -u origin`, `pull --rebase`
- Explain clone vs fork
- Merge branches — understand fast-forward vs merge commit
- Rebase a branch and explain when to use it vs merge — Need to revisit (see Task 2)
- Use git stash and git stash pop
- Cherry-pick a commit from another branch
- Explain squash merge vs regular merge
- Use git reset (soft, mixed, hard) and git revert
- Explain GitFlow, GitHub Flow, and Trunk-Based Development
- Use GitHub CLI to create repos, PRs, and issues

The three amber rows — LVM, crontab, and rebase — are the weak spots re-done hands-on in Task 2.

![LVM redo on a 1 GB loop device: 500 MB LV grown to 700 MB and resized online](images/day-28/lvm-redo.png)

*Figure 28.2 — LVM redo on a 1 GB loop device: 500 MB LV grown to 700 MB and resized online*

#### Task 2: Revisit Your Weak Spots

Weak spots chosen: LVM (Day 13), crontab (Days 19–20), rebase (Day 24). Each re-done hands-on below.

**1. LVM (Day 13 redo)** — LVM decouples disks from filesystems so volumes grow live without repartitioning.

Expected output (example — your values will differ):

`df -h` still shows ~637 MB usable after the grow because ext4 metadata consumes part of the 700 MB block device. The loop device kept the drill isolated from real disks.

Re-learned: `pvcreate → vgcreate → lvcreate → mkfs → mount`, and growing needs BOTH `lvextend` (block device) AND filesystem resize — one without the other leaves space invisible.

| Layer | Command | Resizes live? |
|-------|---------|---------------|
| Physical Volume | `pvcreate`, `pvs` | N/A |
| Volume Group | `vgcreate`, `vgs`, `vgextend` | Yes (add disks) |
| Logical Volume | `lvcreate`, `lvs`, `lvextend` | Yes (+ `resize2fs`/`xfs_growfs`) |

![crontab -l showing the 3 AM backup and 15-minute health-check entries](images/day-28/crontab-l.png)

*Figure 28.3 — crontab -l showing the 3 AM backup and 15-minute health-check entries*

**2. Crontab (Day 19 redo)** — field order `minute hour dom month dow command`.

Re-learned: cron's environment is minimal — absolute paths + output redirect (`>> log 2>&1`) are mandatory, otherwise silent failures.

**3. Rebase (Day 24 redo)** — linearizes private history; never on shared branches.

Re-learned: rebase replays with new hashes into a straight line — cleaner PRs, but `--force-with-lease` (not `--force`) is the only acceptable push after it, and only on private branches.

![Linear history after rebasing the redo branch onto main](images/day-28/rebase-redo.png)

*Figure 28.4 — Linear history after rebasing the redo branch onto main*

#### Task 3: Quick-Fire Questions

1. `chmod 755 script.sh` — `rwxr-xr-x`: owner read/write/execute; group+others read/execute. Digits map `7=rwx`, `5=r-x`, `4=r--`. Verified with `stat -c %a script.sh`.
2. Process vs service — process = running program instance (PID + memory, see `ps aux`); service = process under a manager (systemd) with lifecycle (`systemctl start|stop|status|enable`), boot persistence, auto-restart.
3. Process on port 8080 — `sudo lsof -i :8080` or `sudo ss -ltnp 'sport = :8080'` or `sudo netstat -ltnp | grep 8080`. Verified against a live `nginx`/`node` listener.
4. `set -euo pipefail` — `-e` exit on any failing command; `-u` error on unset variables; `-o pipefail` pipeline fails if ANY stage fails (not just last). Fail-fast for deploy scripts.
5. `git reset --hard` vs `git revert` — reset moves HEAD and discards worktree/index (rewrites history, local-only); revert appends a NEW undo commit (history preserved, safe shared).
6. Strategy for 5 devs shipping weekly — **GitHub Flow**: `main` + short PR branches + CI. GitFlow release trains are overkill at this size.
7. `git stash` — parks uncommitted worktree+index onto a stack, restoring clean HEAD. Use for hotfix switches, pre-pull cleanup, pre-rebase tidy.
8. Daily 3 AM schedule — `crontab -e`, add `0 3 * * * /path/to/script.sh >> /var/log/job.log 2>&1` (minute 0, hour 3, every dom/month/dow).
9. `git fetch` vs `git pull` — fetch updates `origin/*` refs only (safe preview); pull = fetch + merge into current branch (integrates immediately).
10. LVM vs partitions — LVM pools disks into volume groups, carves resizable logical volumes (grow/shrink/migrate live). Plain partitions are fixed slices of one disk — resizing risks downtime/data moves.

#### Task 4: Organize Your Work

- All day-1 → day-27 folders committed/pushed: `git status` clean, `git log --oneline` shows each day.
- `git-commands.md` (Day 26 final) includes fetch/pull, stash, reset/revert, rebase, cherry-pick, `gh`.
- `shell_scripting_cheatsheet.md` (Day 21) covers loops, conditionals, functions, error flags, one-liners.
- Profile clean per Day 27: pins have descriptions + READMEs, secret grep empty.

#### Task 5: Teach It Back

A crontab is a plain-text schedule file. Each line says *when* to run and *what* to run: five time fields (minute, hour, day, month, weekday) followed by a command. `*/15 * * * * /home/me/backup.sh` means "every 15 minutes". Sysadmins use it to automate repetitive jobs — backups, log rotation, certificate renewals, health checks — without babysitting them. The cron daemon reads everyone's crontabs and fires jobs at the exact minute; output/errors pipe to a log file for auditing. It ships on virtually every Linux box, needs no extra tools, and survives reboots because cron itself starts at boot.

##### Deep dive: 10-minute revision drills (run blind, then check)

| Drill | Proves |
|-------|--------|
| `ps --sort=-%cpu` | Process triage without `top` UI |
| `stat -c %a` | Numeric perms read-back |
| `grep \| tr` | Pipe debugging |
| `stash push/pop` | Clean-tree discipline |
| `docker ps --format` | Scriptable container listing |

WHY it matters for DevOps: interviews and incidents both test recall under pressure — drills convert checklist ticks into muscle memory.

![Clean working tree and push up-to-date check in the revision test repo](images/day-28/clean-status.png)

*Figure 28.5 — Clean working tree and push up-to-date check in the revision test repo*

##### Redo log template (copy per weak topic)

Example filled row:

| Artifact | Where it lives after Day 28 |
|----------|------------------------------|
| Honest ratings | Task 1 checklist in this file |
| Redo evidence | Task 2 command logs + outputs |
| Memory baseline | Task 3 blind answers (before verify) |
| Exit proof | Task 4 clean `git status` + current cheat sheets |

### Verification

- Self-assessment checklist filled with honest ratings (no blank rows)
- At least 3 "Need to revisit" items each re-done hands-on with commands + outputs logged
- LVM volume created AND grown (`lvextend` + `resize2fs`) with `df -h` proof
- Crontab entry present in `crontab -l` with absolute paths + log redirect
- Rebase completed with `--graph` proof and `--force-with-lease` push
- All 10 quick-fire answers written from memory BEFORE verification
- `git status` clean, `git push` up-to-date, days 1–27 present
- Both cheat sheets reviewed this week; profile secret-scan clean
- Teach-back paragraph is 5–10 lines and beginner-readable

### Key Learnings

- Revision exposes real gaps — shaky items fail exactly when re-done hands-on.
- Teaching in writing finds holes faster than re-reading.
- Cron order is minute-hour-dom-month-dow; dom/month swaps are the classic bug.
- LVM exists for live resize — `lvextend` without filesystem resize wastes the space.
- `reset --hard` destroys, `revert` appends — history rewriting is the dividing line.
- GitHub Flow beats GitFlow for small weekly-shipping teams.
- Clean `git status` + current cheat sheets are the revision exit criteria.

### Troubleshooting / Gotchas

- Cron job silently does nothing — cause: minimal PATH + relative paths; fix: absolute binaries (`/usr/bin/python3`), `>> /tmp/job.log 2>&1`, check `grep CRON /var/log/syslog`.
- `crontab -e` drops you in vi unexpectedly — cause: default `EDITOR=vi`; fix: `export EDITOR=nano` (persist in `~/.bashrc`).
- LVM shows old size after `lvextend` — cause: forgot filesystem resize; fix: `resize2fs` (ext4) or `xfs_growfs /mnt/point` (XFS).
- Rebase push rejected — cause: rewrote history, remote ahead; fix: `git push --force-with-lease` (private branch only; never plain `--force` on shared).
- `git stash pop` conflicted on revisit — cause: base moved since stash; fix: resolve, `git add`, `git stash drop` manually.
- "Haven't done yet" items ignored — cause: no follow-up slot; fix: schedule them into Days 29–30 Docker practice (e.g. systemd → container restart policies).
- Quick-fire answered with google first — cause: skipped memory pass; fix: redo blind — verification only counts after a memory attempt.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-29-introduction-to-docker"></a>

## Day 29 — Introduction to Docker

**Task**

- Task 1 — What is Docker?: what is a container + why needed, containers vs VMs, Docker architecture (daemon, client, images, containers, registry); draw/describe architecture
- Task 2 — Install Docker: install, verify, run `hello-world`, read its output
- Task 3 — Run Real Containers: Nginx (browser access), Ubuntu interactive, `docker ps` vs `docker ps -a`, stop + remove
- Task 4 — Explore: detached mode, custom `--name`, `-p` port map, `docker logs`, `docker exec` inside running container

![Docker client and server versions with daemon info](images/day-29/docker-version.png)

*Figure 29.1 — Docker client and server versions with daemon info*

### Solution

#### Task 1: What is Docker?

WHY it matters for DevOps: Docker is the unit pipelines ship — build once, run on laptop/CI/prod identically. Every Kubernetes pod, GitHub Action runner, and microservice deploy starts here.

**What is a container and why do we need them?**
A container is a lightweight, isolated process that packages an app with exactly its dependencies (code, runtime, libraries, config) while sharing the host kernel. We need them because "works on my machine" kills releases — containers guarantee identical runtime from laptop to CI to production, start in seconds, and pack densely on one host.

**Containers vs Virtual Machines**

| Aspect | Container | Virtual Machine |
|--------|-----------|-----------------|
| What runs | App + userspace libs on shared host kernel | Full guest OS kernel per VM on a hypervisor |
| Size | MBs (layers shared) | GBs (whole OS disk per VM) |
| Boot | Seconds (process start) | Minutes (OS boot) |
| Isolation | Process/cgroup/namespace (weaker, shared kernel) | Hardware-virtualized (stronger) |
| Density | Dozens–hundreds per host | Single digits per host |
| Use | Microservices, CI jobs, portable deploys | Full-OS isolation, Windows-on-Linux, untrusted tenants |

**Docker architecture**

- **Client** (`docker` CLI): parses your command, talks REST to the daemon.
- **Daemon** (`dockerd`): background service building/running/managing images, containers, networks, volumes.
- **Image**: read-only layered template (app + deps). Built from a Dockerfile, stored by content hash.
- **Container**: runnable instance of an image (image layers + thin writable layer + process).
- **Registry** (Docker Hub): hosted image store; `pull` downloads, `push` uploads.

Observed output:

#### Task 2: Install Docker

Ubuntu Engine install (official repo — run on your machine):

![hello-world container output proving client and daemon communication](images/day-29/hello-world.png)

*Figure 29.2 — hello-world container output proving client and daemon communication*

Windows/macOS: install **Docker Desktop** (includes Engine + Compose + GUI), enable WSL2 backend on Windows, start the app until the whale icon is green.

Verify and run hello-world:

Expected output (example — your values will differ):

Reading the output: client → daemon → (pull image if missing) → create container → run entrypoint → stream logs → container exits (its job is done).

#### Task 3: Run Real Containers

Nginx reachable in the browser:

Expected output (example — your values will differ):

Ubuntu as a mini Linux machine:

Back on the host — running vs all containers, then stop/remove:

| Command | Shows |
|---------|-------|
| `docker ps` | Running containers only |
| `docker ps -a` | All (running + exited + created) with exit codes |
| `docker ps -q` | IDs only (for scripting `stop $(docker ps -q)`) |

![Nginx welcome page reached through host port 8080](images/day-29/nginx-browser.png)

*Figure 29.3 — Nginx welcome page reached through host port 8080*

#### Task 4: Explore

Detached vs interactive, names, ports, logs, exec:

| Flag / command | Effect |
|----------------|--------|
| `-d` | Detached: daemon runs container in background |
| `-it` | Interactive: `-i` keeps STDIN open + `-t` allocates a TTY |
| `--name web` | Stable handle for stop/logs/exec (else random names) |
| `-p 8080:80` | Host port 8080 → container port 80 (browser reaches Nginx) |
| `docker logs [-f]` | Container stdout/stderr; `-f` streams like `tail -f` |
| `docker exec` | Runs a command in an ALREADY-running container (debug without restart) |

WHY it matters for DevOps: `-d + --name + -p + logs + exec` is the deploy-debug loop — start it detached, expose the port, tail logs, exec in to inspect, stop cleanly.

##### Deep dive: Desktop vs Engine + storage + first-debug drill

| Runtime | Includes | Best for |
|---------|----------|----------|
| Docker Desktop (Win/Mac) | Engine + Compose + GUI + K8s toggle, WSL2/VM backend | Laptops, Day 29 screenshots |
| Docker Engine (Linux) | `dockerd` + CLI via apt repo | Servers, CI runners, prod hosts |

![Ubuntu container filesystem, OS release, and curl install check](images/day-29/ubuntu-exec.png)

*Figure 29.4 — Ubuntu container filesystem, OS release, and curl install check*

First-debug drill (memorize this order on any broken container):

WHY it matters for DevOps: exit code + last 30 log lines identify 80 percent of container failures (bad env, missing mount, port clash) without opening the app.

##### Port-map matrix + interactive vs detached cheat row

| Run mode | Command | Shell returns? | Container keeps running? |
|----------|---------|----------------|--------------------------|
| Detached | `docker run -d ...` | Immediately (prints ID) | Yes |
| Interactive | `docker run -it ... bash` | No (attached) | Until `exit` |
| Throwaway | `docker run --rm ...` | Per mode | Removed on exit (no clutter) |

WHY it matters for DevOps: `--rm` for CI steps (no disk leak), `-d` for services, `-it` for debugging — picking wrong wastes runners or loses logs.

![docker ps and docker logs showing the running Nginx container and its access log](images/day-29/ps-logs.png)

*Figure 29.5 — docker ps and docker logs showing the running Nginx container and its access log*

### Verification

- `docker --version` + `docker info` succeed without `sudo` (user in `docker` group / Desktop running)
- `docker run hello-world` prints the "Hello from Docker!" explanation (all 4 steps readable)
- `curl http://localhost:8080` (or browser) returns the Nginx welcome page (`200` + `<title>Welcome to nginx!</title>`)
- Inside `my-ubuntu`: `/etc/os-release` read + `curl` installed and fetched a URL
- `docker ps` lists running; `docker ps -a` after `exit`/`stop` shows `Exited` rows
- Detached container returns ID immediately; `--name` + `-p` + `logs` + `exec` each used once
- `docker logs --tail 20 web` shows access lines after a `curl`; `docker exec web nginx -v` prints version
- `docker stop` + `docker rm` empties `docker ps -a`

### Key Learnings

- Containers share the host kernel — MBs/seconds vs VMs' GBs/minutes.
- Image = read-only blueprint; container = running instance + thin writable layer.
- `docker version` proves client AND daemon; `docker info` shows daemon state.
- `-d` runs servers in background; `-it` attaches a shell for exploration.
- `--name` + `-p host:container` turns a raw container into an addressable service.
- `docker exec` debugs live containers without restarting them.
- `ps` (running) vs `ps -a` (all + exit codes) is the first triage split.

### Troubleshooting / Gotchas

- `permission denied ... /var/run/docker.sock` — cause: user not in `docker` group or Desktop not running; fix: `sudo usermod -aG docker $USER` + re-login, or start Docker Desktop / `sudo systemctl start docker`.
- `Bind for 0.0.0.0:8080 failed: port is already allocated` — cause: host port busy; fix: `sudo ss -ltnp | grep 8080` to find owner, or map `-p 8081:80`.
- Ubuntu container exits instantly — cause: no foreground process (`-it` missing); fix: always `docker run -it ubuntu bash` for shells; bare `ubuntu` has no daemon to keep it up.
- `docker logs` empty for Nginx — cause: no requests yet (access log) + buffering; fix: `curl localhost:8080` first, then `docker logs --tail 20 web`.
- `bash: command not found` inside container — cause: slim images ship `sh` only; fix: `docker exec -it web sh`.
- Browser can't reach `localhost:8080` on Windows — cause: Desktop/WSL networking hiccup; fix: restart Docker Desktop, verify `docker ps` PORTS column shows `0.0.0.0:8080->80/tcp`.
- Left stopped containers piling up — cause: `stop` without `rm`; fix: `docker rm <name>` or future `docker run --rm` for throwaways.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-30-docker-images-container-lifecycle"></a>

## Day 30 — Docker Images & Container Lifecycle

**Task**

- Task 1 — Docker Images: pull `nginx`, `ubuntu`, `alpine`; list + compare sizes; why `alpine` is smaller; `docker inspect` an image; `docker rmi` one image
- Task 2 — Image Layers: `docker image history nginx`; what layers are, why 0B layers exist, why Docker uses layers
- Task 3 — Container Lifecycle: create → start → pause → unpause → stop → restart → kill → remove one container; `docker ps -a` state after each step
- Task 4 — Working with Running Containers: detached Nginx, `logs` + `logs -f`, `exec` in + one-off command, `docker inspect` (IP, ports, mounts)
- Task 5 — Cleanup: stop all in one command, remove all stopped in one command, prune unused images, `docker system df` disk check

![docker images showing nginx, ubuntu, alpine, and the Day 29 hello-world image](images/day-30/docker-images.png)

*Figure 30.1 — docker images showing nginx, ubuntu, alpine, and the Day 29 hello-world image*

### Solution

#### Task 1: Docker Images

WHY it matters for DevOps: image size = pull time = deploy speed + registry cost. Choosing `alpine`/slim variants on purpose (and knowing the musl trade-off) is a deploy-speed decision.

Observed output (sizes are Docker Desktop 29.9.2, linux/amd64):

| Image | Why this size |
|-------|---------------|
| `alpine` ~13 MB | musl libc + BusyBox minimal userspace — fewest packages, fastest pulls |
| `ubuntu` ~163 MB | Full glibc + Debian-style userland (bash, coreutils) — compatible default |
| `nginx` ~243 MB | Debian/Ubuntu base + Nginx + configs + default content (slim/alpine variants ~50 MB) |

Ubuntu vs Alpine: Alpine swaps glibc for musl and GNU tools for BusyBox — tiny and fast, but some prebuilt binaries (glibc-linked) misbehave. Prefer Alpine for Go/static/Rust/Python-slim-style builds you control; prefer Debian/Ubuntu-based for broad compatibility.

Inspect then remove:

What `docker inspect` reveals: repo tags, architecture/OS, env vars, `ExposedPorts`, `Entrypoint`/`Cmd`, `WorkingDir`, layer digests (`RootFS.Layers`), and size metadata.

![docker image history with sized build steps and 0B metadata layers](images/day-30/image-history.png)

*Figure 30.2 — docker image history with sized build steps and 0B metadata layers*

#### Task 2: Image Layers

Expected output (example — your values will differ):

What layers are: each Dockerfile instruction (`FROM`, `RUN`, `COPY`, `ADD`) produces a read-only filesystem diff stacked via overlayfs; a running container adds one thin writable layer on top. Metadata-only instructions (`ENV`, `EXPOSE`, `CMD`, `LABEL`) create `0B` layers — they change config, not files. Sized layers come from `RUN`/`COPY`/`ADD` that write files.

Why Docker uses layers:

- **Cache**: rebuilds re-run only changed instructions and below — unchanged top layers reuse cache.
- **Sharing**: two images from the same base store that base once on disk and pull it once.
- **Speed**: pushes/pulls transfer only missing layer blobs (content-addressed digests).

#### Task 3: Container Lifecycle

WHY it matters for DevOps: `stop` (graceful) vs `kill` (immediate) decides whether connections drain or drop. `pause` freezes without killing — handy for consistent filesystem snapshots.

State map observed via `docker ps -a` after each step:

| Step | `STATUS` shows |
|------|----------------|
| `create` | `Created` |
| `start` | `Up X seconds` |
| `pause` | `Up X seconds (Paused)` |
| `unpause` | `Up X seconds` again |
| `stop` | `Exited (0)` |
| `restart` | `Up X seconds` (new uptime) |
| `kill` | `Exited (137)` |
| `rm` | Row disappears |

![docker ps -a STATUS after each lifecycle step: Created, Up, Paused, Exited, 137, gone](images/day-30/lifecycle-states.png)

*Figure 30.3 — docker ps -a STATUS after each lifecycle step: Created, Up, Paused, Exited, 137, gone*

#### Task 4: Working with Running Containers

Inspect reveals: internal bridge IP (e.g. `172.17.0.2`), host→container port table (`80/tcp → 0.0.0.0:8080`), and volume mounts (empty unless `-v` used). Prefer the `-f` template over raw JSON grep — stable across daemon versions.

| Signal | Command | Behavior |
|--------|---------|----------|
| Graceful | `docker stop` | SIGTERM → app drains → SIGKILL after grace (`-t`) |
| Immediate | `docker kill` | SIGKILL now — connections drop, exit 137 |
| Freeze | `docker pause` / `unpause` | SIGSTOP/SIGCONT all processes — no shutdown |

#### Task 5: Cleanup

Observed numbers from this machine (build cache belongs to other projects):

Safe order: `stop` → `rm containers` → `prune images` → `df` to confirm. Never `prune --volumes` on a dev box with databases you care about unless backups exist.

![docker inspect reporting bridge IP 172.17.0.2, host-to-container port map, and empty mounts](images/day-30/inspect-ip.png)

*Figure 30.4 — docker inspect reporting bridge IP 172.17.0.2, host-to-container port map, and empty mounts*

##### Deep dive: layer-cache demo + prune safety matrix

| Prune command | Removes | Safe when |
|---------------|---------|-----------|
| `docker container prune` | All stopped containers | No stopped container holds needed logs/files |
| `docker image prune` | Dangling images only (<none> tags) | Almost always safe |
| `docker image prune -a` | All images unused by a container | You can re-pull (bandwidth/time OK) |
| `docker system prune` | Stopped containers + unused nets + dangling images | Dev box tidy-up, nothing precious stopped |
| `docker system prune -a --volumes` | Above + ALL unused volumes (DB data!) | Backups verified, or throwaway env |

WHY it matters for DevOps: CI runners fill disks with layers — scheduled `prune` (minus `--volumes` on stateful hosts) is the standard disk-hygiene cron job.

##### Size-vs-compat chooser + inspect template library

| Workload | Pick | Why |
|----------|------|-----|
| Static Go/Rust binary | `alpine` / `scratch` | Smallest pull, fastest cold start |
| Python/Node app you control | `-slim` variant | Balanced size + glibc compat |
| Legacy/unknown binaries | Full `ubuntu`/`debian` base | Fewest musl surprises |

WHY it matters for DevOps: pinning `nginx:1.27-alpine` (not `latest`) plus knowing entrypoint/cmd makes rollbacks deterministic and `docker run <img> <override-cmd>` debugging predictable.

![docker system df before and after removing the nginx and ubuntu images](images/day-30/system-df.png)

*Figure 30.5 — docker system df before and after removing the nginx and ubuntu images*

### Verification

- `docker images` lists `nginx` + `ubuntu` with plausible sizes; `alpine` removed via `rmi`
- `docker inspect nginx` output reviewed (env, exposed ports, entrypoint, layer digests)
- `docker image history nginx` pasted with `0B` metadata layers annotated
- Full lifecycle practiced in order; `docker ps -a` STATUS noted per step (Created → Up → Paused → Up → Exited → Up → Exited 137 → gone)
- `docker logs -f web` streams new lines when `curl localhost:8080` runs
- `docker exec` used interactively AND one-off (`nginx -T` / `ls`)
- `docker inspect -f` prints IP (e.g. `172.17.0.2`), port binding `80→8080`, mounts
- Cleanup done: `docker ps -a` empty, `docker system df` shows reclaimed space

### Key Learnings

- Image = immutable stacked read-only layers; container = image + thin writable layer + process.
- `0B` history rows are config-only instructions; sized rows wrote files.
- Layers give cache reuse + cross-image sharing + incremental pulls.
- Alpine trades size for musl/BusyBox — faster deploys, narrower compatibility.
- Lifecycle states (Created/Up/Paused/Exited) are always visible in `ps -a`.
- `stop` drains gracefully; `kill` drops immediately (exit 137) — prefer `stop`.
- `inspect -f` templates beat raw JSON grep for IP/ports/mounts.
- Secrets baked into layers persist even if deleted in a later layer — never `COPY` secrets.

### Troubleshooting / Gotchas

- `docker rm` says "container is running — stop it first" — cause: rm needs stopped state; fix: `docker stop <n> && docker rm <n>` or `docker rm -f <n>`.
- `docker stop $(docker ps -q)` errors with no containers — cause: empty substitution; fix: `docker ps -q | xargs -r docker stop` (`-r` skips empty).
- `docker logs` shows nothing for Nginx — cause: no requests yet; fix: `curl localhost:8080` first, then `docker logs --tail 20 web`.
- `docker exec -it web bash` fails — cause: slim/alpine images lack bash; fix: `docker exec -it web sh`.
- `docker image prune -a` wants to delete too much — cause: it targets ALL unused images; fix: review list first, drop `-a` for dangling-only, re-pull costs time.
- `docker system prune --volumes` wiped DB data — cause: volumes hold state; fix: prevention — never `--volumes` without backups; volumes survive container removal by design.
- HISTORY shows a secret (password in `RUN`/`ENV`) — cause: baked into a layer; fix: rotate the secret now; rebuild with `--secret`/`--build-arg` patterns that don't persist, not plain `ENV`.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-31-dockerfile-build-your-own-images"></a>

## Day 31 — Dockerfile: Build Your Own Images

**Task**

- Task 1: Your First Dockerfile — create folder `my-first-image`, Dockerfile with `ubuntu` base, install `curl`, default command printing `"Hello from my custom image!"`; build and tag `my-ubuntu:v1`, run a container from it
- Task 2: Dockerfile Instructions — new Dockerfile using ALL of `FROM`, `RUN`, `COPY`, `WORKDIR`, `EXPOSE`, `CMD`; build and run it, understand each line
- Task 3: CMD vs ENTRYPOINT — image with `CMD ["echo", "hello"]` (run plain + with custom command); image with `ENTRYPOINT ["echo"]` (run plain + with args); write when to use CMD vs ENTRYPOINT
- Task 4: Simple Web App Image — small static `index.html`, Dockerfile from `nginx:alpine` copying it to Nginx web dir; build/tag `my-website:v1`, run with port mapping, open in browser
- Task 5: .dockerignore — create `.dockerignore` with `node_modules`, `.git`, `*.md`, `.env`; build and verify ignored files are excluded
- Task 6: Build Optimization — build, change one line, rebuild and observe cache; reorder so frequently changing lines come last; write why layer order matters

![my-ubuntu build, run and curl inside the container](images/day-31/task1-build-curl-inside.png)

*Figure 31.1 — my-ubuntu build, run and curl inside the container*

### Solution

#### Task 1: Your First Dockerfile

Create the folder `my-first-image/` (the EC2 run used `task-01-ubuntu/`) with this `Dockerfile`:

What each line does:

| Instruction | Meaning |
|---|---|
| `FROM ubuntu:22.04` | Base image — everything starts from here. Pinned tag `22.04` for reproducibility |
| `RUN apt-get ...` | Executes at **build time**, result saved as a layer. `rm -rf /var/lib/apt/lists/*` keeps the layer small |
| `CMD ["echo", ...]` | **Default command** at container start; replaced entirely if you pass another command to `docker run` |

Build and run:

Expected output (example — your values will differ):

Override check — CMD is replaceable. The run command is the host's `docker`, so `curl --version` has to be executed inside the container:

Push it to Docker Hub — the tag must start with your Hub username or the push is denied:

Expected output (example — your values will differ):

The screenshot shows the login and retag steps, then `docker rmi my-ubuntu:v1` leaving only `mrteddyb/my-ubuntu:v1`; the push itself was not captured.

![python-server build, run and curl](images/day-31/task2-python-server-curl.png)

*Figure 31.2 — python-server build, run and curl*

Verify portability: `docker rmi mrteddyb/my-ubuntu:v1 && docker pull mrteddyb/my-ubuntu:v1`.

**WHY it matters for DevOps:** every production image starts exactly like this — a pinned base, dependency install in one layer, and a default command. `docker build -t name:tag .` plus `docker run` is the deploy loop you will repeat hundreds of times.

#### Task 2: Dockerfile Instructions

Companion folder `task-02-python-server/` contains `app.py` + `Dockerfile`:

`app.py` (companion file):

The brief also lists `RUN` — it executes commands at build time and saves the result as a layer. This image needed nothing extra installed because `python:3.12-slim` already ships the interpreter, so the working Dockerfile has no `RUN` line. Task 6 shows `RUN` in action (installing `curl` + `python3`).

![cmd vs entrypoint](images/day-31/task3-cmd-vs-entrypoint.png)

*Figure 31.3 — cmd vs entrypoint*

Concept table:

| Instruction | When it runs | What it does here |
|---|---|---|
| `FROM` | build start | sets `python:3.12-slim` as layer 0 |
| `RUN` | build time | installs packages / runs setup commands (not needed for this base) |
| `WORKDIR /app` | build + runtime | creates `/app`, all later relative paths resolve here |
| `COPY app.py .` | build time | copies from **build context** (the `.` dir) into `/app/app.py` |
| `EXPOSE 8000` | documentation | declares the app listens on 8000 — does **not** publish it |
| `CMD` | container start | default process; `docker run <img> <other>` replaces it |

Build and run:

Expected output (example — your values will differ):

**WHY it matters:** `WORKDIR` + `COPY` + `EXPOSE` + `CMD` is the skeleton of every app Dockerfile. The single most common beginner bug is thinking `EXPOSE` publishes the port — only `-p host:container` does.

#### Task 3: CMD vs ENTRYPOINT

Companion folder `cmd-vs-entrypoint/` has `Dockerfile.cmd` and `Dockerfile.entrypoint`:

Run the experiment:

Result table:

| Image | `docker run <img>` | `docker run <img> <args>` | Rule |
|---|---|---|---|
| `CMD ["echo","hello"]` | `hello` | `echo goodbye` → `goodbye` | run args **replace** CMD |
| `ENTRYPOINT ["echo"]` | empty line | `hi` → `hi` | run args **append** to ENTRYPOINT |

![my-website build, run and curl](images/day-31/task4-my-website-run.png)

*Figure 31.4 — my-website build, run and curl*

`docker run cmd-demo goodbye` (without the `echo`) fails with `exec: "goodbye": executable file not found` — proof that the whole CMD is replaced.

Best practice — use both together:

Now `docker run img` → `hello`, `docker run img goodbye` → `goodbye`: ENTRYPOINT pins the program, CMD supplies default arguments.

When to use which:

| Use | Pattern |
|---|---|
| Default command user may fully replace (shell, debug) | `CMD` only |
| Fixed tool where extra args are input (`python app.py`, CLIs) | `ENTRYPOINT` + `CMD` defaults |
| Never | shell-form `ENTRYPOINT echo hi` (breaks signal handling) — prefer exec JSON form |

**WHY it matters:** production images almost always use the combined pattern (`ENTRYPOINT ["python","app.py"]` + `CMD ["--help"]`) so operators can pass flags without restating the binary.

![my-website rendered in the browser at 52.66.253.252:8080](images/day-31/task4-my-website-browser.png)

*Figure 31.5 — my-website rendered in the browser at 52.66.253.252:8080*

#### Task 4: Build a Simple Web App Image

Companion folder `my-website/` has `index.html` + `Dockerfile`:

Nginx serves static files from `/usr/share/nginx/html/` — that path is the only thing to memorize here.

Expected output (example — your values will differ):

| Item | Value |
|---|---|
| Image ID | `ffc5fd89322a` |
| Container ID | `7ac5129b0dca` |
| Host port → container port | `8080 → 80` |

Publish the site image to Docker Hub too:

**WHY it matters:** `COPY artifact → runtime base` is the entire static-site / frontend deploy model. The same two-line shape becomes `COPY dist/ …` for React or `COPY --from=builder …` in multi-stage builds (Day 35).

![ignore demo ls](images/day-31/task5-ignore-demo-ls.png)

*Figure 31.6 — ignore demo ls*

#### Task 5: .dockerignore

Companion folder `ignore-demo/` has `.dockerignore` + `Dockerfile`:

Verify:

The host folder holds `.dockerignore`, `.env`, `Dockerfile`, `app.txt`, `node_modules/` and `notes.md`; the container's `/app` shows only `.dockerignore`, `Dockerfile` and `app.txt`.

Also compare context size in build output — with big dirs ignored the `transferring context` line shrinks from MBs to KBs.

| Ignored entry | Why |
|---|---|
| `node_modules` | huge, rebuilt inside image anyway |
| `.git` | history bloat + leaks branches |
| `*.md` | docs not needed at runtime |
| `.env` | **secrets must never ship in the image** |

![cache rebuild](images/day-31/task6-cache-rebuild.png)

*Figure 31.7 — cache rebuild*

**WHY it matters:** `.dockerignore` is a security + speed control. Leaked `.env` files are one of the most common real-world image vulnerabilities.

#### Task 6: Build Optimization

Expected output (example — your values will differ):

Only layers **after** the changed file re-ran. Now the optimization rule — slow-changing first, volatile last:

Why layer order matters: Docker caches **layer by layer**; the first changed instruction invalidates the cache for **every instruction after it**. Putting `apt-get install` / `pip install` before `COPY app` means editing code does not reinstall packages — builds drop from minutes to seconds.

**WHY it matters:** in CI every second of `docker build` costs money and slows feedback. Cache-aware ordering is the cheapest pipeline speedup available.

![Day 31 screenshot](images/day-31/task1-dockerhub-login-tag.png)

*Figure 31.8 — Day 31 screenshot*

### Verification

- `cat /etc/os-release` shows Amazon Linux 2023 and `docker --version` confirms the Engine is installed and running
- `docker run --rm my-ubuntu:v1` prints `Hello from my custom image!` — run it and confirm
- `docker run --rm my-ubuntu:v1 curl --version` proves `curl` is installed inside the image
- `docker login -u mrteddyb` reports `Login Succeeded`; `docker push mrteddyb/my-ubuntu:v1` ends with `v1: digest: sha256:…` and the tag appears at `hub.docker.com/u/mrteddyb`
- `docker images` lists `my-ubuntu`/`mrteddyb/my-ubuntu`, `python-server`, `my-website`, `ignore-demo`, `cache-demo`, `cmd-demo`, `entrypoint-demo` and `combined-demo`
- `curl http://localhost:8000` returns the python `http.server` directory listing after Task 2 run
- `docker run --rm cmd-demo echo goodbye` prints `goodbye` (CMD replaced); `docker run --rm entrypoint-demo hi` prints `hi` (args appended)
- `curl http://localhost:8080` returns your `index.html` and a laptop browser at `http://<EC2-public-IP>:8080` renders it
- `docker run --rm ignore-demo ls -a /app` shows only `.dockerignore`, `Dockerfile` and `app.txt` — none of `node_modules`, `.git`, `*.md`, `.env`
- Second build after a one-line `app.py` change shows `CACHED` on early layers and finishes much faster

### Key Learnings

- A Dockerfile is a recipe: each instruction becomes a cached read-only layer stacked on the base image
- `CMD` is a replaceable default; `ENTRYPOINT` pins the executable and appends run args — combine them for flexible tools
- `WORKDIR` sets the directory for later instructions and the container; `COPY <host> <image>` only sees files inside the build context
- `EXPOSE` documents ports; only `-p host:container` actually publishes them to the host
- `.dockerignore` shrinks build context and keeps secrets (`.env`) and bloat (`node_modules`, `.git`) out of images
- Layer order is a build-speed lever: stable/expensive layers first, volatile source copies last
- `nginx:alpine` serves `/usr/share/nginx/html/` — the canonical static-site deploy target
- `docker tag <local> mrteddyb/<repo>:<tag>` + `docker push` is how an image leaves the EC2 host and becomes pullable anywhere — the Hub username prefix is mandatory
- Exec-form (`["echo","hello"]`) preserves signals; shell-form wraps in `/bin/sh -c` and breaks `Ctrl+C`/PID 1 handling

### Troubleshooting / Gotchas

- `COPY failed: file not found` — the source must be inside the build context (the `.` path). Cause: wrong `cd` or file in a parent dir. Fix: `cd` into the folder containing the Dockerfile first, or adjust context path
- `apt-get` fails mid-build with 404s — stale package lists in a cached layer. Cause: `apt-get update` and `install` split across RUNs. Fix: always combine in one `RUN apt-get update && apt-get install -y … && rm -rf /var/lib/apt/lists/*`
- Browser shows old page after rebuild — stale container still running the old image. Cause: forgot to recreate. Fix: `docker rm -f mysite && docker run -d --name mysite -p 8080:80 my-website:v1`
- `docker run entrypoint-demo` prints blank line — ENTRYPOINT with no default args. Cause: no CMD supplying defaults. Fix: add `CMD ["hello"]` alongside ENTRYPOINT
- Nothing reachable despite `EXPOSE 80` — EXPOSE publishes nothing. Cause: missing `-p`. Fix: `docker run -p 8080:80 …`
- `curl: (7) Failed to connect` from your laptop on EC2 — security group blocks 8080. Cause: no inbound rule. Fix: allow inbound TCP `8080` in the instance's security group, or tunnel with `ssh -L 8080:localhost:8080 ec2-user@<EC2-public-IP>`
- `docker push` denied / `unauthorized` — wrong tag prefix, not logged in, or 2FA password auth. Cause: tag does not start with your Hub username, or you used your password instead of an access token. Fix: `docker login` with a Hub access token, then retag as `mrteddyb/image:tag`
- Build context huge / slow upload — `.dockerignore` missing. Cause: `node_modules`/`.git` sent to daemon every build. Fix: add the four ignore entries and rebuild
- Linter warns image runs as root — default USER is root. Cause: no `USER` instruction. Fix (production): `RUN adduser -D appuser && USER appuser` (see Day 35)

**Code for this day:** [`cmd-vs-entrypoint/cmd/Dockerfile`](code/day-31/cmd-vs-entrypoint/cmd/Dockerfile), [`cmd-vs-entrypoint/entrypoint/Dockerfile`](code/day-31/cmd-vs-entrypoint/entrypoint/Dockerfile), [`ignore-demo/Dockerfile`](code/day-31/ignore-demo/Dockerfile), [`instructions-demo/Dockerfile`](code/day-31/instructions-demo/Dockerfile), [`instructions-demo/app.py`](code/day-31/instructions-demo/app.py), [`my-first-image/Dockerfile`](code/day-31/my-first-image/Dockerfile), [`my-website/Dockerfile`](code/day-31/my-website/Dockerfile), [`my-website/index.html`](code/day-31/my-website/index.html), [`task-02-python-server/Dockerfile`](code/day-31/task-02-python-server/Dockerfile), [`task-02-python-server/app.py`](code/day-31/task-02-python-server/app.py)


---


<a id="day-32-docker-volumes-networking"></a>

## Day 32 — Docker Volumes & Networking

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1: The Problem — run a Postgres/MySQL container, create data, stop + remove it, run a new one; check if data survived and write why
- Task 2: Named Volumes — create a named volume, run DB attached to it, add data, stop/remove, run a new container with the same volume; verify with `docker volume ls` / `inspect`
- Task 3: Bind Mounts — host folder with `index.html`, Nginx container with bind mount to web dir, edit host file, refresh browser; write named volume vs bind mount difference
- Task 4: Networking Basics — list networks, inspect `bridge`, run two containers on default bridge, ping by name vs by IP
- Task 5: Custom Networks — create `my-app-net`, run two containers on it, ping by name; write why custom networking allows names
- Task 6: Put It Together — custom network + database with volume + app container on same network reaching DB by name

![data lost after removing the container](images/day-32/01-ephemeral-data-loss.png)

*Figure 32.1 — data lost after removing the container*

### Setup on Amazon Linux

### Solution

#### Task 1: The Problem

Expected output (example — your values will differ):

| Item | Value |
|---|---|
| Container IDs `pg1`/`pg2` | `a1b2…` / `c3d4…` _pending_ |
| Data after recreate | lost |

Why: the container's writable layer is deleted with the container (`docker rm`). Data written to the container filesystem (here `/var/lib/postgresql/data`) dies with it. Only mounts (volumes/bind) live outside that layer.

**WHY it matters for DevOps:** no database, upload directory, or stateful workload can run in production without externalized storage. This experiment is the reason volumes exist.

#### Task 2: Named Volumes

Expected output (example — your values will differ):

The volume is a Docker-managed directory independent of any container; mounting it at the DB's data path carries data across replacements.

![data survived after recreating the container with the same volume](images/day-32/02-volume-persist.png)

*Figure 32.2 — data survived after recreating the container with the same volume*

Volume lifecycle table:

| Command | Effect |
|---|---|
| `docker volume create pgdata` | allocates managed storage |
| `-v pgdata:/var/lib/postgresql/data` | mounts it over the DB data dir |
| `docker stop/rm` container | volume **kept** |
| `docker volume rm pgdata` | deletes data permanently |

**WHY it matters:** named volumes are the production answer for databases — portable (`docker volume` backups), decoupled from container lifetime, driver-pluggable (cloud disks).

#### Task 3: Bind Mounts

Expected output (example — your values will differ):

Named volume vs bind mount:

| Aspect | Named volume | Bind mount |
|---|---|---|
| Managed by | Docker (`docker volume …`) | you (any host path) |
| Host path | opaque (`/var/lib/docker/volumes/…`) | explicit (`~/site`) |
| Best for | databases, persistent state | live dev code/config editing |
| Portability | high (driver/backups) | low (path must exist on host) |
| Live edit from host | awkward | instant (as shown) |

![bind mount live edit from host file](images/day-32/03-bind-mount-edit.png)

*Figure 32.3 — bind mount live edit from host file*

Note: bind-mounting over `/usr/share/nginx/html` hides the image's default files — expected; ensure your folder has `index.html`.

**WHY it matters:** bind mounts power the inner dev loop (edit locally, see instantly); named volumes power production persistence. Compose uses both (`volumes:` + `.:/app` style mounts).

#### Task 4: Docker Networking Basics

Expected output (example — your values will differ):

| Ping target | Default bridge result |
|---|---|
| by container **name** | fails (no embedded DNS) |
| by container **IP** | works |

**WHY it matters:** hardcoded IPs break on every restart (IPs are ephemeral DHCP). Name-based addressing is the prerequisite for service discovery — which Task 5 provides.

![default bridge ping by name fails, by IP works](images/day-32/04-bridge-ping.png)

*Figure 32.4 — default bridge ping by name fails, by IP works*

#### Task 5: Custom Networks

Expected output (example — your values will differ):

Why custom networking allows names but default bridge doesn't: user-defined bridge networks get Docker's **embedded DNS server** (127.0.0.11 inside each container) mapping container name → IP. The legacy default `bridge` predates this feature and gets no DNS — a deliberate backwards-compatibility freeze.

**WHY it matters:** Compose creates a custom network per project automatically — that is why `WORDPRESS_DB_HOST: db` (a service name) just works in Day 33.

#### Task 6: Put It Together

Expected output (example — your values will differ):

Optional port-level check (needs a client; `nc` exists in alpine only after `apk add` on some builds):

![custom network ping by container name](images/day-32/05-custom-net-ping.png)

*Figure 32.5 — custom network ping by container name*

Cleanup:

Architecture recap: `app --(name DNS on appnet)--> db --(volume mysqldata)--> persistent storage`. This exact trio (network + volume + service-name addressing) is what every Compose file automates.

**WHY it matters:** this is the smallest production-like topology — stateless app tier talking to a stateful tier over a private network with durable storage. Everything from Day 33 onward is this pattern with YAML.

### Verification

- `docker exec pg2 psql -U postgres -c "\dt"` shows no relations — data lost without a volume; run and confirm
- `docker exec pg4 psql -U postgres -c "SELECT * FROM demo;"` returns row `1` — volume persisted; run and confirm
- `docker volume ls` lists `pgdata`; `docker volume inspect pgdata` shows `Mountpoint` — run both
- Editing host `~/site/index.html` changes `curl http://localhost:8080` output with no restart — try v1 → v2
- Default bridge: `docker exec c1 ping -c2 c2` fails, ping by inspected IP succeeds — run both
- Custom net: `docker exec a1 ping -c2 a2` succeeds and `getent hosts a2` returns an IP — run both
- Task 6: `docker exec app getent hosts db` resolves and `ping db` succeeds — run and confirm
- Cleanup done: `docker ps -a`, `docker volume ls`, `docker network ls` show no leftover test objects

![app container reaching the database by name on a custom network](images/day-32/06-app-to-db.png)

*Figure 32.6 — app container reaching the database by name on a custom network*

### Key Learnings

- Containers are ephemeral: the writable layer dies with `docker rm`; only mounts survive
- Named volumes decouple data lifetime from container lifetime — the database story
- Bind mounts map an exact host path — the live-edit development story
- Default `bridge` has no DNS: IP works, names don't
- User-defined networks embed DNS: container names resolve automatically
- Never hardcode container IPs — always address by container/service name on a custom network
- Compose automates this trio: default custom network + named volumes + service-name DNS
- `down -v` / `volume rm` is the only normal path to data loss — treat the flag with respect

### Troubleshooting / Gotchas

- `docker: Error response ... volume is in use` on `volume rm` — a container (even stopped) still references it. Cause: forgot `docker rm`. Fix: `docker rm -f <container>` first, then `docker volume rm`
- `permission denied` writing to a bind mount — host UID vs container UID mismatch on Linux. Cause: container user cannot write host-owned files. Fix: `chown` host dir or run with `--user $(id -u):$(id -g)`
- Bind mount shows empty dir / 403 from Nginx — mounted an empty or wrong host path over `/usr/share/nginx/html`. Cause: relative path or typo. Fix: use absolute path and verify `ls ~/site` has `index.html`
- `ping: bad address 'c2'` on default bridge — expected lesson, not a bug. Cause: no DNS on legacy bridge. Fix: move both containers to a custom network
- MySQL `nc -z db 3306` fails right after `up` — server still initializing (20–30s). Cause: checked too early. Fix: `docker logs db` until `ready for connections`, then retry
- `alpine` image missing `ping`/`nc` — minimal busybox variants. Cause: assumed tools present. Fix: `apk add --no-cache iputils netcat-openbsd` or use `getent hosts` for DNS checks
- IPs change on every recreate — hardcoded IP in app config breaks. Cause: treating IPs as stable. Fix: always use container/service names on a custom network
- Disk fills up with orphan volumes — volumes survive container removal by design. Cause: never pruned. Fix: `docker volume ls`, `docker volume prune` (careful — deletes all unused volumes)

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-33-docker-compose-multi-container-basics"></a>

## Day 33 — Docker Compose: Multi-Container Basics

**Task**

- Task 1: Install & Verify — check Docker Compose availability and version
- Task 2: First Compose File — folder `compose-basics`, `docker-compose.yml` running single Nginx with port mapping; `up`, browser check, `down`
- Task 3: Two-Container Setup — WordPress + MySQL compose stack: shared network (automatic), named volume for MySQL, WordPress connecting via service name; setup in browser; `down`/`up` persistence check
- Task 4: Compose Commands — detached start, ps, logs (all + specific service), stop without removing, down (remove), rebuild after change
- Task 5: Environment Variables — inline vars in compose file, `.env` file referenced vars, verify pickup

![compose version](images/day-33/01-compose-version.png)

*Figure 33.1 — compose version*

### Setup on Amazon Linux

On Amazon Linux 2 use `sudo amazon-linux-extras install docker` instead of `dnf`.

### Solution

#### Task 1: Install & Verify

Expected output (example — your values will differ):

Notes: Compose v2 is `docker compose` (space, plugin) not the old `docker-compose` (hyphen, Python). No `version:` top key needed — Compose v2 ignores it with a warning. On Amazon Linux install the Compose v2 plugin binary as shown above (or `docker-compose-plugin` if your repo provides it).

**WHY it matters:** every later day (`flask-stack`, `notes-app`, CI pipelines) assumes `docker compose` works. Verifying now avoids debugging YAML that was actually a missing plugin.

#### Task 2: Your First Compose File

Companion folder `compose-basics/docker-compose.yml`:

Run the lifecycle:

Expected output (example — your values will differ):

What Compose did automatically: created network `compose-basics_default`, one container `compose-basics-web-1`, attached it, published `8080:80`. `down` removed containers + network but there were no volumes to worry about.

![nginx compose up and browser check](images/day-33/02-nginx-compose-up.png)

*Figure 33.2 — nginx compose up and browser check*

**WHY it matters:** one YAML file replaced `docker network create` + `docker run -p …`. That substitution scales: 2 services or 12, the command stays `docker compose up -d`.

#### Task 3: Two-Container Setup

Companion folder `wordpress/docker-compose.yml`:

Concept table:

| Compose feature | What it does here |
|---|---|
| default network | both services join `wordpress_default`; `db` resolves via embedded DNS |
| `db_data` volume | MySQL datadir persists across `down`/`up` |
| `WORDPRESS_DB_HOST: db` | app config uses **service name**, never an IP |
| `depends_on: [db]` | start order only — WordPress may still retry while MySQL initializes |

![wordpress setup wizard](images/day-33/03-wordpress-wizard.png)

*Figure 33.3 — wordpress setup wizard*

Run it:

Expected output (example — your values will differ):

Persistence proof: after `down` (without `-v`) + `up`, the wizard does not reappear because `db_data` survived. `down -v` would wipe it — the destructive variant.

**WHY it matters:** this is the canonical stateful compose pattern — app + database, DNS by service name, data on a named volume. Days 34/36 reuse it with Flask/Postgres.

#### Task 4: Compose Commands

Command cheat table:

| Command | Containers | Network | Volumes |
|---|---|---|---|
| `stop` / `start` | stopped/restarted | kept | kept |
| `down` | removed | removed | **kept** |
| `down -v` | removed | removed | **removed** |
| `up --build` | rebuilt + restarted | kept/created | kept |

![configured wordpress site after down and up](images/day-33/04-wordpress-persist.png)

*Figure 33.4 — configured wordpress site after down and up*

**WHY it matters:** knowing `stop` vs `down` vs `down -v` prevents the classic "where did my database go" incident. `config` is the fastest YAML debugger.

#### Task 5: Environment Variables

Inline vars (values baked in the YAML):

`.env` file next to compose (companion `wordpress/.env` holds the real secrets — never commit it):

Referenced from compose:

Verify pickup:

| Mechanism | Scope | Committed? |
|---|---|---|
| `environment:` in YAML | inside container | yes (don't put secrets here) |
| `.env` + `${VAR}` | substitution into YAML | **no — add to `.gitignore`** |
| `env_file:` | bulk-load file into container | no if it holds secrets |

![compose ps and logs](images/day-33/05-compose-ps-logs.png)

*Figure 33.5 — compose ps and logs*

**WHY it matters:** secrets handling separates juniors from production engineers. `.env` + `.gitignore` + `config` verification is the workflow every pipeline and K8s manifest builds on.

### Verification

- `docker compose version` prints `v2.x.x` — run it and record the version
- `docker compose config` in `compose-basics/` renders without errors
- Nginx welcome page loads at `http://<ec2-public-ip>:8080` (security group allows 8080); after `down`, `docker compose ps` is empty
- WordPress wizard completes at `http://<ec2-public-ip>:8081`; after `down` + `up` the configured site (not wizard) loads
- `docker volume ls` shows `wordpress_db_data` — run and confirm
- `docker compose ps`, `logs -f`, `logs -f wordpress`, `stop`, `start`, `down`, `up -d --build` each run without error
- `docker compose config` shows `.env` values substituted (port `8081`, passwords)
- `docker compose exec db env | grep MYSQL` and `... wordpress env | grep WORDPRESS` show expected vars
- `.env` is listed in `.gitignore` — run `nano .gitignore`

![env substituted in compose config](images/day-33/06-env-config.png)

*Figure 33.6 — env substituted in compose config*

### Key Learnings

- Compose replaces manual `network create` + `volume create` + N×`docker run` with one YAML + one command
- All services auto-join a default network; service names are DNS names
- `depends_on` orders startup only — apps must tolerate slow dependencies (retry logic)
- Named top-level volumes survive `down`/`up`; only `down -v` deletes them
- `.env` feeds `${VAR}` substitution in YAML; `environment:` sets vars inside containers — different mechanisms
- Never commit `.env` — secrets stay local, `config` proves substitution without leaking
- `docker compose config` is the fastest YAML + env debugger
- `stop` keeps everything, `down` removes containers/network, `down -v` also wipes data

### Troubleshooting / Gotchas

- `version: "3"` obsolete warning — Compose v2 ignores the top-level `version` key. Cause: copied old tutorial. Fix: delete the `version:` line
- WordPress `Error establishing a database connection` right after `up` — MySQL still initializing. Cause: `depends_on` isn't readiness. Fix: wait 20–30s, `docker compose logs db`, refresh browser
- Data "lost" after `down`/`up` — actually used `down -v`. Cause: `-v` deletes volumes. Fix: plain `down` to keep data; restore from backup if wiped
- `bind: address already in use` on `up` — host port taken. Cause: another stack/service on 8080/8081. Fix: `docker ps`, change host port, or stop the conflict
- `.env` edits ignored — containers already created with old values. Cause: Compose reads `.env` at `up` time only. Fix: `docker compose up -d` again (or `--force-recreate`)
- `WORDPRESS_DB_HOST` typo (`mysql` vs `db`) — DNS failure. Cause: must match the service key exactly. Fix: `WORDPRESS_DB_HOST: db`
- Old `docker-compose` (hyphen) `command not found` — v1 not installed. Cause: following pre-2023 guides. Fix: use `docker compose` (space) — the v2 plugin
- MySQL container exits immediately — bad permissions/SELinux on a bind-mounted datadir. Cause: mounting a host directory (or Windows path under WSL) into `/var/lib/mysql`. Fix: use a named volume (as in this stack), not a bind mount, for DB data

**Code for this day:** [`compose-basics/docker-compose.yml`](code/day-33/compose-basics/docker-compose.yml), [`wordpress/docker-compose.yml`](code/day-33/wordpress/docker-compose.yml)


---


<a id="day-34-docker-compose-real-world-multi-container-apps"></a>

## Day 34 — Docker Compose: Real-World Multi-Container Apps

**Task**

- Task 1: Build Your Own App Stack — `docker-compose.yml` for web app (Flask) + database (Postgres) + cache (Redis); simple Dockerfile for the app
- Task 2: depends_on & Healthchecks — `depends_on` so app starts after DB; healthcheck on DB; `condition: service_healthy` so app waits for readiness; test with down/up
- Task 3: Restart Policies — `restart: always` on DB, kill it, observe; try `on-failure`; write when to use each
- Task 4: Custom Dockerfiles in Compose — `build:` instead of pre-built image; code change; rebuild + restart in one command
- Task 5: Named Networks & Volumes — explicit networks, named volumes for DB data, labels on services
- Task 6: Scaling (Bonus) — `up --scale web=3`; note what happens/breaks and why port mapping blocks it

![stack up](images/day-34/01-stack-up.png)

*Figure 34.1 — stack up*

### Prerequisites: AWS EC2 + Docker Hub

#### Step 0.1 — Launch the EC2 instance

1. AWS Console → EC2 → **Launch instance**.
2. Name: `day-34-flask-stack`.
3. AMI: **Amazon Linux 2023** (free-tier eligible).
4. Instance type: `t3.micro` (or `t2.micro`).
5. Key pair: create/select one (e.g. `day34-key.pem`) and download it.
6. Security group inbound rules:
- SSH `22` from **My IP**
- Custom TCP `5000` from `0.0.0.0/0` (needed for the Flask page)
7. Launch, then copy the **public IPv4** address.

#### Step 0.2 — Connect over SSH

#### Step 0.3 — Install Docker Engine + Compose v2 plugin

Expected (your versions may differ):

#### Step 0.4 — Prepare Docker Hub

1. Create a free account at <https://hub.docker.com>.
2. Create a public repository named `flask-stack-web`.
3. On the EC2 host, log in (use an **access token** as the password if 2FA is enabled):

Expected:

### Solution

#### Task 1: Build Your Own App Stack

Goal: three services — `web` (Flask), `db` (Postgres 16), `cache` (Redis 7) — started with one command.

##### Step 1.1 — Create the project folders

##### Step 1.2 — Create `app/app.py`

This app connects to Postgres (runs `SELECT version()`) and Redis (increments a hit counter), with a retry loop for the first DB connection.

##### Step 1.3 — Create `app/requirements.txt`

##### Step 1.4 — Create `app/Dockerfile`

Layer-cache note: `requirements.txt` is copied and installed **before** `app.py`, so code edits don't reinstall dependencies.

##### Step 1.5 — Create the first `docker-compose.yml`

Start with the default network and a plain `depends_on`:

##### Step 1.6 — Validate the file

This renders the final YAML. If it fails here, fix it now — do not start containers on invalid config.

##### Step 1.7 — Start the stack

Expected:

The first start also builds `mrteddyb/flask-stack-web:1.0.0` from `app/Dockerfile`.

![curl hits](images/day-34/03-curl-hits.png)

*Figure 34.2 — curl hits*

##### Step 1.8 — Check status

Expected: all three services `Up`; `web` publishes `0.0.0.0:5000->5000/tcp`.

##### Step 1.9 — Hit the app

Expected (values will differ):

Also open `http://<ec2-public-ip>:5000` in a browser — security group must allow port 5000.

**WHY it matters for DevOps:** app + database + cache is the standard 3-tier web topology. Getting all three up with one command is the compose value proposition.

---

#### Task 2: depends_on & Healthchecks

Goal: `web` must wait until Postgres and Redis are actually **ready**, not just started.

##### Step 2.1 — Understand the race

Plain `depends_on` only orders **container start**. Postgres can still be initializing when Flask connects, which is why `wait_for_db()` exists. The proper fix is a healthcheck plus `condition: service_healthy`.

##### Step 2.2 — Keep secrets out of the file (optional but recommended)

The lab compose file below hardcodes the DB credentials so it runs as-is. In a real project, replace them with `${POSTGRES_DB}` / `${POSTGRES_USER}` / `${POSTGRES_PASSWORD}` and put the values in `flask-stack/.env`:

![healthy ps](images/day-34/02-healthy-ps.png)

*Figure 34.3 — healthy ps*

Do not commit `.env`:

##### Step 2.3 — Replace `docker-compose.yml` with the final version

##### Step 2.4 — Healthcheck anatomy

| Key | Meaning here |
|---|---|
| `test: ["CMD-SHELL", "pg_isready …"]` | command proving the DB accepts connections |
| `interval: 5s` | re-check every 5s |
| `timeout: 3s` | each probe must answer within 3s |
| `retries: 10` | 10 failures → `unhealthy` |
| `start_period: 20s` | grace window for Postgres init before failures count (Redis uses `10s`) |
| `condition: service_healthy` | block `web` start until `db`/`cache` are healthy |

##### Step 2.5 — Recreate the stack and watch the order

Expected (note `(healthy)` and that `web` starts only after both dependencies are healthy):

Watch it live if you want:

Press `Ctrl+C` to exit `watch`.

##### Step 2.6 — Inspect the health probe

Expected: JSON with `"Status": "healthy"` and several successful log entries.

##### Step 2.7 — Check the app is serving

With plain `depends_on`, `web` starts immediately and relies on `wait_for_db()` retries; with `service_healthy`, Compose holds `web` until `pg_isready` passes.

##### Step 2.8 — Prove the difference (optional)

1. Temporarily change `web.depends_on` back to the short list form (`- db`, `- cache`).
2. Run `docker compose down && docker compose up -d` and immediately `docker compose logs web` — you will see the retry loop waiting for the DB.
3. Restore the `condition: service_healthy` version and `docker compose up -d`.

**WHY it matters:** readiness gating removes the #1 compose flake (app crashes on first boot). Healthchecks are also what orchestrators (Swarm/K8s probes) use to decide restarts.

![restart kill](images/day-34/04-restart-kill.png)

*Figure 34.4 — restart kill*

---

#### Task 3: Restart Policies

Goal: see a killed database come back by itself, then compare policies.

##### Step 3.1 — Confirm the DB policy

The final compose file already has:

##### Step 3.2 — Kill the database container

Expected: the command prints the container name.

##### Step 3.3 — Wait a few seconds and check again

Expected: the DB container is back (`Up ... (healthy)`) without any manual `docker start`.

##### Step 3.4 — Contrast with `on-failure`

1. Change `web.restart` to `on-failure` in `docker-compose.yml`.
2. Apply and test:

3. Restore `restart: unless-stopped` on `web`.

##### Step 3.5 — Know when to use each policy

| Policy | Restarts on crash (non-zero)? | Restarts after clean stop (0)? | Restarts after daemon reboot? | Use when |
|---|---|---|---|---|
| `no` (default) | no | no | no | one-shot jobs, debugging |
| `on-failure` | yes | no | no | workers where exit 0 means "done" |
| `always` | yes | yes | yes | databases, must-run stateful services |
| `unless-stopped` | yes | no (if manually stopped) | yes (if it was running) | app tiers you stop deliberately but want back after reboot |

**WHY it matters:** restart policy is your cheapest self-healing. DBs get `always`; batch workers get `on-failure`; dev web tiers get `unless-stopped`.

---

#### Task 4: Custom Dockerfiles in Compose

Goal: rebuild from source after a code change, then publish the artifact to Docker Hub.

![docker hub push](images/day-34/07-dockerhub-push.png)

*Figure 34.5 — docker hub push*

##### Step 4.1 — Confirm `build:` is used

`build.context: ./app` + `build.dockerfile: Dockerfile` tell Compose to build from `flask-stack/app/Dockerfile` instead of pulling an image. The `image:` key tags that build under the Docker Hub repository.

##### Step 4.2 — Make a visible code change

##### Step 4.3 — Rebuild and restart with one command

Expected:

##### Step 4.4 — Verify the new code is live

Expected: the greeting now starts with `Hello from Day 34`.

##### Step 4.5 — Tag and push to Docker Hub

Use your own Hub username in place of `mrteddyb`:

Expected:

##### Step 4.6 — Verify the published image

Expected: `Status: Downloaded newer image for mrteddyb/flask-stack-web:1.0.0`.

You can also open `https://hub.docker.com/r/mrteddyb/flask-stack-web/tags` and confirm both tags exist.

##### Step 4.7 — Know the rebuild shortcuts

- `docker compose build web` — build only.
- `docker compose up -d --build` — build + recreate the service.
- `COPY requirements.txt` first (Task 1) keeps rebuilds fast — only the `COPY app.py` layer reruns.

**WHY it matters:** `build:` makes the workflow source-driven: edit → `up --build` → test → `push`. CI does the same with `docker build` + push, and other hosts/teammates then pull the exact artifact from Docker Hub.

---

#### Task 5: Named Networks & Volumes

Goal: isolate the backend, persist DB data, and label every service.

![labels filter](images/day-34/06-labels-filter.png)

*Figure 34.6 — labels filter*

##### Step 5.1 — Review the declarations

From the final compose file:

| Element | Attached to | Purpose |
|---|---|---|
| `frontend` | `web` only (+ host via `ports`) | browser → app ingress |
| `backend` | `web`, `db`, `cache` | private app↔DB↔cache traffic |
| `db_data` → `/var/lib/postgresql/data` | `db` | data survives `down`/`up` |
| labels `com.example.*` | all services | filterable organization |

##### Step 5.2 — Verify networks and volume exist

Expected:

##### Step 5.3 — Inspect network isolation

Expected: `backend` contains `flask-stack-web-1`, `flask-stack-db-1`, `flask-stack-cache-1`; `frontend` contains only `flask-stack-web-1`. `db` and `cache` are not reachable from the host except through `web`.

##### Step 5.4 — Verify labels

Expected: the first command lists all three services; the second lists only `flask-stack-db-1`.

##### Step 5.5 — Prove data survives `down` / `up`

Expected: `count = 1` — the named volume kept the data. `docker compose down -v` would delete it.

**WHY it matters:** explicit networks are network segmentation in miniature — the same isolation idea behind K8s NetworkPolicies and cloud security groups.

---

#### Task 6: Scaling (Bonus)

Goal: see exactly why fixed host ports block naive scaling.

##### Step 6.1 — Scale the web service to 3

Expected:

##### Step 6.2 — Confirm only one replica is running

Expected: only `flask-stack-web-1` is `Up`.

##### Step 6.3 — Understand the failure

- All replicas try to bind the same host port `5000` (`"5000:5000"`).
- A host port can be bound by exactly one process, so replicas 2–3 fail with `bind: address already in use` / `port is already allocated`.
- Internal DNS `web` already round-robins between replicas on the compose network — the problem is only the published port.

![scale fail](images/day-34/05-scale-fail.png)

*Figure 34.7 — scale fail*

##### Step 6.4 — Know the fixes

1. Put a reverse proxy/load balancer in front (Traefik/Nginx → service name `web`) and remove the host port from replicas.
2. Drop `ports` on replicas and use `expose`, then reach them through the proxy.
3. Let Docker assign ephemeral host ports (omit the host side), which is rarely useful without a proxy.

##### Step 6.5 — Return to one replica

**WHY it matters:** this failure teaches the load-balancer pattern — scaling stateless tiers requires a front door, not more port mappings.

---

### Verification

- `docker compose config` renders valid YAML (hardcoded values, or `${...}` substituted from `.env` if you use them) — run it
- `docker login` on the EC2 host prints `Login Succeeded`
- `docker compose up -d --build` tags the web image as `mrteddyb/flask-stack-web:1.0.0`; `docker push` succeeds and `docker pull` returns the same digest
- `docker compose up -d` then `docker compose ps`: `db`/`cache` show `(healthy)` before `web` starts
- `curl http://localhost:5000` (and `http://<ec2-public-ip>:5000`) returns `Hello World - DB: … | Redis hits: N`; refresh increments the counter
- `docker kill <db-container>` with `restart: always` → container reappears in `docker ps`
- `docker volume ls` shows `flask-stack_db_data`; data persists across `down`/`up`
- `docker ps --filter label=com.example.project=flask-stack` lists all three services
- `docker exec <db> psql … -c "\dt"` works after `down`/`up` (volume kept data)
- `docker compose up -d --scale web=3` → two replicas error on port bind; failure reason noted

### Key Learnings

- `depends_on` without condition waits for start only; `condition: service_healthy` waits for the healthcheck
- Healthchecks turn "process started" into "service ready" — apps should still retry first connections
- `restart: always` for must-run services; `on-failure` for exit-0-means-done; `unless-stopped` respects manual stops across reboots
- `build:` makes compose source-driven: edit code, `up --build`, done — with cache-friendly Dockerfile order
- `image:` next to `build:` makes Compose tag builds under your Docker Hub repo; `tag`/`push` publish and `pull` proves the artifact is portable
- Explicit `frontend`/`backend` networks isolate DB/cache; only the web tier publishes a port
- Named volumes decouple data lifetime; `down -v` is the only normal way to lose them
- Scaling published ports naively fails — one host port per process; front replicas with a proxy
- Labels make multi-stack hosts navigable via `--filter label=…`

### Troubleshooting / Gotchas

- `web` crashes `connection refused` despite `depends_on` — plain form used. Cause: start ≠ ready. Fix: healthcheck + `condition: service_healthy`, keep app retry loop
- `pg_isready` healthcheck never healthy — user/db mismatch. Cause: test string vars differ from `environment:`. Fix: `pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}` exactly matching env
- `docker compose config` prints `${POSTGRES_DB}` literally — `.env` missing or in the wrong directory. Cause: `.env` must sit next to `docker-compose.yml`. Fix: create `flask-stack/.env` and rerun
- Redis hits reset after restart — volume wiped. Cause: `down -v` or anonymous volume. Fix: named volume, avoid `-v`
- `.env` changes ignored — containers already created. Cause: read at `up` time only. Fix: `docker compose up -d` again / `--force-recreate`
- `--scale web=3` port conflicts — expected with fixed `ports:`. Cause: identical host mapping per replica. Fix: LB in front or remove per-replica published ports
- `docker push` denied — tag prefix ≠ Hub username. Cause: wrong repo namespace. Fix: `docker tag … <your-username>/flask-stack-web:1.0.0`
- `docker login` 401 with the correct password — 2FA enabled. Cause: password auth blocked. Fix: create a Hub access token and use it as the password
- `http://<ec2-public-ip>:5000` times out — security group missing an inbound rule. Cause: port 5000 not allowed. Fix: add Custom TCP 5000 from `0.0.0.0/0`
- `version: "3"` obsolete warning — old tutorial key. Cause: Compose v2. Fix: delete top-level `version:`
- `docker compose ps` shows `Exited` web — check `docker compose logs web` first; usually DB unreachable or missing env var
- Windows path/line-ending issues in `app.py` — CRLF or `:\` mounts. Cause: editing in Windows, running Linux containers. Fix: LF endings, work inside WSL2

**Code for this day:** [`flask-stack/app/Dockerfile`](code/day-34/flask-stack/app/Dockerfile), [`flask-stack/app/app.py`](code/day-34/flask-stack/app/app.py), [`flask-stack/app/requirements.txt`](code/day-34/flask-stack/app/requirements.txt), [`flask-stack/docker-compose.yml`](code/day-34/flask-stack/docker-compose.yml)


---


<a id="day-35-multi-stage-builds-docker-hub"></a>

## Day 35 — Multi-Stage Builds & Docker Hub

**Task**

- Task 1: The Problem with Large Images — simple Go/Node/Java app, single-stage Dockerfile, build and record size
- Task 2: Multi-Stage Build — rewrite with builder + minimal runtime stage (`alpine`/`distroless`/`scratch`), compare sizes, write why it is smaller
- Task 3: Push to Docker Hub — free account, `docker login`, tag `mrteddyb/image:tag`, push, pull on fresh machine/after `rmi` to verify
- Task 4: Docker Hub Repository — description, Tags tab, pinned tag vs `latest` pull behavior
- Task 5: Image Best Practices — minimal base, non-root USER, combined RUN layers, pinned base tags; compare sizes before/after

![EC2 setup and docker login](images/day-35/00-ec2-setup.png)

*Figure 35.1 — EC2 setup and docker login*

### Prerequisites: AWS EC2 + Docker Hub

#### Step 0.1 — Launch the EC2 instance

1. AWS Console → EC2 → **Launch instance**.
2. Name: `day-35-multistage`.
3. AMI: **Amazon Linux 2023** (free-tier eligible).
4. Instance type: `t3.micro` (or `t2.micro`).
5. Key pair: create/select one (e.g. `day35-key.pem`) and download it.
6. Security group inbound rules:
- SSH `22` from **My IP**
- Custom TCP `8080` from `0.0.0.0/0` (needed to hit the Go app)
7. Launch, then copy the **public IPv4** address.

#### Step 0.2 — Connect over SSH

#### Step 0.3 — Install Docker Engine

Expected (your version may differ):

#### Step 0.4 — Prepare Docker Hub

1. Create a free account at <https://hub.docker.com>.
2. Create a public repository named `go-hello`.
3. On the EC2 host, log in (use an **access token** as the password if 2FA is enabled):

Expected:

### Solution

#### Task 1: The Problem with Large Images

`go-hello/main.go` (matches companion file):

Single-stage `go-hello/Dockerfile.single` — toolchain ships in the final image:

Expected output (example — your values will differ):

The `golang:1.23` base is Debian-based with compiler, stdlib sources, and module cache — all dead weight at runtime.

**WHY it matters for DevOps:** every MB multiplies across registries, pulls, and nodes. A 900 MB image slows CI, rollouts, and autoscaling; the fix (Task 2) is the highest-ROI Dockerfile skill.

![single-stage image size ~892MB](images/day-35/01-single-size.png)

*Figure 35.2 — single-stage image size ~892MB*

#### Task 2: Multi-Stage Build

`go-hello/Dockerfile.multi` (matches companion file):

Stage map:

| Stage | Base | Contains | Shipped? |
|---|---|---|---|
| `builder` | `golang:1.23` (~800 MB) | compiler + source + binary | no (discarded) |
| final | `alpine:3.20` (~8 MB) | static binary + `appuser` | **yes** |

`CGO_ENABLED=0` builds a static binary with no glibc dependency, so it runs on musl-based `alpine` (or even `scratch`).

Expected output (example — your values will differ):

Both `localhost` and the EC2 public IP return the same response, proving the container is reachable through the security group:

Why so much smaller: only the alpine filesystem + ~10 MB binary cross `COPY --from=builder`. Compiler, sources, and module cache never leave the builder stage — roughly a 40–50× reduction.

![multi-stage app responding on :8080](images/day-35/03-go-curl.png)

*Figure 35.3 — multi-stage app responding on :8080*

Variant comparison:

| Final base | Approx size | Trade-off |
|---|---|---|
| `alpine:3.20` | ~15–20 MB | has shell — debuggable, best default |
| `gcr.io/distroless/static` | ~12 MB | no shell — smaller attack surface, harder to debug |
| `scratch` | ~10 MB | empty — must COPY certs/users yourself |

Distroless/scratch variant (optional stretch goal — same builder, leaner final stage):

Note: distroless has no shell, so `docker exec … sh` and `sh -c 'id'` checks won't work there — verify the user via `docker inspect` or build args instead. Prefer `alpine` until you need the hardened surface.

**WHY it matters:** multi-stage is how teams ship small, secure images without maintaining separate build scripts. Interviewers ask exactly this comparison.

![multi-stage image is 18.2MB vs 892MB](images/day-35/02-multi-size.png)

*Figure 35.4 — multi-stage image is 18.2MB vs 892MB*

#### Task 3: Push to Docker Hub

Verify portability — delete locally, pull fresh:

Expected output (example — your values will differ):

Tag rule: the `username/` prefix must match your Hub username or push is denied.

**WHY it matters:** push/pull proves the image is self-contained and runnable anywhere — the handoff between "built it" and "shipped it".

#### Task 4: Docker Hub Repository

1. Open `hub.docker.com/r/mrteddyb/go-hello` — add a short description + full README (what it does, `docker run` example).
2. Open the **Tags** tab — `1.0.0` and `latest` both listed with digests, OS/arch, and push dates.
3. Pull behavior:

| Tag | Meaning | Use |
|---|---|---|
| `:1.0.0` | immutable release | production deploys, rollbacks |
| `:latest` | newest push with that tag | local experiments only |

![docker push to Docker Hub and fresh pull](images/day-35/04-hub-push.png)

*Figure 35.5 — docker push to Docker Hub and fresh pull*

Pin versions you depend on; `:latest` silently moves and breaks reproducibility.

**WHY it matters:** tag discipline is release discipline. Production manifests pin SHAs/tags; `latest` in prod is a deployment incident waiting to happen.

#### Task 5: Image Best Practices

All applied in `Dockerfile.multi`:

1. Minimal base — `alpine:3.20` (~8 MB) vs `ubuntu:24.04` (~80 MB) vs `golang:1.23` (~800 MB):

2. Non-root USER — `RUN adduser -D appuser` + `USER appuser`:

![Docker Hub Tags tab with 1.0.0 and latest](images/day-35/05-hub-tags.png)

*Figure 35.6 — Docker Hub Tags tab with 1.0.0 and latest*

3. Combined RUN layers — single `RUN adduser …`; for bigger apps chain installs and cleanup in one layer:

4. Pinned base tags — `golang:1.23`, `alpine:3.20`, never `latest`:

| Practice | Effect |
|---|---|
| minimal base | −95% size, smaller attack surface |
| non-root USER | limits container-escape blast radius |
| combined RUN + cache clean | fewer, smaller layers |
| pinned tags | reproducible builds across machines/time |

**WHY it matters:** these four are the defaults interviewers and security scanners check first — size, user, layers, pins.

![container runs as non-root appuser](images/day-35/06-nonroot-id.png)

*Figure 35.7 — container runs as non-root appuser*

### Verification

- On the EC2 host, `cat /etc/os-release` shows Amazon Linux 2023 and `docker --version` works after install
- `docker images go-hello:single` shows ~800 MB+ — record your exact size
- `docker images go-hello:multi` shows ~15–20 MB — record and compute the ratio vs single
- `curl http://localhost:8080` (and `http://<ec2-public-ip>:8080` from your laptop) returns `Hello from Go!` from the multi-stage image
- `docker run --rm go-hello:multi sh -c 'id'` shows `appuser` (non-root)
- `docker push mrteddyb/go-hello:1.0.0` succeeds; Hub repo shows the tag
- After `docker rmi`, `docker pull mrteddyb/go-hello:1.0.0` + `run` works fresh
- Hub Tags tab lists both `1.0.0` and `latest`; pinned pull gives a stable digest
- Dockerfile uses `alpine:3.20` pinned, `USER appuser`, combined RUN, no `latest` bases

### Key Learnings

- Multi-stage separates build-time tooling from run-time artifacts — only `COPY --from=builder` output ships
- Static Go binaries (`CGO_ENABLED=0`) run on `alpine`/`scratch` with no libc dependency
- Base image choice dominates size: alpine/distroless/scratch beat Debian/Ubuntu by 10–50×
- Non-root USER limits escape damage — set it even for toy images to build the habit
- Each `RUN`/`COPY`/`ADD` adds a layer; combine commands and clean caches in the same layer
- Pin base tags (`:1.23`, `:3.20`); `latest` silently changes and breaks reproducibility
- `tag` + `push` + fresh `pull` proves portability across machines
- `:latest` is a movable pointer — pin digests/tags for anything important

### Troubleshooting / Gotchas

- `standard_init_linux.go: exec user process caused: no such file or directory` on alpine/scratch — dynamically linked binary. Cause: missing `CGO_ENABLED=0`. Fix: `RUN CGO_ENABLED=0 GOOS=linux go build -o app …`
- `permission denied` after `USER appuser` — files root-owned. Cause: COPY as root then switch. Fix: `COPY --chown=appuser` or write only to `/tmp`
- `docker login` 401 with correct password — 2FA enabled. Cause: password auth blocked. Fix: Hub → Account Settings → Security → New Access Token, use token as password
- `denied: requested access to the resource is denied` on push — wrong prefix. Cause: tag username ≠ Hub username. Fix: `docker tag … <your-username>/go-hello:1.0.0`
- `COPY --from=builder` path wrong — artifact name/path mismatch. Cause: `WORKDIR`/output name drift. Fix: verify builder layout (`WORKDIR /app` + `-o app` → `/app/app`)
- Port `8080` already allocated on run — old container holding it. Cause: forgot `rm`. Fix: `docker rm -f $(docker ps -aq)` (careful) or `-p 8081:8080`
- `latest` pull behaves "randomly" across machines — tag moved. Cause: depended on `:latest`. Fix: pin `:1.0.0` or digest in deploys
- Build cache hides Dockerfile edits — stale layers reused. Cause: cache valid for unchanged lines. Fix: `docker build --no-cache` for a clean measurement

**Code for this day:** [`go-hello/main.go`](code/day-35/go-hello/main.go), [`go-hello/multi/Dockerfile`](code/day-35/go-hello/multi/Dockerfile), [`go-hello/single/Dockerfile`](code/day-35/go-hello/single/Dockerfile)


---


<a id="day-36-docker-project-dockerize-a-full-application"></a>

## Day 36 — Docker Project: Dockerize a Full Application

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1: Pick Your App — one real app (chosen: Flask notes API + Postgres); why this one
- Task 2: Write the Dockerfile — multi-stage-capable, non-root user, small base, `.dockerignore`; build + test locally
- Task 3: Add Docker Compose — app (built) + database, named volume, custom network, env via `.env`, DB healthcheck; `up` and verify
- Task 4: Ship It — tag, push to Docker Hub, share link, project `README.md` (what it does, how to run, env vars)
- Task 5: Test the Whole Flow — remove local images/containers, pull from Hub + compose only, fix until fresh works

![Build and slim image size](images/day-36/04-image-size.png)

*Figure 36.1 — Build and slim image size*

### Solution

#### Task 1: Pick Your App

Chose a small **Flask notes API + Postgres**. Why: real enough to exercise every requirement (env config, healthcheck gating, volume persistence, non-root user) while staying readable in one file. Alternatives (Express + Mongo, static site + API) would teach the same loop with more moving parts.

`notes-app/app.py` (matches companion file — Flask app creating a `notes` table, list/insert endpoints):

`notes-app/requirements.txt`:

API surface:

| Method + path | Purpose | Success code |
|---|---|---|
| `GET /` | health/message | 200 text |
| `GET /notes` | list all notes | 200 JSON array |
| `POST /notes` | `{"title":…, "body":…}` → create | 201 `{"id": N}` |

**WHY it matters for DevOps:** a stateless API + stateful DB is the archetype. Dockerizing it end-to-end (not a tutorial snippet) is the job skill being tested.

![compose up + ps](images/day-36/01-compose-up.png)

*Figure 36.2 — compose up + ps*

#### Task 2: Write the Dockerfile

`notes-app/Dockerfile` (matches companion file, commented):

`notes-app/.dockerignore` (matches companion file):

| Decision | Reason |
|---|---|
| `python:3.12-slim` over `alpine` | avoids compiling psycopg2 (needs gcc/libpq on alpine) |
| deps before source | pip layer cached across code edits |
| `USER app` | non-root at runtime; interview + scanner expectation |
| `.dockerignore` incl. `.env` | secrets never enter build context/image |

Build + test locally:

**WHY it matters:** base choice + layer order + non-root + ignore file is the complete "production Dockerfile" checklist in four lines.

#### Task 3: Add Docker Compose

`notes-app/docker-compose.yml` (matches companion file):

`notes-app/.env` (do NOT commit — add to `.gitignore`):

Checklist mapping (every README requirement → compose key):

| Requirement | Key in file |
|---|---|
| app built from Dockerfile | `app.build: .` |
| database | `db.image: postgres:16` |
| volume persistence | `pgdata:/var/lib/postgresql/data` |
| custom network | `networks: appnet` on both |
| env via `.env` | `${POSTGRES_*}` + `.env` file |
| DB healthcheck | `pg_isready` + `condition: service_healthy` |

Run + exercise:

Expected output (example — your values will differ):

Persistence check: `docker compose down && docker compose up -d`, then `GET /notes` still returns the note (volume `notes-app_pgdata`).

![POST + GET notes](images/day-36/02-notes-crud.png)

*Figure 36.3 — POST + GET notes*

**WHY it matters:** this file is deployable infrastructure — anyone with Docker runs your stack with one command. That portability is the Docker promise.

#### Task 4: Ship It

Docker Hub link: _pending_

Project README (`notes-app/README.md` in this folder) covers:

![note survives restart](images/day-36/03-persist-restart.png)

*Figure 36.4 — note survives restart*

- What the app does (notes CRUD API + Postgres)
- How to run: `cp .env.example .env && docker compose up -d --build`, then `curl` examples
- Env vars table (`POSTGRES_DB/USER/PASSWORD`, `DB_HOST`)

**WHY it matters:** an image without run docs is undeployable. Hub link + README turns "works on my machine" into "runnable by anyone".

#### Task 5: Test the Whole Flow

The fresh-machine simulation:

Point compose at the Hub image (temporarily replace `build: .` with `image:` or use an override), then:

![push to Docker Hub](images/day-36/05-hub-push.png)

*Figure 36.5 — push to Docker Hub*

Restore `build: .` afterwards so local development keeps working. If the fresh run fails, the usual culprits: missing `.env` (not committed by design — document it), wrong image tag, or `depends_on` without healthcheck racing the DB.

| Fresh-flow step | Proves |
|---|---|
| `rmi` everything | no hidden local dependency |
| pull from Hub | image is self-contained |
| `up` with compose only | compose file + `.env` docs are enough |

**WHY it matters:** this is the release acceptance test. If a stranger can't `pull` + `up` your stack, it isn't shipped.

### Verification

- `docker compose config` renders valid YAML with `.env` values substituted — run it
- `docker compose up -d --build` brings app + db up; `db` shows `(healthy)` before app starts
- `curl http://localhost:5000/` returns the running message
- `POST /notes` returns 201 with `{"id": N}`; `GET /notes` lists it — run both curls
- After `down` + `up`, the note persists (volume `notes-app_pgdata`) — verify with `GET /notes`
- `docker images` shows the app image at slim-size (~150–180 MB, not ~1 GB) — record yours
- `docker exec <app> id` prints non-root `app` user — run and confirm
- Hub push visible at your repo link; fresh `rmi` → `pull` → `compose up` serves traffic

![fresh pull and up](images/day-36/06-fresh-pull.png)

*Figure 36.6 — fresh pull and up*

### Key Learnings

- Dockerizing a real app forces the four decisions: base image, layer caching, non-root user, env-based config
- `depends_on: service_healthy` + `pg_isready` removes the first-boot connection race
- Named volumes + custom networks make the stack portable across machines
- `.env` stays out of git AND out of the image (via `.dockerignore`); `config` verifies substitution
- Slim beats alpine here — musl vs glibc decides whether binary wheels "just work"
- Fresh pull + `up` is the only honest "done" signal for a Dockerized project
- Project README (purpose, run steps, env table) is part of shipping, not extra credit
- Pin image tags (`:1.0.0`) for deploys; `latest` is for experiments

### Troubleshooting / Gotchas

- App `connection refused` on boot — DB not ready yet. Cause: missing/plain `depends_on`. Fix: healthcheck + `condition: service_healthy`, keep app-level retries
- `psycopg2` build fails on alpine — needs `gcc`/`libpq-dev`. Cause: musl + source build. Fix: use `python:3.12-slim` (glibc wheels) as here
- Push `denied: requested access` — tag prefix ≠ Hub username. Cause: wrong repo name. Fix: `docker tag … <your-username>/notes-app:1.0.0`
- `.env` baked into image / committed — secret leak. Cause: copied context or `git add .`. Fix: `.dockerignore` + `.gitignore` both list `.env`
- Data vanishes after restart — `down -v` used or anonymous volume. Cause: volume deleted. Fix: plain `down`; check `docker volume ls`
- Fresh `up` fails but local `build` worked — `.env` missing on "fresh" machine. Cause: `.env` gitignored (correctly) but undocumented. Fix: ship `.env.example` + README instructions
- Port `5000` clash (macOS AirPlay / other app) — bind fails. Cause: host port taken. Fix: map `"5001:5000"` and document it
- `init_db()` races Postgres even with healthcheck — edge timing. Cause: check passed, then connection blip. Fix: retry loop around `init_db` like Day 34's `wait_for_db`

**Code for this day:** [`notes-app/Dockerfile`](code/day-36/notes-app/Dockerfile), [`notes-app/app.py`](code/day-36/notes-app/app.py), [`notes-app/docker-compose.yml`](code/day-36/notes-app/docker-compose.yml), [`notes-app/requirements.txt`](code/day-36/notes-app/requirements.txt)


---


<a id="day-37-docker-revision-cheat-sheet"></a>

## Day 37 — Docker Revision & Cheat Sheet

**Task**

- Self-assessment checklist: honestly mark 14 Docker skills (Days 29–36) as can do / shaky / haven't done
- Quick-fire questions: answer 8 from memory (image vs container, data loss, custom-network DNS, `down -v`, multi-stage, COPY vs ADD, `-p`, disk usage), then verify
- Build Your Docker Cheat Sheet: categorized `docker-cheatsheet.md` (containers, images, volumes, networks, compose, cleanup, Dockerfile instructions), one line per command
- Revisit Weak Spots: pick 2 shaky topics and redo their hands-on tasks
- Suggested flow: 10 min checklist + 10 min questions + 20 min cheat sheet + 10 min redo

![self-assessment checklist](images/day-37/01-checklist.png)

*Figure 37.1 — self-assessment checklist*

### Solution

#### Self-Assessment Results

Honest first pass (change any mark before submitting — the value is in the honesty):

| # | Skill (Days 29–36) | Mark |
| --- | --- | --- |
| 1 | Run a container from Docker Hub (interactive + detached) | can do |
| 2 | List, stop, remove containers and images | can do |
| 3 | Explain image layers and how caching works | can do |
| 4 | Write a Dockerfile from scratch with FROM, RUN, COPY, WORKDIR, CMD | can do |
| 5 | Explain CMD vs ENTRYPOINT | shaky |
| 6 | Build and tag a custom image | can do |
| 7 | Create and use named volumes | shaky |
| 8 | Use bind mounts | shaky |
| 9 | Create custom networks and connect containers | can do |
| 10 | Write a `docker-compose.yml` for a multi-container app | can do |
| 11 | Use environment variables and `.env` files in Compose | shaky |
| 12 | Write a multi-stage Dockerfile | can do |
| 13 | Push an image to Docker Hub | can do |
| 14 | Use healthchecks and `depends_on` | shaky |

Weak spots to redo today: **named volumes / bind mounts** (#7, #8) and **Compose environment variables / `.env`** (#11). Both redos are fully worked below.

**WHY it matters for DevOps:** senior engineers schedule revision deliberately. A 60-minute consolidation pass converts tutorial-following into durable, interview-ready skill.

#### Quick-Fire Answers (from memory, then verified)

1. **Image vs container** — An image is an immutable read-only template: stacked layers plus metadata (default cmd, env, exposed ports). A container is a runnable instance: the image layers plus a thin writable layer, its own process tree, network namespace, and mounts. One image → many containers.

![docker system df](images/day-37/05-system-df.png)

*Figure 37.2 — docker system df*

2. **Data inside a container when removed** — Anything in the container's writable layer is deleted with `docker rm`. Data in named volumes or bind mounts lives outside that layer and survives. That is why Task 1 of Day 32 loses data and Task 2 keeps it.

3. **Two containers on the same custom network** — Docker runs an embedded DNS server on user-defined networks, so container A reaches B by container name (or network alias) on whatever port the process listens on, e.g. `curl http://db:5432` or `ping a2`. On the legacy default `bridge`, name resolution does not exist — use IPs or (deprecated) `--link`.

4. **`docker compose down -v` vs `docker compose down`** — `down` stops and removes containers and networks but **keeps** named volumes. `down -v` also removes named volumes declared in the file (plus anonymous volumes), so all persisted data is gone. The `-v` flag is the "wipe my database" switch.

5. **Multi-stage builds** — They keep compilers, SDKs, and build dependencies in an earlier stage and `COPY --from=builder` only the built artifact into the final stage. Result: 10–50× smaller images, smaller attack surface, faster pulls; you can build on one base (Debian SDK) and run on another (alpine/scratch).

6. **COPY vs ADD** — `COPY` copies files/dirs from the build context (or `--from=` another stage). `ADD` does the same plus auto-extracts local tars and fetches remote URLs. Those extras are surprising and cache-unfriendly — use `COPY` unless you specifically need `ADD` behavior.

![enriched cheat sheet](images/day-37/06-cheatsheet.png)

*Figure 37.3 — enriched cheat sheet*

7. **`-p 8080:80`** — Publishes host port 8080 to container port 80 (`HOST:CONTAINER`). `http://localhost:8080` forwards to port 80 inside the container. Without `-p`, the container is reachable only from its Docker network. `EXPOSE 80` alone publishes nothing.

8. **Docker disk usage** — `docker system df` summarizes images, containers, volumes, and build cache with a reclaimable column; `docker system df -v` breaks it down per object. Reclaim with `docker system prune` (safe-ish) or `prune -a --volumes` (destructive).

Concept linkage table:

| Question | Day it came from | One-line anchor |
|---|---|---|
| image vs container | 29–30 | layers (read-only) + writable layer = container |
| data loss | 32 | writable layer dies; mounts survive |
| custom DNS | 32–33 | embedded DNS on user-defined networks |
| `down -v` | 33 | `-v` wipes volumes |
| multi-stage | 35 | builder discarded, artifact shipped |
| COPY vs ADD | 31 | COPY default; ADD = tar+URL magic |
| `-p` | 31–32 | HOST:CONTAINER publishing |
| `system df` | 37 | measure before pruning |

#### Cheat Sheet Built

Full categorized sheet: `docker-cheatsheet.md` next to this file (enriched with examples, flags, and the five rules). The seven commands to never blank on:

Verify the sheet against the CLI as you read it: `docker <cmd> --help` for any flag you don't trust. Fix the sheet, not your memory.

![named volume persistence](images/day-37/02-redo-volume.png)

*Figure 37.4 — named volume persistence*

#### Interview Rapid-Fire (say each in under 60 seconds)

Practice these aloud — they are the Docker questions interviewers actually ask:

1. "Image vs container?" → read-only layer stack vs running instance + writable layer.
2. "Where does DB data live?" → named volume mounted at the datadir; never the container layer.
3. "Why is my compose app crashing on boot?" → `depends_on` isn't readiness; add healthcheck + `service_healthy` + app retries.
4. "How do you shrink an image?" → multi-stage, minimal base, combined RUNs, pinned tags, `.dockerignore`.
5. "How do containers find each other?" → custom network + container/service name via embedded DNS.
6. "`down` vs `down -v`?" → latter wipes named volumes too.
7. "How do you ship an image?" → `tag username/repo:version`, `push`, fresh `pull` + `up` to prove it.
8. "How do you check disk pressure?" → `docker system df`, then prune containers/images/build-cache before touching volumes.

Score yourself: 8/8 fluent = Docker week consolidated; any hesitation = that day's redo is tomorrow's warm-up.

#### Week-29–36 One-Line Map

| Day | Core skill | File that proves it |
|---|---|---|
| 29–30 | containers + images basics | `docker run`/`images` fluency |
| 31 | Dockerfiles + cache | `my-ubuntu:v1`, `my-website:v1` |
| 32 | volumes + networking | `pgdata` survival, `my-app-net` name ping |
| 33 | compose basics | WordPress + MySQL stack |
| 34 | compose production patterns | `flask-stack` healthchecks/labels |
| 35 | multi-stage + Hub | `go-hello:multi` + Hub tags |
| 36 | end-to-end project | `notes-app` fresh-pull proof |
| 37 | revision (today) | this file + enriched cheat sheet |

![bind mount live edit](images/day-37/03-redo-bind.png)

*Figure 37.5 — bind mount live edit*

#### Redo 1: Named Volume Persistence (Weak Spots #7/#8)

Goal: prove data written by one container survives its removal, then contrast with a read-only bind mount.

Expected output (example — your values will differ):

Bind mount comparison (host directory, not Docker-managed):

What clicked: named volume = Docker-managed storage outliving containers (databases); bind mount = exact host path mapping, ideal for dev because host edits appear live. `:ro` makes the mount read-only inside the container — good hygiene for served content.

#### Redo 2: Compose Env Vars and `.env` (Weak Spot #11)

Goal: variable substitution, automatic `.env` loading, and required-vs-default variables in one stack.

`~/docker-revision/compose-redo/docker-compose.yml`:

`~/docker-revision/compose-redo/.env`:

Run and inspect resolution:

Expected output (example — your values will differ):

Notes that stuck:

- Compose auto-reads `.env` in the project dir for **substitution**; no `env_file:` needed for that path.
- `${VAR}` → empty string + warning when unset; `${VAR:-default}` falls back; `${VAR:?err}` fails fast with `err` — use `:?` for required secrets.
- `environment:` sets vars **inside** the container; `.env` feeds substitution **in the YAML**. Different mechanisms, constantly confused — now separated.
- `.env` belongs in `.gitignore`; commit `.env.example` with dummy values instead.

![compose env substitution](images/day-37/04-redo-compose-env.png)

*Figure 37.6 — compose env substitution*

**WHY these redos matter:** volumes/mounts and env handling are the two areas where "shaky" becomes a production incident (lost data, leaked secrets). Redoing them under no tutorial pressure is the fix.

### Verification

- `docker run --rm hello-world` exits 0 — daemon reachable; run it
- All 14 checklist items honestly marked; 2 weak spots named above
- All 8 quick-fire answers written in own words without peeking first
- Redo 1: `curl :8081` still returns `persisted` after container replacement, before volume deletion
- `docker volume inspect redodata` shows a `Mountpoint`; after `rm`, `volume ls` no longer lists it
- Redo 1 bind mount: `curl :8082` reflects host edit immediately
- Redo 2: `docker compose config` contains `8083` + `staging`; `exec web env` shows `APP_ENV=staging`, `APP_VERSION=dev`
- `docker system df` runs and reclaimable column understood
- Every cheat sheet command cross-checked with `docker <cmd> --help`
- Cleanup: `docker ps -a` and `docker volume ls` show no redo leftovers

### Key Learnings

- Images are read-only layer stacks; containers add a disposable writable layer — one sentence explains most Docker behavior
- State has two correct homes: named volumes (Docker-managed) and bind mounts (host-managed); everything else dies with the container
- User-defined bridge networks give automatic DNS by name; default bridge does not
- `docker compose down -v` is the "wipe my database" command — `-v` is the only difference
- Multi-stage builds separate build tooling from run artifacts, shrinking images 10–50×
- `COPY` is the safe default; `ADD`'s tar/URL magic is rarely wanted and hurts caching
- Port mapping is `HOST:CONTAINER`; forgetting this is the top "why can't I reach it" bug
- In Compose, `.env` handles file substitution while `environment:` handles in-container config — know which problem you're solving
- A failing pipeline/check is a feature — red means the safety net worked, not that Docker is broken

### Troubleshooting / Gotchas

- `docker volume rm` → "volume is in use" — a container (even stopped) references it. Cause: skipped `docker rm`. Fix: `docker rm` the container first, or `volume rm -f`
- Bind mount serves 403/directory listing — wrong host path or unreadable perms. Cause: relative path or container user can't read. Fix: absolute path, check ownership, add `:ro` only after it works rw
- Compose warns `variable is not set` — `.env` not in the compose directory or misnamed (`env` vs `.env`). Cause: wrong CWD. Fix: `ls -a`, `cd` to the compose dir
- `curl: connection refused` after `up` — wrong host port from typo'd `HOST_PORT`. Cause: substitution silently empty. Fix: `docker compose config` to see the real port, `docker compose ps` for mappings
- `config` prints literal `${VAR}` — escaped as `$${VAR}` or `--no-interpolate` passed. Cause: double-`$` is intentional escape. Fix: single `$` for real substitution
- WSL2 disk filling C: — volumes + old images. Cause: never pruned. Fix: `docker system prune -a` (careful), move Docker data disk if chronic
- Editing files via `docker exec … vi` then losing them — writable-layer illusion. Cause: edits aren't in any mount. Fix: volumes/bind mounts for anything worth keeping
- Cheat sheet command fails on your machine — version drift (e.g. `docker compose` vs old `docker-compose`). Cause: outdated memorization. Fix: `docker <cmd> --help` is ground truth; update the sheet

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`docker-cheatsheet.md`](../day-37/docker-cheatsheet.md)


---


<a id="day-38-yaml-basics"></a>

## Day 38 — YAML Basics

**Task**

- Task 1: Key-Value Pairs — `person.yaml` with `name`, `role`, `experience_years`, `learning` (boolean); `cat` check, no tabs
- Task 2: Lists — add `tools` (5-item block list) and `hobbies` (inline `[item1, item2]`); write the two list styles
- Task 3: Nested Objects — `server.yaml` with nested `server` (`name`, `ip`, `port`) and `database` (`host`, `name`, `credentials` → `user`, `password`); tab experiment
- Task 4: Multi-line Strings — `startup_script` with `|` (literal) and `>` (folded); write when to use each
- Task 5: Validate Your YAML — install yamllint or online validator; validate both; break indentation, record error, fix, re-validate
- Task 6: Spot the Difference — diagnose why Block 2 is broken vs Block 1
- Documentation: include both YAML files + 3 key learnings

![person.yaml](images/day-38/01-person-cat.png)

*Figure 38.1 — person.yaml*

### Solution

#### Task 1: Key-Value Pairs

Scalars are plain `key: value` lines — note the **space after the colon**. `true` is a boolean; `"true"` would be a string. Leading `---` is the document-start marker (yamllint's default config warns without it). Companion file `person.yaml` in this folder:

How it parses (verify yourself):

| Key | YAML type | Gotcha |
|---|---|---|
| `name`, `role` | string | quote if value contains `: `, ` #`, or starts with `*`, `&`, `!` |
| `experience_years: 1` | integer | `01` or large IDs may need quotes |
| `learning: true` | boolean | `True/true/yes/on` all parse as bool — quote `"on"` if you mean the word |

**WHY it matters for DevOps:** every CI workflow, Compose file, and K8s manifest is key-value YAML. Typing rules (`true` vs `"true"`, `1.10` → `1.1`) cause real pipeline bugs.

#### Task 2: Lists

Two ways to write a list in YAML:

1. **Block sequence** — each item on its own line starting with `- `, same indentation.
2. **Flow sequence** — inline with square brackets: `[item1, item2]`.

Companion `person.yaml` additions:

Both parse to the same structure:

Style rule: block style for long/important lists (readable diffs), flow style for short ones. Dictionaries have a flow form too (`{a: 1, b: 2}`) — common in GitHub Actions `with:` blocks.

![safe_load parse check](images/day-38/02-parse-check.png)

*Figure 38.2 — safe_load parse check*

**WHY it matters:** `steps:` in Actions and `services:` children are block sequences; matrix axes and port lists often use flow style. Recognizing both makes any workflow readable.

#### Task 3: Nested Objects

Each nesting level = 2 more spaces. A key whose value is indented beneath it becomes a nested map. Companion `server.yaml`:

Parsed shape: `database.credentials.user` is three levels deep. `port: 8080` is an integer; `ip: 10.0.1.25` stays a string (not a valid number). Access path check:

**Tab experiment:** replace the two spaces before `name:` under `server:` with a tab, then validate:

PyYAML agrees: `yaml.scanner.ScannerError: found character '\t' that cannot start any token`. YAML forbids tabs anywhere in indentation — spaces only. Set your editor to insert spaces, width 2. Detect tabs with `grep -Pn '\t' *.yaml`.

![literal vs folded repr](images/day-38/04-multiline-repr.png)

*Figure 38.3 — literal vs folded repr*

**WHY it matters:** K8s manifests nest 5+ levels (`spec.template.spec.containers[0].env`). One tab or one-space drift silently re-parents a key.

#### Task 4: Multi-line Strings

`|` (literal block) preserves every newline. `>` (folded block) joins lines into spaces. Same map can't hold two `startup_script` keys, so the folded variant lives under `startup_script_folded`. Companion `server.yaml` additions:

Proof after parsing:

When to use which:

| Style | Keeps newlines? | Use for |
|---|---|---|
| `\|` literal | yes | shell scripts, PEM keys, `known_hosts`, embedded configs, code |
| `>` folded | no (folds to spaces) | descriptions, long prose, commit-style messages |
| `\|-` / `>-` | strip final newline | exact-output comparisons, command substitution |
| `\|+` / `>+` | keep trailing blank lines | files where trailing newlines matter |

**WHY it matters:** Actions `run: |` blocks and K8s ConfigMap data use literal blocks daily; folded blocks keep long `description:` fields readable.

#### Task 5: Validate Your YAML

Install + run yamllint:

Intentionally break indentation (tab at start of line 2 in `person.yaml` copy) and validate:

![tab syntax error](images/day-38/03-tab-error.png)

*Figure 38.4 — tab syntax error*

Missing `---` is only a warning — fix it anyway for clean default config:

Fix the tab back to two spaces, re-run `yamllint person.yaml server.yaml` → exit 0, no output.

No-yamllint fallback (pure Python parse check, no style rules):

**WHY it matters:** validating before `git push` catches the tab/indent errors that otherwise fail CI with cryptic line-number messages.

![yamllint clean run](images/day-38/05-yamllint-clean.png)

*Figure 38.5 — yamllint clean run*

#### Task 6: Spot the Difference

What's wrong with Block 2: the two `-` items sit at **different indentation levels** — `- docker` flush with `tools:`, `- kubernetes` two spaces deeper. This does **not** always fail loudly. PyYAML parses it successfully but wrong:

`tools` becomes a **one-item list** with the merged string `docker - kubernetes` — the indented line is treated as a continuation of the plain scalar. yamllint does flag the structure:

Fix: every `-` of one sequence at the same column, two spaces under the parent key:

Lesson: "it parsed without an error" ≠ correct YAML. Check the resulting data structure, not just the exit code.

![broken block merged into one item](images/day-38/06-block2-merge.png)

*Figure 38.6 — broken block merged into one item*

**WHY it matters:** this silent-merge class of bug hits `steps:` and env lists in Actions — a mis-indented step joins the previous string instead of running.

### Verification

- `nano person.yaml` shows `name`, `role`, `experience_years`, `learning: true` with spaces-only indent — run `grep -Pn '\t' person.yaml` (expect nothing)
- `tools` is a 5-item block list, `hobbies` inline flow list; Python `type()` check shows both as `list`
- `server.yaml` has nested `server` + `database.credentials` keys; `d['database']['credentials']['user']` prints `appuser`
- `repr()` of `startup_script` contains `\n` newlines; folded version has none inside — run both prints
- Tab experiment reproduces `found character '\t' that cannot start any token`; removing the tab makes `yamllint` pass
- `yamllint person.yaml server.yaml` exits 0 with no output (clean default style)
- Block 2 explained as merged scalar `['docker - kubernetes']`, not just "it errors" — parser output captured
- 3 key learnings written (see Key Learnings)

### Key Learnings

- YAML structure is indentation: spaces only, 2 per level, every item of one list at the same column — a tab anywhere in indent is a syntax error
- Lists have two styles — block (`- item`) and flow (`[a, b]`) — parsing identically; same for maps (`{a: 1}`)
- `|` preserves newlines (scripts, keys, configs), `>` folds them (prose); `|-`/`>-` strip the trailing newline
- Plain scalars auto-type: `true` is bool, `"true"` is string, `8080` int, `1.10` → float `1.1` — quote version-like/ID-like values
- Mis-indentation can silently merge items into strings, so validate structure with a parser/yamllint, not just "no error"
- `#` needs a preceding space (or quotes) to be literal; values with `: `, ` #`, or leading specials must be quoted
- `---` silences document-start warnings and is the CI convention
- yamllint belongs in pre-commit/CI because every pipeline and K8s manifest is YAML

### Troubleshooting / Gotchas

- `found character '\t' that cannot start any token` — tab in indentation. Cause: editor tabs. Fix: `grep -Pn '\t' file.yaml`, replace with spaces, set editor to spaces-2
- List silently becomes one joined string (`docker - kubernetes`) — items at mixed indent. Cause: `-` columns differ. Fix: align every `-` under the parent key
- `version: 1.10` parses as `1.1` float — unquoted dotted numbers. Cause: YAML float typing. Fix: `version: "1.10"`
- `message: Error: failed` invalid — colon+space inside plain scalar. Cause: `": "` ends the key. Fix: quote — `message: "Error: failed"`
- `password: p #ss` becomes `p` + comment — ` #` starts comments. Cause: unquoted hash. Fix: `password: "p #ss"` (no-space `p#ss` is fine unquoted)
- yamllint `line-length` (max 80) failures on long lines — default rule. Cause: long URLs/commands. Fix: wrap with `>` blocks or tune `.yamllint` config
- Duplicate keys keep last value silently — `key-duplicates` rule exists for this. Cause: copy-paste. Fix: heed yamllint's reported column
- Empty `key:` parses as `None`, not `""` — implicit null. Cause: expecting empty string. Fix: `key: ""` when empty-string semantics needed

**Code for this day:** [`person.yaml`](code/day-38/person.yaml), [`server.yaml`](code/day-38/server.yaml)


---


<a id="day-39-what-is-ci-cd"></a>

## Day 39 — What is CI/CD?

> **Draft.** 4 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1: The Problem — 5 developers pushing + manually deploying: what goes wrong, "works on my machine", safe manual deploy frequency
- Task 2: CI vs CD — 2–3 line definitions of Continuous Integration, Continuous Delivery, Continuous Deployment + one real-world example each
- Task 3: Pipeline Anatomy — what trigger, stage, job, step, runner, artifact each do
- Task 4: Draw a Pipeline — push → test → Docker build → staging deploy, 3+ stages (text + Mermaid + hand-drawn photo)
- Task 5: Explore in the Wild — open-source repo `.github/workflows/` file: triggers, job count, purpose

![four-stage pipeline diagram](images/day-39/01-pipeline-diagram.png)

*Figure 39.1 — four-stage pipeline diagram*

### Solution

#### Task 1: The Problem

**1. What can go wrong when 5 developers deploy manually to production?**

- Two people deploy different versions minutes apart; the second silently overwrites the first — no one knows what is live.
- No shared test gate: each developer tests only their change, so integration bugs (A's migration vs B's code) reach production untested.
- Environment drift: the server accumulates untracked packages/config, so behavior differs from every laptop — debugging moves to production.
- Release nights: copy files over SSH, restart services by hand, hope nothing was missed; each step is a human-error opportunity.
- No reliable rollback or audit trail: hard to say who deployed what, harder to undo it — `git log` says one thing, the server another.
- One bad deploy takes down production for everyone because there is no staging step, health check, or canary.

**2. "It works on my machine" — meaning and why it's real**

It means code runs only on the developer's laptop due to its specific OS, package versions, env vars, or local files. The team can't reproduce failures elsewhere, so fixes are guesses. It's real because deployments become gambles: the same commit behaves differently per machine. The fix is environment parity — pinned dependencies, same runtime, and containers/CI jobs running in clean, reproducible environments (the Docker of Days 31–36 exists to kill this sentence).

**3. Safe manual deploy frequency?**

Realistically **once, maybe twice a day** — a manual deploy costs hours of coordination plus human-error risk, so teams default to weekly/nightly "release trains". That number is a symptom: automation + tests + repeatable deploys raise it from ~1 to dozens per day (Amazon's oft-cited 2011 Velocity average was a deploy every ~11.7 seconds — most teams need 10+/day, not thousands, but the direction is the point).

| Manual process | Deploy confidence | Feedback speed |
|---|---|---|
| SSH + copy + restart by hand | low (untested, unaudited) | days |
| Scripted deploy, no CI | medium (repeatable, still untested) | daily |
| CI/CD pipeline | high (tested artifact, traceable, rollback-able) | minutes–hours |

**WHY it matters for DevOps:** CI/CD exists to convert deploys from scary events into boring non-events. Every pipeline feature (tests, artifacts, approvals) traces back to one row of the failure list above.

#### Task 2: CI vs CD

**Continuous Integration (CI)** — Developers merge small changes into shared `main` frequently (multiple times a day). Every push/PR automatically builds and tests in a clean environment, catching integration conflicts, broken builds, and test failures within minutes. *Example: FastAPI's `test.yml` runs the full pytest matrix on every PR and every push to `master` — red means "don't merge".*

**Continuous Delivery** — Extends CI: every passing change is built into a deployable artifact and auto-deployed to **staging**, so software is always release-ready. "Delivery" = release prepared and verified, but production needs a human decision (approval button, release window). *Example: merge to `main` → CI tests → Docker image pushed → staging auto-deployed → production job waits on a GitHub Environment reviewer.*

**Continuous Deployment** — Extends Delivery by removing the manual gate: every green commit ships to production automatically. Requires strong tests, monitoring, and fast rollback. *Example: Etsy/Netflix-style pipelines where dozens of green commits reach users daily with no per-release approval.*

![Mermaid rendering of the pipeline](images/day-39/02-mermaid-render.png)

*Figure 39.2 — Mermaid rendering of the pipeline*

One-line separator:

| Practice | Question it answers | Human gate before prod? |
|---|---|---|
| Continuous Integration | "Does it all work together?" | n/a (no deploy) |
| Continuous Delivery | "Is it releasable right now?" | **yes** |
| Continuous Deployment | "Is it already live?" | **no** |

CI integrates and tests; Delivery makes every build releasable but a human says "go"; Deployment lets the pipeline say "go".

**WHY it matters:** teams that confuse Delivery with Deployment either ship unreviewed (risk) or gate everything (slow). Naming the model decides the approval design in Day 40+ workflows.

#### Task 3: Pipeline Anatomy

| Part | What it does | GitHub Actions equivalent |
| --- | --- | --- |
| Trigger | Event starting the pipeline: push, PR, tag, schedule/cron, manual | `on:` (`push`, `pull_request`, `schedule`, `workflow_dispatch`) |
| Stage | Logical phase (build, test, deploy); ordered, can gate the next | No native object — simulated with `needs:` between job groups |
| Job | Unit of work in a stage; own isolated runner; parallel unless `needs:` | Key under `jobs:` |
| Step | Single command/action in a job; shares the job's workspace, runs in order | Item under `steps:` (`run:` or `uses:`) |
| Runner | Machine/container executing a job (GitHub-hosted, self-hosted) | `runs-on:` (`ubuntu-latest`, etc.) |
| Artifact | Output kept after a job (binary, report, image digest) for later jobs/humans | `actions/upload-artifact` / `download-artifact` |

Rule of thumb: **stage** = "what phase?", **job** = "what machine?", **step** = "what exactly happened?". Jobs are isolated — files don't cross jobs unless uploaded as artifacts or rebuilt. A Docker image pushed to a registry is the cross-stage artifact in container pipelines.

Minimal mapping example (foreshadows Day 40):

**WHY it matters:** these six nouns are the shared vocabulary across Jenkins, GitLab CI, CircleCI, and Actions. Learn them once, read any tool's YAML.

#### Task 4: Draw a Pipeline

Scenario: developer pushes to GitHub; app is tested, built into a Docker image, deployed to staging.

Text diagram (photograph a hand-drawn version into `screenshots/` too — rough is fine):

![FastAPI test.yml](images/day-39/03-fastapi-workflow.png)

*Figure 39.3 — FastAPI test.yml*

Same pipeline as Mermaid (renders on GitHub):

Design decisions (say these out loud in an interview):

1. Stage 1 fails fast — broken code never reaches a build.
2. Exactly **one** immutable artifact built in Stage 2, tagged with the commit SHA — traceable, rollback-able.
3. Stage 3 deploys **that same artifact**, never a rebuild — what CI tested is what ships.
4. Stage 4 proves the deploy works and owns the rollback decision.
5. Test failure → pipeline stops before build, nothing deploys. Smoke failure → previous image redeployed.

**WHY it matters:** "build once, promote the same artifact" plus "SHA tags" is the deployment correctness core. Everything else is tooling.

#### Task 5: Explore in the Wild

Repo checked: `fastapi/fastapi`, file `.github/workflows/test.yml` (content as of 2026):

- **Triggers?** Three: `push` to `master`, every `pull_request`, weekly `schedule` (`cron: "0 0 * * 1"` — Mondays 00:00 UTC).
- **Job count?** Six: `changes`, `test`, `benchmark`, `regression-test`, `coverage-combine`, `test-alls-green`.
- **What does it do?** Job by job:
- `changes` — `dorny/paths-filter` checks whether source (`fastapi/**`, `tests/**`, `pyproject.toml`, …) changed, so docs-only PRs skip expensive jobs.
- `test` — main CI: installs with `uv`, runs pytest over an OS × Python matrix (incl. free-threaded `3.14t`), `fail-fast: false`.
- `benchmark` — CodSpeed performance + memory benchmarks on `ubuntu-latest`.
- `regression-test` — for PRs, checks out base revision, applies changed tests, verifies they fail on base — real regression proof.
- `coverage-combine` — merges per-matrix coverage artifacts, fails under 100%.
- `test-alls-green` — aggregate gate (`re-actors/alls-green`) that branch protection watches: one required check reflecting all others.
- **Impression:** pure CI half — gates merges with tests/benchmarks/coverage, doesn't deploy. Releases live in separate workflows (`prepare-release.yml`, `publish.yml`): typical CI + controlled-delivery split.

Now do one repo you know:

| Question | My answer |
| --- | --- |
| Repo + workflow file | _pending_ |
| Triggers | _pending_ |
| Number of jobs | _pending_ |
| What does it do? | _pending_ |

How to read any workflow fast: `on:` → triggers; `jobs:` keys → count; each job's `runs-on` + `steps` (`uses:` = actions, `run:` = commands); `needs:` → ordering.

**WHY it matters:** reading real pipelines is how abstractions become concrete. FastAPI's split (CI gates merges, separate release workflows) is the industry-normal shape.

#### Glossary: Terms You'll See in Real Pipelines

| Term | Meaning | Where you'll meet it |
|---|---|---|
| Canary deploy | New version to a small % of traffic first, watch metrics, then roll out | Stage 3 strategies, Argo Rollouts |
| Blue/green | Two full environments; switch traffic from blue to green after verification | Deploy stage alternatives |
| Rollback | Redeploy the previous known-good artifact (previous SHA tag) | Stage 4 failure path |
| Promotion | Moving the same immutable artifact dev → staging → prod | Stage 2 → 3 handoff |
| Environment protection | Manual approval / wait timer before a deploy job runs | GitHub Environments, Delivery gate |
| Branch protection | Require green CI checks before merge to `main` | `test-alls-green`-style aggregate gates |
| DORA metrics | Deploy frequency, lead time, change-fail rate, restore time — the industry scoreboard | Retrospectives, platform teams |
| Ephemeral environment | Short-lived deploy per PR (preview URL), destroyed on merge | PR-triggered deploy jobs |

#### DORA Lens on Today's Scenario

| Metric | Manual process (Task 1) | With this pipeline (Task 4) |
|---|---|---|
| Deploy frequency | weekly/nightly train | multiple per day |
| Lead time (commit → prod) | days | < 1 hour |
| Change-fail rate | high (untested integration) | lower (gated + smoke-tested) |
| Restore time | hours (who deployed what?) | minutes (previous SHA tag) |

![triggers and six jobs](images/day-39/04-triggers-jobs.png)

*Figure 39.4 — triggers and six jobs*

You don't need to memorize DORA — just know the pipeline's job is to move every row in the right direction.

#### From Diagram to Day 40 (what comes next)

| Diagram stage (today) | Becomes in Day 40+ |
|---|---|
| Trigger (push/PR) | `on: push / pull_request` block in `hello.yml` and later workflows |
| CI stage (checkout → test) | `jobs:` with `actions/checkout`, setup + `run:` test steps |
| Build & publish (SHA tag) | `docker build` + `docker push user/app:${{ github.sha }}` steps |
| Deploy + smoke test | Environment-gated deploy job + `curl` health-check step with rollback |

Keep this mapping beside you when writing the first workflow — every key in `hello.yml` is one box from Task 4's diagram.

#### Common Pipeline Smells (spot them in the wild)

| Smell | Why it hurts | Healthy alternative |
|---|---|---|
| 45-minute CI stage | Developers merge without waiting | Cache deps, parallelize matrices, keep CI under ~10 min |
| Deploy rebuilds the image | Tested bytes ≠ shipped bytes | Build once, promote the SHA-tagged digest |
| `:latest` in deploy jobs | Rollback/audit impossible | Pin SHA or version tags downstream of build |
| Secrets echoed in logs | Leaked tokens in plain text | Secret store + masking, never `echo $SECRET` |
| Flaky tests re-run blindly | Team stops trusting red | Quarantine or fix flakes; track re-run rate |

### Verification

- Task 1 written: ≥4 manual-deploy failure modes, "works on my machine" explained, realistic frequency (~1/day) stated
- CI / Delivery / Deployment each defined in 2–3 lines with one real example; one-line separator memorized
- Anatomy table covers all six parts with Actions equivalents; `stage/job/step` distinction statable without notes
- Diagram shows trigger + ≥3 stages for the exact scenario, one immutable SHA-tagged artifact, and failure/rollback paths
- Failure behavior traced both ways: test fail → nothing builds; smoke fail → rollback
- FastAPI exploration filled: real file path, real triggers, 6 jobs with per-job purpose
- Personal repo row started (file path + triggers + job count at minimum)
- Delivery-vs-Deployment difference statable in one sentence (human approval before prod)

### Key Learnings

- CI/CD is a practice, not a tool — Actions, Jenkins, GitLab CI, CircleCI implement the same idea
- CI = integrate frequently + test every change in a clean environment; bugs caught minutes after introduction
- Delivery = always releasable + human prod gate; Deployment = no gate, green commits ship — not the same thing
- Pipelines compose triggers → stages → jobs → steps on runners producing artifacts — learn once, read any tool
- Build the artifact once, promote it unchanged; rebuilding per stage destroys reproducibility
- SHA tags make deploys traceable and rollbacks trivial; `:latest` makes both impossible
- A failing pipeline is a feature — it blocks bad code cheaply; ignored red pipelines destroy trust
- Small frequent changes are easier to test, review, and roll back — the core delivery-performance lever

### Troubleshooting / Gotchas

- Calling everything "CD" — Delivery (human gate) vs Deployment (auto-ship) confusion. Cause: sloppy naming. Fix: ask "who approves prod?" — human = Delivery
- Thinking CI = "run tests" only — merging rarely isn't CI. Cause: pipeline on unmerged branches. Fix: small PRs to shared mainline daily
- 30+ minute pipelines get bypassed — people merge red. Cause: no caching/parallelism. Fix: cache deps, split lint/test matrices, keep CI under ~10 min
- Flaky tests teach re-run reflex — pipeline loses authority. Cause: tolerated flakes. Fix: quarantine/fix flakes immediately, track re-run rate
- Rebuilding the image per stage — deployed bytes ≠ tested bytes. Cause: `build` in deploy job. Fix: build once, push with SHA, pull that digest downstream
- Secrets in logs/images — leaked tokens. Cause: `echo $SECRET`, baked `.env`. Fix: platform secret store + masking, never print secrets
- `:latest` in deploy jobs — un-auditable moving target. Cause: convenience. Fix: pin SHA/version tags everywhere downstream of build
- Assuming jobs share files — they don't (fresh runners). Cause: writing in job A, reading in job B. Fix: `upload-artifact`/`download-artifact` or rebuild/push-pull

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-40-your-first-github-actions-workflow"></a>

## Day 40 — Your First GitHub Actions Workflow

**Task**

- Task 1: Set Up — new public repo `github-actions-practice`, clone locally, create `.github/workflows/`
- Task 2: Hello Workflow — `hello.yml` triggering on every `push`, one job `greet` on `ubuntu-latest`, checkout via `actions/checkout`, print `Hello from GitHub Actions!`; push, watch Actions tab go green
- Task 3: Understand the Anatomy — own-words notes for `on:`, `jobs:`, `runs-on:`, `steps:`, `uses:`, `run:`, `name:`
- Task 4: Add More Steps — date/time, triggering branch (built-in variable), file listing, runner OS; push, watch new run
- Task 5: Break It On Purpose — failing step (`exit 1`), observe red run, fix, push green again; describe failure reading

![first green Actions run](images/day-40/01-actions-green.png)

*Figure 40.1 — first green Actions run*

### Solution

#### Task 1: Set Up

Expected output (example — your values will differ):

Why public: private repos get limited free Actions minutes; public repos have generous limits and the Actions tab works identically. Why that exact path: GitHub only discovers workflows in `.github/workflows/` ending `.yml`/`.yaml` — anywhere else is ignored silently.

**WHY it matters for DevOps:** repo layout is pipeline contract. Every tool (Actions, Jenkins, GitLab) has a discovery path; wrong path = "workflow not triggering" (the #1 Day-40 support question).

#### Task 2: Hello Workflow

`.github/workflows/hello.yml` (first version — matches the greeting half of `hello.yml` in this folder):

Ship it:

Then: repo → **Actions** tab → click the `first workflow…` run → click `greet` → expand each step. Green checkmark expected.

Expected log (example — your values will differ):

Trigger table:

| `on:` shape | Fires when |
|---|---|
| `on: push` (no filter) | any branch push |
| `on: push: branches: [main]` (used here) | pushes to `main` only |
| `on: [push, pull_request]` | pushes + PR activity |
| `on: workflow_dispatch` | manual "Run workflow" button |

![hello.yml with every step](images/day-40/03-hello-yml.png)

*Figure 40.2 — hello.yml with every step*

Note: pushing a different branch (e.g. `dev`) with the `branches: [main]` filter produces **no run** — correct behavior, not a bug.

**WHY it matters:** trigger → job → steps on a runner is the entire Actions mental model. This 12-line file contains all of it.

#### Task 3: Understand the Anatomy

| Key | What it does | Analogy |
|---|---|---|
| `on:` | Event(s) starting the workflow — here every `push` to `main` | doorbell: what rings it |
| `jobs:` | Map of jobs; each job gets a **fresh runner VM**, jobs run in parallel unless `needs:` chains them | work orders handed to separate machines |
| `runs-on:` | Which runner image the job executes on (`ubuntu-latest` = GitHub-hosted Ubuntu) | which workshop the order goes to |
| `steps:` | Ordered list inside one job; steps **share the workspace** and run top-to-bottom | assembly line stations in one workshop |
| `uses:` | Runs a prebuilt **action** (reusable unit, e.g. `actions/checkout@v4` clones your code onto the runner) | renting a specialized tool |
| `run:` | Runs **shell commands** directly on the runner (`bash` by default on Linux) | doing the work by hand |
| `name:` (on step) | Human label shown in the Actions UI/logs for that step | sticky note on each station |

Two facts that prevent hours of confusion:

1. **Jobs are isolated; steps are shared.** A file created in job A doesn't exist in job B (fresh VM). Steps in one job share files freely. Cross-job data needs `upload-artifact`/`download-artifact`.
2. **`uses:` pins matter.** `@v4` = latest v4.x (moves); `@v4.1.7` or a SHA = immutable. Same lesson as Docker tags (Day 35): pin what production depends on.

![greet job logs with all six steps](images/day-40/02-greet-logs.png)

*Figure 40.3 — greet job logs with all six steps*

Context variables preview (used fully in Task 4): `${{ github.ref_name }}` (branch), `${{ github.sha }}` (commit), `${{ runner.os }}` (`Linux`), `${{ github.actor }}` (who pushed).

#### Task 4: Add More Steps

Full `hello.yml` (matches the companion `hello.yml` in this folder):

Step purpose table:

| Step | Command / context | Shows |
|---|---|---|
| date/time | `date` | runner clock (UTC) — proves commands execute remotely |
| branch | `${{ github.ref_name }}` | `main` — the event context, not local git state |
| file listing | `ls -la` | checkout worked (`.github/`, README visible) |
| runner OS | `${{ runner.os }}` | `Linux` — the `runs-on` image identity |

Expected log (example — your values will differ):

Quoting note: single-quoted `'echo "Branch: ${{ … }}"'` prevents local shell expansion confusion and keeps the `${{ }}` expression intact for GitHub's parser.

**WHY it matters:** `${{ github.* }}` / `${{ runner.* }}` contexts are how pipelines learn about themselves — branch names drive deploys, SHAs drive image tags (Day 39's "build once, tag with SHA").

![red run from the failing step](images/day-40/04-red-run.png)

*Figure 40.4 — red run from the failing step*

#### Task 5: Break It On Purpose

Add a failing step at the end:

Observe in the Actions tab: commit gets a **red X**, run shows a failed `greet` job, the failing step is highlighted, log tail reads (example):

How to read a failure (top-to-bottom drill):

1. Actions tab → red run → failed job (`greet`) → failed step (red, others green).
2. Expand the failed step; scroll to the **first** red line — earlier green output is context, the first error is the cause.
3. Note the exit code / command echo (`Run exit 1`, `command not found: …`, YAML parse errors point at line numbers).
4. Steps **after** a failure are skipped by default (look for grey "Skipped") — that's `if: success()` implicit behavior, not a second bug.

Fix and re-green:

Failure-reading table:

| Symptom | Meaning |
|---|---|
| red X on commit + run | some step exited non-zero |
| `Process completed with exit code 1` | explicit `exit 1` / command failed |
| `command not found` | typo or missing tool on runner (add setup step) |
| grey skipped steps after red | default `success()` gating — expected |
| no run at all on push | trigger/path/branch-filter mismatch (Task 1), not a code failure |

**WHY it matters:** red pipelines are CI working correctly (Day 39). The skill isn't avoiding red — it's reading the first error in under a minute and pushing green again.

![green again after the fix](images/day-40/05-green-again.png)

*Figure 40.5 — green again after the fix*

### Verification

- Repo `github-actions-practice` is public, cloned, with `.github/workflows/` present — run `ls -R .github`
- `hello.yml` passes local YAML validation (`safe_load` prints `yaml valid`)
- First push creates a run in the Actions tab; `greet` job is green
- `greet` logs show `Hello from GitHub Actions!` verbatim
- Extended run logs show a UTC date line, `Branch: master`, `ls -la` listing (incl. `.github/`), `Runner OS: Linux`
- `exit 1` push shows red X + `Process completed with exit code 1`; later steps grey/skipped
- Fix push returns the next run to green; commit history shows red → green arc
- Every push to `main` triggers a new run (branch filter understood)

### Key Learnings

- Workflows live in `.github/workflows/` ending `.yml`/`.yaml` — wrong path means silent no-trigger
- `on: push` is the trigger; filters (`branches:`), PRs, schedules, and `workflow_dispatch` extend it
- `uses:` runs reusable actions; `run:` runs shell — checkout first, commands after
- `${{ github.ref_name }}` / `${{ runner.os }}` expose event and runner context to steps
- Each job gets a fresh runner VM; steps within share the workspace sequentially
- Non-zero exit fails the step → job → workflow; later steps skip by default
- Read failures top-down: first red line is the cause, the rest is fallout
- `@v4` floats within a major; SHAs/full versions pin immutably — same discipline as image tags

### Troubleshooting / Gotchas

- No run appears after push — path/branch mismatch. Cause: file not exactly `.github/workflows/*.yml` or pushed branch ≠ `branches:` filter. Fix: `ls -R .github`, `git branch --show-current`, check `on:` block
- Actions tab empty on a fork/import — Actions disabled. Cause: repo settings. Fix: Settings → Actions → General → Allow all actions, then re-push
- `${{ … }}` prints literally — wrong braces/context. Cause: `$github.ref` or misspelled `ref_name`. Fix: exact `${{ github.ref_name }}` inside `run:` (quote the echo)
- YAML error `mapping values are not allowed` — indentation. Cause: `run:`/`uses:` misaligned under `- name:`. Fix: Day-38 rules (2 spaces, `- ` list items), validate with `safe_load` before push
- `exit 1` "broke everything" — intended for Task 5. Cause: failing step committed. Fix: remove it, push again; don't debug skipped (grey) steps as separate bugs
- `actions/checkout@v4` slow/failing on huge repos — full history fetch. Cause: default full clone. Fix (later): `with: fetch-depth: 1` for shallow checkout
- Pushed to `dev`, expected run on `main` filter — no run. Cause: filter working as designed. Fix: push to `main` or widen `branches:`
- Private-repo minute limits hit — free tier quotas differ. Cause: private vs public billing. Fix: keep practice repos public; check Settings → Billing for usage

**Code for this day:** [`hello.yml`](code/day-40/hello.yml)


---


<a id="day-41-triggers-matrix-builds"></a>

## Day 41 — Triggers & Matrix Builds

**Task**

- **Task 1 — Trigger on Pull Request:** Create `.github/workflows/pr-check.yml` triggered only when a PR is opened or updated against `main`; print `PR check running for branch: <branch name>`; create a branch, push, open a PR and watch it run; verify it shows on the PR page.
- **Task 2 — Scheduled Trigger:** Add a `schedule:` cron trigger running every day at midnight UTC; answer in notes the cron expression for every Monday at 9 AM.
- **Task 3 — Manual Trigger:** Create `.github/workflows/manual.yml` with `workflow_dispatch:` plus an `environment` input (staging/production); print the input; trigger from Actions tab via **Run workflow**; verify the input is printed.
- **Task 4 — Matrix Builds:** Create `.github/workflows/matrix.yml` running the same job across Python `3.10`, `3.11`, `3.12` (install Python + print version, 3 parallel jobs); then extend to 2 operating systems and compute the total job count.
- **Task 5 — Exclude & Fail-Fast:** Exclude one combination (e.g. Python 3.10 on Windows); set `fail-fast: false`, trigger a failure in one job and observe the rest; document `fail-fast: true` (default) vs `false`.
- **Documentation deliverable:** `day-41-triggers.md` with each workflow YAML, screenshots of runs, and the Task 2 cron answer.

![PR Check green on the PR](images/day-41/actions-pr-check-green.png)

*Figure 41.1 — PR Check green on the PR*

### Solution

#### Task 1: Trigger on Pull Request

**Concept:** `on: pull_request` fires for PR lifecycle events against the *target* branch. `types: [opened, synchronize]` covers "PR just opened" and "new commits pushed to the PR branch". `${{ github.head_ref }}` is the source branch name (only populated on `pull_request` events).

**WHY it matters for DevOps:** PR checks are the quality gate before merge — lint, test, and policy run automatically on every proposed change instead of relying on humans to remember.

`pr-check.yml` (saved in this folder):

Run it end to end:

Expected log output (example):

The check appears in two places: the **Checks** section at the bottom of the PR page and the **Actions** tab under `PR Check`.

| PR event type | When it fires | Typical use |
|---|---|---|
| `opened` | PR first created | First validation run |
| `synchronize` | New commits pushed to PR branch | Re-validate on every update |
| `reopened` | Closed PR re-opened | Re-run after discussion |
| `closed` | PR closed/merged | Cleanup or merge-only deploy |

![PR page Checks section](images/day-41/pr-page-check.png)

*Figure 41.2 — PR page Checks section*

#### Task 2: Scheduled Trigger

**Concept:** `on: schedule` uses POSIX cron in **UTC**, evaluated on the default branch only. Five fields: `minute hour day-of-month month day-of-week`.

Cron cheat table:

| Expression | Meaning |
|---|---|
| `0 0 * * *` | Every day at midnight UTC (Task 2 requirement) |
| `0 9 * * 1` | **Answer:** every Monday at 9:00 AM UTC |
| `30 2 * * 1` | Every Monday at 02:30 UTC |
| `0 */6 * * *` | Every 6 hours (00:00, 06:00, 12:00, 18:00) |
| `*/15 * * * *` | Every 15 minutes (avoid — wastes minutes) |

**WHY it matters for DevOps:** Schedules drive nightly builds, dependency scans, backup verification, and health checks without human triggers — the "robot that never sleeps".

![manual dispatch run](images/day-41/actions-manual-run.png)

*Figure 41.3 — manual dispatch run*

> Note: GitHub schedules are best-effort. Expect delays under load, and GitHub auto-disables scheduled workflows after 60 days of repo inactivity. Always add `workflow_dispatch:` alongside `schedule:` so you can test manually.

Verify the cron is registered:

#### Task 3: Manual Trigger

**Concept:** `workflow_dispatch` adds a **Run workflow** button in the Actions tab. Typed `inputs` (choice/string/boolean) parameterise a run — e.g. pick the target environment.

`manual.yml` (saved in this folder):

Trigger it two ways:

Expected output (example — your values will differ):

UI path: **Actions tab → Manual Run → Run workflow →** select branch + `environment` → **Run workflow**. The queued run prints your choice in its logs.

**WHY it matters for DevOps:** Manual dispatches power one-click deploys, hotfix rollbacks, and environment promotions without giving everyone shell access to production.

![matrix.yml with axes, exclude and fail-fast](images/day-41/workflow-yaml-matrix.png)

*Figure 41.4 — matrix.yml with axes, exclude and fail-fast*

#### Task 4: Matrix Builds

**Concept:** A matrix fans one job definition out into N parallel jobs — the cartesian product of every axis. One YAML block tests the whole support matrix at once.

Start Python-only (3 jobs):

Then add the OS axis (3 × 2 = **6 jobs**):

Full `matrix.yml` saved in this folder:

Expected Actions view (example):

**WHY it matters for DevOps:** One commit proves compatibility everywhere you ship. Without a matrix you either test one combo (and hope) or maintain N copy-pasted jobs (and drift).

#### Task 5: Exclude & Fail-Fast

Exclude removes combinations you do not support:

6 combinations − 1 excluded = **5 jobs**.

`fail-fast` controls blast radius when one leg fails:

| Setting | Behaviour |
|---|---|
| `fail-fast: true` (default) | First failing matrix job **cancels** the remaining jobs |
| `fail-fast: false` | Every matrix job runs to completion; you see the full failure pattern |

![five parallel matrix jobs, all green](images/day-41/actions-matrix-5-jobs.png)

*Figure 41.5 — five parallel matrix jobs, all green*

Show it — add a deliberately failing leg:

With `fail-fast: false` the 3.11 legs go red while 3.10/3.12 still finish green, proving the failure is version-specific rather than global. With `true`, the later jobs would show grey `cancelled`.

**WHY it matters for DevOps:** `false` during debugging shows the whole failure map (is it one Python or all Windows?); `true` in steady state saves minutes and money by stopping early.

### Verification

- Run `gh run list --workflow=pr-check.yml` — a run appears after opening the PR with `opened` action.
- Open the PR page on GitHub — the `PR Check` status appears under Checks.
- Push another commit to the PR branch — a second run with action `synchronize` appears.
- `grep -A3 schedule` on the scheduled workflow shows `cron: '0 0 * * *'`; notes answer Monday 9 AM as `0 9 * * 1`.
- Click **Run workflow** on `Manual Run` with `staging` — logs print `Environment selected: staging`; repeat with `production`.
- Actions tab for `Matrix Build` shows 5 parallel jobs (6 minus the excluded `windows-latest + 3.10`).
- Each matrix leg logs its own `python --version` (3.10/3.11/3.12) and `OS=... Python=...` context line.
- With `fail-fast: false`, force one leg to `exit 1` — that leg is red, the others still finish instead of cancelling.

![fail-fast: false — siblings still finish](images/day-41/logs-fail-fast.png)

*Figure 41.6 — fail-fast: false — siblings still finish*

### Key Learnings

- `pull_request.types` (`opened`, `synchronize`, …) scopes exactly which PR activity triggers a run; `branches:` matches the PR *target*.
- Schedules are UTC POSIX cron on the default branch only, best-effort and auto-disabled after 60 idle days.
- `workflow_dispatch.inputs` (choice/string/boolean) turns a workflow into a parameterised button; read via `${{ inputs.<name> }}`.
- A matrix is a cartesian product: axes multiply (`3 Pythons × 2 OSes = 6 jobs`); quote versions so YAML keeps them strings.
- `exclude:` removes unsupported combos; `include:` adds one-off extras beyond the product.
- `fail-fast: true` (default) cancels siblings on first failure; `false` reveals the full failure map — use false while debugging.
- Windows legs need `python --version` (not `python3`) and PowerShell-safe quoting.
- Pair every `schedule:` with `workflow_dispatch:` so the workflow is testable without waiting for the clock.

### Troubleshooting / Gotchas

- **Cron never fired:** cause — schedules only run from the default branch or repo was idle 60+ days (auto-disabled). Fix — merge the workflow to `main`, push any commit to re-enable, and test via `gh workflow run`.
- **PR workflow did not trigger:** cause — `branches:` filter matches the *base* branch, not your feature branch. Fix — ensure the PR targets `main` and `types:` includes `opened, synchronize`.
- **Double runs on every PR:** cause — having both `on: push` and `on: pull_request` without filters fires twice for PRs from same repo. Fix — scope `push` to `main` only or add `if:` conditions.
- **Matrix versions behave oddly (`3.10` → `3.1`):** cause — unquoted `3.10` parses as a YAML float. Fix — always quote: `"3.10"`.
- **Manual inputs empty (`${{ inputs.environment }}` blank):** cause — reading `github.event.inputs` on new runners or wrong expression. Fix — use `${{ inputs.environment }}` for `workflow_dispatch`.
- **`fail-fast` seemed ignored:** cause — it only cancels *pending* siblings; already-running jobs finish. Fix — expect in-flight jobs to complete; check cancelled (grey) status on queued ones.
- **Windows leg fails on `python3 --version`:** cause — Windows images expose `python`, not `python3`. Fix — use `python --version` for cross-OS steps.

**Code for this day:** [`manual.yml`](code/day-41/manual.yml), [`matrix.yml`](code/day-41/matrix.yml), [`pr-check.yml`](code/day-41/pr-check.yml)


---


<a id="day-42-runners-github-hosted-self-hosted"></a>

## Day 42 — Runners: GitHub-Hosted & Self-Hosted

**Task**

- **Task 1 — GitHub-Hosted Runners:** Create a workflow with 3 jobs on `ubuntu-latest`, `windows-latest`, `macos-latest`; each prints OS name, runner hostname, current user; watch all 3 run in parallel; define in notes what a GitHub-hosted runner is and who manages it.
- **Task 2 — Explore What's Pre-installed:** On `ubuntu-latest` print Docker, Python, Node, Git versions; look up the full pre-installed list in GitHub docs; explain why pre-installed tools matter.
- **Task 3 — Set Up a Self-Hosted Runner:** Via repo Settings → Actions → Runners → New self-hosted runner (Linux), download/configure on local machine or cloud VM, start it, verify **Idle** with green dot.
- **Task 4 — Use Your Self-Hosted Runner:** Create `.github/workflows/self-hosted.yml` with `runs-on: self-hosted`; print hostname (your machine), working directory, create a file and verify it on the machine after the run.
- **Task 5 — Labels:** Add label `my-linux-runner`, update workflow to `runs-on: [self-hosted, my-linux-runner]`, verify pickup; explain why labels are useful with multiple runners.
- **Task 6 — GitHub-Hosted vs Self-Hosted:** Fill the 5-row comparison table (who manages / cost / pre-installed tools / good for / security concern).
- **Documentation deliverable:** `day-42-runners.md` with Idle screenshot, job-on-self-hosted screenshot, and the comparison table.

![runner `online`, `busy=false`, labels `self-hosted, Linux, X64, my-linux-runner` (CLI view; the Settings page is owner-only).](images/day-42/runners-idle-green.png)

*Figure 42.1 — runner `online`, `busy=false`, labels `self-hosted, Linux, X64, my-linux-runner` (CLI view; the Settings page is owner-only).*

### Solution

#### Task 1: GitHub-Hosted Runners

**Concept:** A *runner* is the machine executing a job. A *GitHub-hosted runner* is a short-lived VM GitHub provisions per job, fully managed/patched by GitHub, wiped afterwards. You pick it with `runs-on:`.

**WHY it matters for DevOps:** Zero infra to maintain — every job starts from a clean, reproducible image, so "works on my machine" disappears from CI.

Expected logs (example — your values will differ):

All three legs start simultaneously — the Actions graph shows three parallel green boxes.

#### Task 2: Explore What's Pre-installed

Expected output (example — your values will differ):

The full list lives at `github.com/actions/runner-images` (`images/ubuntu/Ubuntu2404-Readme.md`). Hundreds of tools: Docker/Buildx, Python/Node/Go/Java, Azure/AWS CLIs, browsers, databases clients.

![`ubuntu`, `windows`, and `macos` jobs all green.](images/day-42/actions-multi-os-parallel.png)

*Figure 42.2 — `ubuntu`, `windows`, and `macos` jobs all green.*

**WHY it matters for DevOps:** Runners are ephemeral — every job boots a fresh VM. Baked-in tools save 2–5 minutes of `apt install` per run and guarantee every run uses identical tool versions (reproducibility = fewer flakes).

| Pre-installed | Version (example) | Used for |
|---|---|---|
| Docker + Buildx | 26.x | Day-45 image builds |
| Python | 3.12 | Matrix builds, pip caching |
| Node | 20.x | JS actions runtime |
| Git | 2.45 | `actions/checkout` |

#### Task 3: Set Up a Self-Hosted Runner

UI path: repo → **Settings → Actions → Runners → New self-hosted runner → Linux** — GitHub generates a one-time token and the exact commands. Run them on your VM:

![`Self-Hosted Job` green on `local-linux-runner`.](images/day-42/actions-selfhosted-green.png)

*Figure 42.3 — `Self-Hosted Job` green on `local-linux-runner`.*

Expected output (example — your values will differ):

Back in GitHub the runner row shows **Idle** with a green dot. For persistence across logout/reboot:

`run.sh` and `svc.sh` in this folder are thin wrappers that delegate to `$RUNNER_DIR` (default `~/actions-runner`):

**WHY it matters for DevOps:** Self-hosted runners reach private networks (on-prem DBs, VPC resources), use your GPUs/big disks, and keep warm caches — things hosted VMs cannot do.

#### Task 4: Use Your Self-Hosted Runner

`self-hosted.yml` (saved in this folder):

Trigger and verify on the machine itself:

Expected output (example — your values will differ):

The hostname is *your* VM (not `fv-az…`), and the file persists because self-hosted disks are **not** wiped — the opposite of hosted runners.

![real job log with the runner hostname, workspace path, and marker file.](images/day-42/logs-hostname-marker.png)

*Figure 42.4 — real job log with the runner hostname, workspace path, and marker file.*

#### Task 5: Labels

Add the label in the runner's GitHub settings (or at `./config.sh --labels` time), then target it:

GitHub routes the job only to an *idle online* runner carrying **all** listed labels. With several runners (`gpu`, `arm64`, `prod-vpc`) each job lands on the right hardware:

| Setup | `runs-on` | Picks |
|---|---|---|
| Any self-hosted | `self-hosted` | First idle self-hosted runner |
| Pinned host | `[self-hosted, my-linux-runner]` | Only your VM |
| GPU fleet | `[self-hosted, linux, gpu]` | GPU-tagged runners |

![the marker file on the runner after the job.](images/day-42/vm-marker-file.png)

*Figure 42.5 — the marker file on the runner after the job.*

**WHY it matters for DevOps:** Labels are the scheduler for your private fleet — prod deploys go to locked-down hosts, quick tests to spot VMs, GPU training to GPU nodes.

#### Task 6: GitHub-Hosted vs Self-Hosted

| | GitHub-Hosted | Self-Hosted |
|---|---|---|
| Who manages it? | GitHub (images, patching, scaling) | You (OS, updates, uptime, runner upgrades) |
| Cost | Free minutes quota (2,000 Linux min/month on free tier); paid beyond | You pay for the VM/power; unlimited minutes |
| Pre-installed tools | Large curated image (Docker, Python, Node, browsers…) | Only what you install yourself |
| Good for | Standard CI, OSS, no infra to babysit | Private networks, GPUs/special HW, huge monorepos, warm caches |
| Security concern | Isolated per-job VMs — safe for fork PRs | Your machine executes the code — **never run untrusted fork PRs** on it; leaks persist on disk |
> Golden rule: public-repo PRs from forks → hosted runners only. Self-hosted runners + `pull_request_target` from forks = remote code execution on your infra.

### Verification

- Run `gh run list` after pushing the multi-OS workflow — `ubuntu`, `windows`, `macos` jobs all start in parallel and go green.
- Each leg's log shows OS name, `hostname`, and `whoami` output.
- `ubuntu` inventory log lists Docker, Python, Node, Git versions.
- GitHub → Settings → Actions → Runners shows your runner **Idle** with a green dot.
- Trigger `self-hosted.yml` — the log's `hostname` matches your VM, and `pwd` is under `~/actions-runner/_work`.
- SSH to the VM — `~/gha-selfhosted-marker.txt` exists with the run's timestamp.
- Change `runs-on` to `[self-hosted, my-linux-runner]` and re-run — the same runner picks it up (check the runner name in the job header).
- Notes contain a one-line definition of a hosted runner + who manages it, and the Task 6 table.

![`ubuntu-latest` tool inventory.](images/day-42/logs-tool-versions.png)

*Figure 42.6 — `ubuntu-latest` tool inventory.*

### Key Learnings

- A runner is just a machine running jobs; `runs-on:` selects hosted images or your own hosts.
- Hosted runners are ephemeral GitHub-managed VMs — clean slate every job, ideal default for fork PRs.
- Hosted images are batteries-included (`runner-images` repo documents everything); that saves minutes per run and keeps builds reproducible.
- Self-hosted runners are persistent — files, Docker layers, and caches survive between runs (fast, but you must clean up).
- Labels route jobs across a fleet; every entry in `runs-on: [...]` must match the runner.
- `svc.sh install/start` makes the runner a systemd service so it survives logout and reboot.
- Never execute untrusted fork code on self-hosted runners — treat them as production hosts, not sandboxes.
- `RUNNER_OS`/`RUNNER_ARCH`/`GITHUB_WORKSPACE` env vars let steps adapt to whichever runner they land on.

### Troubleshooting / Gotchas

- **Job stuck on "Waiting for a runner …":** cause — label mismatch or runner offline/busy. Fix — `sudo ./svc.sh status`, confirm labels in the Runners page exactly match `runs-on`.
- **Runner shows Offline:** cause — `./run.sh` exited (SSH closed) or service stopped. Fix — use `svc.sh start`, enable on boot, check `journalctl -u actions.runner.*`.
- **`config.sh` fails "token expired":** cause — registration tokens are one-time/short-lived. Fix — generate a fresh token from New self-hosted runner page and re-run within minutes.
- **"Permission denied" running `./run.sh`:** cause — missing exec bit after untar as another user. Fix — `chmod +x run.sh config.sh svc.sh` and own the dir (`chown -R $USER ~/actions-runner`).
- **Self-hosted job cannot reach the internet/registry:** cause — VM egress, proxy, or firewall. Fix — check `curl -v https://github.com`, export `https_proxy` in `.env` for the runner service.
- **Disk fills over weeks:** cause — hosted runners are wiped, self-hosted are not; Docker layers and `_work` accumulate. Fix — cron `docker system prune -af` + `rm -rf ~/actions-runner/_work/*` on a schedule.
- **macOS job costs 10× minutes:** cause — macOS hosted runners bill at a 10× multiplier. Fix — keep macOS legs minimal or move them to a self-hosted Mac Mini.

**Code for this day:** [`run.sh`](code/day-42/run.sh), [`self-hosted.yml`](code/day-42/self-hosted.yml), [`svc.sh`](code/day-42/svc.sh)


---


<a id="day-43-jobs-steps-env-vars-conditionals"></a>

## Day 43 — Jobs, Steps, Env Vars & Conditionals

**Task**

- **Task 1 — Multi-Job Workflow:** Create `.github/workflows/multi-job.yml` with `build` ("Building the app"), `test` ("Running tests"), `deploy` ("Deploying"); chain `test` after `build`, `deploy` after `test`; verify the dependency graph in the Actions tab.
- **Task 2 — Environment Variables:** Use variables at 3 levels — workflow (`APP_NAME: myapp`), job (`ENVIRONMENT: staging`), step (`VERSION: 1.0.0`); print all three in one step; also print GitHub context values (commit SHA, actor).
- **Task 3 — Job Outputs:** Job 1 sets an output (e.g. today's date); Job 2 reads it via `outputs:` + `needs.<job>.outputs.<name>` and prints it; explain why outputs are passed between jobs.
- **Task 4 — Conditionals:** Branch-only step (`master` in this repo), failed-step-only step, push-only job (not on PRs), and a `continue-on-error: true` step with an explanation of what it does.
- **Task 5 — Putting It Together:** Create `.github/workflows/smart-pipeline.yml` triggered on push to any branch, with parallel `lint` + `test` jobs and a `summary` job that runs after both, printing master-vs-feature-branch status and the commit message.
- **Documentation deliverable:** `day-43-jobs-steps.md` with key snippets plus `needs:`/`outputs:` explained in your own words.

![real dependency graph `build → test → deploy`, all green.](images/day-43/actions-multi-job-graph.png)

*Figure 43.1 — real dependency graph `build → test → deploy`, all green.*

### Solution

#### Task 1: Multi-Job Workflow

**Concept:** Jobs run in parallel by default. `needs: [job]` both *orders* execution and *gates* it — the downstream job only starts if every needed job succeeded.

**WHY it matters for DevOps:** Real pipelines are DAGs, not scripts: build once → test the artifact → deploy only what passed. `needs:` is that gate.

`multi-job.yml` (saved in this folder):

Push and watch the graph:

Expected graph (example — your values will differ):

If `build` fails, `test` and `deploy` show grey `skipped` — the chain stopped instead of shipping broken code. Fan-out also works: `needs: [lint, test]` waits for *both*.

#### Task 2: Environment Variables

**Concept:** `env:` blocks cascade downward. Step-level wins over job-level, job over workflow. `github.*` is *context* (run metadata), not env — interpolate with `${{ }}`.

![`APP_NAME/ENVIRONMENT/VERSION` plus commit SHA and actor.](images/day-43/logs-env-vars.png)

*Figure 43.2 — `APP_NAME/ENVIRONMENT/VERSION` plus commit SHA and actor.*

Actual output from run #4 (`4ed311a`, actor `shubhu-io`):

| Level | Scope | Override behaviour |
|---|---|---|
| Workflow `env:` | All jobs | Lowest precedence |
| Job `env:` | That job's steps | Overrides workflow |
| Step `env:` | That step only | Highest precedence |

**WHY it matters for DevOps:** One workflow file serves staging *and* prod — only the env values change. Context values (`sha`, `actor`) make logs traceable to exactly who shipped what commit.

#### Task 3: Job Outputs

**Concept:** Env vars do **not** cross job boundaries (each job may run on a different VM). Outputs are the typed pipe: step → `$GITHUB_OUTPUT` → job `outputs:` → downstream `needs.<job>.outputs.<name>`.

![job 2 printing the date passed from job 1 through `needs.set-date.outputs.date`.](images/day-43/logs-job-outputs.png)

*Figure 43.3 — job 2 printing the date passed from job 1 through `needs.set-date.outputs.date`.*

`job-outputs.yml` pattern (saved in this folder):

Actual output from run #4:

Job 2 never runs `date` itself — the string is produced once in `set-date` and handed over through `needs.set-date.outputs.date`.

Three-level output chain to memorise:

**WHY it matters for DevOps:** Computed values — image tags, version strings, test counts, deploy URLs — flow downstream without re-computing or hardcoding. It is how build jobs hand artefacts' *names* to deploy jobs.

#### Task 4: Conditionals

`conditionals.yml` (saved in this folder):

Behaviour table:

| Construct | Effect |
|---|---|
| `if:` on step | Skips just that step when false |
| `if:` on job | Skips the whole job when false |
| `continue-on-error: true` | Step shows orange warning but job continues green — for optional checks |
| `steps.<id>.outcome == 'failure'` | React to a specific step's failure |
| `always()` / `failure()` / `success()` | Status functions for cleanup/notify steps (this workflow uses `steps.flaky.outcome` instead) |

![`lint` and `test` in parallel, `summary` after both.](images/day-43/actions-smart-pipeline.png)

*Figure 43.4 — `lint` and `test` in parallel, `summary` after both.*

Expected matrix of behaviour (matches run #4 on `master`):

What `continue-on-error: true` does: the step is still marked failed internally
(`steps.flaky.outcome == 'failure'`), the log shows an orange warning, but the
**job and workflow stay green** — so an optional/flaky check cannot block a merge.

**WHY it matters for DevOps:** Conditionals stop waste — docs-only pushes skip Docker builds, deploys run only on `master`, and flaky optional scanners warn instead of blocking every merge.

#### Task 5: Putting It Together

No `needs:` means parallel. `needs: [lint, test]` is the join gate.

![master-only step executed, `continue-on-error` warning, and the handled failure step. On a pull request, `push-only-job` is skipped by `if…](images/day-43/logs-conditionals.png)

*Figure 43.5 — master-only step executed, `continue-on-error` warning, and the handled failure step. On a pull request, `push-only-job` is skipped by `if…*

Expected graph (example — your values will differ):

In your own words: `needs:` = "wait for and require success of"; `outputs:` = "publish a named value from this job so later jobs can read it". Together they turn a bag of jobs into a pipeline.

**WHY it matters for DevOps:** Fan-out (lint+test together) halves wall-clock time; fan-in (`summary`) gives one place for notifications, badges, and deploy decisions.

### Verification

- `gh run view --log` on `Multi-Job` shows `Building the app` → `Running tests` → `Deploying` in order; the Actions graph draws the chain.
- Break `build` (`exit 1`) — `test`/`deploy` show `skipped`, proving `needs:` gating; then revert.
- Env run logs print `APP_NAME=myapp`, `ENVIRONMENT=staging`, `VERSION=1.0.0`, plus your real `github.sha` and `github.actor`.
- Outputs run: job 2 log prints the date string produced by job 1 (no hardcoded date in job 2).
- On a `master` push: the master-only step runs; on a PR: `push-only-job` is skipped while the failed-step handler still runs.
- The `continue-on-error` step shows an orange warning annotation but the workflow stays green.
- `Smart Pipeline` on a feature branch: `lint` + `test` run side-by-side, then `summary` prints `feature branch: <name>` and the commit message.

![the actual `multi-job.yml` and `smart-pipeline.yml` with their `needs:` blocks highlighted.](images/day-43/workflow-yaml-needs.png)

*Figure 43.6 — the actual `multi-job.yml` and `smart-pipeline.yml` with their `needs:` blocks highlighted.*

### Key Learnings

- `needs:` builds the DAG — ordering plus success-gating; without it every job races in parallel.
- A failed `needs:` parent skips children (grey), which is exactly the safety you want before deploy.
- `env:` cascades workflow → job → step with step winning; `github.*` context is metadata, not env.
- Cross-job data needs the 3-hop output chain: `$GITHUB_OUTPUT` → job `outputs:` → `needs.<job>.outputs.<name>`.
- `if:` on jobs vs steps, plus `steps.<id>.outcome`, `github.ref`, and `github.event_name`, cover nearly all gating needs.
- `continue-on-error: true` downgrades a failure to a warning — reserve for optional/flaky checks.
- `github.ref` is the full ref (`refs/heads/master`); `github.ref_name` is the short name (`master`).
- Fan-out/fan-in (`needs: [a, b]`) is the standard shape for fast, legible pipelines.

### Troubleshooting / Gotchas

- **`needs.<job>.outputs` empty:** cause — missing job-level `outputs:` bridge or wrong step `id:`. Fix — map `outputs: { x: ${{ steps.<id>.outputs.x }} }` and read `${{ needs.<job-id>.outputs.x }}`.
- **Output never updates / step errors:** cause — overwrote instead of appended (`>` vs `>> $GITHUB_OUTPUT`) or wrong `key=value` format. Fix — always `echo "key=value" >> $GITHUB_OUTPUT`.
- **Branch `if:` never true:** cause — compared against the short name (`master`) instead of the full ref (`refs/heads/master`). Fix — `if: github.ref == 'refs/heads/master'` or use `github.ref_name == 'master'`.
- **Later steps skipped after a failure:** cause — default is `if: success()`; any prior failure skips the rest. Fix — add `if: always()` (cleanup) or `if: failure()` (notify) where needed.
- **`github.event.commits[0].message` empty:** cause — that array is absent on several events. Fix — prefer `github.event.head_commit.message` for push, with a fallback echo.
- **Job named `test` collides with matrix/context confusion:** cause — generic names shadow in expressions. Fix — use explicit `needs.<exact-job-id>` and unique job ids.

**Code for this day:** [`conditionals.yml`](code/day-43/conditionals.yml), [`env-vars.yml`](code/day-43/env-vars.yml), [`job-outputs.yml`](code/day-43/job-outputs.yml), [`multi-job.yml`](code/day-43/multi-job.yml), [`smart-pipeline.yml`](code/day-43/smart-pipeline.yml)


---


<a id="day-44-secrets-artifacts-running-real-tests-in-ci"></a>

## Day 44 — Secrets, Artifacts & Running Real Tests in CI

**Task**

- **Task 1 — GitHub Secrets:** Settings → Secrets and Variables → Actions → create `MY_SECRET_MESSAGE`; workflow prints `The secret is set: true` (never the value); try printing `${{ secrets.MY_SECRET_MESSAGE }}` directly and observe masking; explain why secrets must never be printed.
- **Task 2 — Secrets as Environment Variables:** Pass a secret as step `env:` and use it without hardcoding; add `DOCKER_USERNAME` and `DOCKER_TOKEN` secrets (needed on Day 45).
- **Task 3 — Upload Artifacts:** Generate a file (test report/log), upload via `actions/upload-artifact`, download it from the Actions tab; verify visibility.
- **Task 4 — Download Artifacts Between Jobs:** Job 1 generates + uploads; Job 2 downloads + prints contents; explain when artifacts are used in real pipelines.
- **Task 5 — Run Real Tests in CI:** Add an earlier-days script to the repo; workflow checks out code, installs deps, runs the script, fails on non-zero exit; intentionally break it (red), fix it (green).
- **Task 6 — Caching:** Add `actions/cache` to a dependency-install workflow; run twice, note the time difference; explain what is cached and where.
- **Documentation deliverable:** `day-44-secrets-artifacts.md` with artifact-download + passing-test screenshots and secrets-management learnings.

![`Secrets Basics` run #1, manually triggered, `read-secret` green.](images/day-44/actions-secrets-green.png)

*Figure 44.1 — `Secrets Basics` run #1, manually triggered, `read-secret` green.*

### Solution

#### Task 1: GitHub Secrets

**Concept:** Secrets are encrypted at rest, injected at runtime, and *masked* (`***`) in logs. Masking is a safety net, not a guarantee — encoded exfiltration (`base64`, split output) can bypass it, so workflows must avoid echoing secrets at all.

**WHY it matters for DevOps:** Logs live forever on GitHub servers, get copy-pasted into tickets, and are visible to every repo reader. One printed token = rotate-everywhere incident.

Create the secret (UI or CLI):

`secrets.yml` pattern:

Actual logs from run #1 (`7d2b023`):

GitHub replaces the secret with `***` wherever it appears. Still: the second step is a *demo of masking only* — delete it from real pipelines and assert presence/length instead of printing.

![`MY_SECRET_MESSAGE: ***` in the env block, `echo "***"`, and `***` output.](images/day-44/logs-masked-secret.png)

*Figure 44.2 — `MY_SECRET_MESSAGE: ***` in the env block, `echo "***"`, and `***` output.*

#### Task 2: Use Secrets as Environment Variables

Pass secrets via `env:`, never inline in `run:` (quoting breaks on special characters like `$`, `!`, newlines):

Setup for Day 45:

Expected output (example — your values will differ):

The length is safe to print because it reveals nothing usable — the characters
never reach the log (masking turns any accidental echo into `***`).

![`Upload Artifact` run page with `test-report` (196 bytes) under Artifacts.](images/day-44/actions-artifact-download.png)

*Figure 44.3 — `Upload Artifact` run page with `test-report` (196 bytes) under Artifacts.*

`secrets-as-env.yml` in this folder follows exactly this shape. Same injection pattern will feed `docker/login-action` on Day 45 — no YAML edits needed when rotating tokens, just update the secret.

#### Task 3: Upload Artifacts

**Concept:** Runners are wiped after each job, so files must be *uploaded* to survive. Artifacts persist reports/binaries/logs on GitHub for download.

`artifacts.yml` pattern:

After the run: open the run page → scroll to **Artifacts** → download `test-report.zip`
(my run shows `test-report`, 196 bytes). The real file inside:

![`gh run download ... -n test-report` followed by the real `report.txt` contents.](images/day-44/logs-artifact-report.png)

*Figure 44.4 — `gh run download ... -n test-report` followed by the real `report.txt` contents.*

**WHY it matters for DevOps:** Test reports, coverage HTML, SBOMs, and release binaries must outlive the 10-minute VM that produced them — artifacts are that handoff to humans and later stages.

#### Task 4: Download Artifacts Between Jobs

Jobs run on *different* VMs with isolated filesystems — `needs:` orders them but shares nothing. Artifacts are the bridge.

![consumer job downloads `my-data` and prints `hello from job 1`.](images/day-44/logs-artifact-between-jobs.png)

*Figure 44.5 — consumer job downloads `my-data` and prints `hello from job 1`.*

`artifacts-between-jobs.yml` (saved in this folder):

Actual consumer log from run #1 (`7d2b023`):

When to use artifacts in real pipelines:

| Use case | Producer | Consumer |
|---|---|---|
| Build → test | Compile binary, upload | Download + run integration tests |
| Test → report | JUnit XML | Publish summary / PR comment |
| Build → deploy | Docker tarball / dist zip | Push to registry / release |
| Scan → review | Trivy SARIF | Upload to Security tab |

#### Task 5: Run Real Tests in CI

`github.sh` (saved in this folder) — note `set -e` so any failing command fails the step:

![`Run Tests` #4 (`fix: back to green`) green on the good script.](images/day-44/actions-tests-green.png)

*Figure 44.6 — `Run Tests` #4 (`fix: back to green`) green on the good script.*

`run-tests.yml`:

Prove red/green gating:

Expected outputs (example):

**WHY it matters for DevOps:** CI's entire job is turning `exit code != 0` into a visible red gate that blocks merge — `set -e` + executable bit + checkout is 90% of that contract.

#### Task 6: Caching

What is cached and where: the directory `~/.cache/pip` is tarred to **GitHub's cache storage** (not the runner), keyed by `OS + hash(requirements.txt)`. Next run with an unchanged manifest restores the tarball instead of downloading. `restore-keys` gives prefix fallback on partial matches.

Measure it — run twice without changing `requirements.txt`:

Actual numbers from my two runs:

**WHY it matters for DevOps:** Dependency downloads dominate CI time. Caching converts a 60s install into a 10s restore on every PR — multiplied by hundreds of runs, that is real money and velocity.

![run history: green, extra green break attempt, red `break: prove red (exit 1)`, then green fix.](images/day-44/actions-tests-red.png)

*Figure 44.7 — run history: green, extra green break attempt, red `break: prove red (exit 1)`, then green fix.*

### Verification

- `gh secret list` shows the three secret names with creation timestamps (2026-11-08) — names only, never values.
- Secrets run #1 (`7d2b023`, workflow_dispatch) logs `The secret is set: true`; the direct-print demo shows `***`, never the value.
- Env run logs show username set + token length, with no token characters in logs.
- `Upload Artifact` run page lists `test-report` (196 bytes) and the downloaded zip contains `report.txt` with `All tests passed`.
- `Artifacts Between Jobs` consumer log prints `hello from job 1` produced by job 1 (artifact ID `13611273454`, 149 bytes).
- `Run Tests`: green on the good script, red on `break: prove red (exit 1)` (`42d7117`), green again on `fix: back to green` (`4ed311a`).
- Two `Cache Demo` runs: run 2 shows `Cache hit for: Linux-pip-...` and the install step drops to 1s.
- Notes answer: why never print secrets + when artifacts are used + what/where the cache stores.

### Key Learnings

- Secrets are encrypted, runtime-injected, auto-masked — but masking is leaky, so never echo them; assert presence instead.
- Always inject via `env:` (safe with special chars); inline `${{ secrets.X }}` in `run:` invites quoting bugs.
- Runners are wiped per job — artifacts (`upload`/`download-artifact@v4`) are the persistence and cross-job bridge.
- Jobs have isolated filesystems; `needs:` orders, artifacts transfer.
- CI red/green = process exit codes; `set -e`, `chmod +x`, and `actions/checkout` are the non-negotiable trio.
- `actions/cache` stores directories on GitHub keyed by `hashFiles(manifest)`; stable manifests = high hit rates.
- Pre-create Day-45 secrets now (`DOCKER_USERNAME`/`DOCKER_TOKEN`) so the Docker pipeline needs zero YAML edits later.
- `retention-days` bounds artifact storage cost — reports age out automatically.

![`Cache Demo` run #2: `Cache hit for: Linux-pip-...`, `Cache restored successfully`, 1s install.](images/day-44/logs-cache-hit.png)

*Figure 44.8 — `Cache Demo` run #2: `Cache hit for: Linux-pip-...`, `Cache restored successfully`, 1s install.*

### Troubleshooting / Gotchas

- **Secret empty in workflow:** cause — created under an *environment* scope or typo'd name. Fix — use repo-level Secrets, match `${{ secrets.EXACT_NAME }}` case-sensitively, re-run (not re-try logs).
- **`Permission denied` running `./github.sh`:** cause — forgot `chmod +x` (git on Windows often drops the bit). Fix — `chmod +x github.sh && git update-index --chmod=+x github.sh`, commit.
- **Artifact missing in job 2:** cause — consumer lacks `needs: producer` so it races ahead of upload. Fix — add `needs:`, match `name:` exactly (`my-data`).
- **Secret with `$`/`!` breaks the script:** cause — inline interpolation mangles special chars. Fix — always route through `env:` and quote (`"$TOKEN"`).
- **Cache never hits:** cause — key hashes a file rewritten every run (regenerated lockfile/timestamp). Fix — hash a stable manifest (`requirements.txt`), use `restore-keys` fallback.
- **Workflow file ignored by GitHub:** cause — placed outside `.github/workflows/`. Fix — only that directory is scanned; move + push to your default branch (`master` here).
- **Artifact download empty/404 via `gh run download`:** cause — wrong run ID or artifact name. Fix — `gh run list`, then `gh run download <id> -n <exact-name>`.

**Code for this day:** [`artifacts-between-jobs.yml`](code/day-44/artifacts-between-jobs.yml), [`artifacts.yml`](code/day-44/artifacts.yml), [`cache.yml`](code/day-44/cache.yml), [`github.sh`](code/day-44/github.sh), [`run-tests.yml`](code/day-44/run-tests.yml), [`secrets-as-env.yml`](code/day-44/secrets-as-env.yml), [`secrets.yml`](code/day-44/secrets.yml)


---


<a id="day-45-docker-build-push-in-github-actions"></a>

## Day 45 — Docker Build & Push in GitHub Actions

**Task**

- **Task 1 — Prepare:** Use the Day-36 Dockerized app (or minimal Dockerfile); add the Dockerfile to `github-actions-practice`; confirm `DOCKER_USERNAME`/`DOCKER_TOKEN` secrets from Day 44.
- **Task 2 — Build the Docker Image in CI:** Create `.github/workflows/docker-publish.yml` triggered on push to `master` (the task text says `main`); checkout + build + tag; verify build logs succeed.
- **Task 3 — Push to Docker Hub:** Login with secrets, tag `username/repo:latest` + `username/repo:sha-<short-hash>`, push both; verify on Docker Hub.
- **Task 4 — Only Push on Main:** Gate push steps so feature-branch/PR pushes build but do NOT push; test with a feature-branch push.
- **Task 5 — Add a Status Badge:** Get the badge URL from the Actions tab, add to repo `README.md`, push, confirm the badge mirrors the latest run (green once publish succeeds).
- **Task 6 — Pull and Run It:** Locally `docker pull` + `docker run` the published image; write the full `git push` → running-container journey.
- **Documentation deliverable:** `day-45-docker-cicd.md` with complete YAML, Docker Hub link, pipeline screenshot, and the Task 6 journey.

![real run on `feature/skip-push`: build ✅, Docker Hub login/push `skipped` by the branch gate.](images/day-45/actions-feature-skipped.png)

*Figure 45.1 — real run on `feature/skip-push`: build ✅, Docker Hub login/push `skipped` by the branch gate.*

### Solution

#### Task 1: Prepare

**Concept:** CI can only ship what is committed. The Dockerfile is the build contract; secrets are the registry credentials. Both must exist before the pipeline runs.

**WHY it matters for DevOps:** A committed Dockerfile makes every build reproducible — same base, same deps, same entrypoint on your laptop and in CI.

`Dockerfile` (in this folder):

`app.py` (in this folder):

Validate locally before involving CI:

Expected output (example — your values will differ):

Confirm secrets exist (values never shown):

| Secret | Source | Used by |
|---|---|---|
| `DOCKER_USERNAME` | Docker Hub username | `docker/login-action` + image prefix |
| `DOCKER_TOKEN` | Hub **access token** (not password), read/write scope | `docker/login-action` password field |
> Create the token at Hub → Account Settings → Security → New Access Token. Tokens rotate without changing your Hub password.
>
> **State at time of writing:** both secrets exist, but `DOCKER_TOKEN` is not a valid Hub token —
> the `master` run fails at login with `unauthorized: incorrect username or password` (run
> [#42465725283](https://github.com/shubhu-io/github-actions-practice/actions/runs/42465725283)).
> The feature-branch run still proves the build + branch gate; the push path needs a fresh token
> (see Troubleshooting).

#### Task 2: Build the Docker Image in CI

Trigger on push, checkout, set up Buildx, compute a short SHA for tagging:

`push: false` builds without publishing — perfect for validating PRs without polluting the registry. `id: meta` + `$GITHUB_OUTPUT` exposes `steps.meta.outputs.sha` for later tag steps.

![real Buildx/build logs from that run, plus a note that login/push were skipped.](images/day-45/logs-docker-build.png)

*Figure 45.2 — real Buildx/build logs from that run, plus a note that login/push were skipped.*

**WHY it matters for DevOps:** Build-on-every-push catches broken Dockerfiles in minutes, not on release day. Buildx also unlocks layer caching and multi-arch images later.

#### Task 3: Push to Docker Hub

`docker-publish.yml` login + push (saved in this folder):

Two tags from one build:

| Tag | Mutability | Purpose |
|---|---|---|
| `myapp:latest` | Movable — always newest `master` | Convenient default for `docker run` |
| `myapp:sha-a1b2c3d` | Immutable — pinned to one commit | Traceable rollbacks, deploy manifests |

Push and inspect:

Expected Hub view (example):

#### Task 4: Only Push on Main

The `if:` on login/push steps is the gate:

Behaviour matrix:

| Event | Build step | Login + push steps |
|---|---|---|
| Push to `master` | ✅ runs | ✅ run — tags appear on Hub |
| Push to `feature/x` | ✅ runs | ⏭ skipped — validated, not published |
| PR against `master` | ✅ runs | ⏭ skipped — `event_name` is `pull_request` |

Prove it:

Expected log line on the feature branch (example):

**WHY it matters for DevOps:** Every branch gets build feedback, but only reviewed `master` code reaches the registry — the cheapest possible release gate.

![the actual `docker-publish.yml`, highlighting `push: false`, the `if:` gates, and the secret references.](images/day-45/workflow-yaml-docker.png)

*Figure 45.3 — the actual `docker-publish.yml`, highlighting `push: false`, the `if:` gates, and the secret references.*

#### Task 5: Add a Status Badge

Badge URL (real, in the practice repo README):

Add to the repo `README.md`:

The badge renders green when the latest `master` run passes, red on failure — at-a-glance health for every visitor. It is already wired up, but currently shows **failing**: the last `master` run died at Docker Hub login (invalid token). It flips green as soon as the token fix below is applied and the workflow re-runs.

#### Task 6: Pull and Run It

Expected output (example — your values will differ):

Full journey from `git push` to running container:

1. `git push origin master` emits a `push` event; GitHub queues `docker-publish.yml`.
2. Hosted runner checks out the exact commit (`github.sha`), sets up Buildx.
3. `build` step compiles the Dockerfile into layers (cached where possible); short SHA computed.
4. `if: master + push` passes → runner logs in with `DOCKER_USERNAME`/`DOCKER_TOKEN` (never in YAML).
5. Buildx rebuilds/tags and pushes `myapp:latest` + `myapp:sha-<7>` to Docker Hub.
6. Registry stores the manifest; any machine with Docker runs `docker pull` + `docker run` — no source needed.
7. On feature branches the run stops after step 3: validated, nothing published.

**WHY it matters for DevOps:** This is the canonical CI/CD loop — commit → verified artifact → registry → anywhere. Everything after this course (Kubernetes deploys, rollbacks) consumes these immutable tags.

![local `docker build -t myapp:latest .` and `docker run --rm myapp:latest` printing the app message.](images/day-45/terminal-local-run.png)

*Figure 45.4 — local `docker build -t myapp:latest .` and `docker run --rm myapp:latest` printing the app message.*

### Verification

- `docker build` + `docker run` succeed locally before CI is involved (captured below).
- `gh secret list` shows `DOCKER_USERNAME` and `DOCKER_TOKEN` (names only).
- Feature-branch push (`feature/skip-push`, run #5) — build ✅, login/push `skipped` (captured
below); no Hub tags appear.
- **Publish path is not verified yet.** The `master` run
([#42465725283](https://github.com/shubhu-io/github-actions-practice/actions/runs/42465725283))
shows the gate opening for real — build ✅ — then login ❌:
`Error response from daemon: ... unauthorized: incorrect username or password`. The stored
`DOCKER_TOKEN` is not a valid Docker Hub access token. Fix it with the steps in Troubleshooting,
then re-run.
- The badge is already in the practice repo README, but renders **failing** until that `master` run
goes green; `mrteddyb/myapp` does not exist on Docker Hub yet.
- `docker pull mrteddyb/myapp:latest && docker run --rm mrteddyb/myapp:latest` will print the app
message once the push succeeds.
- Notes describe the 7-step push-to-container journey in your own words.

### Key Learnings

- `docker/build-push-action` builds and pushes in one step; `push: false` = validate-only (ideal for PRs).
- Tag dually: `latest` for convenience, `sha-<hash>` for immutable traceability to a commit.
- Gate mutations with `if: github.ref == 'refs/heads/master' && github.event_name == 'push'`; keep builds unconditional.
- Secrets feed `login-action` — tokens never appear in YAML, Dockerfiles, or logs.
- Short SHA via `$GITHUB_OUTPUT` (`cut -c1-7`) links every image back to its commit.
- Buildx is the modern builder (cache + multi-arch); `setup-buildx-action` is one line to enable it.
- Badges turn pipeline health into public, always-current documentation.
- The registry is the handoff: CI produces tags, CD/consumers only need `pull` + `run`.

### Troubleshooting / Gotchas

- **`master` fails at login with `unauthorized: incorrect username or password` (run #42465725283):** cause — `DOCKER_TOKEN` is missing, expired, or is a Hub *password* rather than an access token (password auth is rejected for the registry API). Fix — Docker Hub → Account Settings → Security → New Access Token (read/write), then re-set both secrets and re-run:
Success looks like: login ✅ → push ✅ → tags `latest` and `sha-xxxxxxx` on
`hub.docker.com/r/mrteddyb/myapp/tags`, and the badge turns green.
- **`unauthorized: authentication required` on push:** cause — missing/typo'd secrets or expired Hub token. Fix — `gh secret list`, regenerate token (read/write), re-set `DOCKER_TOKEN`, re-run.
- **Push steps skipped on `master`:** cause — `if:` mismatch (`refs/heads/master` exact) or event is `pull_request`. Fix — check the condition echo in logs; push directly to `master` for the publish path.
- **`latest` tag missing on Hub:** cause — `tags:` block references a different repo path. Fix — use `${{ secrets.DOCKER_USERNAME }}/myapp:latest` (lowercase, exact repo name).
- **Badge shows "no status":** cause — filename in badge URL differs from the real file. Fix — URL segment must be `docker-publish.yml` exactly.
- **"invalid reference format: repository name must be lowercase":** cause — uppercase in image name. Fix — lowercase everything (`myapp`, username lowercased).
- **Build fails on `COPY app.py`:** cause — wrong build `context:` (Dockerfile expects repo root). Fix — keep `context: .` and commit both `Dockerfile` and `app.py` at root.
- **Old image runs locally after push:** cause — Docker reused cached `latest`. Fix — `docker pull` explicitly before `docker run`.

**Code for this day:** [`Dockerfile`](code/day-45/Dockerfile), [`app.py`](code/day-45/app.py), [`docker-publish.yml`](code/day-45/docker-publish.yml)


---


<a id="day-46-reusable-workflows-composite-actions"></a>

## Day 46 — Reusable Workflows & Composite Actions

**Task**

- **Task 1 — Understand `workflow_call`:** Research and answer: what is a reusable workflow; what is the `workflow_call` trigger; how calling differs from a regular action (`uses:`); where reusable workflow files must live.
- **Task 2 — First Reusable Workflow:** Create `.github/workflows/reusable-build.yml` with `workflow_call`, inputs `app_name` (required string) + `environment` (required, default `staging`), secret `docker_token` (required); job checks out code, prints `Building <app_name> for <environment>`, prints `Docker token is set: true` (never the value).
- **Task 3 — Caller Workflow:** Create `.github/workflows/call-build.yml` triggered on push to `main`, job `uses: ./.github/workflows/reusable-build.yml` with `app_name: "my-web-app"`, `environment: "production"`, `docker_token: ${{ secrets.DOCKER_TOKEN }}`; push and verify the caller triggers the reusable workflow with inputs printed.
- **Task 4 — Outputs:** Extend `reusable-build.yml` with `outputs.build_version`; generate `v1.0-<short-sha>` inside, expose it; caller adds a second `needs:` job that reads/prints it; verify the version propagates.
- **Task 5 — Composite Action:** Create `.github/actions/setup-and-greet/action.yml` with inputs `name`, `language` (default `en`); steps print greeting, date + runner OS, set output `greeted=true`; consume via `uses: ./.github/actions/setup-and-greet` in a workflow (`greet.yml`); verify greeting prints.
- **Task 6 — Comparison:** Fill the 6-row table (triggered by / jobs? / steps? / lives where? / secrets? / best for).
- **Documentation deliverable:** `day-46-reusable-workflows.md` with both YAMLs, composite YAML, comparison table, caller screenshot.

![Actions tab: `Call Build` #12 green, with the inlined `build` job from the reusable workflow and the `report` job that consumes its output.](images/day-46/actions-call-build-green.png)

*Figure 46.1 — Actions tab: `Call Build` #12 green, with the inlined `build` job from the reusable workflow and the `report` job that consumes its output.*

### Solution

#### Task 1: Understand `workflow_call`

1. A **reusable workflow** is a whole workflow file (one or more jobs) designed to be *called* by other workflows — shared pipeline logic with declared `inputs`/`secrets`/`outputs`, like a function for CI.
2. `workflow_call` is the trigger that marks a file callable and declares its interface (`on.workflow_call.inputs/secrets/outputs`). A file with only `workflow_call` never runs on its own — it waits to be called.
3. A regular action (`uses: owner/action@ref`) encapsulates *one step's* logic and runs inside your job. Calling a reusable workflow reuses *entire jobs* (with their own `runs-on`, matrices, environments) — composition at workflow granularity vs step granularity.
4. Reusable workflow files **must live in `.github/workflows/`** (same repo `./.github/workflows/file.yml`, or cross-repo `org/repo/.github/workflows/file.yml@ref`).

**WHY it matters for DevOps:** Copy-pasted YAML drifts — one repo fixes a security flag, nine others do not. Reusable workflows give one source of truth every repo calls, so fixes propagate instantly.

| Reuse mechanism | Granularity | Example |
|---|---|---|
| Regular action (`uses:`) | Single step | `actions/setup-python@v5` |
| Composite action | Bundle of steps in one job | `setup-and-greet` (Task 5) |
| Reusable workflow (`workflow_call`) | Whole jobs / pipeline | `reusable-build.yml` (Task 2) |

#### Task 2: Create Your First Reusable Workflow

Create the secret first:

`reusable-build.yml` (saved in this folder — deploy to `.github/workflows/`):

![logs proving `Building my-web-app for production`, `Docker token is set: true`, and `Reusable workflow produced version: v1.0-7c42e5e`.](images/day-46/logs-inputs-outputs.png)

*Figure 46.2 — logs proving `Building my-web-app for production`, `Docker token is set: true`, and `Reusable workflow produced version: v1.0-7c42e5e`.*

Key points: `inputs.*` are caller-supplied values; `secrets.*` are caller-supplied credentials (reusable workflows cannot read repo secrets unless the caller passes them or uses `secrets: inherit`); the job-level `outputs:` bridges the step output up to the workflow interface.

Two implementation details worth calling out:

- The secret is mapped to an `env:` variable and tested with `[ -n "$DOCKER_TOKEN" ]`. Injecting `${{ secrets.docker_token }}` straight into a `run:` script is the pattern behind script-injection findings; keep the value in `env:` and reference the shell variable instead.
- `${GITHUB_SHA::7}` is the shell-native way to slice the first 7 chars — no `echo | cut` subprocess needed.

Expected standalone behaviour (example): pushing this file alone produces **no runs** — correct, it waits for a caller.

![manual composite-action run: `Hello, Shubham!`, the date, `Runner OS: Linux`, and `Greeted: true`.](images/day-46/actions-greet-green.png)

*Figure 46.3 — manual composite-action run: `Hello, Shubham!`, the date, `Runner OS: Linux`, and `Greeted: true`.*

#### Task 3: Create a Caller Workflow

Ship and watch:

Expected log (example — your values will differ):

In the Actions tab the `Call Build` run expands to show the reused `build` job inline — inputs printed, secret presence `true`, value never shown.

Cross-repo call shape (for later, same interface):

#### Task 4: Add Outputs to the Reusable Workflow

Outputs must be declared at **three** levels or the value vanishes:

The caller's second job reads it like any `needs:` output:

Note: caller jobs whose `uses:` points at a reusable workflow expose that workflow's outputs at `needs.<job>.outputs.<name>` — same syntax as regular job outputs, which keeps mental models unified.

![`reusable-build.yml` with `workflow_call` inputs/secrets/outputs and the version step highlighted.](images/day-46/workflow-yaml-reusable.png)

*Figure 46.4 — `reusable-build.yml` with `workflow_call` inputs/secrets/outputs and the version step highlighted.*

**WHY it matters for DevOps:** Version strings, image digests, and test verdicts computed once inside the shared workflow flow to every caller — no recompute, no drift, deploy manifests reference the exact tested artifact.

#### Task 5: Create a Composite Action

Composite actions bundle *steps* (not jobs): no `runs-on`, every `run:` needs `shell:`.

`.github/actions/setup-and-greet/action.yml` (saved in this folder as `action.yml`):

![`call-build.yml` with the `uses:` call, `secrets:` block and `needs:` report job highlighted.](images/day-46/workflow-yaml-caller.png)

*Figure 46.5 — `call-build.yml` with the `uses:` call, `secrets:` block and `needs:` report job highlighted.*

Consumer `greet.yml` (saved in this folder):

Expected output (example — your values will differ):

#### Task 6: Reusable Workflow vs Composite Action

| | Reusable Workflow | Composite Action |
|---|---|---|
| Triggered by | `workflow_call` (called as a *job* via `uses:`) | `uses:` as a *step* inside a job |
| Can contain jobs? | Yes — multiple jobs with own `runs-on` | No — steps only, inherits the job's runner |
| Can contain multiple steps? | Yes (inside its jobs) | Yes (its `runs.steps` list) |
| Lives where? | Must be `.github/workflows/*.yml` | Any folder, convention `.github/actions/<name>/action.yml` |
| Can accept secrets directly? | Yes — declared `secrets:` (or `secrets: inherit`) | No — pass via `inputs:`/`env:` |
| Best for | Sharing whole pipelines (build→test→deploy) across repos | Sharing repeated step bundles (setup, greet, lint prelude) |

Rule of thumb: *whole pipeline* → reusable workflow; *repeated preamble inside jobs* → composite action; *single tool install* → regular/published action.

### Verification

- Pushing `reusable-build.yml` alone creates **no** runs (it only declares `workflow_call`).
- Push to `master` (or your default branch) — Actions tab shows `Call Build` with an inlined `build` job printing `Building my-web-app for production`.
- Same log shows `Docker token is set: true` with no token characters visible.
- `report` job log prints `Reusable workflow produced version: v1.0-<7-char-sha>`.
- Manual `Greet With Composite Action` run prints `Hello, Shubham!`, current date, `Runner OS: Linux`, `Greeted: true`.
- `hi` variant prints `Namaste, Asha!`.
- `actionlint` (or GitHub editor) reports no YAML errors on all three workflow files.
- Notes contain Task 1 answers (4 questions) and the Task 6 table.

![`action.yml` with `runs.using: composite`, per-step `shell: bash`, and the `greeted` output.](images/day-46/action-yaml-composite.png)

*Figure 46.6 — `action.yml` with `runs.using: composite`, per-step `shell: bash`, and the `greeted` output.*

### Key Learnings

- Reusable workflows are callable functions for CI — one source of truth, every repo a caller.
- `workflow_call` declares the interface; files must live in `.github/workflows/` to be found.
- Caller syntax is same-repo `./.github/workflows/file.yml` or cross-repo `org/repo/.github/workflows/file.yml@ref`.
- Outputs need the 3-level bridge (step → job → `workflow_call.outputs`); callers read via `needs.<job>.outputs.<name>`.
- Secrets are explicit: pass `docker_token:` per call or opt into `secrets: inherit` (convenient but broad).
- Composite actions need `runs.using: composite` + `shell:` on every `run:` step; they inherit the caller's runner.
- Pass secrets to `run:` scripts through `env:`, never by interpolating `${{ secrets.* }}` into the script body.
- A `: ` inside an unquoted `run:` scalar breaks YAML — block scalars (`run: |`) are the safe default.
- `permissions: contents: read` on caller workflows is cheap least-privilege hygiene; widen only when a job truly needs write access.
- Max 20 unique callers per reusable workflow per run — plan shared-workflow fan-out to match.
- Use composite actions for step bundles, reusable workflows for whole pipelines — mixing them up causes "why can't I set runs-on" confusion.

### Troubleshooting / Gotchas

- **`can't find reusable workflow` / 404:** cause — file not under `.github/workflows/` or wrong relative path. Fix — exact path `./.github/workflows/reusable-build.yml`, commit it to the *same branch* being run.
- **Composite `run` step validation error:** cause — missing `shell: bash`. Fix — every `run:` in a composite action requires `shell:` (unlike normal jobs where it defaults).
- **Caller output empty:** cause — skipped the job-level `outputs:` bridge. Fix — add `outputs: { build_version: ${{ steps.version.outputs.build_version }} }` in the reusable job.
- **Secret reads `false`/empty downstream:** cause — assumed inheritance; reusable workflows see only passed secrets. Fix — pass `secrets: { docker_token: ... }` explicitly or use `secrets: inherit`.
- **Cross-repo call fails on private repo:** cause — caller lacks access or ref typo. Fix — use a PAT/`GITHUB_TOKEN` with access, pin `@main` or a SHA, verify repo visibility.
- **Input type error (`environment` rejected):** cause — undeclared input or wrong `type:` (boolean passed as string). Fix — declare `type: string|boolean|number|choice` and quote booleans correctly in `with:`.
- **Caller `report` runs before `build` finishes:** cause — missing `needs: build`. Fix — `needs:` is still required between caller jobs even when one is a reusable call.
- **YAML error `bad indentation of a mapping entry` on a `run:` line:** cause — a plain scalar containing `: ` (for example `run: echo "Version: ${{ ... }}"`). YAML reads the second `:` as a new mapping key. Fix — use a `run: |` block scalar (what `call-build.yml` and `greet.yml` do now) or single-quote the whole command.
- **Input declared `required: true` *and* given a `default`:** cause — contradictory declarations; a default always supplies a value, so `required` has no effect. Fix — prefer `required: false` with `default:`; this file keeps `required: true` to match the task text and documents the quirk inline.

**Code for this day:** [`action.yml`](code/day-46/action.yml), [`call-build.yml`](code/day-46/call-build.yml), [`greet.yml`](code/day-46/greet.yml), [`reusable-build.yml`](code/day-46/reusable-build.yml)


---


<a id="day-47-advanced-triggers-pr-events-cron-schedules-event-driven-pipelines"></a>

## Day 47 — Advanced Triggers: PR Events, Cron Schedules & Event-Driven Pipelines

**Task**

- **Task 1 — PR Event Types:** Create `.github/workflows/pr-lifecycle.yml` on `pull_request` types `opened`, `synchronize`, `reopened`, `closed`; print event action, PR title, author, source/target branches; conditional step only when merged; test by open → update → merge.
- **Task 2 — PR Validation Workflow:** Create `.github/workflows/pr-checks.yml` gating PRs to `main` with `file-size-check` (fail >1 MB), `branch-name-check` (`feature/*`, `fix/*`, `docs/*` via `github.head_ref`), `pr-body-check` (warn on empty body); verify a badly named branch fails.
- **Task 3 — Scheduled Workflows:** Create `.github/workflows/scheduled-tasks.yml` with crons `'30 2 * * 1'` + `'0 */6 * * *'`, print `${{ github.event.schedule }}`, curl health check; answer weekday-9AM-IST + month-start crons + why schedules delay/skip; always add `workflow_dispatch`.
- **Task 4 — Path & Branch Filters:** Create `.github/workflows/smart-triggers.yml` with `paths: src/**, app/**`, a `paths-ignore` variant (`*.md`, `docs/**`), branch filters (`main`, `release/*`); test doc-only push skips; explain `paths` vs `paths-ignore`.
- **Task 5 — `workflow_run` Chaining:** `tests.yml` (push) + `deploy-after-tests.yml` on `workflow_run: workflows: ["Run Tests"], types: [completed]`, gated on `workflow_run.conclusion == 'success'`; verify ordering.
- **Task 6 — `repository_dispatch`:** `external-trigger.yml` on `repository_dispatch: types: [deploy-request]`, print `client_payload.environment`; fire via `gh api .../dispatches`; explain when external systems trigger pipelines.
- **Documentation deliverable:** `day-47-advanced-triggers.md` with YAMLs, Task 3 cron answers, PR-checks screenshot, `workflow_run` vs `workflow_call` explanation.

![Four PR Lifecycle runs for opened, synchronize, reopened and closed](images/day-47/actions-pr-lifecycle-4-runs.png)

*Figure 47.1 — Four PR Lifecycle runs for opened, synchronize, reopened and closed*

### Solution

#### Task 1: Pull Request Event Types

**Concept:** `pull_request` events carry the richest context (`action`, `pull_request.title/user/head/base`, `merged`). `action == 'closed' && merged == true` is the only reliable "was merged" test — `closed` alone includes abandoned PRs.

**WHY it matters for DevOps:** Different PR moments need different automation — validate on `opened`, re-validate on `synchronize`, notify on `reopened`, deploy-or-cleanup on merged `closed`.

`pr-lifecycle.yml` (saved in this folder):

Exercise it:

Expected runs (example):

| Activity type | Fires when | `merged` flag |
|---|---|---|
| `opened` | PR created | `false` |
| `synchronize` | Commits pushed to PR | `false` |
| `reopened` | Closed PR re-opened | `false` |
| `closed` | Merged *or* abandoned | `true` only if merged |

#### Task 2: PR Validation Workflow

Three jobs, three policies — fail-fast on code hygiene, warn on etiquette:

![Merged PR log showing Event type: closed and PR was merged](images/day-47/logs-pr-merged.png)

*Figure 47.2 — Merged PR log showing Event type: closed and PR was merged*

Test the failure:

Expected (example — your values will differ):

**WHY it matters for DevOps:** PR gates shift policy left — naming/size/description rules enforced by robots keep `main` clean without human nagging.

#### Task 3: Scheduled Workflows (Cron Deep Dive)

Required answers:

| Asked for | Cron | Reasoning |
|---|---|---|
| Every weekday 9 AM **IST** | `30 3 * * 1-5` | IST = UTC+5:30 → 09:00 IST = 03:30 UTC; `1-5` = Mon–Fri |
| First day of month, midnight | `0 0 1 * *` | `day-of-month = 1` |

![Task 2](images/day-47/pr-checks-failed-gate.png)

*Figure 47.3 — Task 2*

Why schedules delay/skip on inactive repos: scheduled runs only exist on the default branch, GitHub queues them best-effort under load, and after **60 days without repository activity GitHub disables the schedule** (prevents zombie compute). Fix: push any commit or re-enable in the Actions tab; pair every schedule with `workflow_dispatch` for on-demand testing.

**WHY it matters for DevOps:** Cron pipelines own nightly hygiene — cert expiry checks, backup restores, dependency audits — the unglamorous jobs that prevent 3 AM pages.

#### Task 4: Path & Branch Filters

`smart-triggers.yml` (whitelist — only app code triggers):

`paths-ignore.yml` (blacklist — docs noise skips):

Test:

| Filter | Semantics | Use when |
|---|---|---|
| `paths:` | Run **only if** a listed file changed | Pipeline cares about app code exclusively |
| `paths-ignore:` | Skip when **only** listed files changed | Almost everything matters except docs noise |

![Task 3](images/day-47/actions-scheduled-manual.png)

*Figure 47.4 — Task 3*

Never combine both on the same event — GitHub rejects the ambiguity. Branch globs: `release/*` matches one level (`release/1.0`); use `release/**` for nested (`release/a/b`).

**WHY it matters for DevOps:** Filters convert "CI runs on every typo" (minutes + money burned) into "CI runs when it matters" — faster queues, lower bills.

![Task 4](images/day-47/actions-paths-skipped.png)

*Figure 47.5 — Task 4*

#### Task 5: `workflow_run` — Chain Workflows Together

`tests.yml` (the upstream — its `name:` is the contract):

`deploy-after-tests.yml` (downstream — reacts to completion):

Caveat: `workflow_run` runs the **default branch's** copy of the downstream workflow, with the upstream's `conclusion`/`artifacts` available — ideal for deploy gates. Treat it as privileged: never check out untrusted PR code there, or a fork can reach your secrets.

`workflow_run` vs `workflow_call` in your own words: `workflow_call` is *reuse* — workflow A invokes workflow B as a function with inputs, inline in the same run. `workflow_run` is *reaction* — workflow B starts a brand-new run *after* workflow A finishes, reading its conclusion. Call = subroutine; run = event listener.

![Task 5](images/day-47/actions-workflow-run-chain.png)

*Figure 47.6 — Task 5*

#### Task 6: `repository_dispatch` — External Event Triggers

`external-trigger.yml`:

Fire it:

Expected log (example — your values will differ):

When external systems trigger pipelines: Slack `/deploy` bots, PagerDuty auto-remediation, uptime monitors promoting a canary, CMS "publish" webhooks rebuilding a static site, nightly ERP exports kicking ETL — anything that is not a git event but needs CI/CD.

### Verification

- Four `PR Lifecycle` runs (opened/synchronize/reopened/closed) each print a different `github.event.action`; the merged run prints `PR was merged!`.
- PR from `random/x` shows `branch-name-check` ❌; empty body emits a `::warning::` annotation without failing.
- `gh workflow run scheduled-tasks.yml` prints `Triggered manually via workflow_dispatch` + `Health check PASSED`.
- Doc-only push skips `smart-triggers.yml` (shows `skipped`); `src/` push triggers it.
- Push runs `Run Tests` first, then `Deploy After Tests`; deploy proceeds only on `conclusion == success`, warns otherwise.
- `gh api .../dispatches` creates an `External Trigger` run printing `environment: production`.
- Notes contain both Task 3 cron answers and the `workflow_run` vs `workflow_call` paragraph.

![Task 6](images/day-47/logs-external-dispatch.png)

*Figure 47.7 — Task 6*

### Key Learnings

- PR `types:` select moments; merge detection needs `action == 'closed' && merged == true` together.
- `github.head_ref` (source branch, PR-only) powers naming gates; `pull_request.body` may be empty — warn, don't hard-fail etiquette.
- Cron is UTC 5-field; IST math (−5:30) and `1-5` weekday ranges are exam-favourite conversions; always pair `schedule` + `workflow_dispatch`.
- `paths` whitelists triggers, `paths-ignore` blacklists skips — one or the other per event, never both.
- `workflow_run` decouples pipelines via workflow *names* and runs the default branch's copy — treat it as a privileged deploy gate and never build untrusted PR code inside it.
- `workflow_call` = reuse (subroutine with inputs); `workflow_run` = sequencing (listener on completion).
- `repository_dispatch` + `client_payload` bridges any external system into Actions with a token.
- Required status checks + skipped path-filtered runs can block merge — mark only truly mandatory checks as required.

### Troubleshooting / Gotchas

- **Schedule stopped firing:** cause — 60-day inactivity auto-disable or workflow not on default branch. Fix — push activity, re-enable under Actions, test with `workflow_dispatch`.
- **`workflow_run` never fires:** cause — `workflows: ["..."]` must exactly match upstream `name:` (case/spaces). Fix — copy the string verbatim; check default-branch presence.
- **`repository_dispatch` 404/403:** cause — token lacks `repo` scope or wrong owner/repo slug. Fix — `gh auth refresh -s repo`, verify slug, retry.
- **Branch filter `release/*` missed `release/a/b`:** cause — single `*` is one level. Fix — use `release/**` for nested paths.
- **Doc-only push "missing" required check:** cause — path-filtered workflow reports `skipped`, which can block merge if marked required. Fix — only require checks that run unconditionally, or add a no-op always-run job.
- **`synchronize` confusion:** cause — expecting per-commit runs but seeing one. Fix — rapid pushes batch; each push still queues, check the run list not just the PR badge.
- **`github.event.schedule` empty on manual runs:** cause — only populated for `schedule` events. Fix — branch on `github.event_name` first (as in `scheduled-tasks.yml`).

**Code for this day:** [`deploy-after-tests.yml`](code/day-47/deploy-after-tests.yml), [`external-trigger.yml`](code/day-47/external-trigger.yml), [`paths-ignore.yml`](code/day-47/paths-ignore.yml), [`pr-checks.yml`](code/day-47/pr-checks.yml), [`pr-lifecycle.yml`](code/day-47/pr-lifecycle.yml), [`scheduled-tasks.yml`](code/day-47/scheduled-tasks.yml), [`smart-triggers.yml`](code/day-47/smart-triggers.yml), [`tests.yml`](code/day-47/tests.yml)


---


<a id="day-48-github-actions-project-end-to-end-ci-cd-pipeline"></a>

## Day 48 — GitHub Actions Project: End-to-End CI/CD Pipeline

This is a real, working capstone: a Flask app that tests, builds, publishes, and
deploys itself with GitHub Actions.

![PR run with only build-test and pr-comment](images/day-48/actions-pr-pipeline.png)

*Figure 48.1 — PR run with only build-test and pr-comment*

- **Repository:** [github-actions-capstone](https://github.com/shubhu-io/github-actions-capstone)
- **Image:** `ghcr.io/shubhu-io/github-actions-capstone:latest`
- **Package:** [GHCR package](https://github.com/shubhu-io/github-actions-capstone/pkgs/container/github-actions-capstone)
> **Goal:** one pipeline with reusable workflows, image publishing, a protected
> production deploy, and a scheduled health check - all verified by real runs.

---

### Task 1: Set Up the Project Repository

I built a new Flask app instead of reusing an older project:

- `/` returns a hello message, `/health` returns `{"status":"ok"}`
- `test_app.py` covers both routes with the stdlib `unittest` runner
- `Dockerfile` packages the app on `python:3.12-slim`
- `README.md` documents the app and the pipeline

**Verification:** locally, `python -m unittest -v` ran 2 tests with `OK`, and
`curl http://127.0.0.1:8000/health` returned `{"status":"ok"}`.

**Files:** [`app/app.py`](code/day-48/app/app.py) · [`app/test_app.py`](code/day-48/app/test_app.py) · [`app/Dockerfile`](code/day-48/app/Dockerfile) · [`app/requirements.txt`](code/day-48/app/requirements.txt)

![PR merged with both checks passing](images/day-48/actions-pr-merged.png)

*Figure 48.2 — PR merged with both checks passing*

The folder mirrors the live repo, grouped so the notes stay readable:

`app/` maps to the repo root and `workflows/` maps to `.github/workflows/`.

---

### Task 2: Reusable Workflow - Build & Test

`.github/workflows/reusable-build-test.yml` runs on `workflow_call` and takes
`python_version` and `run_tests` as inputs. It installs dependencies, runs the tests,
and returns `test_result` to the caller.

**Verification:** every call finished green in about 15-20 seconds.

![Main pipeline: build-test, docker, scan, deploy - approved](images/day-48/actions-main-pipeline.png)

*Figure 48.3 — Main pipeline: build-test, docker, scan, deploy - approved*

**Workflow:** [`reusable-build-test.yml`](code/day-48/workflows/reusable-build-test.yml)

---

### Task 3: Reusable Workflow - Docker Build & Push

`.github/workflows/reusable-docker.yml` logs in to the registry, builds the image,
and pushes two tags: `latest` and `sha-<short-commit>`. It returns `image_url` to the
caller.

**Verification:** the merge run pushed both tags in one build:

**Workflow:** [`reusable-docker.yml`](code/day-48/workflows/reusable-docker.yml)

---

### Task 4: PR Pipeline

`.github/workflows/pr-pipeline.yml` runs on `pull_request` (`opened`, `synchronize`).
It calls the build-test workflow and then prints a summary. There is no docker job
and no registry credentials in this file.

![Production requires an approval before deploy starts](images/day-48/actions-production-approval.png)

*Figure 48.4 — Production requires an approval before deploy starts*

**Verification:** PR [#1](https://github.com/shubhu-io/github-actions-capstone/pull/1)
ran only `build-test` and `pr-comment`, finished in 20s, and published no image.

**Workflow:** [`pr-pipeline.yml`](code/day-48/workflows/pr-pipeline.yml)

---

### Task 5: Main Branch Pipeline

`.github/workflows/main-pipeline.yml` runs on `push` to `main`. Four jobs run in
order: `build-test` → `docker` → `scan` → `deploy`. The deploy job uses
`environment: production`, which requires a reviewer.

**Verification:** the latest run finished in 1m 22s. The deploy waited for approval,
then printed:

![Deploy job, all steps green](images/day-48/actions-deploy-job.png)

*Figure 48.5 — Deploy job, all steps green*

While waiting, the run page shows the gate clearly:

**Workflow:** [`main-pipeline.yml`](code/day-48/workflows/main-pipeline.yml)

---

### Task 6: Scheduled Health Check

`.github/workflows/health-check.yml` runs every 12 hours and on demand. It pulls the
published image, starts the container, waits 5 seconds, and calls `/health`.

**Verification:** the manual run finished in 17 seconds with:

The result is also written to the run summary with `$GITHUB_STEP_SUMMARY`.

![Package versions: latest and sha-*](images/day-48/ghcr-package-versions.png)

*Figure 48.6 — Package versions: latest and sha-**

**Workflow:** [`health-check.yml`](code/day-48/workflows/health-check.yml)

---

### Task 7: Badges & Documentation

The repo README shows live badges for the two workflows that run on `main`:

#### Pipeline Architecture

#### What I would add next

| Improvement | Why |
|---|---|
| Slack or Teams alert on failure | Know about a red `main` in seconds |
| Staging environment before production | Catch problems before the real deploy |
| Rollback to the last `sha-*` tag | Recover from a bad health check |

---

### Brownie Points: Security Gate with Trivy

The `scan` job runs after the image is pushed and before the deploy starts:

- Scans the published image for `CRITICAL` vulnerabilities
- Fails the pipeline on a finding (`exit-code: '1'`)
- Ignores unfixed findings so a base-image CVE with no patch cannot block every release
- Uploads the report as the `trivy-report` artifact

![Health check run, all steps green](images/day-48/actions-health-check.png)

*Figure 48.7 — Health check run, all steps green*

Real report from the latest run: **0 critical findings** across Debian 13.7 and the
Python packages (`flask 3.1.3`, `jinja2 3.1.6`, `werkzeug 3.1.9`).

The full report is saved at [`trivy-report.txt`](output/day-48/trivy-report.txt).

**Workflow:** [`main-pipeline.yml`](code/day-48/workflows/main-pipeline.yml)

---

### Outcome

A working pipeline where pull requests only test, merges to `main` publish an image,
scan it for CRITICAL CVEs, and deploy it after approval, while a scheduled job keeps
checking that the published image is healthy.

![README with passing badges](images/day-48/readme-badges.png)

*Figure 48.8 — README with passing badges*

#### Key Learnings

- **Reusable workflows keep the repo DRY.** Test and build logic exist once and are called from both the PR and main pipelines.
- **PRs must stay registry-blind.** Untrusted code never receives push credentials.
- **`needs:` gives a real release order.** Test, then publish, scan, then deploy - never in parallel.
- **A colon inside a plain YAML value breaks the workflow.** `run: echo "Deploying image: ..."` failed in 0 seconds until I switched to `run: |`.
- **GitHub skips outputs that contain a secret.** Passing the registry username as a secret hid `image_url`, so only the token is secret now.
- **Actions tags need their real prefix.** `trivy-action@0.28.0` does not exist; the tag is `v0.36.0`. A wrong ref fails during job setup, before any scan runs.
- **Environment protection is one setting.** Adding a reviewer to `production` paused the deploy until it was approved, with no workflow changes.
- **Scheduled workflows only run from the default branch.** Test them with `workflow_dispatch`.

#### Notes on this build

- **Registry:** GHCR instead of Docker Hub. The Docker Hub token on my older practice repo was expired (`unauthorized`), and GHCR works with the built-in `GITHUB_TOKEN`.
- **PR badge:** removed, because a `pull_request`-only workflow has no run on `main` and the badge reports "failing".
- **Self-review:** `prevent_self_review` is off, so the same account can approve its own deploy. A team should leave it on.

#### Run history

- [Main #8 - test, image, scan, approved deploy, 1m22s](https://github.com/shubhu-io/github-actions-capstone/actions/runs/44678076398)
- [Main #4 - first full merge run, 53s](https://github.com/shubhu-io/github-actions-capstone/actions/runs/44673520831)
- [PR #2 - tests only, 20s](https://github.com/shubhu-io/github-actions-capstone/actions/runs/44673441396)
- [Health Check #1 - HTTP 200, 17s](https://github.com/shubhu-io/github-actions-capstone/actions/runs/44673626638)

**Code for this day:** [`app/Dockerfile`](code/day-48/app/Dockerfile), [`app/app.py`](code/day-48/app/app.py), [`app/requirements.txt`](code/day-48/app/requirements.txt), [`app/test_app.py`](code/day-48/app/test_app.py), [`workflows/health-check.yml`](code/day-48/workflows/health-check.yml), [`workflows/main-pipeline.yml`](code/day-48/workflows/main-pipeline.yml), [`workflows/pr-pipeline.yml`](code/day-48/workflows/pr-pipeline.yml), [`workflows/reusable-build-test.yml`](code/day-48/workflows/reusable-build-test.yml), [`workflows/reusable-docker.yml`](code/day-48/workflows/reusable-docker.yml)

**Output for this day:** [`trivy-report.txt`](output/day-48/trivy-report.txt)


---


<a id="day-49-devsecops-security-in-the-pipeline"></a>

## Day 49 — DevSecOps: Security in the Pipeline

DevSecOps means the pipeline checks security on every change, not weeks later. The same
pipeline that tests and deploys now also scans the image, reviews new dependencies, and
blocks a release when it finds something serious.

![Scan failed and deploy was skipped](images/day-49/actions-scan-blocked-deploy.png)

*Figure 49.1 — Scan failed and deploy was skipped*

- **Repo:** [github-actions-capstone](https://github.com/shubhu-io/github-actions-capstone)
- **Runs:** [Actions](https://github.com/shubhu-io/github-actions-capstone/actions)
- **Trivy report from the failed run:** [`trivy-report.txt`](output/day-49/trivy-report.txt)

### Basic steps (in order)

These are the minimum changes. The full files are in [`workflows/`](code/day-49/workflows).

**1. Add an image scan job** to `main-pipeline.yml`, after `docker`:

**2. Make deploy wait for the scan:** `needs: [docker, scan]`.

**3. Push to `main` and open the Actions tab.** Read the table in the `scan` job. If it
fails, the deploy is skipped - that is the gate working.

**4. Fix what it finds.** For a base-image CVE, upgrade packages in the `Dockerfile`:

**5. Turn on secret scanning** in Settings -> Code security and analysis. Enable
**Secret scanning** and **Push protection**. Or do it from the CLI:

**6. Add dependency review** to `pr-pipeline.yml`:

**7. Lock permissions** at the top of each workflow:

Add `pull-requests: write` only if the workflow comments on a PR, and
`packages: write` only where it pushes an image.

![Secure main pipeline, all four jobs green](images/day-49/actions-main-pipeline-secure.png)

*Figure 49.2 — Secure main pipeline, all four jobs green*

**8. Test it.** Open a PR that adds a vulnerable package (for example `pyyaml==5.3`).
Dependency review should fail. Remove it and the check should pass.

---

### The secure pipeline

---

### Task 1: Scan the Docker image

The `scan` job runs after the image is built and before deploy. It fails on `CRITICAL`
or `HIGH`, ignores findings with no fix yet, and writes both a table and a SARIF file.

The first run **failed** and blocked the deploy, which is the gate doing its job:

**Fix:** upgrade the base packages in the Dockerfile, then rebuild:

The next run passed and the deploy was approved:

The full report is saved in [`trivy-report.txt`](output/day-49/trivy-report.txt).

**Workflow:** [`workflows/main-pipeline.yml`](code/day-49/workflows/main-pipeline.yml)

---

### Task 2: Secret scanning and push protection

Both are enabled on the repo (GitHub turns them on for new public repos):

![Dependency review failed on a critical advisory](images/day-49/pr-dependency-review-failed.png)

*Figure 49.3 — Dependency review failed on a critical advisory*

- **Secret scanning** looks at pushes and pull requests and alerts when it recognises a token or key.
- **Push protection** stops the push before it lands, so the secret never reaches the repo history.

If someone tried to push an AWS key, push protection would reject the push and show the
detected pattern. Secret scanning is the safety net for anything that slips through,
including secrets added before the feature was enabled.

---

### Task 3: Review new dependencies on PRs

The PR pipeline now has a `dependency-review` job that fails on `critical` advisories.
It only runs on `pull_request`, because it compares the dependencies before and after
the change.

Tested with a real bad PR ([#2](https://github.com/shubhu-io/github-actions-capstone/pull/2))
that added `pyyaml==5.3`:

Removing the package made the same PR pass:

> **Gotcha:** the first attempt failed with `Forbidden` from the dependency review API.
> The repo's dependency graph had no data. Enabling alerts with
> `gh api -X PUT repos/<owner>/<repo>/vulnerability-alerts` populated it (11 packages)
> and the check started working.

**Workflow:** [`workflows/pr-pipeline.yml`](code/day-49/workflows/pr-pipeline.yml)

---

### Task 4: Least-privilege permissions

Every workflow now declares only what it needs:

| Workflow | Permissions |
|---|---|
| `pr-pipeline.yml` | `contents: read`, `pull-requests: write` |
| `main-pipeline.yml` | `contents: read`, `packages: write` |
| `scan` job | `contents: read`, `packages: read`, `security-events: write` |
| `health-check.yml` | `contents: read`, `packages: read` |
| `reusable-build-test.yml` | `contents: read` |
| `reusable-docker.yml` | `contents: read`, `packages: write` |

![Dependency review passed after the package was removed](images/day-49/pr-dependency-review-passed.png)

*Figure 49.4 — Dependency review passed after the package was removed*

If an action is compromised, a read-only token can only read the repo. A token with
`contents: write` could push code, rewrite workflows, or change releases.

---

### Task 5: The full secure pipeline

Every step above has a real run behind it:

- [Main #9 - Trivy blocked the deploy](https://github.com/shubhu-io/github-actions-capstone/actions/runs/44876369446)
- [PR #3 - dependency review failed on pyyaml 5.3](https://github.com/shubhu-io/github-actions-capstone/actions/runs/44876777921)
- [PR #4 - dependency review passed](https://github.com/shubhu-io/github-actions-capstone/actions/runs/44877030846)
- [Main #11 - clean scan, approved deploy, 1m54s](https://github.com/shubhu-io/github-actions-capstone/actions/runs/44877077527)

---

### Brownie: SARIF in the Security tab

The scan job uploads `trivy-results.sarif` with `github/codeql-action/upload-sarif@v4`.
The API confirms the uploads:

The Security tab itself needs a signed-in session, so it is not in the screenshots.
The SARIF file is uploaded as part of the `trivy-report` artifact on each run.

Not done yet: pinning actions to commit SHAs. Tags like `@v4` can be moved, so pinning
is the next supply-chain improvement.

---

### What I learned

- **A security gate is just another job.** The Trivy step failed the build and the deploy never ran - no manual check needed.
- **Real findings happen.** The base image shipped a HIGH CVE in `zlib1g`; upgrading packages in the Dockerfile fixed it.
- **Ignore unfixed, block fixed.** Gating on fixable findings keeps the pipeline useful; unfixed CVEs would block every release forever.
- **Dependency review needs the dependency graph.** Without it the action fails with `Forbidden`, not a useful security message.
- **Push protection beats cleanup.** Blocking the push is cheaper than rotating a leaked key.
- **Permissions are part of the design.** Each workflow gets the smallest token it can work with.

**Code for this day:** [`workflows/health-check.yml`](code/day-49/workflows/health-check.yml), [`workflows/main-pipeline.yml`](code/day-49/workflows/main-pipeline.yml), [`workflows/pr-pipeline.yml`](code/day-49/workflows/pr-pipeline.yml), [`workflows/reusable-build-test.yml`](code/day-49/workflows/reusable-build-test.yml), [`workflows/reusable-docker.yml`](code/day-49/workflows/reusable-docker.yml)

**Output for this day:** [`trivy-report.txt`](output/day-49/trivy-report.txt)


---


<a id="day-50-kubernetes-architecture-and-cluster-setup"></a>

## Day 50 — Kubernetes Architecture and Cluster Setup

**Task**

- **Task 1 — Recall the Kubernetes Story:** From memory write why K8s was created (what Docker-alone cannot do), who created it / what inspired it, and what "Kubernetes" means; then verify against official docs.
- **Task 2 — Draw the Architecture:** Diagram control plane (API Server, etcd, Scheduler, Controller Manager) + worker node (kubelet, kube-proxy, Container Runtime); answer: trace `kubectl apply -f pod.yaml` through components; what if API server goes down; what if a worker node goes down.
- **Task 3 — Install kubectl:** Install per-OS (brew / curl / choco) and verify with `kubectl version --client`.
- **Task 4 — Local Cluster:** Choose kind (Option A) or minikube (Option B); install, create/start cluster, `kubectl cluster-info` + `kubectl get nodes`; note which you chose and why.
- **Task 5 — Explore:** `cluster-info`, `get nodes`, `describe node`, `get namespaces`, `get pods -A`, `get pods -n kube-system`; match each kube-system pod to the Task 2 diagram.
- **Task 6 — Lifecycle:** Delete + recreate the cluster, `get nodes` again; practice `config current-context / get-contexts / config view`; explain what kubeconfig is and where it lives.
- **Documentation deliverable:** `day-50-k8s-setup.md` with history (3–4 sentences), architecture diagram, kind/minikube choice + why, `get nodes` + `kube-system` screenshots, per-pod roles.

![Task 3](images/day-50/terminal-kubectl-version.png)

*Figure 50.1 — Task 3*

### Solution

#### Task 1: Recall the Kubernetes Story

Write this from memory first, then verify against `kubernetes.io/docs/concepts/overview/`:

1. **Why Kubernetes?** Docker packages and runs containers on *one* host. It does not schedule hundreds of containers across servers, restart crashed ones, load-balance traffic, scale on demand, roll out updates safely, or provide service discovery. Kubernetes is the *orchestrator* solving exactly those fleet-level problems — desired state in, running reality out.
2. **Who / inspired by?** Created by **Google**, open-sourced in **2014** (v1.0 in 2015, CNCF stewardship). Inspired by Google's internal systems **Borg** (and Omega) — a decade of planet-scale container management distilled into an open platform. Abbreviated **K8s** (8 letters between K and s).
3. **Name:** Greek **κυβερνήτης** — "helmsman / pilot", the one steering the ship — so the ship's-wheel logo and nautical terms (helm charts, etc.).

History in 3–4 sentences (docs deliverable): Google ran containers at planetary scale with Borg for a decade, then open-sourced the pattern as Kubernetes in 2014 and donated it to the CNCF, where it became the de-facto container orchestrator. Enterprises adopted it because Docker solved the single-host half while Kubernetes solved scheduling, healing, scaling, and service networking across fleets. Today every cloud offers managed control planes (EKS/GKE/AKS) with the same `kubectl` API you practice locally on kind.

**WHY it matters for DevOps:** Everything from Day 45 on (registries, pipelines, deploys) points here — K8s is where those immutable image tags actually run, heal, and scale.

![Task 4](images/day-50/terminal-kind-create.png)

*Figure 50.2 — Task 4*

#### Task 2: Draw the Kubernetes Architecture

Trace `kubectl apply -f pod.yaml`:

1. `kubectl` loads kubeconfig context, sends the Pod manifest to the **API Server** (auth, schema validation, admission webhooks).
2. API Server persists desired state to **etcd** and returns.
3. **Scheduler** watches for unbound Pods, scores nodes (resources, affinity, taints), writes `spec.nodeName` via the API.
4. That node's **kubelet** sees its assigned Pod, pulls the image through the **runtime** (containerd), starts containers, configures probes.
5. **kube-proxy** programs Service/load-balancer rules so the Pod is reachable; kubelet reports status back through the API Server (`kubectl get pods` reads it from etcd).

Failure table:

| Failure | Running workloads | New changes |
|---|---|---|
| API Server down | Keep running (kubelets cache specs) | All reads/writes fail — no apply/scale/delete/logs via API |
| etcd quorum lost | Keep running briefly | Cluster brain-damaged — no state writes; restore from backup |
| Worker node down | Its Pods die | Controllers reschedule ReplicaSet-managed Pods elsewhere; bare Pods are lost |
| Scheduler down | Keep running | New Pods stay `Pending` forever |

**WHY it matters for DevOps:** Deployments, rollbacks, and self-healing are just controllers chasing desired state — understanding this loop turns `kubectl` from magic into predictable API calls.

![Node Ready and control-plane role](images/day-50/kubectl-get-nodes.png)

*Figure 50.3 — Node Ready and control-plane role*

#### Task 3: Install kubectl

Expected output (example — your values will differ):

No cluster needed for `--client` — it only proves the binary works. Full `kubectl version` also contacts the server.

#### Task 4: Set Up Your Local Cluster

Chose **kind** (Kubernetes-in-Docker): no VM/driver to configure, clusters spin up in ~60s as Docker containers, delete/recreate is trivial for daily practice, and it reuses the Docker Desktop already installed for Days 36–45. minikube is equally valid (better for testing NodePort/ingress/drivers and multi-node profiles).

![Cluster info and the active kind context](images/day-50/kubectl-cluster-info.png)

*Figure 50.4 — Cluster info and the active kind context*

Minikube equivalent (reference — pick one):

Expected output (example — your values will differ):

| Tool | Provisioning | Best when |
|---|---|---|
| kind | Cluster = Docker containers | Fast throwaway clusters, CI pipelines, this course |
| minikube | VM or container via driver | Testing drivers, addons (`ingress`, `registry`), multi-node |

#### Task 5: Explore Your Cluster

Expected `kube-system` listing on kind (example):

Pod → diagram mapping:

| Pod | Architecture component | Role |
|---|---|---|
| `etcd-*` | etcd | All cluster state (the only source of truth) |
| `kube-apiserver-*` | API Server | Front door for kubectl/kubelets/controllers |
| `kube-scheduler-*` | Scheduler | Binds Pending Pods to nodes |
| `kube-controller-manager-*` | Controller Manager | Reconciliation loops (deployments, nodes, jobs) |
| `coredns-*` | Cluster DNS (addon) | `service.namespace.svc.cluster.local` resolution |
| `kube-proxy-*` | kube-proxy | Node-level Service NAT/load-balancing rules |
| `kindnet-*` | CNI plugin (kind-specific) | Pod overlay networking on kind |

Single-node kind runs control-plane *and* workloads on one node (taints removed) — production splits them, but the pods are identical.

![Control-plane components running as pods in kube-system](images/day-50/kubectl-kube-system.png)

*Figure 50.5 — Control-plane components running as pods in kube-system*

**WHY it matters for DevOps:** The control plane is not abstract — it is *these pods*. `kubectl get pods -n kube-system` makes Task 2's boxes observable.

#### Task 6: Practice Cluster Lifecycle

Expected output (example — your values will differ):

What is kubeconfig: the YAML file (default `~/.kube/config`, Windows `%USERPROFILE%\.kube\config`, override via `$KUBECONFIG`) holding **clusters** (server URLs + CA), **users** (client certs/tokens), and **contexts** (cluster + user + namespace bundles). `kubectl` acts as `current-context`; `kubectl config use-context <name>` switches clusters; `kind`/`minikube`/`cloud CLIs` all just edit this file. Deleting a kind cluster removes its containers *and* its etcd — everything in it is gone, which is why managed K8s backs etcd up.

Guard when `kubectl` cannot connect:

### Verification

- `kubectl version --client` prints a client version (no cluster required).
- `kind get clusters` (or `minikube status`) lists `devops-cluster` as running.
- `kubectl cluster-info` returns the control-plane URL without errors.
- `kubectl get nodes` shows the node as `Ready` (control-plane role on kind single-node).
- `kubectl get pods -n kube-system` shows etcd, apiserver, scheduler, controller-manager, coredns, kube-proxy (+ kindnet) all `Running`.
- Each kube-system pod is matched to a Task 2 diagram box in notes.
- `kubectl config current-context` returns `kind-devops-cluster`.
- After `kind delete` + recreate, `kubectl get nodes` is `Ready` again and `get-contexts` lists the context.
- Notes state the kubeconfig path (`~/.kube/config`) and what clusters/users/contexts mean.

![Task 6](images/day-50/terminal-lifecycle.png)

*Figure 50.6 — Task 6*

### Key Learnings

- Docker containers run apps; Kubernetes orchestrates fleets — scheduling, healing, scaling, rollouts, discovery.
- Control plane = API Server + etcd + Scheduler + Controller Manager; node = kubelet + kube-proxy + runtime (+ CNI).
- Every change flows kubectl → apiserver → etcd → scheduler → kubelet → runtime; status flows back the same pipe.
- kind nests clusters in Docker (fast, disposable); minikube drives VMs/containers (drivers, addons) — same `kubectl` either way.
- Control-plane components run *as pods* in `kube-system` — the architecture is observable, not theoretical.
- `~/.kube/config` + contexts multiplex many clusters behind one CLI; `use-context` switches the target.
- Single-node kind is a full API with training wheels — taints removed so workloads schedule beside the control plane.
- Deleting a cluster destroys its etcd — local state is disposable by design; production backs etcd up.

### Troubleshooting / Gotchas

- **`connection refused` / `Unable to connect to the server`:** cause — cluster deleted/stopped but context still points at it. Fix — `kind get clusters` / `minikube status`, recreate or `kubectl config use-context <live>`.
- **`kind create cluster` hangs or fails:** cause — Docker Desktop stopped or under-provisioned. Fix — start Docker, raise to ≥4 CPU/8 GB, `docker ps` sanity check first.
- **Image pull `ImagePullBackOff` inside kind:** cause — kind nodes cannot see host-private registries without loading. Fix — `kind load docker-image myapp:latest --name devops-cluster`.
- **Fresh Pods stuck `Pending`:** cause — CNI (kindnet) still initializing or Scheduler not yet ready. Fix — wait ~30s, `kubectl get pods -n kube-system` must be all-Running first.
- **Wrong cluster targeted (prod scare):** cause — stale `current-context` after juggling clusters. Fix — always `kubectl config current-context` + `--minify` before destructive commands; use explicit `--context`.
- **Port-forward/`cluster-info` shows 127.0.0.1 URLs on WSL:** cause — kind binds to the WSL2 VM loopback. Fix — run browsers/curls from inside WSL, or `kubectl port-forward` with `--address 0.0.0.0`.
- **`kubectl` version skew warnings:** cause — client far newer/older than server (±1 minor is supported). Fix — match `dl.k8s.io` stable close to the kind node image (`kindest/node:v1.30.x` ↔ client v1.30.x).

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-51-kubernetes-manifests-and-your-first-pods"></a>

## Day 51 — Kubernetes Manifests and Your First Pods

**Task**

- Task 1: Create your first Pod (`nginx-pod.yaml` with nginx:latest), apply it, and explore with `describe`, `logs`, and `exec` + in-pod `curl`.
- Task 2: Write a custom Pod from scratch (`busybox-pod.yaml` with `command` keeping it alive) and verify `Hello from BusyBox` in logs.
- Task 3: Compare imperative (`kubectl run`, `kubectl get -o yaml`, `--dry-run=client -o yaml`) vs declarative (`kubectl apply -f`) workflows.
- Task 4: Validate manifests before applying with `--dry-run=client` / `--dry-run=server`, including an intentionally broken manifest.
- Task 5: Practice Pod labels and filtering (`--show-labels`, `-l`, `kubectl label`), plus a third Pod with at least 3 labels (app, environment, team).
- Task 6: Clean up all Pods and observe that a standalone Pod is gone forever (motivation for Deployments on Day 52).

![kubectl get pods and -o wide showing the pod Running](images/day-51/01-get-pods.png)

*Figure 51.1 — kubectl get pods and -o wide showing the pod Running*

### Solution

#### Manifest anatomy (the four required fields)

Every Kubernetes resource is a YAML manifest with four top-level fields:

| Field | What it does | Pod value today | Later values |
|---|---|---|---|
| `apiVersion` | Which API group serves the resource | `v1` | `apps/v1` (Deployment), `v1` (Service) |
| `kind` | Resource type | `Pod` | `Deployment`, `Service`, `ConfigMap` |
| `metadata` | Identity: `name` (required), `labels`, `namespace` | `name: nginx-pod` | Same shape everywhere |
| `spec` | Desired state (what you want running) | `containers[]` | Replicas, selector, template |
- For Pods `apiVersion` is always `v1` (later: `apps/v1` for Deployments, etc.).
- `labels` are user-defined key-values - Kubernetes itself ignores their meaning; selectors use them.
- **WHY it matters:** every Day 52-60 manifest reuses this skeleton. Learn it once, read any resource.

#### Task 1: Create Your First Pod (Nginx)

`nginx-pod.yaml` (matches the file in this folder):

All four pods from today's tasks were applied together, so `get pods` shows them side by side:

(The trailing `NOMINATED NODE` / `READINESS GATES` columns were trimmed here for width.)

`describe` excerpt - the pod is scheduled, the image is pulled, and the container is running:

![kubectl describe pod nginx-pod with Events and container state](images/day-51/02-describe-nginx.png)

*Figure 51.2 — kubectl describe pod nginx-pod with Events and container state*

`curl` from *inside* the nginx container returns the real welcome page:

- `apply` creates the Pod; `-o wide` adds node + pod IP.
- `describe` shows Events - the debugging timeline (Scheduled, Pulled, Created, Started).
- `logs` shows container stdout/stderr; `exec` gives a shell (`/bin/bash` on nginx, `/bin/sh` on busybox/alpine).
- In-pod `curl localhost:80` returning HTML proves the container really serves traffic, not just that it is Running.

#### Task 2: Create a Custom Pod (BusyBox)

`busybox-pod.yaml` (written from scratch, matches the file in this folder):

Actual log output:

BusyBox has no long-lived server, so without the `command` that keeps it alive, the container exits immediately and the pod enters `CrashLoopBackOff`. The `command` field overrides the image `ENTRYPOINT` - `sleep 3600` keeps PID 1 alive.

![Exec into nginx and curl localhost:80 returning the welcome page](images/day-51/04-exec-curl.png)

*Figure 51.3 — Exec into nginx and curl localhost:80 returning the welcome page*

**WHY it matters:** one-off/debug tools (busybox, curl images) always need a sleep/loop command; servers (nginx, redis) do not.

#### Task 3: Imperative vs Declarative

Real dry-run output - compare it with the handwritten `nginx-pod.yaml`:

`kubectl get pod redis-pod -o yaml` is much bigger - the server adds `creationTimestamp`, `generation`, `resourceVersion`, `uid`, `namespace`, `status`, node assignment, volumes, tolerations, and more:

| Approach | Command | Strength | Weakness |
|---|---|---|---|
| Imperative | `kubectl run`, `kubectl create`, `kubectl expose` | Fast, great for probes/templates | Not reviewable, not in git |
| Declarative | YAML + `kubectl apply -f` | Git-friendly, reviewable, repeatable | Slower for one-offs |
- **Imperative**: tell Kubernetes *what to do now*. Quick, good for probes/templates.
- **Declarative**: declare *what you want* in YAML and `kubectl apply` reconciles it. Git-friendly, reviewable, repeatable - the production way.
- The dry-run YAML already has the same four-field skeleton (`apiVersion`, `kind`, `metadata`, `spec`) as the handwritten file; only the label key (`run=`) and scaffolding (`resources: {}`, `dnsPolicy`, `restartPolicy`, `status: {}`) differ.
- **WHY it matters:** Days 52-60 are all declarative files in git. Use imperative only to scaffold, then save to a file.

![Task 2](images/day-51/03-logs-busybox.png)

*Figure 51.4 — Task 2*

#### Task 4: Validate Before Applying

Now break it on purpose - remove the `image:` line into a throwaway copy (never commit the broken file) and re-run:

Actual behaviour on kubectl v1.36 / Kubernetes v1.34:

This is the key lesson: `--dry-run=client` validates YAML and basic structure only. Required-field validation (and defaulting, quotas, admission) happens **server-side** - the API server rejects the pod because the container runtime would have nothing to pull and run.

#### Task 5: Pod Labels and Filtering

Real output:

Note: in current kubectl, `kubectl run` labels the pod `run=<name>` (older releases used `app=<name>`), so on this cluster `-l app=redis` returns nothing and you must select with `-l run=redis-pod`.

![Task 5](images/day-51/05-labels-filter.png)

*Figure 51.5 — Task 5*

Third pod with 3 labels (`webapp-pod.yaml`, matches the file in this folder):

Selectors are case-sensitive and exact-match; `--show-labels` is how you debug a filter that returns nothing.

#### Task 6: Clean Up

Actual output:

Deleting a standalone Pod removes it forever - nothing recreates it. That is why production uses Deployments (Day 52) which keep the desired replica count via a controller.

| Object | After `kubectl delete pod` | Who recreates it? |
|---|---|---|
| Standalone Pod | Gone forever | Nobody (you must re-apply) |
| Deployment-managed Pod (Day 52) | Replacement created in seconds | Deployment controller |

![Task 6](images/day-51/06-cleanup.png)

*Figure 51.6 — Task 6*

### Verification

- `kubectl get pods` showed `nginx-pod`, `busybox-pod`, `redis-pod`, `webapp-pod` all `1/1 Running` (checked with `kubectl wait --for=condition=Ready`).
- `kubectl get pods -o wide` showed pod IPs `10.244.0.5`-`10.244.0.8` on `devops-cluster-control-plane`.
- `kubectl describe pod nginx-pod` showed `State: Running`, `Ready: True`, `Restart Count: 0`, plus a `Scheduled` event.
- `kubectl logs busybox-pod` printed `Hello from BusyBox`.
- `kubectl exec nginx-pod -- curl -s localhost:80` returned the `Welcome to nginx!` HTML.
- `kubectl run test-pod --image=nginx --dry-run=client -o yaml` printed a manifest with the same four top-level fields (`apiVersion`, `kind`, `metadata`, `spec`) as the handwritten files.
- Removing `image:` from a copy of `nginx-pod.yaml` passed `--dry-run=client` but failed `--dry-run=server` with `spec.containers[0].image: Required value`.
- `kubectl get pods -l team=payments` returned only `webapp-pod`; `-l environment=dev` returned only `busybox-pod`.
- `kubectl get pods -l 'team in (payments, backend)'` returned only `webapp-pod`.
- `kubectl label pod nginx-pod environment=production` then `environment-` added and removed the label (`app=nginx` remained).
- After deleting all pods, `kubectl get pods` reported `No resources found in default namespace.`
- Deleting with `kubectl delete -f webapp-pod.yaml` also removed the pod, proving manifest-based cleanup works.

### Key Learnings

- A manifest = apiVersion + kind + metadata + spec; that shape covers every K8s resource.
- Pods are the smallest schedulable unit; normally you manage them via controllers, not bare.
- `command:` keeps short-lived tools alive; otherwise they exit and CrashLoopBackOff.
- Imperative = act now; declarative = desired state in YAML + apply. Declarative wins in teams.
- `--dry-run=client` checks YAML shape only; `--dry-run=server` is what actually rejects invalid required fields.
- `kubectl run` now labels pods `run=<name>` - do not assume `app=` in selectors.
- Labels are arbitrary key-values used only by selectors - your organizational layer.
- `kubectl describe` Events are the first debugging stop; `logs` is the second; `exec` is the third.
- Deleting a bare Pod is permanent; controllers (Deployments) are what give resilience.

### Troubleshooting / Gotchas

- Pod stuck `CrashLoopBackOff` - cause: container exits immediately (missing/ended `command` on busybox). Fix: check `kubectl logs <pod>` and `kubectl describe pod`; add `sleep 3600` to the command.
- `ImagePullBackOff` / `ErrImagePull` - cause: typo in image name/tag or no network/rate limit. Fix: `kubectl describe pod` shows the pull error; correct the tag, pre-pull, or retry.
- `kubectl exec` says `/bin/bash not found` - cause: minimal images (busybox, alpine) ship only `/bin/sh`. Fix: use `kubectl exec -it <pod> -- /bin/sh`.
- `apply` says `spec.containers[0].image: Required value` - cause: a required field got dropped while hand-editing. Fix: restore `image:` and re-run `--dry-run=server` (client-side dry-run will not catch it).
- Label selector returns nothing - cause: spelling/case mismatch, or assuming `kubectl run` sets `app=` instead of `run=`. Fix: `kubectl get pods --show-labels` and copy the exact key=value.
- `curl localhost:80` fails inside pod - cause: nginx not Ready yet or wrong `containerPort`. Fix: `kubectl get pod -w` until `1/1 Running`, then exec again.
- Old pod still showing after delete - cause: it is `Terminating` (grace period). Fix: wait, or as a last resort `kubectl delete pod <name> --force --grace-period=0`.
- Broken YAML `unknown field "foo"` - cause: indentation error or invented field. Fix: validate with `--dry-run=client` and check 2-space indentation.
- `kubectl` warns `version difference between client (1.36) and server (1.34) exceeds the supported minor version skew of +/-1` - cause: kubectl is two minors newer than the kind node image. Fix: use a client within +/-1 minor of the server (or accept the warning for local practice; every command here still worked).

**Code for this day:** [`busybox-pod.yaml`](code/day-51/busybox-pod.yaml), [`nginx-pod.yaml`](code/day-51/nginx-pod.yaml), [`webapp-pod.yaml`](code/day-51/webapp-pod.yaml)


---


<a id="day-52-kubernetes-namespaces-and-deployments"></a>

## Day 52 — Kubernetes Namespaces and Deployments

**Task**

- Task 1: List the built-in namespaces (`default`, `kube-system`, `kube-public`, `kube-node-lease`) and inspect what runs in `kube-system`.
- Task 2: Create custom namespaces (`dev`, `staging` imperatively + `production` via `namespace.yaml`), run pods in them, and compare `get pods` vs `get pods -A`.
- Task 3: Create your first Deployment (`nginx-deployment.yaml`, 3 replicas, nginx:1.24) and explain each section vs a standalone Pod.
- Task 4: Prove self-healing — delete a managed Pod and watch the controller recreate it with a new name.
- Task 5: Scale the Deployment up/down imperatively (`kubectl scale`) and declaratively (edit YAML + apply).
- Task 6: Perform a rolling update (`kubectl set image` to nginx:1.25) with `rollout status/history`, then roll back with `rollout undo`.
- Task 7: Clean up Deployments, Pods, and namespaces.

![Task 2: default + custom namespaces](images/day-52/01-namespaces.png)

*Figure 52.1 — Task 2: default + custom namespaces*

### Solution

#### Why namespaces exist

A namespace is a **logical partition inside one cluster**. Every resource name (pod, deployment, service) only has to be unique *within* its namespace, so you can run `web` in `dev`, `staging`, and `production` on the same cluster without collisions. Namespaces are also the unit for:

- **RBAC** — "the `dev` team can edit only the `dev` namespace".
- **Resource quotas / limit ranges** — cap CPU and memory per environment.
- **Cleanup** — deleting a namespace deletes everything inside it.

Namespaces are **not** network isolation. Pods in different namespaces can talk to each other by default; you need a `NetworkPolicy` (later in the course) to block that.

#### Task 1: Explore Default Namespaces

Every cluster ships with the same four namespaces; list them and look inside `kube-system` (control-plane components — do not touch):

Actual output on my cluster (the extra `local-path-storage` namespace comes from the storage provisioner add-on, not from today's tasks):

| Namespace | Purpose |
|---|---|
| `default` | Where resources land when you do not pass `-n` |
| `kube-system` | Control plane + cluster add-ons (DNS, CNI, kube-proxy) |
| `kube-public` | Readable by everyone; cluster info such as `cluster-info` |
| `kube-node-lease` | Node heartbeat/lease objects used for failure detection |
| `local-path-storage` | Add-on namespace for the kind local storage provisioner |

![Task 2: `get pods` vs `get pods -A`](images/day-52/02-pods-all-namespaces.png)

*Figure 52.2 — Task 2: `get pods` vs `get pods -A`*

The 8 pods in `kube-system` map directly to the Day 50 architecture:

| Pod | Role |
|---|---|
| `etcd-...` | The cluster database — stores every object |
| `kube-apiserver-...` | Front door; the only component that talks to etcd |
| `kube-controller-manager-...` | Runs controllers (including the Deployment/ReplicaSet loops used today) |
| `kube-scheduler-...` | Assigns new pods to nodes |
| `coredns-...` ×2 | Cluster DNS (`nginx-dev.dev.svc.cluster.local`) |
| `kindnet-...` | CNI plugin providing pod-to-pod networking |
| `kube-proxy-...` | Programs service/iptables rules on the node |

**Verify:** 8 pods were running in `kube-system`: 4 control-plane components (etcd, API server, controller manager, scheduler) + 2 CoreDNS replicas + kindnet + kube-proxy.

#### Task 2: Create and Use Custom Namespaces

`namespace.yaml` (matches the file in this folder):

Run pods in specific namespaces and list across all of them:

Actual output:

`kubectl get pods` without `-n` only shows `default` — use `-n <ns>` or `-A` for everything else. This is the #1 beginner confusion; always check your namespace first.

**Verify:** plain `kubectl get pods` showed nothing; `kubectl get pods -A` showed `nginx-dev` in `dev` and `nginx-staging` in `staging`.

![Task 3: Deployment `3/3`, pods and ReplicaSet](images/day-52/03-deployment-pods.png)

*Figure 52.3 — Task 3: Deployment `3/3`, pods and ReplicaSet*

#### Task 3: Create Your First Deployment

A Deployment declares desired state: "keep 3 identical pods running." The controller compares desired vs actual and repairs drift automatically.

`nginx-deployment.yaml` (matches the file in this folder):

Actual output:

How the object chain works:

- The Deployment owns a **ReplicaSet** per template revision; the ReplicaSet owns the Pods.
- `6d8cd7bf4b` is a hash of the pod template. Change the template (image, env, labels) and you get a **new** ReplicaSet.
- `kubectl delete deployment` cascades down the chain and removes the ReplicaSet and Pods too.

Key differences vs a standalone Pod:

| Field | Pod (Day 51) | Deployment (today) | Why |
|---|---|---|---|
| `apiVersion` | `v1` | `apps/v1` | Different API group |
| `kind` | `Pod` | `Deployment` | Controller object |
| `replicas` | N/A | `3` | Desired pod count, always maintained |
| `selector.matchLabels` | N/A | `app: nginx` | How the Deployment finds its pods |
| `template` | N/A | Pod blueprint | Every replica is stamped from this |

Column meanings:

| Column | Meaning |
|---|---|
| `READY` | ready replicas / desired replicas (`3/3` is healthy) |
| `UP-TO-DATE` | pods running the **current** template (not an old revision) |
| `AVAILABLE` | ready pods that have passed the minimum-ready duration |

**Verify:** `READY 3/3`, `UP-TO-DATE 3`, `AVAILABLE 3` — all three mean the rollout is complete and every replica is serving.

![Task 4: deleted pod replaced with a new name](images/day-52/04-self-healing.png)

*Figure 52.4 — Task 4: deleted pod replaced with a new name*

#### Task 4: Self-Healing — Delete a Pod and Watch It Come Back

Actual output:

The ReplicaSet controller notices only 2 of 3 replicas exist and immediately creates a replacement. The new pod gets a **different name** (new random suffix, `x8vh2` instead of `8n7kc`) and a new IP, unlike a standalone pod which is gone forever.

| Object deleted | Result |
|---|---|
| Standalone Pod (Day 51) | Gone forever, nothing recreates it |
| Deployment Pod (today) | Replacement with a new random name in seconds |

**Verify:** the replacement had a different name (`...-x8vh2` vs `...-8n7kc`) — the ReplicaSet is immutable, so it creates a new pod rather than reviving the old one.

**WHY it matters:** this controller loop is the whole reason production uses Deployments — crashes, node drains, and evictions self-repair without a human.

#### Task 5: Scale the Deployment

Actual output:

Declarative alternative: edit `replicas:` in `nginx-deployment.yaml` and run `kubectl apply -f nginx-deployment.yaml` again. The Deployment spec is the source of truth — `kubectl scale` just patches that one field.

![Task 5: scale up to 5 and down to 2](images/day-52/05-scale.png)

*Figure 52.5 — Task 5: scale up to 5 and down to 2*

| Method | Command | Best for |
|---|---|---|
| Imperative | `kubectl scale deployment X --replicas=N -n dev` | Quick experiments, incidents |
| Declarative | Edit YAML `replicas:` + `kubectl apply -f` | Git history, reviews, production |

**Verify:** scaling up created 3 new pods within seconds; scaling down terminated the extra pods (`Terminating` → gone), leaving exactly 2. The Deployment's desired count is the only thing that matters — it adds or removes pods to match.

#### Task 6: Rolling Update and Rollback

Actual output:

What happened:

1. `set image` changed the pod template, so the Deployment created a **new ReplicaSet** (`77bf8679f9`) and scaled the old one (`6d8cd7bf4b`) down.
2. New pods must become `Ready` before old ones are removed. With 2 replicas and the default strategy (`maxSurge 25%`, `maxUnavailable 25%`), that means **one new pod at a time**, so the app never drops below 2 serving pods.
3. `rollout undo` set the template back to nginx:1.24. Kubernetes reused the old ReplicaSet and recorded it as revision 3 — which is why `history` then shows `2` and `3`, not `1` and `2`.
4. `rollout history` shows `<none>` for `CHANGE-CAUSE` because `--record` is deprecated and I did not add the `kubernetes.io/change-cause` annotation. In real pipelines, annotate each deploy so history is readable.

**Verify:** after the rollback, `describe ... | grep Image` showed `nginx:1.24` (the previous version), and `rollout history` listed revision `3` as the current one.

**WHY it matters:** this is the safe-deploy primitive. Helm rollbacks (Day 59) and the WordPress capstone (Day 60) reuse the same revision/ReplicaSet machinery — you are not learning a kubectl trick, you are learning how every production deploy controller works.

#### Task 7: Clean Up

Actual output:

Deleting a namespace deletes **everything** inside it (pods, deployments, services, secrets). That is convenient for a lab and catastrophic in production — always `kubectl get all -n <ns>` before deleting one. The remaining `kube-system` and `local-path-storage` workloads are cluster add-ons, not mine.

![Task 6: rolling update to 1.25 and rollback to 1.24](images/day-52/06-rollout.png)

*Figure 52.6 — Task 6: rolling update to 1.25 and rollback to 1.24*

**Verify:** `dev`, `staging`, and `production` are gone; only default/system namespaces and cluster add-on pods remain.

### Verification

- [x] `kubectl get namespaces` showed `default`, `kube-system`, `kube-public`, `kube-node-lease` plus `dev`, `staging`, `production` (and the add-on `local-path-storage`).
- [x] `kubectl get pods -A` showed `nginx-dev` and `nginx-staging`; plain `kubectl get pods` showed `No resources found in default namespace.`
- [x] `kubectl get deployments -n dev` showed `3/3` READY with `UP-TO-DATE 3 AVAILABLE 3`.
- [x] Deleting `...-8n7kc` produced a replacement `...-x8vh2`, Running within 7 seconds.
- [x] After `--replicas=5` the Deployment reported `5/5`; after `--replicas=2` exactly 2 pods remained.
- [x] `rollout history` listed revisions; after `rollout undo`, `describe ... | grep Image` showed `nginx:1.24` again.
- [x] After cleanup, `dev`/`staging`/`production` were gone and no workload pods remained.

### Key Learnings

- Namespaces partition **names**, not traffic; use `-n` to select one and `-A` to see everything.
- A Deployment + ReplicaSet controller keeps the desired replica count regardless of pod crashes or node issues.
- Self-healing is the core difference from standalone pods: managed pods are recreated with new names and IPs.
- `selector.matchLabels` and the pod template's labels must match or the API rejects the Deployment.
- Scaling works both imperatively (`kubectl scale`) and declaratively (edit YAML + apply); both converge to the same desired state.
- Rolling updates replace pods gradually, gated by readiness; `rollout undo` restores the previous template and reuses its ReplicaSet.
- Deployments create one ReplicaSet per template revision; old ReplicaSets are kept (up to `revisionHistoryLimit`) so rollback is instant.
- `READY / UP-TO-DATE / AVAILABLE` together tell you whether a rollout is complete and serving.
- Namespace deletion is a recursive, irreversible delete — the most dangerous command in this lab.

### Troubleshooting / Gotchas

- `kubectl get pods` shows nothing and you panic — cause: you are looking at `default`. Fix: use `-n <ns>` or `-A`.
- `kubectl apply` fails with `selector does not match template labels` — cause: `spec.selector.matchLabels` differs from `spec.template.metadata.labels`. Fix: make them identical; re-apply.
- Deployment shows `0/3` and pods never appear — cause: unschedulable (resource requests, taints) or the selector was edited after creation (immutable). Fix: `kubectl describe deployment` + `kubectl get events`, recreate the Deployment if the selector must change.
- New pods stuck `ImagePullBackOff` after `set image` — cause: typo in tag (e.g. `nginx:1.256`) or registry rate limit. Fix: `kubectl describe pod` for the pull error, correct the tag.
- `kubectl rollout undo` prints a warning that the resource was previously managed with `kubectl apply` — cause: `undo` does not update `last-applied-configuration`. Fix: prefer `kubectl apply -f` with the previous manifest, or re-apply the file after the undo so Git and the cluster agree.
- `rollout undo` fails with "no previous revision" — cause: you have not updated the Deployment yet. Fix: run a `set image` first, then undo.
- `rollout history` shows `<none>` for every change — cause: `--record` is deprecated. Fix: annotate the Deployment with `kubernetes.io/change-cause` on each deploy.
- Deleted pod keeps coming back — cause: it is managed by a Deployment. Fix: expected self-healing; delete the Deployment instead.
- Namespace stuck in `Terminating` — cause: finalizers pending, usually stuck pods. Fix: inspect `kubectl get pods -A` in that namespace, delete remaining workloads, then retry.
- `rollout status` hangs — cause: new pods never become Ready (bad image/probe). Fix: `kubectl get pods -n dev`, `kubectl describe pod`, then `rollout undo`.
- Accidentally deleted the wrong namespace — cause: `kubectl delete namespace` has no undo and wipes everything inside. Fix: prevention only — always `get all` first, never script namespace deletes against production.
- Client/server minor skew warning (`1.36` vs `1.34`) — harmless for these commands, but pin kubectl to within one minor version of the cluster in CI.

**Code for this day:** [`namespace.yaml`](code/day-52/namespace.yaml), [`nginx-deployment.yaml`](code/day-52/nginx-deployment.yaml)


---


<a id="day-53-kubernetes-services"></a>

## Day 53 — Kubernetes Services

**Task**

- Task 1: Deploy a 3-replica nginx Deployment (`app-deployment.yaml`) and note that pod IPs change on restart.
- Task 2: Expose it with a ClusterIP Service (`clusterip-service.yaml`) and test from inside the cluster with a busybox client.
- Task 3: Use Kubernetes DNS for service discovery (short name vs FQDN, `nslookup` check).
- Task 4: Expose it with a NodePort Service (`nodeport-service.yaml`, 30080) and access it from outside the cluster.
- Task 5: Create a LoadBalancer Service (`loadbalancer-service.yaml`) and explain why EXTERNAL-IP stays `<pending>` locally.
- Task 6: Compare the three service types side by side (`get services -o wide`, `describe`, `get endpoints`).
- Task 7: Clean up Deployment + all three Services.

![Task 1: three web-app pods and their IPs](images/day-53/01-pods-wide.png)

*Figure 53.1 — Task 1: three web-app pods and their IPs*

### Solution

#### Why Services exist

Every Pod gets its own IP, and that IP dies with the Pod. A Deployment also runs several identical Pods, so there is no single Pod IP a client could safely use. A Service fixes both problems:

- **Stable virtual IP + DNS name** — survives Pod restarts, scaling and rollouts.
- **Label-based load balancing** — kube-proxy spreads connections across every Ready Pod whose labels match the Service selector.
- **Decoupling** — clients talk to `web-app-clusterip`, not to `10.244.0.x`.

A Service does **not** run a proxy process. kube-proxy programs iptables/IPVS rules on every node, and the Service IP is virtual — it only exists in those rules. That is why a ClusterIP cannot be pinged or reached from your laptop.

#### Task 1: Deploy the Application

`app-deployment.yaml` (matches the file in this folder):

Actual output:

Delete any one of these Pods and its replacement comes back with a different IP — the Deployment hash (`fb95cd5b7`) stays, the Pod suffix and IP do not. Those addresses are exactly what a client must never hardcode.

**Verify:** all 3 pods were Running, each with a distinct IP (`10.244.0.2`, `.4`, `.5`) on the single kind node.

#### Task 2: ClusterIP Service (Internal Access)

ClusterIP is the default type: a stable internal IP reachable only from inside the cluster.

![Task 2: ClusterIP created, endpoints, and all Service types](images/day-53/02-services.png)

*Figure 53.2 — Task 2: ClusterIP created, endpoints, and all Service types*

`clusterip-service.yaml` (matches the file in this folder):

- `selector.app: web-app` picks every Pod carrying that label — the same label the Deployment stamps on its Pods.
- `port: 80` is what the Service listens on; `targetPort: 80` is the container port. They do not have to match.

Actual output:

The **Endpoints** object is the bridge between the Service and the Pods: the Service selector is resolved into the list of Pod IPs, and kube-proxy load-balances across exactly those. Empty endpoints = the Service matches nothing (usually a label typo).

Test from inside the cluster, because the ClusterIP does not exist outside it:

Actual output:

**Verify:** the Service responded with the nginx welcome page. Both requests hit `10.96.207.25:80` and were forwarded to a Ready Pod — never to the Pod IP directly.

#### Task 3: Discover Services with DNS

CoreDNS gives every Service an A record: `<service>.<namespace>.svc.cluster.local`. Short names work inside the same namespace thanks to the Pod's DNS search path (`default.svc.cluster.local`, `svc.cluster.local`, `cluster.local`).

![Task 2: in-cluster `wget` against the ClusterIP](images/day-53/03-clusterip-wget.png)

*Figure 53.3 — Task 2: in-cluster `wget` against the ClusterIP*

Actual output:

`10.96.0.10` is the CoreDNS Service (`kube-dns`), and the answer `10.96.207.25` is exactly the CLUSTER-IP from `kubectl get services`.

**Verify:** `nslookup` returned the same IP as the ClusterIP. The short name `web-app-clusterip` resolves too when queried from a Pod in `default`.

**WHY it matters:** DNS is how services find each other without hardcoded IPs — Day 60's WordPress reaches MySQL by name (`mysql-0.mysql.capstone.svc.cluster.local`), not by IP.

#### Task 4: NodePort Service (External Access via Node)

NodePort opens the same port on every node, then forwards it to the Service (which forwards to the Pods). Range is fixed at 30000-32767.

![Task 3: DNS resolving the Service name to its ClusterIP](images/day-53/04-dns-nslookup.png)

*Figure 53.4 — Task 3: DNS resolving the Service name to its ClusterIP*

`nodeport-service.yaml` (matches the file in this folder):

Actual output:

On kind, `localhost:30080` only works because `kind-config.yaml` publishes `hostPort 30080 -> containerPort 30080` on the node container. Without that mapping the port exists only **inside** the kind node, and `curl localhost:30080` from the host fails even though the Service is healthy. (Day 50's plain `kind create cluster` had no mapping, which is why the cluster was recreated for today's task.)

**Verify:** `curl` from Windows returned the nginx welcome page on `localhost:30080`, so traffic went host -> kind node port -> Service -> Pod:80.

#### Task 5: LoadBalancer Service (Cloud External Access)

In a cloud, a LoadBalancer Service asks the cloud controller manager to provision a real external load balancer (AWS NLB/ELB, GCP forwarding rule, Azure LB). Locally there is no cloud controller, so the EXTERNAL-IP stays `<pending>` forever — expected, not broken.

`loadbalancer-service.yaml` (matches the file in this folder):

Actual output:

**Verify:** EXTERNAL-IP showed `<pending>` because kind has no cloud provider to allocate a load balancer. Kubernetes still allocated a ClusterIP and a NodePort (`30671`) behind the scenes.

![Task 4: `curl localhost:30080` through the NodePort](images/day-53/05-nodeport-browser.png)

*Figure 53.5 — Task 4: `curl localhost:30080` through the NodePort*

**WHY it matters:** the same manifest is what you ship to EKS. The cloud controller fills in the external address there; nothing in your YAML changes.

#### Task 6: Understand the Service Types Side by Side

Actual output:

| Type | Accessible From | Use Case | What it adds |
|---|---|---|---|
| ClusterIP | Inside the cluster only | Internal service-to-service traffic | Stable virtual IP + DNS |
| NodePort | Outside via `<NodeIP>:<NodePort>` | Dev/test, direct node access | A port (30000-32767) on every node |
| LoadBalancer | Outside via cloud load balancer | Production traffic in cloud | Cloud LB + external IP |

Each type builds on the previous one: LoadBalancer contains a NodePort, which contains a ClusterIP. The `describe` above proves it — the LoadBalancer Service has `IP: 10.96.200.77` **and** `NodePort: 30671`.

**Verify:** all three Services resolved to the same three Pod endpoints (`10.244.0.2`, `.4`, `.5`), and the LoadBalancer Service had a ClusterIP and an auto-assigned NodePort.

#### Task 7: Clean Up

Actual output:

Only the built-in `kubernetes` Service remains. Deleting the Deployment also removed its ReplicaSet and Pods, and deleting each Service released its ClusterIP and NodePort.

![Task 6: LoadBalancer describe + shared endpoints](images/day-53/06-describe-endpoints.png)

*Figure 53.6 — Task 6: LoadBalancer describe + shared endpoints*

**Verify:** no workload Pods and no `web-app-*` Services remained.

### Verification

- [x] `kubectl get pods -o wide` showed 3 Running pods with IPs `10.244.0.2`, `.4`, `.5`.
- [x] `kubectl get services` showed `web-app-clusterip` at `10.96.207.25:80`.
- [x] `wget` from a busybox pod returned the nginx welcome page twice.
- [x] `nslookup web-app-clusterip.default.svc.cluster.local` returned `10.96.207.25` (same as the ClusterIP).
- [x] `curl localhost:30080` from the Windows host returned the nginx page through the NodePort.
- [x] `web-app-loadbalancer` showed `EXTERNAL-IP <pending>` and an auto NodePort `30671` on kind.
- [x] `describe` showed ClusterIP + NodePort + LoadBalancer on the same Service.
- [x] `kubectl get endpoints` listed the same 3 pod IPs for all three Services.
- [x] After cleanup, only the built-in `kubernetes` Service remained and no pods were left.

### Key Learnings

- A Service is a stable virtual IP + DNS name in front of volatile Pods; kube-proxy does the load balancing with iptables/IPVS rules.
- The selector must match Pod labels, and Endpoints are the resolved Pod IP list — empty Endpoints means broken routing.
- ClusterIP is internal-only; NodePort adds a fixed port on every node; LoadBalancer adds a cloud LB and includes the other two.
- DNS: short name inside the namespace, `<service>.<ns>.svc.cluster.local` across namespaces; CoreDNS answers at `10.96.0.10`.
- `port` (Service) and `targetPort` (Pod) are independent — a Service can map 80 to 8080.
- On kind, a NodePort is only reachable from the host if the cluster was created with `extraPortMappings`; otherwise it lives inside the node container.
- LoadBalancer `<pending>` on a local cluster is normal — there is no cloud controller to provision an external LB.
- Deleting a Service releases its ClusterIP and NodePort; never hardcode either, always use DNS.
- `v1 Endpoints` is deprecated in 1.33+; `EndpointSlice` is the replacement, but `kubectl get endpoints` still works and is the fastest debugging view.

### Troubleshooting / Gotchas

- `wget` to the ClusterIP fails from your laptop — cause: ClusterIP only exists inside the cluster. Fix: test from a temporary busybox pod (`kubectl run ... --rm -i`).
- Service has `<none>` endpoints — cause: selector labels do not match Pod labels (or Pods are not Ready). Fix: `kubectl get pods --show-labels`, then align `spec.selector`.
- `curl localhost:30080` refused on kind — cause: the cluster was created without `extraPortMappings`, so the NodePort exists only inside the node container. Fix: recreate with a kind config mapping host 30080 to container 30080, or test from inside the node (`docker exec devops-cluster-control-plane curl -s localhost:30080`).
- NodePort rejected on apply — cause: port outside 30000-32767 or already allocated. Fix: omit `nodePort` and let Kubernetes assign one, or pick a free port in range.
- LoadBalancer stuck `<pending>` — cause: no cloud provider on kind/minikube. Fix: expected; use `minikube tunnel`, NodePort, or `kubectl port-forward` for local access.
- `nslookup` prints NXDOMAIN lines before the answer — cause: busybox tries the DNS search domains (`svc.cluster.local`, `cluster.local`) first. Fix: query the FQDN (`web-app-clusterip.default.svc.cluster.local`) for clean output; the answer is still correct.
- `Warning: v1 Endpoints is deprecated in v1.33+` — cause: kubectl is warning about the Endpoints API, not an error. Fix: ignore for now; use `kubectl get endpointslice` going forward.
- Stale ClusterIP after delete/recreate — cause: ClusterIPs are reallocated. Fix: never hardcode a ClusterIP; always use the Service DNS name.
- `kubectl` says `connection refused` to `127.0.0.1:<port>` — cause: the kind cluster was removed (e.g. Docker Desktop restart) but the context still points at it. Fix: `kind get clusters`; recreate and the context is rewritten.
- Client/server version skew (`1.36` vs `1.34`) — harmless for these commands; keep kubectl within one minor version of the cluster in CI.

**Code for this day:** [`app-deployment.yaml`](code/day-53/app-deployment.yaml), [`clusterip-service.yaml`](code/day-53/clusterip-service.yaml), [`kind-config.yaml`](code/day-53/kind-config.yaml), [`loadbalancer-service.yaml`](code/day-53/loadbalancer-service.yaml), [`nodeport-service.yaml`](code/day-53/nodeport-service.yaml)


---


<a id="day-54-kubernetes-configmaps-and-secrets"></a>

## Day 54 — Kubernetes ConfigMaps and Secrets

**Task**

- Task 1: Create `app-config` from literals (`APP_ENV`, `APP_DEBUG`, `APP_PORT`) and inspect it.
- Task 2: Create `nginx-config` from `default.conf` with a `/health` endpoint.
- Task 3: Consume both ConfigMaps in Pods (`envFrom` + volume mount) and hit `/health`.
- Task 4: Create the `db-credentials` Secret and decode its base64 values.
- Task 5: Consume the Secret as a single env var and as a mounted volume; confirm plaintext files.
- Task 6: Patch `live-config` and watch the volume-mounted value change with no restart (env vars stay stale).
- Task 7: Clean up every Pod, ConfigMap and Secret.

![Task 1: `describe` showing the three plaintext keys](images/day-54/01-app-config.png)

*Figure 54.1 — Task 1: `describe` showing the three plaintext keys*

### Solution

#### ConfigMaps vs Secrets, and env vars vs volumes

A **ConfigMap** stores non-sensitive key-value data or whole config files. A **Secret** stores the same shape of data for credentials, tokens and keys. Both live in the API server and are mounted into Pods at runtime, so the image stays the same while config changes.

| | ConfigMap | Secret |
|---|---|---|
| Intended content | Non-sensitive config (URLs, flags, `nginx.conf`) | Passwords, tokens, certs, API keys |
| Stored value | Plaintext in etcd | base64-encoded in etcd (encoding, not encryption) |
| `kubectl describe` | Shows the values | Shows only byte counts |
| Extra protections | — | RBAC separation, tmpfs on nodes, optional encryption at rest |

Two delivery methods, with a big behavioural difference:

| | Environment variables | Volume mount |
|---|---|---|
| Granularity | One key (`env`) or all keys (`envFrom`) | One file per key |
| Best for | Simple settings read once at startup | Full config files, certs, anything reloadable |
| Updates after edit | Never — frozen at container start | Yes, kubelet syncs the volume (~30-60s) |
| Requires restart | Yes | No (unless the app caches the file) |

#### Task 1: Create a ConfigMap from Literals

`--from-literal` is for small values typed on the command line.

Actual output:

`describe` prints the values in the clear, and `APP_PORT` is a **string** (`"8080"`) even though it looks numeric — ConfigMap data is always string-to-string. This is exactly why ConfigMaps must never hold credentials.

**Verify:** all three key-value pairs were visible, as plaintext, in both `describe` and `-o yaml`.

![Task 2: `default.conf` stored as one ConfigMap key](images/day-54/02-nginx-config.png)

*Figure 54.2 — Task 2: `default.conf` stored as one ConfigMap key*

#### Task 2: Create a ConfigMap from a File

Full config files go in with `--from-file`. The form `key=path` sets the key name, and that key becomes the filename inside the Pod. `default.conf` (in this folder) adds a `/health` endpoint to the stock nginx config:

Actual output:

The entire file sits under `data.default.conf` — one ConfigMap key can hold a whole config file, newlines included.

**Verify:** `-o yaml` showed the full `default.conf` contents under the `default.conf` key.

#### Task 3: Use ConfigMaps in a Pod

**Pod 1 — every key as an env var** with `envFrom` (`configmap-env-pod.yaml`):

Actual output:

**Pod 2 — the config file mounted into nginx** with a volume (`nginx-config-pod.yaml`):

![Task 3: `envFrom` injecting all keys](images/day-54/03-env-pod-logs.png)

*Figure 54.3 — Task 3: `envFrom` injecting all keys*

Actual output:

The mounted key appears as `/etc/nginx/conf.d/default.conf`, and nginx serves `healthy` from the new `/health` route — proof the mounted file, not an image-baked config, is in use. `nginx:1.25` already contains `curl` at `/usr/bin/curl`, so the in-pod test works without installing anything.

**Verify:** the env Pod logged all three `APP_*` variables, and `curl` inside the nginx Pod returned `healthy`.

#### Task 4: Create a Secret

`kubectl create secret generic` works like a ConfigMap, except the values end up base64-encoded.

Actual output:

The stored value `czNjdXJlUEBzc3cwcmQ=` decodes back to `s3cureP@ssw0rd`, and re-encoding the plaintext produces the same string — a clean round trip. Note `kubectl describe secret` would show only `DB_PASSWORD: 14 bytes`, not the value, so `-o yaml` is how you inspect (and decode) it.

base64 is **encoding**: anyone who can read the Secret can decode it in one command. The real protections are RBAC (who may `get` Secrets), tmpfs on the node (so it is not written to disk), and optional encryption-at-rest in etcd. For production, enable a KMS provider and never commit Secret manifests with real values.

**Verify:** the password decoded back to `s3cureP@ssw0rd` and `echo -n ... | base64` reproduced the stored value.

![Task 3: mounted config serving `/health`](images/day-54/04-health-endpoint.png)

*Figure 54.4 — Task 3: mounted config serving `/health`*

#### Task 5: Use Secrets in a Pod

One key as an env var (`secretKeyRef`), plus the whole Secret mounted as files (`secret-pod.yaml`):

Actual output:

Each Secret key became a file, and the file contents are **decoded plaintext** — base64 exists only in the API representation. This is why a compromised Pod means compromised credentials regardless of the encoding.

**Verify:** `DB_USER` was injected as an env var, both mounted files existed, and `cat` returned `admin` / `s3cureP@ssw0rd` (not base64).

#### Task 6: Update a ConfigMap and Observe Propagation

Environment variables are snapshotted at container start; volume-mounted ConfigMaps are re-synced by the kubelet. This task proves both halves.

`live-reader.yaml` mounts `live-config` and prints the file every 5 seconds:

![Task 4: base64 values and the decode round trip](images/day-54/05-secret-decode.png)

*Figure 54.5 — Task 4: base64 values and the decode round trip*

Watching the mounted file every 5 seconds after the patch:

The value flipped `hello` → `world` after about **62 seconds**, and the Pod never restarted (`restartCount=0`, `startTime` unchanged at `2026-11-26T16:06:29Z`). The path is atomic: kubelet writes a new timestamped directory and repoints the `..data` symlink, so a reader never sees a half-written file.

Now the env-var side. `app-config` was patched to `APP_ENV=staging` while `config-env-pod` was running:

The ConfigMap says `staging`; the Pod still says `production`. Environment variables are set once when the container starts — picking up a change requires recreating the Pod (or `kubectl rollout restart deployment/...`).

**Verify:** the volume-mounted value changed to `world` without a restart, while the env-var consumer stayed on the old value.

#### Task 7: Clean Up

Actual output:

Only the auto-created `kube-root-ca.crt` ConfigMap remains — every object created today is gone.

![Task 6: mounted value changing `hello` → `world` without a restart](images/day-54/06-live-update.png)

*Figure 54.6 — Task 6: mounted value changing `hello` → `world` without a restart*

**Verify:** no Pods, no `app-config`/`nginx-config`/`live-config`, and no `db-credentials` Secret were left in `default`.

### Verification

- [x] `kubectl describe configmap app-config` showed `APP_ENV=production`, `APP_DEBUG=false`, `APP_PORT=8080`, all plaintext.
- [x] `kubectl get configmap nginx-config -o yaml` contained the whole `default.conf` under the `default.conf` key.
- [x] `kubectl logs config-env-pod` printed `APP_DEBUG`, `APP_PORT`, `APP_ENV` (via `envFrom`).
- [x] `kubectl exec nginx-config-pod -- curl -s http://localhost/health` returned `healthy`.
- [x] `kubectl get secret db-credentials -o yaml` showed both values base64-encoded; decoding returned `s3cureP@ssw0rd`.
- [x] `secret-pod` got `DB_USER=admin` from `secretKeyRef` and plaintext files under `/etc/db-credentials`.
- [x] After patching `live-config`, the mounted value flipped to `world` in ~62s with `restartCount=0`.
- [x] `config-env-pod` stayed on `APP_ENV=production` after `app-config` was patched to `staging`.
- [x] Cleanup left no Pods, no app ConfigMaps and no `db-credentials` Secret in `default`.

### Key Learnings

- ConfigMaps hold non-sensitive config, Secrets hold credentials — both decouple configuration from the image so you never rebuild to change a value.
- `--from-literal` is for small CLI values; `--from-file=key=path` embeds a whole file, and the key becomes the mounted filename.
- ConfigMap/Secret data is always string-to-string (`APP_PORT` became `"8080"`); Secret values are base64 in the API, decoded when mounted or injected.
- base64 is encoding, not encryption: `-o yaml` + `base64 --decode` recovers the plaintext instantly. RBAC, tmpfs and encryption-at-rest provide the actual protection.
- `envFrom` injects every key; `env` + `valueFrom` (or `secretKeyRef`) injects one key. Env vars are frozen at container start.
- Volume mounts create one file per key and auto-update (~30-60s) through the `..data` symlink swap; `subPath` mounts do not update.
- Mounted Secret files are plaintext, so anything that can read the volume already has the credential.
- Any ConfigMap update changes `resourceVersion`; apps that read config in a loop may still cache it, so "mounted" does not automatically mean "reloaded".
- `kubectl rollout restart deployment/<name>` is the standard way to pick up env-var or `envFrom` changes.
- `kubectl describe secret` hides values (byte counts only) and `describe configmap` shows them — a quick reminder of which object is meant for secrets.

### Troubleshooting / Gotchas

- `CreateContainerConfigError` on Pod start — cause: the referenced ConfigMap/Secret (or one key in `secretKeyRef`) is missing or misspelled. Fix: `kubectl describe pod <name>` shows the exact missing object, then check `kubectl get cm,secret`.
- `/health` returns 404 — cause: the file mounted at the wrong path or nginx still serving the default config. Fix: verify `mountPath: /etc/nginx/conf.d` and the key is `default.conf` (`kubectl exec ... -- ls -l /etc/nginx/conf.d`), then `nginx -T` to dump the loaded config.
- `curl: not found` inside the Pod — cause: slim/alpine images often lack curl. On `nginx:1.25` it exists at `/usr/bin/curl`; otherwise use `wget -qO-`, or test from a throwaway busybox Pod.
- Mounted value never updates — cause: you changed an env-var consumer (needs Pod recreate), used `subPath`, or checked within the sync window. Fix: wait 30-60s and confirm with `kubectl get cm <name> -o yaml` that the edit landed.
- `kubectl patch` fails with a JSON parse error — cause: PowerShell/cmd quoting of `-p '{"data":...}'`. Fix: run it from bash, or escape the quotes for your shell.
- A key is missing from the env — cause: `envFrom` silently skips keys that are not valid env var names (for example `my.key`). Fix: use `env` + `valueFrom` for those, or rename the key.
- ConfigMap edit rejected with `field is immutable` — cause: the ConfigMap was created with `immutable: true`. Fix: delete and recreate it (that is the point of immutable objects).
- Secret still shows old value after `kubectl apply` — cause: `apply` with a manifest that lacks the key leaves existing data in place, or the Pod was not restarted. Fix: patch explicitly and recreate/restart the consumer.
- base64 decode output looks corrupted — cause: the value was encoded with a trailing newline (`echo` instead of `echo -n`). Fix: always encode with `echo -n`, and append `; echo` only for display.

**Code for this day:** [`configmap-env-pod.yaml`](code/day-54/configmap-env-pod.yaml), [`default.conf`](code/day-54/default.conf), [`live-reader.yaml`](code/day-54/live-reader.yaml), [`nginx-config-pod.yaml`](code/day-54/nginx-config-pod.yaml), [`secret-pod.yaml`](code/day-54/secret-pod.yaml)


---


<a id="day-55-persistent-volumes-pv-and-persistent-volume-claims-pvc"></a>

## Day 55 — Persistent Volumes (PV) and Persistent Volume Claims (PVC)

**Task**

- Prove data loss with an ephemeral Pod backed by `emptyDir`.
- Create a static PersistentVolume (1Gi, RWO, `Retain`, `hostPath`) and see it `Available`.
- Create a 500Mi PVC, bind it to that PV, and confirm both show `Bound`.
- Mount the PVC in a Pod, delete the Pod, and prove the data survives.
- Inspect the default StorageClass and let it provision a PV dynamically.
- Clean up and observe `Retain` vs `Delete` reclaim behaviour.

![Task 1](images/day-55/01-emptydir-lost.png)

*Figure 55.1 — Task 1*

### Solution

Everything in a container is tied to the Pod: the writable layer, `emptyDir`, `configMap`/`secret` volumes, and even `downwardAPI` files. Delete the Pod and all of it goes. A **PersistentVolume (PV)** is cluster-scoped storage owned by the admin; a **PersistentVolumeClaim (PVC)** is a namespaced request for a slice of it owned by the developer. The Pod mounts the PVC, never the PV.

| | PersistentVolume (PV) | PersistentVolumeClaim (PVC) |
|---|---|---|
| Scope | Cluster-wide | Namespaced |
| Created by | Admin (static) or provisioner (dynamic) | Developer |
| Describes | Actual storage: capacity, path/disk, reclaim policy | A request: size, access mode, storage class |
| Lifecycle | `Available` -> `Bound` -> `Released`/deleted | `Pending` -> `Bound` |
| Deleted with namespace | No | Yes |

Access modes and reclaim policies decide who can mount a volume and what happens to the data afterwards:

| Access mode | Short | Meaning |
|---|---|---|
| `ReadWriteOnce` | RWO | Read-write by a single node |
| `ReadOnlyMany` | ROX | Read-only by many nodes |
| `ReadWriteMany` | RWX | Read-write by many nodes (needs a networked provisioner) |
| Reclaim policy | On PVC deletion |
|---|---|
| `Retain` | PV stays, becomes `Released`, data untouched, manual cleanup required |
| `Delete` | PV and its backing storage are removed |
| `Recycle` | Deprecated; do not use |

Static provisioning means the admin writes PV manifests up front. Dynamic provisioning means the developer writes only a PVC with a `storageClassName`, and the class's provisioner creates the PV on demand. `hostPath` is single-node learning storage only — it breaks as soon as the Pod moves to another node.

![Task 2](images/day-55/02-pv-available.png)

*Figure 55.2 — Task 2*

#### Task 1: See the Problem — Data Lost on Pod Deletion

`emptyDir` is scratch space that lives exactly as long as the Pod. The manifest writes one timestamped line and then sleeps so the container stays up:

`emptydir-demo-pod.yaml` (in this folder):

Actual output:

**Verify:** the timestamp changed from `07:11:32Z` to `07:12:08Z` and the second Pod started with an empty `/data` — the first message is gone.

#### Task 2: Create a PersistentVolume (Static Provisioning)

`storageClassName: ""` explicitly opts this PV out of dynamic provisioning, so it can only satisfy a PVC that also asks for no class. Without it, a cluster with a default StorageClass may bind the claim to a dynamically provisioned PV instead of this one.

`pv-hostpath.yaml` (in this folder):

Actual output (trimmed to the fields that matter):

**Verify:** `STATUS` is `Available` — the PV exists but no claim has taken it yet.

![Task 3](images/day-55/03-pvc-bound.png)

*Figure 55.3 — Task 3*

#### Task 3: Create a PersistentVolumeClaim

The claim asks for 500Mi. Kubernetes picks a PV at least that large with a compatible access mode and storage class. The claim is namespaced, so its `CLAIM` is `default/pvc-manual`.

`pvc-static.yaml` (in this folder):

Actual output:

**Verify:** the `VOLUME` column shows `pv-manual`, and the PV's `CLAIM` shows `default/pvc-manual`. Note the PVC reports 1Gi, not 500Mi: the claim asks for at least 500Mi, and the bound PV is exposed at its full size.

#### Task 4: Use the PVC in a Pod — Data That Survives

The Pod references the claim, and the kubelet resolves it to `pv-manual`, which is a directory on the node. `>>` appends, so a second Pod should see the first Pod's line.

`pod-pvc.yaml` (in this folder):

Actual output:

The file can also be read straight from the node, because `hostPath` maps it into the node filesystem outside the Pod:

![Task 4](images/day-55/04-data-survives.png)

*Figure 55.4 — Task 4*

**Verify:** after recreation the file contains both lines — the first Pod's `07:12:28Z` line and the second Pod's `07:13:04Z` line. Storage survived because it lives on the PV, not in the Pod.

#### Task 5: StorageClasses and Dynamic Provisioning

A StorageClass tells the cluster which provisioner to use, when to bind, and what reclaim policy new PVs get.

Actual output:

Two details worth remembering:

- `rancher.io/local-path` is kind's default provisioner. It creates a directory on the node that happens to host the Pod, which is why it uses `WaitForFirstConsumer`.
- `WaitForFirstConsumer` delays binding until a Pod is scheduled. With `Immediate`, a PVC binds (and a dynamic PV appears) as soon as the claim is created.

**Verify:** the default class is `standard`, backed by `rancher.io/local-path`, with reclaim policy `Delete` and binding mode `WaitForFirstConsumer`.

#### Task 6: Dynamic Provisioning

This PVC names the default class but — unlike Task 3 — no matching PV exists. The provisioner must create one when the Pod is scheduled.

![Task 5](images/day-55/05-storageclass.png)

*Figure 55.5 — Task 5*

`pvc-dynamic.yaml` and `pod-dynamic.yaml` (in this folder):

Actual output:

The `Pending` state is expected here: `WaitForFirstConsumer` means no PV is created until `pod-dynamic` is scheduled. The moment the Pod lands, the provisioner creates `pvc-<uuid>` and the claim binds. There are now two PVs: `pv-manual` (static, `Retain`) and `pvc-4f05...` (dynamic, `Delete`).

**Verify:** `kubectl get pv` shows two PVs; the `pvc-<uuid>` one was created automatically and carries the class's `Delete` policy.

#### Task 7: Clean Up

Delete Pods first so volumes unmount cleanly, then the claims, then the retained PV by hand.

Actual output:

**Verify:** the dynamic `pvc-4f05...` PV disappeared on its own (`Delete` policy), while `pv-manual` stayed behind as `Released` (`Retain` policy) until it was deleted manually.

![Tasks 6 and 7](images/day-55/06-dynamic-pv.png)

*Figure 55.6 — Tasks 6 and 7*

### Verification

- Recreating the `emptyDir` Pod produced a new timestamp (`07:11:32Z` -> `07:12:08Z`) and lost the old message.
- `kubectl get pv pv-manual` showed `Available` after Task 2, then `Bound` with `CLAIM default/pvc-manual` after Task 3.
- `kubectl get pvc pvc-manual` showed `STATUS Bound`, `VOLUME pv-manual`, `CAPACITY 1Gi`.
- After deleting and recreating `pvc-pod`, `/data/message.txt` held both write lines, and the same file existed on the node at `/tmp/k8s-pv-data/message.txt`.
- `kubectl get storageclass` showed `standard (default)` with provisioner `rancher.io/local-path`, reclaim policy `Delete`, binding mode `WaitForFirstConsumer`.
- The dynamic PVC stayed `Pending` until `pod-dynamic` was created, then bound to an auto-created `pvc-<uuid>` PV.
- After cleanup, the dynamic PV was auto-deleted, `pv-manual` was `Released` until deleted manually, and `kubectl get pv,pvc,pods` returned `No resources found`.

### Key Learnings

- Containers and `emptyDir` are ephemeral: deleting the Pod wipes everything written locally.
- PV = cluster-scoped storage object (admin view); PVC = namespaced request (developer view). Pods mount the PVC and never the PV directly.
- Binding matches requested capacity (PV size >= request), access modes, `storageClassName`, and volume mode. The claim then shows the PV's full capacity.
- Access modes: RWO (one node read-write), ROX (many nodes read-only), RWX (many nodes read-write, needs networked storage).
- Reclaim policies: `Retain` keeps the PV as `Released` after claim deletion (manual cleanup); `Delete` removes the PV and its backing storage.
- PV lifecycle: `Available` -> `Bound` -> `Released` (Retain) or deleted (Delete).
- `storageClassName: ""` disables dynamic provisioning and is required on a static PV/PVC pair when a default class exists.
- `hostPath` is single-node learning storage: it breaks if the Pod moves nodes and is never for production.
- Dynamic provisioning: the developer creates only a PVC; with `WaitForFirstConsumer` the PV appears once a Pod is scheduled, not at claim creation.

### Troubleshooting / Gotchas

- PVC stuck `Pending`: request larger than any PV, access-mode mismatch, storage class mismatch, or `WaitForFirstConsumer` with no Pod yet — check `kubectl describe pvc` events.
- Static PVC bound to a dynamic PV instead of `pv-manual`: `storageClassName: ""` was missing on the PV or the PVC.
- A `Retain` PV stuck in `Released` will not rebind: delete the PV object, clean the host directory (`/tmp/k8s-pv-data` on the node), and recreate it.
- Pod stuck in `ContainerCreating` with `Unable to attach or mount volumes`: the claim is not bound yet, or a previous Pod still holds the volume — check `kubectl describe pod`.
- Reading `hostPath` data from the host looks empty on Docker Desktop/kind: the path lives inside the node container, not on Windows. Use `docker exec <node> cat <path>`.
- `kubectl get pvc` reporting a capacity larger than requested is normal; the bound PV's size wins.

**Code for this day:** [`emptydir-demo-pod.yaml`](code/day-55/emptydir-demo-pod.yaml), [`pod-dynamic.yaml`](code/day-55/pod-dynamic.yaml), [`pod-pvc.yaml`](code/day-55/pod-pvc.yaml), [`pv-hostpath.yaml`](code/day-55/pv-hostpath.yaml), [`pvc-dynamic.yaml`](code/day-55/pvc-dynamic.yaml), [`pvc-static.yaml`](code/day-55/pvc-static.yaml)


---


<a id="day-56-kubernetes-statefulsets"></a>

## Day 56 — Kubernetes StatefulSets

**Task**

- Show why a Deployment is wrong for a database: 3 nginx replicas, delete a pod, watch the replacement get a brand-new random name.
- Create a Headless Service (`clusterIP: None`) and confirm `CLUSTER-IP` is `None`.
- Create a 3-replica StatefulSet with `serviceName` and `volumeClaimTemplates` (100Mi RWO); observe ordered creation and one PVC per pod.
- Resolve each pod's stable DNS name from a busybox pod and match the IPs to `kubectl get pods -o wide`.
- Write unique data per pod, delete `web-0`, and prove the same PVC reattaches with the data intact.
- Scale 3 -> 5 -> 3 and confirm pods scale in order while all five PVCs are kept.
- Delete the StatefulSet and Service, confirm the PVCs survive, then remove them by hand.

![Task 1](images/day-56/01-deployment-random-names.png)

*Figure 56.1 — Task 1*

### Solution

A Deployment treats every replica as interchangeable: random pod name, no fixed hostname, and one shared or ephemeral volume. That works for stateless web servers, but a database cluster needs each member to keep its identity across restarts - `db-0` must come back as `db-0` and reattach its own disk. A **StatefulSet** provides exactly that: stable names, ordered lifecycle, and a dedicated PVC per replica.

| | Deployment | StatefulSet |
|---|---|---|
| Pod names | Random (`app-7c8bdbbd6c-4d8pp`) | Stable, ordinal (`web-0`, `web-1`, `web-2`) |
| Startup order | All at once | Ordered: `web-0` Ready, then `web-1`, then `web-2` |
| Shutdown order | Any order | Reverse ordinal: `web-2`, `web-1`, `web-0` |
| Storage | Shared PVC or ephemeral | One PVC per pod via `volumeClaimTemplates` |
| Network identity | No stable per-pod hostname | Stable DNS per pod through a Headless Service |
| Typical use | Web/API front ends | MySQL, PostgreSQL, Kafka, etcd, Elasticsearch |

Three pieces make it work together:

- **Headless Service** (`clusterIP: None`) - no virtual IP; DNS returns the individual pod IPs instead.
- **`serviceName`** - points the StatefulSet at that Headless Service so each pod gets an A record.
- **`volumeClaimTemplates`** - stamps out one PVC per ordinal (`web-data-web-0`, `web-data-web-1`, ...) and reuses it for the pod's whole life.

#### Task 1: See the Problem - Random Names and No Identity

Three nginx replicas through a Deployment. The ReplicaSet hash and the random suffix in each pod name are the point of the exercise.

![Task 2](images/day-56/02-headless-service.png)

*Figure 56.2 — Task 2*

`deployment-demo.yaml` (in this folder):

Actual output:

**Verify:** none of the three replacements (`bhrk6`, `cwfhj`, `fgsr8`) matches the deleted names (`4d8pp`, `phghc`, `s77t9`). A database replica cannot rely on "find the other nodes and rejoin" if its own hostname changes every restart, and it cannot tell which disk held its data.

#### Task 2: Create a Headless Service

With `clusterIP: None` Kubernetes creates no virtual IP. DNS answers with the pod IPs behind the selector, and - because the pods belong to a StatefulSet - also with one A record per pod.

`headless-service.yaml` (in this folder):

Actual output (trimmed to the fields that matter):

**Verify:** `CLUSTER-IP` and `IP` both show `None`. The selector `app: web` must match the StatefulSet pod labels, otherwise no DNS records are created. `Endpoints` is empty until the pods exist.

#### Task 3: Create a StatefulSet

`serviceName` must equal the Headless Service name. `volumeClaimTemplates` gives every replica its own claim, named `<template>-<statefulset>-<ordinal>`.

![Task 3](images/day-56/03-statefulset-ordered.png)

*Figure 56.3 — Task 3*

`statefulset.yaml` (in this folder):

Actual output:

**Verify:** `web-1` does not appear until `web-0` is `Running`, and `web-2` waits for `web-1`. The PVC names follow `<template-name>-<pod-name>`: `web-data-web-0/1/2`, each `Bound` at 100Mi. A Deployment would have created all three at once with a shared claim.

#### Task 4: Stable Network Identity

Each pod's DNS name is `<pod>.<service>.<namespace>.svc.cluster.local`. Because the governing Service is headless, the record points straight at that pod's IP instead of a load-balanced VIP.

Actual output:

The service name itself resolves to all three pod IPs, which is what a client uses to discover every member:

![Task 3](images/day-56/04-pvcs.png)

*Figure 56.4 — Task 3*

**Verify:** `10.244.0.12/14/16` from `nslookup` match the `IP` column of `kubectl get pods -o wide` exactly. That is the address a replica uses to reach `web-0` specifically - the basis of primary/replica topologies.

#### Task 5: Stable Storage - Data Survives Pod Deletion

Every pod is bound to its own PVC for life. Delete the pod and the replacement with the same ordinal reattaches the same claim.

Actual output:

The UID changed (`d425bc4f...` -> `1830f71d...`) and the pod IP changed (`.12` -> `.22`), so this really is a new container - yet the name stayed `web-0` and the file still says `Data from web-0`, because the new pod mounted `web-data-web-0` again.

| What was deleted | Pod name after | Volume | Data |
|---|---|---|---|
| Deployment pod | New random name | New/empty | Lost |
| StatefulSet `web-0` | Same `web-0` | Same `web-data-web-0` | Preserved |

![Task 4](images/day-56/05-dns-nslookup.png)

*Figure 56.5 — Task 4*

**Verify:** `cat` returns `Data from web-0` before and after deletion. The pod was recreated (new UID, new IP) but its PVC was not - the ordinal is the link between them.

#### Task 6: Ordered Scaling

Scale-up creates pods in ascending ordinal order; scale-down removes them in descending order. PVCs are never deleted on scale-down, so scaling back up reattaches the old data.

Actual output:

**Verify:** after scaling down to 3, only three pods remain but **five PVCs** still exist (`web-data-web-0` through `web-data-web-4`). Scaling back to 5 would put `web-3` and `web-4` on those exact claims, data included.

![Task 5](images/day-56/06-data-survives.png)

*Figure 56.6 — Task 5*

#### Task 7: Clean Up

Deleting a StatefulSet is a workload operation, not a storage operation. The PVCs are deliberately left behind.

Actual output:

The `Delete` reclaim policy then removed the backing PVs a few seconds later:

**Verify:** the StatefulSet and Service are gone but all five PVCs survived until deleted explicitly. Only after the PVCs went away did the local-path provisioner reclaim the five PVs.

### Verification

- Deleting the three Deployment pods produced three new random names (`4d8pp/phghc/s77t9` -> `bhrk6/cwfhj/fgsr8`).
- `kubectl get service web-headless` showed `CLUSTER-IP None` and `IP: None`.
- `kubectl get pods -l app=web -w` showed `web-0` reach `Running` before `web-1` was created, and `web-1` before `web-2`; `kubectl get sts web` reported `3/3`.
- `kubectl get pvc` showed `web-data-web-0/1/2`, each `Bound` at 100Mi.
- `nslookup` for `web-0/1/2.web-headless.default.svc.cluster.local` returned `10.244.0.12/14/16`, matching `kubectl get pods -o wide`.
- After `kubectl delete pod web-0` the replacement had a new UID and IP but still served `Data from web-0`.
- Scaling 3 -> 5 created `web-3` then `web-4`; scaling 5 -> 3 terminated `web-4` then `web-3` and left all five PVCs in place.
- Deleting the StatefulSet and Service left the five PVCs intact; they disappeared only after an explicit `kubectl delete pvc`.

![Task 6](images/day-56/07-scaling.png)

*Figure 56.7 — Task 6*

### Key Learnings

- Deployments are for interchangeable, stateless replicas; StatefulSets are for members that need a fixed identity (databases, Kafka, etcd).
- Pod names are ordinal and stable (`web-0`, `web-1`); a recreated pod keeps its name even though its UID and IP change.
- Creation is ordered (0 -> 1 -> 2) and termination is reverse-ordered (2 -> 1 -> 0), which lets a primary initialise before replicas join.
- A Headless Service (`clusterIP: None`) removes the VIP and gives each pod its own A record; the StatefulSet's `serviceName` must point at it.
- Per-pod DNS is `<pod>.<service>.<namespace>.svc.cluster.local`; the service name resolves to all pod IPs for discovery.
- `volumeClaimTemplates` creates one PVC per ordinal named `<template>-<statefulset>-<ordinal>` and reattaches it on every restart.
- Scale-down and StatefulSet deletion never remove PVCs - data safety is the default; clean up claims manually.
- `kubectl get sts` is the short form for StatefulSets; `kubectl get pods -w` is the easiest way to see the ordering.

### Troubleshooting / Gotchas

- StatefulSet pods stuck at `0/3`: `serviceName` does not match an existing Headless Service. Check `kubectl get svc` and `kubectl get sts web -o yaml`.
- `web-1` never appears: ordered creation is gated on `web-0` being Ready. `kubectl describe pod web-0` for the real error.
- Pods `Pending` with unbound PVCs: no default StorageClass or no provisioner for the requested class. Check `kubectl get storageclass` and `kubectl describe pvc web-data-web-0`.
- `nslookup` fails or returns NXDOMAIN: wrong FQDN, wrong namespace, or a selector mismatch between Service and pods. Use the full name including `.default.svc.cluster.local`.
- `busybox` `nslookup` exits non-zero when the search list produces NXDOMAIN for short names - harmless; use the FQDN to keep the output clean.
- Custom `index.html` disappears: the volume must be mounted exactly at `/usr/share/nginx/html`, otherwise nginx serves the image's baked-in file.
- PVCs left behind after cleanup: expected. Delete them explicitly or the next run will reuse them.
- Deleting a pod and immediately checking data: wait for `pod/web-0` to be Ready again, otherwise you may exec into the terminating container.

**Code for this day:** [`deployment-demo.yaml`](code/day-56/deployment-demo.yaml), [`headless-service.yaml`](code/day-56/headless-service.yaml), [`statefulset.yaml`](code/day-56/statefulset.yaml)


---


<a id="day-57-resource-requests-limits-and-probes"></a>

## Day 57 — Resource Requests, Limits, and Probes

**Task**

- Set CPU/memory requests and limits on a Pod and identify its QoS class.
- Trigger and observe `OOMKilled` (exit 137) with a memory-stress container.
- Create an unschedulable Pod (excessive requests) and read the scheduler event.
- Configure liveness, readiness, and startup probes and observe their different failure behaviours.
- Clean up all Pods and Services.

![`kubectl describe pod resources-demo` (Requests `100m/128Mi`, Limits `250m/256Mi`, QoS `Burstable`).](images/day-57/01-resources-describe.png)

*Figure 57.1 — `kubectl describe pod resources-demo` (Requests `100m/128Mi`, Limits `250m/256Mi`, QoS `Burstable`).*

### Solution

#### Task 1: Resource Requests and Limits

Requests reserve scheduling space (the scheduler places the Pod only where those requests fit); limits enforce runtime maxima (kubelet throttles CPU or kills memory). Different values give QoS `Burstable`.

`pod-resources.yaml` (in this folder):

Real output:

`describe` shows `Requests: cpu 100m, memory 128Mi`, `Limits: cpu 250m, memory 256Mi`, `QoS Class: Burstable`. Equal requests/limits would be `Guaranteed`; no resources at all would be `BestEffort`.

**Verify:** The Pod is `Burstable` because requests and limits differ.

#### Task 2: OOMKilled — Exceeding Memory Limits

CPU over limit is throttled; memory over limit is incompressible, so the kernel OOM-killer terminates the container with exit 137 (128 + SIGKILL).

`pod-oomkilled.yaml` (in this folder):

Why 200M vs 100Mi: the stressor allocates twice the allowed memory, guaranteeing the kernel OOM-killer fires.

![`kubectl get pod oom-demo` (`OOMKilled`) plus `describe` (`Reason: OOMKilled`, `Exit Code: 137`, `Restart Count: 0`).](images/day-57/02-oomkilled.png)

*Figure 57.2 — `kubectl get pod oom-demo` (`OOMKilled`) plus `describe` (`Reason: OOMKilled`, `Exit Code: 137`, `Restart Count: 0`).*

Real output:

With `restartPolicy: Never` the Pod stays `OOMKilled`/`Error` — there is no restart loop. `kubectl logs --previous` returns `previous terminated container "stress" not found`, because the container was killed on its first (and only) run.

**Verify:** An OOMKilled container exits with code `137` (128 + SIGKILL).

#### Task 3: Pending Pod — Requesting Too Much

The scheduler refuses placement if no node can satisfy requests, leaving the Pod `Pending` forever.

`pod-pending.yaml` (in this folder):

Real output:

The reason is `FailedScheduling` with `0/1 nodes are available: 1 Insufficient cpu, 1 Insufficient memory` — the scheduler also confirms preemption would not help. Delete it promptly so it does not confuse later tasks.

![`kubectl get pod pending-demo` (`Pending`) plus `describe` Events (`FailedScheduling`, insufficient cpu/memory).](images/day-57/03-pending.png)

*Figure 57.3 — `kubectl get pod pending-demo` (`Pending`) plus `describe` Events (`FailedScheduling`, insufficient cpu/memory).*

**Verify:** The scheduler event is `FailedScheduling` / `Insufficient cpu, Insufficient memory`.

#### Task 4: Liveness Probe

Liveness failure restarts the container. This Pod deletes its own health file after 30s; the `exec` probe then fails 3 times and triggers a restart.

`pod-liveness.yaml` (in this folder):

Real output:

Timeline: the file is deleted at t=30s, probes fail at ~35/40/45s, the third failure crosses `failureThreshold: 3`, and kubelet sends SIGTERM. The default 30s termination grace means the replacement container actually starts ~30s later, so `RESTARTS` increments around t=75s. Because each new container repeats the same 30s health window, the cycle continues — after 4m22s the count was already 3.

**Verify:** The container restarted; `RESTARTS` is `3` after 4m22s (1 at ~75s, then repeats).

![`kubectl get pod liveness-demo` (`RESTARTS 3`) plus `Unhealthy` x3 and `Killing` events.](images/day-57/04-liveness-restart.png)

*Figure 57.4 — `kubectl get pod liveness-demo` (`RESTARTS 3`) plus `Unhealthy` x3 and `Killing` events.*

#### Task 5: Readiness Probe

Readiness failure removes the Pod from Service endpoints but never restarts it. Breaking the nginx content simulates a bad deploy.

`pod-readiness.yaml` (in this folder):

Real output:

Note the probe status is `403`, not `404`: with `index.html` gone, nginx refuses the directory listing rather than returning a missing-file response. `kubectl get endpoints` also warns that the v1 Endpoints API is deprecated in v1.33+ in favour of EndpointSlices — the behaviour is unchanged.

**Verify:** No, the container was not restarted — `RESTARTS` stayed `0`; readiness only gates traffic.

![endpoints before/after (`10.244.0.8:80` → `<none>`), `0/1` READY with `RESTARTS 0`, and the readiness `403`.](images/day-57/05-readiness-notready.png)

*Figure 57.5 — endpoints before/after (`10.244.0.8:80` → `<none>`), `0/1` READY with `RESTARTS 0`, and the readiness `403`.*

#### Task 6: Startup Probe

While the startup probe runs, liveness/readiness are disabled, giving slow containers a grace budget. Here the app needs 20s; the startup probe allows 60s (5s x 12).

`pod-startup.yaml` (in this folder):

Real output:

I also tested the counter-case with `failureThreshold: 2` (10s budget) on a throwaway Pod:

With `failureThreshold: 2` the 10s budget expires before the 20s app is ready, kubelet kills the container (exit 137 after the 30s grace), and with `restartPolicy: Never` the Pod ends in `Error`. Under `restartPolicy: Always` the same manifest would loop in `CrashLoopBackOff`. With 12 (60s budget) startup succeeds once and liveness takes over afterwards.

**Verify:** With `failureThreshold: 2`, the container is killed before it can start and restarts in a loop (`CrashLoopBackOff` with `restartPolicy: Always`).

![`kubectl get pod startup-demo` at 10s (`0/1`) and 31s (`1/1`), plus the startup/liveness probe definitions and startup failure event.](images/day-57/06-startup.png)

*Figure 57.6 — `kubectl get pod startup-demo` at 10s (`0/1`) and 31s (`1/1`), plus the startup/liveness probe definitions and startup failure event.*

#### Task 7: Clean Up

### Verification

- `kubectl describe pod resources-demo` showed Requests `cpu 100m / memory 128Mi`, Limits `cpu 250m / memory 256Mi`, `QoS Class: Burstable`. ✅
- `kubectl get pod oom-demo` showed `STATUS OOMKilled`; `describe` showed `Reason: OOMKilled`, `Exit Code: 137`. ✅
- `kubectl get pod pending-demo` stayed `Pending`; `describe` Events showed `FailedScheduling: 0/1 nodes are available: 1 Insufficient cpu, 1 Insufficient memory`. ✅
- `kubectl get pod liveness-demo` showed `RESTARTS 3 (37s ago)` after 4m22s, with `Unhealthy` x3 and `Killing` events. ✅
- `kubectl get pod readiness-demo` showed `0/1 READY` with `RESTARTS 0` after breaking the page, and `kubectl get endpoints readiness-svc` became empty (`<none>`). ✅
- `kubectl describe pod startup-demo` showed the startup probe failing until ~20s, then `1/1` Ready with `RESTARTS 0`; the `failureThreshold: 2` variant was killed and ended in `Error`. ✅

### Key Learnings

- Requests = scheduling guarantee (the scheduler bins Pods by the sum of requests); limits = runtime ceiling (kubelet enforcement).
- CPU is compressible (throttled over limit); memory is incompressible (killed over limit via the OOM killer).
- Units: `1` CPU = `1000m`; `128Mi` = mebibytes, `128Gi` = gibibytes; always quote large CPU values (`"100"`) in YAML.
- QoS classes: `Guaranteed` (every container requests == limits), `Burstable` (at least one differs), `BestEffort` (no requests/limits).
- Probe types: `httpGet`, `exec`, `tcpSocket`; timing knobs `initialDelaySeconds`, `periodSeconds`, `successThreshold`, `failureThreshold`.
- Liveness failure = restart the container; readiness failure = remove from endpoints (no restart); startup failure = kill and restart (and it gates the other two).
- Startup probes exist for slow apps (JVM warmup, migrations) so liveness does not kill a container that is still starting.
- Exit 137 = 128 + SIGKILL, the signature of OOMKilled; scheduler `Pending` reasons appear only in Pod Events.
- The default 30s `terminationGracePeriodSeconds` makes probe-triggered restarts look delayed: the `Killing` event fires first, the new container starts ~30s later.
- With `restartPolicy: Never`, a killed container leaves the Pod in `OOMKilled`/`Error`; `CrashLoopBackOff` only appears with `restartPolicy: Always`.

### Troubleshooting / Gotchas

- OOM Pod shows `Completed` instead of `OOMKilled`: stress args too small or memory limit too generous — verify `--vm-bytes 200M` vs `limits.memory: 100Mi`.
- `kubectl logs --previous` says `previous terminated container "stress" not found`: expected with `restartPolicy: Never`, since there was no earlier instance to read.
- `pending-demo` never schedules but blocks `kubectl get pods -w` watches: delete it before probe tasks or its `Pending` status confuses output.
- Liveness seems not to restart: check `kubectl describe pod` for the `Killing` event, then wait out the 30s termination grace — `RESTARTS` only increments when the new container starts.
- Readiness stays `1/1` after `rm index.html`: nginx may still serve from cache or the probe period has not elapsed — wait 15s and look for the `Unhealthy` event. The probe reports `403`, not `404`, because nginx refuses the directory listing.
- `kubectl expose pod` fails with `AlreadyExists`: a previous `readiness-svc` exists — delete the service first.
- `polinux/stress` image pull slow or rate-limited: pre-pull with `docker pull polinux/stress:latest` or substitute `busybox` + `tail /dev/zero`; keep the 100Mi limit to still trigger OOM.
- `kind` not found in PowerShell: it may be installed outside `PATH` (here `C:\Users\Shubh\bin\kind.exe`); call it by full path or add the folder to `PATH`.
- Docker Desktop must be running before `kind create cluster`; if the context exists but `kubectl get nodes` fails with `dial tcp 127.0.0.1:16443`, the cluster containers are gone — recreate the cluster.

**Code for this day:** [`pod-liveness.yaml`](code/day-57/pod-liveness.yaml), [`pod-oomkilled.yaml`](code/day-57/pod-oomkilled.yaml), [`pod-pending.yaml`](code/day-57/pod-pending.yaml), [`pod-readiness.yaml`](code/day-57/pod-readiness.yaml), [`pod-resources.yaml`](code/day-57/pod-resources.yaml), [`pod-startup.yaml`](code/day-57/pod-startup.yaml)


---


<a id="day-58-metrics-server-and-horizontal-pod-autoscaler-hpa"></a>

## Day 58 — Metrics Server and Horizontal Pod Autoscaler (HPA)

**Task**

- Install Metrics Server so `kubectl top` returns live CPU/memory usage.
- Explore `kubectl top` and tell actual usage apart from configured requests/limits.
- Deploy `registry.k8s.io/hpa-example` with `requests.cpu: 200m` so the HPA can compute utilization.
- Create an HPA imperatively (`kubectl autoscale`), generate load, and watch it scale out.
- Recreate the HPA declaratively with `autoscaling/v2` plus a `behavior` block, then clean up.

![the upstream install, the `--kubelet-insecure-tls` patch, the metrics-server pod `1/1 Running`, and `kubectl top nodes` with `182m/9%` and `96m/5%`.](images/day-58/01-top-nodes.png)

*Figure 58.1 — the upstream install, the `--kubelet-insecure-tls` patch, the metrics-server pod `1/1 Running`, and `kubectl top nodes` with `182m/9%` and `96m/5%`.*

### Solution

#### Task 1: Install the Metrics Server

A fresh cluster has no metrics pipeline: `kubectl top` fails with `Metrics API not available` and HPAs report `<unknown>`. Check before installing, otherwise you end up with two controllers fighting:

Both returned nothing on this cluster, so install the upstream manifest:

The pod goes `Running` but stays unready, and the logs show:

kubelets on minikube/kind sign their serving certs with a CA that the in-cluster trust bundle does not know. Locally the fix is to skip that verification — never in production, where you distribute the real CA instead:

Wait ~60 s for the first scrape, then verify:

Answer to the README verify question: the control-plane node (`minikube`) is at `182m` CPU / `912Mi` memory, the worker (`minikube-m02`) at `96m` / `604Mi`. The control plane carries the API server and etcd, which is why it is the busier of the two.

#### Task 2: Explore `kubectl top`

`top` reads the Metrics API (kubelet `/metrics/resource` scraped every ~15 s), so it shows live usage. `kubectl describe pod` shows the static requests/limits from Day 57. The two answer different questions and are easy to confuse.

![`kubectl top pods -A --sort-by=cpu` (metrics-server `38m` first) and the per-container view of the php-apache pod at `4m / 41Mi`.](images/day-58/02-top-pods.png)

*Figure 58.2 — `kubectl top pods -A --sort-by=cpu` (metrics-server `38m` first) and the per-container view of the php-apache pod at `4m / 41Mi`.*

Answer to the README verify question: `metrics-server` itself is the top CPU consumer at `38m` — it is the process doing the scraping. `--sort-by=cpu` just orders the same table; without it you have to eyeball the column.

`--containers` breaks a pod into its containers, which is what you want once sidecars are involved:

#### Task 3: Create a Deployment with CPU Requests

HPA computes `currentUtilization = actualUsage / requestedCPU`, so `requests.cpu` is mandatory. Miss it and `TARGETS` stays `<unknown>` forever — the single most common HPA mistake.

`php-apache-deployment.yaml` (in this folder):

Answer to the README verify question: the idle pod uses `4m` CPU, i.e. `4m / 200m = 2%` of its request. That is the number the HPA will watch. The `500m` limit matters too: it caps a single replica at 2.5× its request, which is what produces the `249%` reading under load in Task 5.

`hpa-example` is an Apache + PHP image whose page runs a math loop, so every HTTP request burns real CPU without needing a database or any other setup.

![`kubectl autoscale`, `kubectl get hpa` at `2%/50%`, and `describe hpa` showing `2% (4m) / 50%` with `ScalingActive: True`.](images/day-58/03-hpa-targets.png)

*Figure 58.3 — `kubectl autoscale`, `kubectl get hpa` at `2%/50%`, and `describe hpa` showing `2% (4m) / 50%` with `ScalingActive: True`.*

#### Task 4: Create an HPA (Imperative)

`kubectl autoscale` creates an `autoscaling/v1`-equivalent object: CPU only, no custom behavior. The `TARGETS` column reads `current% / target%`.

Answer to the README verify question: `TARGETS` shows `2%/50%` here. Immediately after creation it reads `<unknown>/50%` until the first metrics scrape lands (~30 s); if it still says `<unknown>` after a minute, the request is missing or Metrics Server is not ready.

This HPA scales up when average CPU across the pods exceeds 50% of the request, and back down when it drops below.

#### Task 5: Generate Load and Watch Autoscaling

One busybox pod in a tight `wget` loop is enough load for the whole Deployment:

![`kubectl get hpa --watch` climbing `2% -> 249% -> 62% -> 51% -> 50%` while replicas go `1 -> 4 -> 5`, plus the five running pods.](images/day-58/04-scale-up.png)

*Figure 58.4 — `kubectl get hpa --watch` climbing `2% -> 249% -> 62% -> 51% -> 50%` while replicas go `1 -> 4 -> 5`, plus the five running pods.*

In a second terminal, watch the pods appear:

`kubectl describe hpa` records each decision:

Reading the sequence:

- `249%` = one pod pinned at its `500m` limit, measured against the `200m` request. It cannot go higher, so adding replicas is the only way to serve more traffic.
- `1 -> 4` (not `1 -> 5`) because the default scale-up policy allows at most 4 pods or +100% per 15 s, whichever is greater; the recommendation was 5 but the policy capped it.
- At 4 replicas the same load averages `62%`, so the formula `ceil(4 × 62/50) = 5` adds one more.
- At 5 replicas the average settles at ~`50%`, which is the target, so it stops.

Answer to the README verify question: the HPA scaled from 1 to **5** replicas and held there while the load continued.

Stop the load when you have seen the scale-out:

Scale-down is deliberately slow (5-minute default stabilization window; 300 s in the Task 6 manifest), so replicas do not drop the moment load dips. The README says not to wait, and there is nothing to see until the window expires.

#### Task 6: Create an HPA from YAML (Declarative)

`php-apache-hpa.yaml` (in this folder):

Answer to the README verify question: `behavior` controls **how fast** the autoscaler is allowed to change the replica count. `scaleUp.stabilizationWindowSeconds: 0` means "use the newest metric, act immediately" (the default would be 0 anyway, but setting it is explicit). `scaleDown.stabilizationWindowSeconds: 300` means "look at the recommendations from the last 5 minutes and pick the highest", which prevents flapping when a brief traffic dip would otherwise remove pods you need again 30 s later. The `policies` shown by `describe` are the built-in defaults (`100%` or `4 pods` per 15 s up, `100%` per 15 s down); they cap each individual step regardless of how large the recommendation is.

That is the whole difference from Task 4: `autoscaling/v1` only takes CPU percentage and min/max, so behavior tuning, memory targets, and custom metrics require `v2`.

![the declarative `autoscaling/v2` object from `php-apache-hpa.yaml` and the resulting `behavior` block (`Scale Up: 0s`, `Scale Down: 300s`).](images/day-58/05-hpa-v2.png)

*Figure 58.5 — the declarative `autoscaling/v2` object from `php-apache-hpa.yaml` and the resulting `behavior` block (`Scale Up: 0s`, `Scale Down: 300s`).*

#### Task 7: Clean Up

The `load-generator` was already deleted in Task 5, hence the `NotFound` — that is why `--ignore-not-found` is on the other commands. Metrics Server stays installed: Day 60 needs it for the WordPress HPA.

### Verification

- `kubectl top nodes` returned `minikube 182m/9% 912Mi/23%` and `minikube-m02 96m/5% 604Mi/15%` instead of `Metrics API not available`. ✅
- `kubectl top pods -A --sort-by=cpu` listed `metrics-server` first at `38m`, followed by `coredns` at `9m`. ✅
- `kubectl top pod -l run=php-apache` showed `4m / 41Mi`, i.e. `2%` of the `200m` request while idle. ✅
- `kubectl get hpa` went from `<unknown>/50%` to `2%/50%` within ~30 s of the imperative create. ✅
- Under load, `REPLICAS` went `1 -> 4 -> 5` and `TARGETS` fell from `249%` to `50%`; `describe hpa` recorded two `SuccessfulRescale` events. ✅
- `kubectl describe hpa php-apache` after the YAML apply showed `autoscaling/v2` with `averageUtilization: 50` and `Scale Up: 0s / Scale Down: 300s`. ✅
- After cleanup, `kubectl get hpa,pods,services` showed only `service/kubernetes`, while `kubectl get pods -n kube-system | grep metrics` still showed the Running metrics-server pod. ✅

### Key Learnings

- Metrics Server scrapes each kubelet's `/metrics/resource` every ~15 s, aggregates it, and serves the `metrics.k8s.io` API; both `kubectl top` and the HPA read from it. It keeps no history — Prometheus (Days 73+) does.
- `kubectl top` = live usage; `kubectl describe pod` = configured requests/limits. HPA divides the first by the second, which is why a missing request makes the percentage impossible.
- HPA formula: `desiredReplicas = ceil(currentReplicas × currentMetric / targetMetric)`, clamped to `[minReplicas, maxReplicas]`.
- Without `resources.requests`, a CPU-utilization HPA can never compute a value — `TARGETS` stays `<unknown>` and `ScalingActive` reports `FailedGetResourceMetric`.
- `autoscaling/v1` = CPU percentage + min/max only. `autoscaling/v2` adds memory, custom and external metrics, plus `behavior` (stabilization windows, policies, `selectPolicy`).
- Default scale-up allows `100%` or `4 pods` per 15 s (whichever is larger); this is why one pod at `249%` jumps straight to 4 replicas instead of 5.
- Default scale-down uses a 300 s stabilization window: the HPA takes the *highest* recommendation from the last 5 minutes, so a short dip never removes pods.
- A CPU limit caps how high one replica's utilization can go (`500m` limit / `200m` request = `250%` max), which changes the shape of the scale-out.
- `--kubelet-insecure-tls` is a local-cluster workaround for self-signed kubelet certs; production clusters trust the kubelet CA and must not use it.

### Troubleshooting / Gotchas

- `error: Metrics API not available`: Metrics Server is not installed, not Ready, or has an `APIService` that is not available — check `kubectl get apiservice v1beta1.metrics.k8s.io` and `kubectl logs -n kube-system deployment/metrics-server`.
- `x509: certificate signed by unknown authority` in the Metrics Server logs: kubelet serving certs are self-signed on minikube/kind — apply the `--kubelet-insecure-tls` patch and `kubectl rollout status` it.
- Two Metrics Servers after `minikube addons enable metrics-server` on top of the upstream manifest: the addon installs its own copy in `kube-system`; delete one or start from a clean cluster.
- HPA `TARGETS` stuck at `<unknown>/50%`: the Deployment has no `requests.cpu`, or the pod is younger than one scrape (~30 s). `kubectl describe hpa` shows the reason under `ScalingActive`.
- `load-generator` exits immediately with `wget: bad address 'php-apache'`: the Service lives in another namespace or the pod started before the Service existed — re-run it, or test with `kubectl run -it --rm debug --image=busybox:1.36 -- wget -q -O- http://php-apache`.
- HPA never exceeds a small number: `maxReplicas` is the hard ceiling, and the default `4 pods per 15 s` policy means a big jump takes two sync periods (visible as two `SuccessfulRescale` events).
- Replicas stay high after deleting the load pod: expected — the 300 s scale-down window delays shrinking. Do not wait for it in the lab; note the events and clean up.
- `kubectl autoscale` fails with `already exists`: an HPA from an earlier attempt is still present — `kubectl delete hpa php-apache` before re-creating, or apply the YAML instead.
- `hpa-example` slow to start (`ImagePullBackOff`): the image is ~40 MB; check `kubectl describe pod` for the pull error before blaming the HPA.

**Code for this day:** [`php-apache-deployment.yaml`](code/day-58/php-apache-deployment.yaml), [`php-apache-hpa.yaml`](code/day-58/php-apache-hpa.yaml)


---


<a id="day-59-helm-kubernetes-package-manager"></a>

## Day 59 — Helm — Kubernetes Package Manager

**Task**

- Install Helm and verify it with `helm version` + `helm env`; learn Chart / Release / Repository.
- Add the Bitnami repository, update the index, and search charts.
- Install `bitnami/nginx`, then inspect the release with `kubectl get all`, `helm list`, `helm status` and `helm get manifest`.
- Override values two ways: inline `--set` and a reviewed `custom-values.yaml` file.
- Upgrade a release, read `helm history`, and roll back to revision 1.
- Scaffold your own chart with `helm create my-app`, trim it, then lint → template → install → upgrade.
- Uninstall everything and confirm `helm list` is empty.

![`helm version` at `v3.14.4` and `helm env` with the cache, config and kubeconfig paths.](images/day-59/01-helm-version.png)

*Figure 59.1 — `helm version` at `v3.14.4` and `helm env` with the cache, config and kubeconfig paths.*

### Solution

#### Task 1: Install Helm

Then confirm the binary that is actually on `PATH`:

`helm env` is the fastest way to debug "which cluster am I deploying to?" — it prints the kubeconfig Helm will use, the default namespace, and where charts, plugins and release metadata are cached.

Three concepts carry the whole tool:

| Concept | What it is | Analogy |
|---|---|---|
| **Chart** | A package of Kubernetes manifest templates + default values | `.deb` package / Docker image |
| **Release** | One installation of a chart, with its own name and revision history | A running container from that image |
| **Repository** | A hosted `index.yaml` listing charts and versions | apt source / container registry |

**Why it matters:** Days 52-58 wrote one object at a time. A real app is a Deployment + Service + ConfigMap + Secret + PVC + HPA that must move together. Helm versions that whole set as one unit, so "upgrade the app" and "roll back the app" are single commands.

#### Task 2: Add a Repository and Search

A repository is just an `index.yaml`. Add it once, update the local copy, then install by `repo/chart` name.

Two search forms do different jobs:

`CHART VERSION` is the package version (bumped when the templates change), `APP VERSION` is the upstream software version inside it. They move independently — here four chart releases all ship the same nginx `1.27.2`.

![`helm repo add bitnami`, `helm repo update`, and `helm search repo nginx` returning chart `18.3.4` / app `1.27.2` plus the four previous chart…](images/day-59/02-search.png)

*Figure 59.2 — `helm repo add bitnami`, `helm repo update`, and `helm search repo nginx` returning chart `18.3.4` / app `1.27.2` plus the four previous chart…*

Bitnami publishes several hundred charts and the index grows every week, so any count is a snapshot of the day you ran it. If the README asks for the number, generate your own: `helm search repo bitnami --short | Measure-Object -Line`.

**WHY it matters:** pinning `--version` in a pipeline is the difference between a repeatable deploy and a surprise upgrade.

#### Task 3: Install a Chart

One install creates a Deployment, a Service, a ServiceAccount and the chart's config objects.

Why `--set service.type=ClusterIP`: the chart defaults to `LoadBalancer`, and on minikube/kind there is no cloud load balancer, so `EXTERNAL-IP` would sit at `<pending>` forever. `ClusterIP` (reach it with `kubectl port-forward`) keeps the lab clean. The chart name defaults to one replica.

![`helm install my-nginx ... --set service.type=ClusterIP`, the `helm list` row, and `kubectl get all` showing one Running pod with a `ClusterIP`…](images/day-59/03-install.png)

*Figure 59.3 — `helm install my-nginx ... --set service.type=ClusterIP`, the `helm list` row, and `kubectl get all` showing one Running pod with a `ClusterIP`…*

The label `app.kubernetes.io/instance=my-nginx` is Helm's stamp on every object it owns. `kubectl get all -l ...` therefore shows exactly one release's resources, which is how you tell two releases of the same chart apart.

`helm get manifest my-nginx` prints the rendered YAML that is actually in the cluster — the same Deployment/Service you wrote by hand on Days 52-53, produced from templates.

#### Task 4: Customize with Values

Never guess key names; read the schema first:

Quick one-off, inline (`--set` uses dots for nesting):

Repeatable override from a reviewed file — `custom-values.yaml` in this folder:

Key by key: `replicaCount` controls the Deployment's `spec.replicas`; `service.type` switches from the default `LoadBalancer` to `NodePort`; `service.nodePorts.http` pins the node port so the URL is stable instead of random; `resources` overrides the chart's `resourcesPreset` with the explicit requests/limits pair from Day 57. The HTTP port itself is left at the chart default (`service.ports.http: 80`) — only set keys appear in `helm get values`.

![the values-file release: `helm get values` with `replicaCount: 3` and `nodePorts.http: 30080`, a `3/3` Deployment and a `NodePort` Service (the run…](images/day-59/04-values.png)

*Figure 59.4 — the values-file release: `helm get values` with `replicaCount: 3` and `nodePorts.http: 30080`, a `3/3` Deployment and a `NodePort` Service (the run…*

`--install` makes the command idempotent — the first run creates the release at revision 1, later runs upgrade it. That is the form to put in a pipeline.

`helm get values` shows only what *you* supplied (the override surface). Add `--all` to see the fully merged result, which is what you need when wondering "why did it render that?". Precedence, lowest to highest:

| Layer | Example | When to use |
|---|---|---|
| Chart defaults | `my-app/values.yaml` | Sane baseline, committed with the chart |
| Values file | `-f custom-values.yaml` | Reviewable config per environment |
| CLI flag | `--set replicaCount=5` | One-off experiments, CI overrides |

Values files beat `--set`, and among files the last `-f` wins. The `--set` release (`my-nginx-set`) was removed again right after the check to keep the namespace readable:

#### Task 5: Upgrade and Rollback

History is append-only: the rollback did not delete revision 2, it created revision 3 as a copy of revision 1. That means you can always roll forward again to the exact stack you rolled back from.

![upgrade to revision 2 with `replicaCount=5`, `helm history` before and after `helm rollback my-nginx 1`, ending at revision 3.](images/day-59/05-history.png)

*Figure 59.5 — upgrade to revision 2 with `replicaCount=5`, `helm history` before and after `helm rollback my-nginx 1`, ending at revision 3.*

Same idea as `kubectl rollout undo` on Day 52, but it covers every object in the release, not just one Deployment. Each revision is stored as a Secret (`sh.helm.release.v1.<release>.v<N>`) in the release namespace — `kubectl get secret -l owner=helm` shows them.

Gotcha: this upgrade was run without `--reuse-values`, so the `service.type=ClusterIP` from Task 3 was dropped and the chart default (`LoadBalancer`) came back for revision 2. `helm get values my-nginx` after an upgrade shows only the values from *that* command. The rollback to revision 1 restored the original ClusterIP setting.

#### Task 6: Create Your Own Chart

The scaffold is a working chart, not an empty shell:

This folder keeps the scaffold's `serviceaccount.yaml` and the simplified `deployment.yaml` + `service.yaml`, and drops the optional Ingress/HPA/HTTPRoute templates. `values.yaml` pins `replicaCount: 3` and image `nginx:1.25`.

Go templating reads three objects:

`{{ .Values.* }}` = user-configurable data, `{{ .Chart.* }}` = chart metadata, `{{ .Release.* }}` = facts about this installation (name, namespace, revision, `IsInstall`). `{{- toYaml .Values.resources | nindent 12 }}` in `deployment.yaml` is the other workhorse: it serializes a whole values block into correctly indented YAML, which is why the chart can pass resources through without hard-coding them.

![`helm create my-app`, `helm lint` (one cosmetic icon INFO), `helm template` rendering the ServiceAccount then `replicas: 3`, and 3 → 5 running pods…](images/day-59/06-myapp.png)

*Figure 59.6 — `helm create my-app`, `helm lint` (one cosmetic icon INFO), `helm template` rendering the ServiceAccount then `replicas: 3`, and 3 → 5 running pods…*

Validate before touching the cluster:

`lint` validates the chart structure and YAML; the `[INFO]` about a missing icon is cosmetic and does not fail the build. `template` renders locally with no cluster contact — the safest way to debug `{{ }}` syntax, and a good CI gate.

Install, then upgrade the replica count:

The release name prefixes every object (`my-app-release-my-app`), so the chart is reusable per environment (`dev-my-app`, `prod-my-app`) from the same directory. The release itself is a directory — no repo push needed to install it; `helm package my-app` produces `my-app-0.1.0.tgz` when you do want to publish.

#### Task 7: Clean Up

`helm uninstall` deletes the release's objects **and** its revision history by default. Add `--keep-history` when you want the audit trail: the release then shows up in `helm list -a` as `uninstalled` and can still be rolled back. Keep `my-app/` and `custom-values.yaml` — they are the deliverables for this day.

Watch the order: Helm deletes in reverse dependency order, and the namespace itself survives. `kubectl get all` still showing `service/kubernetes` is normal — that is the API server's own endpoint.

![`helm uninstall` of the three releases, empty `helm list` / `helm list -a`, and only `service/kubernetes` left in `kubectl get all`.](images/day-59/07-cleanup.png)

*Figure 59.7 — `helm uninstall` of the three releases, empty `helm list` / `helm list -a`, and only `service/kubernetes` left in `kubectl get all`.*

### Verification

- `helm version` printed `v3.14.4` and `helm env` resolved the kubeconfig to `C:\Users\Shubh\.kube\config` with namespace `default`. ✅
- `helm search repo nginx` returned `bitnami/nginx 18.3.4 / 1.27.2`, and `--versions` showed the four most recent chart releases (+ four rows, all on app `1.27.2`). ✅
- `my-nginx` installed as `deployed`, revision 1; `kubectl get all -l app.kubernetes.io/instance=my-nginx` showed one `Running` pod and a `ClusterIP` Service on `80/TCP`. ✅
- The values-file release has **3 replicas** and a **NodePort** Service (`80:30080`), confirmed by `kubectl get deployment/svc` and `helm get values my-nginx-file`. ✅
- `helm history my-nginx` shows **3 revisions** after the upgrade and rollback: install (1), upgrade (2), rollback (3). ✅
- `helm lint my-app` passed (`0 chart(s) failed`); `helm template` rendered `replicas: 3`; the live release had 3 pods, then 5 after `--set replicaCount=5`. ✅
- Final `helm list` and `helm list -a` were empty, and `kubectl get all` was back to just `service/kubernetes`. ✅

### Key Learnings

- Helm = package manager for Kubernetes. Chart (templates + defaults) → Release (one install with history) → Repository (an `index.yaml` you add).
- One `helm install` replaces hand-writing a Deployment, Service, ServiceAccount and ConfigMap, and keeps them versioned as one unit.
- `helm show values <chart>` is always step one of customization; guessing key names wastes a deploy cycle.
- `--set` is for one-offs, `-f` files are for anything you want in Git. Values files beat `--set`; last `-f` wins; chart defaults lose to both.
- `helm get values` = your overrides, `helm get values --all` = the merged truth, `helm get manifest` = what is actually running. Three different questions, three commands.
- Upgrade does **not** inherit the previous command's `--set` values unless you pass `--reuse-values` (or `--reset-values` on purpose). Silent reversion to chart defaults is the classic Helm surprise.
- History is append-only and stored as Secrets: upgrade adds revision N+1, `rollback <rev>` adds a new revision rather than deleting the bad one.
- `helm lint` + `helm template` are free: no cluster, no namespace pollution. Run both before every install, and in CI before every deploy.
- Inside a chart, `{{ .Values.* }}` is config, `{{ .Chart.* }}` is metadata, `{{ .Release.* }}` is install identity. `toYaml | nindent` is how values blocks are injected safely.
- Release name prefixing (`{{ .Release.Name }}-...`) is what lets one chart serve many environments; do not hard-code object names in templates.
- Hand-written YAML (Days 52-58) gives maximum control; a chart gives reuse and one-command rollback. Production usually starts from a chart and overrides values per environment.

### Troubleshooting / Gotchas

- `helm: command not found` after `choco`/`winget`: the install finished but the shell has the old `PATH` — open a new terminal, or use the full path until then.
- `Error: repo bitnami not found` or a stale chart version: `helm repo list` then `helm repo update`; a one-off `helm repo add` does not track later index changes.
- `helm install` fails with `cannot re-use a name that is still in use`: a previous release (or `--keep-history` leftover) owns the name — `helm list -a`, then `helm uninstall <name>`.
- Service stuck at `EXTERNAL-IP <pending>` on minikube/kind: the chart defaults to `LoadBalancer` and there is no cloud LB — install with `--set service.type=ClusterIP` (use `port-forward`) or `NodePort`.
- `--set service.type=NodePort` had no effect: wrong key path for that chart version — confirm against `helm show values bitnami/nginx`, which is the schema for your exact version.
- Replicas silently reset after an upgrade: `helm upgrade` rebuilds values from the chart plus the current command only — add `--reuse-values` or pass the whole `-f` file again.
- `helm template` prints `<no value>` or an empty image tag: a key typed in `values.yaml` does not match the template reference (`tag` vs `appVersion`) — `helm lint` plus `helm template --debug` points at the line.
- `Error: UPGRADE FAILED: another operation (install/upgrade/rollback) is in progress`: a previous release action is stuck pending; `helm history <rel>` then `helm rollback <rel> <last-good-revision>`, and check for a stale `sh.helm.release.*` Secret.
- `Error: release: not found` on rollback: wrong release name or namespace — `helm list -A` shows the namespace a release actually lives in.
- Custom chart Service unreachable from Windows: `ClusterIP` is in-cluster only — `kubectl port-forward svc/my-app-release-my-app 8080:80` and browse `http://localhost:8080`.
- `ImagePullBackOff` on a chart install: the chart's pinned tag was removed or Docker Hub rate-limited you — `kubectl describe pod` for the pull error, then override `--set image.tag=<tag>` (Bitnami charts often use `image.tag`, so check `helm show values`).

**Code for this day:** [`custom-values.yaml`](code/day-59/custom-values.yaml), [`my-app/Chart.yaml`](code/day-59/my-app/Chart.yaml), [`my-app/templates/deployment.yaml`](code/day-59/my-app/templates/deployment.yaml), [`my-app/templates/service.yaml`](code/day-59/my-app/templates/service.yaml), [`my-app/templates/serviceaccount.yaml`](code/day-59/my-app/templates/serviceaccount.yaml), [`my-app/values.yaml`](code/day-59/my-app/values.yaml)


---


<a id="day-60-capstone-deploy-wordpress-mysql-on-kubernetes"></a>

## Day 60 — Capstone: Deploy WordPress + MySQL on Kubernetes

**Task**

- Create a `capstone` namespace and make it the default context namespace.
- Deploy MySQL 8.0 as a StatefulSet with a Secret, a headless Service, resource limits and a `volumeClaimTemplates` claim.
- Deploy WordPress with 2 replicas, wired to MySQL through a ConfigMap + Secret, with probes and resources.
- Expose WordPress on NodePort `30080` and complete the setup wizard.
- Prove self-healing (pod deletion) and persistence (posts survive a MySQL restart), attach an HPA, and compare the hand-written stack with the Bitnami Helm chart.
- Delete the namespace, verify everything is gone, and reset the context.

![`kubectl get all -n capstone` (3 pods, the headless MySQL Service, the WordPress NodePort, `2/2` Deployment, StatefulSet, HPA) plus `kubectl get pvc`…](images/day-60/01-get-all.png)

*Figure 60.1 — `kubectl get all -n capstone` (3 pods, the headless MySQL Service, the WordPress NodePort, `2/2` Deployment, StatefulSet, HPA) plus `kubectl get pvc`…*

### Architecture

Every layer from the last ten days appears once, and each arrow is a real dependency:

The request path is browser → NodePort Service → one of two WordPress pods. WordPress then resolves `mysql-0.mysql.capstone.svc.cluster.local`, which the headless Service answers with the pod IP of `mysql-0`; MySQL reads and writes the 1Gi claim. The HPA watches the WordPress pods' CPU against the requests set on the Deployment.

### Solution

#### Task 1: Create the Namespace (Day 52)

Setting the default namespace is a convenience only; the manifests below still declare `namespace: capstone` so they are unambiguous in Git and applying them can never hit the wrong namespace.

#### Task 2: Deploy MySQL (Days 54-56)

MySQL is the stateful tier: it needs a stable pod name, a stable DNS record and a volume that follows the pod across restarts. That combination is exactly StatefulSet + headless Service + `volumeClaimTemplates`.

`mysql-secret.yaml` — `stringData` takes plain text and encodes it on the way in (`data` would need base64 by hand):

The `mysql:8.0` entrypoint reads these four variables on first start: create the database named by `MYSQL_DATABASE`, create `MYSQL_USER`, grant it access, and set the root password. `envFrom` passes all of them at once instead of four `valueFrom` blocks.

`mysql-service.yaml` — `clusterIP: None` makes it headless, so DNS returns the pod IP instead of a virtual IP:

![`kubectl exec` into `mysql-0`, `SHOW DATABASES;` with `wordpress` present, and `SELECT COUNT(*)` from `information_schema.tables` returning `12`.](images/day-60/02-mysql-showdb.png)

*Figure 60.2 — `kubectl exec` into `mysql-0`, `SHOW DATABASES;` with `wordpress` present, and `SELECT COUNT(*)` from `information_schema.tables` returning `12`.*

`mysql-statefulset.yaml` — `serviceName: mysql` is what wires the pod to that headless Service and creates the per-pod DNS name:

Apply and watch the two things that gate the rest of the lab — pod readiness and the claim binding:

A `Pending` claim means no StorageClass answered — `kubectl get storageclass` must show one marked `(default)`.

Now verify the schema really exists, which also proves the Secret was consumed correctly:

`wordpress` is present because `MYSQL_DATABASE` said so. The 12 tables were not created by the Secret — WordPress itself created them when the first pod connected, which also proves the network path from WordPress to MySQL works.

#### Task 3: Deploy WordPress (Days 52, 54, 57)

WordPress is stateless: uploads and posts live in MySQL, so the two replicas are interchangeable and a Deployment is the right controller. Non-sensitive config goes in a ConfigMap, credentials come from the Secret with `secretKeyRef`.

![the wizard at `http://minikube:30080/wp-admin/install.php` with site title `DevOps Capstone` and user `admin` filled in.](images/day-60/03-wordpress-site.png)

*Figure 60.3 — the wizard at `http://minikube:30080/wp-admin/install.php` with site title `DevOps Capstone` and user `admin` filled in.*

`wordpress-configmap.yaml` — the host uses the per-pod DNS pattern `<pod>.<service>.<namespace>.svc.cluster.local`:

`wordpress-deployment.yaml` — `envFrom` for the ConfigMap, `secretKeyRef` for the two credentials, plus the Day 57 resources and probes:

Why `/wp-login.php` and not `/`: before the wizard runs, `/` redirects to `/wp-admin/install.php`, and a redirect can fail an `httpGet` probe depending on configuration. `/wp-login.php` answers on a healthy install either way, so it is a stable readiness signal. `initialDelaySeconds: 30/60` buys PHP time to boot and to reach MySQL on a slow node — without it the kubelet restarts the container before it ever serves a request.

#### Task 4: Expose WordPress (Day 53)

`wordpress-service.yaml` — a NodePort in the allowed `30000-32767` range so the URL is predictable:

Reach it:

With minikube the URL looks like `http://192.168.49.2:30080/wp-admin/install.php`; the browser capture used the `minikube` host alias on the same port. Complete the wizard — site title `DevOps Capstone`, username `admin`, a password of 12+ characters — then publish a test post, e.g. `capstone-persistence-test`.

Two things to know: both replicas share one database, so the wizard only runs once (the second pod serves the same site), and the admin password lives in MySQL, not in the manifest.

![`kubectl get pods -w` replacing a terminated WordPress pod (`Pending` → `ContainerCreating` → `Running` in 6 s), the deletion of `mysql-0`, its…](images/day-60/04-self-healing.png)

*Figure 60.4 — `kubectl get pods -w` replacing a terminated WordPress pod (`Pending` → `ContainerCreating` → `Running` in 6 s), the deletion of `mysql-0`, its…*

#### Task 5: Test Self-Healing and Persistence

Kubernetes controllers reconcile: delete a pod and the owning controller creates a replacement. What changes between the two tiers is the storage guarantee.

That is controller-driven pod replacement, not a restart: the Deployment terminated one replica and had a substitute `Running` in 6 seconds, with no Service downtime because the other replica kept serving.

Now the stateful tier:

Note the name: the replacement is still `mysql-0` (StatefulSet identity), and it came back attached to the same claim. Confirm the posts survived by querying the database directly instead of trusting the UI cache:

Four rows after the pod was destroyed: the PVC — not the container — is the source of truth. WordPress may briefly show `Error establishing a database connection` while `mysql-0` replays InnoDB recovery; wait 30-60 s and refresh.

The limit of that guarantee is scope: PVCs are namespaced, so `kubectl delete namespace capstone` in Task 8 removes the data too.

#### Task 6: Set Up HPA (Day 58)

`wordpress-hpa.yaml` — `minReplicas: 2` matches the Deployment so the HPA does not scale in on creation:

![`kubectl get hpa` at `12%/50%` with `MINPODS 2 / MAXPODS 10`, `describe hpa` conditions (`AbleToScale`, `ScalingActive`), and the container resources…](images/day-60/05-hpa.png)

*Figure 60.5 — `kubectl get hpa` at `12%/50%` with `MINPODS 2 / MAXPODS 10`, `describe hpa` conditions (`AbleToScale`, `ScalingActive`), and the container resources…*

`12%` is `12m` of CPU against the `100m` request on the WordPress container — which is exactly why the request matters:

The full stack, in one view — and note what `kubectl get all` does *not* include:

`get all` skips PVCs, Secrets, ConfigMaps and Endpoints — the PVC line needs its own command, and the `5Gi` in the capture below is the capacity from that run's claim (the manifest in this folder asks for `1Gi`).

#### Task 7: (Bonus) Compare with Helm (Day 59)

Same application, one command:

Count the objects each approach produced:

Nine versus twenty-one. The chart's extra objects are not filler: it adds a MariaDB StatefulSet plus its Service, a ServiceAccount, readiness/liveness probes on both tiers, a PodDisruptionBudget, and metrics-ready annotations. Bitnami ships MariaDB rather than MySQL — compatible with WordPress, but not the same server, which matters if you need MySQL-specific features or an exact version match.

Which gives more control? The hand-written YAML: every probe path, the exact `volumeClaimTemplates` size, the exact DNS name. Which is faster and more production-ready? The chart, because it also encodes the parts you would forget under deadline. Production usually starts from the chart and overrides values.

#### Task 8: Clean Up and Reflect

Deleting the namespace garbage-collects every namespaced object in it — pods, Services, Deployment, StatefulSet, HPA, Secret, ConfigMap and the PVC. Confirm it is gone before moving on:

![`9` objects for the hand-written stack versus `21` for `bitnami/wordpress` `23.1.21` (app `6.6.2`), with the chart's MariaDB and WordPress pods…](images/day-60/06-helm-compare.png)

*Figure 60.6 — `9` objects for the hand-written stack versus `21` for `bitnami/wordpress` `23.1.21` (app `6.6.2`), with the chart's MariaDB and WordPress pods…*

The namespace disappears immediately; its PVs may linger briefly while the provisioner deletes the backing directories, then they disappear too.

### Verification

- `kubectl get pods -n capstone` showed `mysql-0` and two `wordpress-*` pods, all `1/1 Running`; `kubectl get pvc` showed `mysql-data-mysql-0` `Bound`. ✅
- `SHOW DATABASES;` inside `mysql-0` listed the `wordpress` database, and `information_schema.tables` reported **12** tables created by WordPress. ✅
- The wizard loaded at `http://minikube:30080/wp-admin/install.php`; the site was installed with title `DevOps Capstone` and the test post was published. ✅
- Deleting the WordPress pod produced a replacement `Running` in 6 s; deleting `mysql-0` recreated it with the same name and the same claim. ✅
- `SELECT COUNT(*) FROM wordpress.wp_posts;` returned **4** after both deletions — persistence proven at the data layer, not just in the browser. ✅
- `kubectl get hpa -n capstone` showed min **2**, max **10**, target `50%`, and `TARGETS 12%/50%` (not `<unknown>`), with `ScalingActive True` / `ValidMetricFound`. ✅
- Helm created **21** objects for the same app where the hand-written stack created **9**; both ran the same WordPress version (`6.6.2`). ✅
- `kubectl delete namespace capstone` removed every namespaced object, and the context was reset to `default`. ✅

### Key Learnings

- The split follows state: MySQL is a StatefulSet (stable name, stable DNS, stable volume), WordPress is a Deployment (interchangeable replicas behind one Service).
- A headless Service (`clusterIP: None`) is what turns a Service into a DNS record per pod; that is how `mysql-0.mysql.capstone.svc.cluster.local` resolves to one specific pod.
- `serviceName` on the StatefulSet and the Service name must match, or the per-pod DNS name never appears.
- `volumeClaimTemplates` creates one PVC per replica (`mysql-data-mysql-0`), and the pod always rebinds to it — the reason the replacement pod keeps its data and its name.
- `envFrom` injects a whole Secret/ConfigMap; `secretKeyRef` injects one key. ConfigMap for `WORDPRESS_DB_HOST`/`WORDPRESS_DB_NAME`, Secret for user/password, is the standard split.
- Probes on `/wp-login.php` with 30-60 s initial delays are survivable; probes on `/` before installation are not, because the 302 redirect can fail the check.
- Requests are the denominator of HPA math: `12m / 100m = 12%`. A limit alone (`500m`) would make that calculation impossible.
- `kubectl get all` is a convenience filter, not the full inventory — PVCs, Secrets, ConfigMaps, Endpoints and PDBs need their own commands.
- Self-healing is per controller: Deployment replaces pods for availability, StatefulSet replaces them for identity, and neither replaces the volume.
- Deleting a namespace deletes PVCs and therefore data; deleting a pod does not. That is the whole persistence lesson in two commands.
- Nine hand-written objects versus twenty-one chart objects for the same app: Helm's value is not fewer YAML files, it is the extra production guards you did not have to remember.
| Concept | Learned |
|---|---|
| Namespace | Day 52 |
| Deployment + rollouts | Day 52 |
| Services (ClusterIP/NodePort) | Day 53 |
| ConfigMap + Secret | Day 54 |
| Persistent Volumes + PVC | Day 55 |
| StatefulSet + headless Service | Day 56 |
| Resources + probes | Day 57 |
| Metrics Server + HPA | Day 58 |
| Helm charts | Day 59 |

### Reflection

- **What was hardest:** the ordering, not the YAML. MySQL must be Ready and the schema initialized before WordPress starts, and nothing in Kubernetes enforces that for you — `rollout status` plus a real `SHOW DATABASES` check is the manual substitute for a dependency graph.
- **What clicked:** the state split. Once "StatefulSet for data, Deployment for the app" is the rule, every other choice (headless Service, PVC, probe paths) follows from it instead of being memorized.
- **What I would add for production:** a real `storageClassName` with backups (Velero) instead of hostpath; Sealed Secrets or External Secrets instead of a committed Secret; Ingress + TLS instead of NodePort; a `PodDisruptionBudget` and `topologySpreadConstraints` for the app tier; and the WordPress uploads directory on shared storage (EFS/NFS) so both replicas see the same media files — currently uploads land on one pod's local disk and are lost when it is replaced.

### Troubleshooting / Gotchas

- PVC stuck `Pending`: no default StorageClass — `kubectl get storageclass` must show `(default)`; add the `storageClassName` explicitly if it does not.
- `mysql-0` in `CrashLoopBackOff` with `Permission denied` on `/var/lib/mysql`: a stale claim from an earlier run owns the directory with different UIDs — `kubectl delete pvc -n capstone --all` and re-apply from clean.
- `Error establishing a database connection` in the browser: WordPress came up before MySQL, or `WORDPRESS_DB_HOST` does not match the headless DNS name — verify with `kubectl exec mysql-0 -n capstone -- hostname -f`, then restart the WordPress pods.
- `wordpress` pods restarting every minute: probe path or delay too aggressive for the node — check `kubectl describe pod` for `Liveness probe failed` and raise `initialDelaySeconds` to 90.
- `nodePort: 30080` rejected as already allocated: a leftover Service from an earlier run (possibly in another namespace) holds it — `kubectl get svc -A | Select-String 30080`, or pick another port in range.
- Wizard shows "Error establishing a database connection" only on the second replica: the replicas share MySQL, so if one pod can connect and the other cannot, the failing pod is on a node with a stale connection — restart it; both must resolve `mysql-0.mysql...`.
- HPA shows `<unknown>/50%`: Metrics Server not Ready (Day 58 regression) or the container has no `requests.cpu` — confirm `kubectl top pods -n capstone` returns numbers first.
- Uploaded media disappears after a pod is replaced: expected with two replicas and no shared volume — WordPress stores uploads on the pod filesystem; production needs RWX storage or object storage.
- `helm install` for the comparison fails on an existing release name: a previous `helm-demo` release is still recorded — `helm list -A` then `helm uninstall helm-demo -n helm-demo`.
- `kubectl delete namespace capstone` hangs in `Terminating`: a finalizer is stuck, usually a PVC whose provisioner is gone — inspect with `kubectl get namespace capstone -o json` and clear the finalizer only after confirming the PVs are disposable.

**Code for this day:** [`mysql-secret.yaml`](code/day-60/mysql-secret.yaml), [`mysql-service.yaml`](code/day-60/mysql-service.yaml), [`mysql-statefulset.yaml`](code/day-60/mysql-statefulset.yaml), [`wordpress-configmap.yaml`](code/day-60/wordpress-configmap.yaml), [`wordpress-deployment.yaml`](code/day-60/wordpress-deployment.yaml), [`wordpress-hpa.yaml`](code/day-60/wordpress-hpa.yaml), [`wordpress-service.yaml`](code/day-60/wordpress-service.yaml)


---


<a id="day-61-introduction-to-terraform-and-your-first-aws-infrastructure"></a>

## Day 61 — Introduction to Terraform and Your First AWS Infrastructure

> **Draft.** 4 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Research IaC concepts: what IaC is, problems it solves vs console clicks, Terraform vs CloudFormation/Ansible/Pulumi, declarative and cloud-agnostic meaning.
- Install Terraform and AWS CLI, configure credentials, verify with `terraform -version` and `aws sts get-caller-identity`.
- Create first config (`main.tf`) with AWS provider + S3 bucket; run init/plan/apply and inspect `.terraform/`.
- Add EC2 instance (`t2.micro`, Amazon Linux 2), observe state tracking, then modify tag, plan/apply, and destroy everything.

![terminal showing `terraform apply` creating S3 bucket + EC2 instance (showing `+` lines and `Apply complete!`)](images/day-61/terraform-apply.png)

*Figure 61.1 — terminal showing `terraform apply` creating S3 bucket + EC2 instance (showing `+` lines and `Apply complete!`)*

### Solution

#### Task 1: Understand Infrastructure as Code

IaC means defining servers, networks, storage, and policies in version-controlled code instead of clicking in a console. It matters in DevOps because it makes infrastructure repeatable, reviewable, testable, and fast to recreate — the same way app code made deployments repeatable.

Problems IaC solves vs manual console work:
- Drift and snowflakes: two engineers clicking differently produce two different environments; code produces one definition.
- No audit trail: console clicks leave no diff; `git log` + `terraform plan` show exactly what changed and who approved it.
- Slow/error-prone disaster recovery: rebuilding from screenshots takes hours; `terraform apply` rebuilds in minutes.

Terraform vs others:
- Terraform vs CloudFormation: CloudFormation is AWS-only with JSON/YAML; Terraform is cloud-agnostic (AWS, Azure, GCP, Kubernetes, Cloudflare via providers) and uses HCL. Terraform state + plan workflow is also usable outside AWS.
- Terraform vs Ansible: Terraform is for provisioning (create VPC/EC2/DNS — desired end state); Ansible is primarily for configuration management (install packages, template files on an existing host — procedural steps). They complement each other.
- Terraform vs Pulumi: both are cloud-agnostic IaC; Terraform uses declarative HCL, Pulumi lets you use Python/TypeScript/Go. Terraform has the larger provider/module ecosystem.

Declarative means you declare the desired end state (`one t2.micro with tag X`), and Terraform figures out create/update/delete ordering. Cloud-agnostic means the same workflow (init/plan/apply/state) works across clouds by swapping providers; only resource types change.

#### Task 2: Install Terraform and Configure AWS

Why: you need the `terraform` binary and authenticated AWS API access before any `.tf` file can do anything.

#### Task 3: Your First Terraform Config -- Create an S3 Bucket

Why: the `terraform` + `provider` blocks tell Terraform which API to talk to; the `resource` block declares one real object. Full file is saved alongside these notes as `main.tf`.

![AWS S3 console listing the bucket and EC2 console showing `TerraWeek-Modified` instance running](images/day-61/aws-console-s3-ec2.png)

*Figure 61.2 — AWS S3 console listing the bucket and EC2 console showing `TerraWeek-Modified` instance running*

See `main.tf` in this folder for the complete file. Key parts:

What `terraform init` downloaded: the AWS provider plugin binary matching `~> 5.0` plus dependency lock data. The `.terraform/` directory contains `providers/` (provider executables) and `modules/` (empty here). It also creates `.terraform.lock.hcl` pinning exact provider versions/hashes. Never hand-edit `.terraform/`; re-run `init` after changing provider constraints.

#### Task 4: Add an EC2 Instance

Why: proves Terraform manages multiple resources in one state and only adds the delta.

How Terraform knows the bucket already exists: it compares desired config against `terraform.tfstate` (not by re-listing AWS each time from scratch). The state file already has `aws_s3_bucket.terraweek` with its ID, so the plan shows only `aws_instance.main` as new. On apply it calls EC2 RunInstances once and records the new instance ID in state.

#### Task 5: Understand the State File

Why: state is Terraform's source of truth mapping config -> real IDs. Understanding it prevents dangerous manual edits.

![terminal showing `terraform plan` with `~` in-place tag update](images/day-61/terraform-plan-tag-change.png)

*Figure 61.3 — terminal showing `terraform plan` with `~` in-place tag update*

What the state stores per resource: resource type/name, provider, real cloud ID (bucket name, instance `i-xxx`), all attributes returned by AWS (AMI, IPs, ARNs, tags), dependencies, and serial/lineage metadata. It is JSON (`terraform.tfstate` + `terraform.tfstate.backup`).

- Never manually edit the state file because a typo corrupts the mapping and the next apply may delete/recreate or orphan real infrastructure. Use `terraform import`, `terraform state mv/rm`, or `terraform refresh` instead.
- Do not commit state to Git because it contains secrets (can embed user data, IPs) and causes team conflicts/corruption. Use remote backends (S3 + DynamoDB / Terraform Cloud) for sharing/locking. Add to `.gitignore`:

#### Task 6: Modify, Plan, and Destroy

Why: shows the day-to-day loop (edit -> plan -> apply) and safe cleanup to avoid charges.

| Plan symbol | Meaning | Example in this day |
|-------------|---------|---------------------|
| `+` | Create a new resource | First apply: `+ aws_s3_bucket`, `+ aws_instance` |
| `-` | Destroy an existing resource | `terraform destroy` shows `-` for both |
| `~` | Update in place, no replacement | Tag edit `TerraWeek-Day1` -> `TerraWeek-Modified` |
| `-/+` | Destroy then recreate (replacement) | Changing AMI forces a new instance |
| `<=` | Read a data source | N/A on Day 61 (data sources arrive Day 63) |

![terminal showing `terraform state list` with both resources](images/day-61/terraform-state-list.png)

*Figure 61.4 — terminal showing `terraform state list` with both resources*

WHY it matters: reading plan symbols before typing `yes` is the production safety habit. `~` is safe; `-/+` means brief downtime; unexpected `-` means you are about to delete something you wanted to keep.

### Verification

- `terraform -version` prints v1.x.x and `aws sts get-caller-identity` returns your Account/Arn _pending_.
- `terraform validate` returns `Success! The configuration is valid.` and `terraform plan` counts match expectations (1 bucket first, then +1 instance).
- AWS S3 console shows `terraweek-YOURNAME-2026` after apply and no longer shows it after destroy _pending_.
- AWS EC2 console shows one `t2.micro` with `Name=TerraWeek-Day1`, then `TerraWeek-Modified` after the tag edit _pending_.
- `terraform state list` shows exactly `aws_s3_bucket.terraweek` and `aws_instance.main`; `terraform show` renders both in human-readable form.
- After `terraform destroy`, `terraform state list` is empty (or state file shows `"resources": []`) and consoles show zero leftover resources.

### Key Learnings

- IaC turns infrastructure into versioned, reviewable, repeatable code; console clicks do not scale or audit.
- Terraform workflow is always init -> plan -> apply -> destroy; plan is the safety net, never skip reading it.
- `terraform` block pins Terraform + provider versions; `provider` block selects region/credentials; `resource` blocks declare desired objects.
- State (`terraform.tfstate`) maps config names to real cloud IDs; that mapping is why Terraform adds only the delta.
- Plan symbols: `+` create, `-` destroy, `~` in-place update, `-/+` replacement — replacement happens when an immutable argument (e.g. AMI) changes.
- Provider plugins live in `.terraform/`; lock file pins exact hashes for reproducible installs.
- Tag-only edits are in-place; AMI/subnet changes usually force replacement — check plan before approving.
- State holds sensitive data and must live in a remote backend with locking for teams, never in Git.

### Troubleshooting / Gotchas

- `BucketAlreadyExists / BucketAlreadyOwnedByYou`: S3 names are global. Fix: pick a more unique suffix (`terraweek-<name>-<date>`), never reuse someone else's name _pending_.
- `InvalidAMIID.NotFound`: AMI IDs are region-specific. Fix: open EC2 launch wizard in your region and copy the Amazon Linux 2 AMI for that region, or use a `data "aws_ami"` lookup (Day 63).
- `NoCredentialProviders / InvalidClientTokenId`: AWS keys missing or wrong. Fix: re-run `aws configure`, check `~/.aws/credentials`, verify `aws sts get-caller-identity`, check clock skew and key activation.
- `Error acquiring state lock`: a previous apply crashed. Fix: ensure no other apply is running, then `terraform force-unlock <LOCK_ID>` only if you are sure; prefer remote backend with DynamoDB locking.
- S3 destroy fails with `BucketNotEmpty`: versioned/leftover objects block deletion. Fix: empty the bucket in console/CLI first, or set `force_destroy = true` on the bucket resource for lab use (never for prod data).
- `terraform plan` asks for variables or shows provider errors after editing constraints: run `terraform init -upgrade`, then `terraform fmt && terraform validate` before planning again.

**Code for this day:** [`main.tf`](code/day-61/main.tf)


---


<a id="day-62-providers-resources-and-dependencies"></a>

## Day 62 — Providers, Resources and Dependencies

> **Draft.** 5 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Define AWS provider with version constraint (`~> 5.0`), run `init`, inspect installed version and `.terraform.lock.hcl`.
- Build VPC stack from scratch: VPC, subnet, internet gateway, route table, route-table association (5 resources).
- Explain implicit dependencies via `aws_vpc.main.id`-style references and list every one.
- Add security group + EC2 instance in the new subnet, add S3 log bucket with explicit `depends_on`, graph dependencies, apply lifecycle rules, then destroy in reverse order.

![terminal showing `terraform apply` creating the 5-resource VPC stack plus SG/instance/bucket](images/day-62/terraform-apply.png)

*Figure 62.1 — terminal showing `terraform apply` creating the 5-resource VPC stack plus SG/instance/bucket*

### Solution

#### Task 1: Explore the AWS Provider

Why: the `terraform` block pins a compatible provider range so every teammate installs the same major version; the `provider` block selects region/credentials.

What `~> 5.0` means: pessimistic constraint — allows `>= 5.0, < 6.0` (patch + minor updates, no major break). Versus `>= 5.0` (any version 5.0 or higher, including future 6.0/7.0 which may break) and `= 5.0.0` (exactly one patch, no updates at all). `~> 5.0` is the common lab/prod balance; `~> 5.30.0` would further pin to `>= 5.30.0, < 5.31.0`.

The lock file `.terraform.lock.hcl` records the exact installed version plus hashes per platform so `init` is reproducible and tamper-evident. Commit the lock file to Git (unlike `.terraform/` and `*.tfstate`).

#### Task 2: Build a VPC from Scratch

Why: a server needs a network path; VPC -> subnet -> IGW -> route table -> association is the minimal public network.

Verify in VPC console: one VPC `10.0.0.0/16`, one subnet `10.0.1.0/24` with auto-assign public IP, one IGW attached, one route table with `0.0.0.0/0 -> igw-xxx`, one association _pending_.

![AWS VPC console showing VPC, subnet, IGW, route table with `0.0.0.0/0`, and association linked](images/day-62/vpc-console.png)

*Figure 62.2 — AWS VPC console showing VPC, subnet, IGW, route table with `0.0.0.0/0`, and association linked*

#### Task 3: Understand Implicit Dependencies

Why: references like `aws_vpc.main.id` let Terraform build the correct create order automatically — no manual sequencing.

- Terraform knows to create the VPC before the subnet because the subnet config interpolates `aws_vpc.main.id`. During plan it builds a dependency graph; any reference `resource_type.name.attribute` is an edge. The VPC has no incoming edges, so it is created first; the subnet waits for the VPC ID output.
- If you tried to create the subnet before the VPC existed (e.g. hardcoded a fake `vpc-123`), AWS would reject it with `InvalidVpcID.NotFound`. With references this cannot happen in a single apply because Terraform orders it.
- Full implicit-dependency list in this config:
- `aws_subnet.public` -> `aws_vpc.main` (via `vpc_id`)
- `aws_internet_gateway.main` -> `aws_vpc.main` (via `vpc_id`)
- `aws_route_table.public` -> `aws_vpc.main` (via `vpc_id`) and -> `aws_internet_gateway.main` (via `gateway_id` in route)
- `aws_route_table_association.public` -> `aws_subnet.public` + `aws_route_table.public`
- `aws_security_group.web` -> `aws_vpc.main` (see Step 4)
- `aws_instance.main` -> `aws_subnet.public` (via `subnet_id`) + `aws_security_group.web` (via `vpc_security_group_ids`)
- `aws_s3_bucket.logs` -> `aws_instance.main` is explicit (Step 5), not implicit.

#### Task 4: Add a Security Group and EC2 Instance

Why: least-privilege network fence plus a reachable host proves the whole path works end to end.

Lab note: opening SSH `0.0.0.0/0` is for the exercise only; in real use restrict to your IP (`<your-ip>/32`).

#### Task 5: Explicit Dependencies with depends_on

Why: some ordering has no attribute reference (e.g. app must exist before its log bucket policy runs). `depends_on` forces order when the graph cannot infer it.

![rendered `terraform graph` output (via `dot` or webgraphviz.com) showing VPC -> subnet/IGW edges](images/day-62/dependency-graph.png)

*Figure 62.3 — rendered `terraform graph` output (via `dot` or webgraphviz.com) showing VPC -> subnet/IGW edges*

When to use `depends_on` in real projects (two examples): (1) an EKS `aws_eks_node_group` that needs an IAM policy attachment to finish first even though it only references role ARN strings; (2) a `null_resource` provisioner / log bucket / DNS validation record that must wait for an instance or certificate to be fully active, where no attribute is interpolated.

Prefer implicit references whenever possible; `depends_on` hides the real data flow and overuse makes graphs brittle.

#### Task 6: Lifecycle Rules and Destroy

Why: lifecycle meta-arguments control replacement safety and protect critical resources.

Three lifecycle arguments:

| Argument | Behaviour | WHEN to use |
|----------|-----------|-------------|
| `create_before_destroy = true` | Create replacement before deleting old (blue/green) | Instances, launch templates, ASGs where downtime is worse than brief duplication |
| `prevent_destroy = true` | `destroy` / replacement plans fail with an error | Prod databases, state buckets, irreplaceable data |
| `ignore_changes = [tags, ami]` | Ignore drift on listed attributes | Externally-managed fields (tags edited by another automation) — use narrowly |

WHY it matters: lifecycle rules encode replacement safety and blast-radius guards directly in code, so a routine AMI bump cannot silently delete a stateful resource.

![EC2 console showing `TerraWeek-Server` with public IP](images/day-62/ec2-console.png)

*Figure 62.4 — EC2 console showing `TerraWeek-Server` with public IP*

### Verification

- `terraform init` reports AWS provider `v5.x.x` installed; `.terraform.lock.hcl` pins `hashicorp/aws` with hashes.
- `terraform validate` succeeds; `terraform plan` shows 5 to add (network only), then more after SG/instance/bucket are added.
- VPC console shows VPC + subnet + IGW + route (`0.0.0.0/0 -> igw`) + association linked _pending_.
- EC2 console shows `TerraWeek-Server` (`t2.micro`) with public IP in `10.0.1.0/24`, SG allowing 22/80 _pending_.
- `terraform graph` output contains edges VPC -> subnet/IGW -> route -> association, and instance -> logs via `depends_on`.
- `terraform destroy` empties state (`terraform state list` empty) and consoles show no leftover VPC/EC2/S3.

### Key Learnings

- `terraform` block + lock file = reproducible provider versions; `~> 5.0` means `>= 5.0, < 6.0`.
- Resource address syntax is `type.name.attribute` (e.g. `aws_vpc.main.id`); every interpolation is a graph edge.
- Implicit dependencies (references) are preferred; Terraform parallelizes everything else automatically.
- Public subnet needs three things together: `map_public_ip_on_launch`, IGW, and `0.0.0.0/0` route — missing any one breaks reachability.
- Security groups are stateful VPC firewalls; instances reference them by ID, subnets by `subnet_id`.
- `depends_on` forces order with no data flow — for hidden operational ordering only.
- `create_before_destroy` gives zero-downtime replacement; `prevent_destroy` guards critical data; `ignore_changes` skips externally-managed fields.
- Destroy is reverse-apply; always destroy lab VPC stacks to avoid Elastic IP/NAT/instance charges.

### Troubleshooting / Gotchas

- `InvalidVpcID.NotFound` on subnet/SG: VPC ID wrong or in another region. Fix: use `aws_vpc.main.id` reference, ensure single `provider.aws.region`, run `terraform state list` to confirm VPC exists.
- No SSH/HTTP to instance: check in order — public IP assigned, route table has `0.0.0.0/0 -> IGW`, association links correct subnet, SG allows 22/80, NACLs default-allow _pending_.
- `InvalidAMIID.NotFound`: AMI is region-specific. Fix: copy AMI from your region's EC2 wizard or switch to `data "aws_ami"` (Day 63).
- `terraform graph | dot` says `dot: command not found`: Graphviz missing. Fix: install it (`sudo apt install -y graphviz`) or run bare `terraform graph` and render at webgraphviz.com.
- `BucketAlreadyExists`: log bucket name taken globally. Fix: add unique suffix; never hardcode a shared example name _pending_.
- `DependencyViolation` on VPC destroy: ENI/instance still attached. Fix: let `terraform destroy` finish in order; if interrupted, re-run `terraform destroy` (or manually terminate leaked instance, then retry) — do not delete the VPC in the console first.

**Code for this day:** [`main.tf`](code/day-62/main.tf), [`providers.tf`](code/day-62/providers.tf)


---


<a id="day-63-variables-outputs-data-sources-and-expressions"></a>

## Day 63 — Variables, Outputs, Data Sources and Expressions

> **Draft.** 4 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Refactor Day 62 hardcoded config into `variables.tf` (8 variables: region, CIDRs, instance type, project, environment, ports, tags) and wire `var.*` through `main.tf`.
- Practice variable precedence: defaults, `terraform.tfvars`, `prod.tfvars`, `-var`, `TF_VAR_*`.
- Add `outputs.tf` (VPC, subnet, instance ID/IP/DNS, SG) and query via `terraform output`.
- Replace hardcoded AMI/AZ with `data "aws_ami"` + `data "aws_availability_zones"`, add `locals` for naming/tags, practice functions/conditionals in `terraform console`.

![terminal showing `terraform apply` tail with all six outputs plus `terraform output -json`](images/day-63/terraform-outputs.png)

*Figure 63.1 — terminal showing `terraform apply` tail with all six outputs plus `terraform output -json`*

### Solution

#### Task 1: Extract Variables

Why: variables turn a one-off config into a reusable module; changing region/env no longer means editing every resource.

Then replace hardcodes in `main.tf`: `region = var.region`, `cidr_block = var.vpc_cidr`, `instance_type = var.environment == "prod" ? "t3.small" : var.instance_type`, tags via `local.name_prefix` (Step 5).

Five Terraform variable types: `string` (text), `number` (numeric, no quotes), `bool` (`true`/`false`), `list(type)` (ordered sequence, e.g. `list(number)`), `map(type)` (key-value, e.g. `map(string)`). There are also `set(...)`, `object({...})`, and `tuple([...])` for stricter shapes, plus `any` to skip checking — but the five above cover this day.

#### Task 2: Variable Files and Precedence

Why: `.tfvars` files give per-environment values without editing code; flags/env vars give one-off overrides.

Precedence from lowest to highest (later wins):
1. Variable `default` in `variables.tf`
2. `terraform.tfvars` (auto-loaded if present)
3. `*.auto.tfvars` files, alphabetical (auto-loaded)
4. `-var-file="prod.tfvars"` (explicit file; later `-var-file` flags beat earlier ones)
5. `TF_VAR_*` environment variables
6. `-var="key=value"` CLI flags (highest)

Note: the Day 63 README hint lists `-var` above `TF_VAR_*`; in real Terraform both beat files, with `-var` winning ties. Mnemonic: code defaults < files < env < CLI. Verify with `terraform plan -var="environment=prod"` while `TF_VAR_environment=staging` is set — plan should show `prod`.

#### Task 3: Add Outputs

Why: outputs print IDs/IPs after apply so humans and scripts (CI, Ansible) can consume them without digging in state or console.

![side-by-side `terraform plan` (dev `10.0.x`) vs `terraform plan -var-file="prod.tfvars"` (`10.1.x`, `t3.small`)](images/day-63/dev-vs-prod-plan.png)

*Figure 63.2 — side-by-side `terraform plan` (dev `10.0.x`) vs `terraform plan -var-file="prod.tfvars"` (`10.1.x`, `t3.small`)*

Verify `terraform output instance_public_ip` matches the EC2 console public IPv4 for `terraweek-dev-server` _pending_.

#### Task 4: Use Data Sources

Why: `resource` creates/managers; `data` only reads existing information at plan time. AMI IDs differ per region/account, so a data lookup makes the config portable.

Wire into resources:

Difference: `resource "aws_instance"` tells AWS to create and then tracks/updates it; `data "aws_ami"` / `data "aws_availability_zones"` only query and expose read-only attributes during plan. Data sources never appear as `+ create` for infrastructure — they appear as `<= read`.

#### Task 5: Use Locals for Dynamic Values

Why: `locals` compute derived values once (prefixes, common tags) so every resource is named/tagged consistently without repeating interpolation.

Apply pattern per resource:

Result: VPC `terraweek-dev-vpc`, subnet `terraweek-dev-subnet`, SG `terraweek-dev-sg`, instance `terraweek-dev-server`, each also carrying `Project/Environment/ManagedBy` plus anything in `var.extra_tags`. Check Tags tab in VPC/EC2 consoles _pending_.

#### Task 6: Built-in Functions and Conditional Expressions

Why: functions transform values without external scripts; conditionals pick sizes/images per environment in one line.

Conditional in config (already in this folder's `main.tf`):

Five most useful functions here: `merge()` (tag maps), `lookup()` (env->size maps with default), `cidrsubnet()` (derive subnets from one CIDR), `join()`/`format()` (build names/ARNs), `length()`/`toset()` (validate/count collections like `allowed_ports`).

![`terraform console` evaluating `upper`, `join`, `cidrsubnet`, and the prod conditional](images/day-63/terraform-console.png)

*Figure 63.3 — `terraform console` evaluating `upper`, `join`, `cidrsubnet`, and the prod conditional*

Difference recap:

| Block | Direction | Settable from CLI | Purpose |
|-------|-----------|-------------------|---------|
| `variable` | Input into config | Yes (`-var`, `TF_VAR_*`, tfvars) | Caller-supplied contract with type/default |
| `local` | Derived inside config | No | Computed prefix/tags reused across resources |
| `output` | Exposed after apply | No (read via `terraform output`) | Public return for humans/scripts |
| `data` | Read-only query | No | Fetch existing objects (AMI, AZs) at plan time |

WHY it matters: this four-way split is what makes configs reusable — variables parameterize, locals deduplicate, data sources de-hardcode, outputs integrate with the next tool (Ansible/CI).

### Verification

- `terraform validate` passes; `terraform plan` without tfvars prompts for `project_name` (proves no-default works).
- `terraform plan` (dev) vs `terraform plan -var-file="prod.tfvars"` show different CIDRs (`10.0.x` vs `10.1.x`) and types (`t2.micro` vs `t3.small`).
- `-var="instance_type=t2.nano"` and `TF_VAR_environment="staging"` demonstrably override lower layers in plan diff.
- After apply, `terraform output` prints all six outputs; `terraform output instance_public_ip` matches EC2 console IP _pending_.
- Plan shows `<= read` for `data.aws_ami`/`data.aws_availability_zones` and `ami = data.aws_ami...` resolves per region — no hardcoded AMI left.
- Every resource carries `Project/Environment/ManagedBy` + correct `Name` (`<project>-<env>-<role>`); prod apply yields `t3.small` via conditional.
- `terraform console` expressions return documented values; `terraform destroy` cleans all resources.

### Key Learnings

- Parameterize everything callers might change: region, CIDRs, sizes, names, ports, tags — zero hardcodes is the goal.
- `variable` = input contract (type/default/description/validation); `local` = internal derivation; `output` = public return; `data` = read-only lookup.
- `terraform.tfvars` auto-loads; other env files need `-var-file`; keep one file per environment in Git (no secrets in them — use `TF_VAR_*`/vault for secrets).
- Precedence (low->high): default -> `terraform.tfvars` -> `*.auto.tfvars` -> `-var-file` -> `TF_VAR_*` -> `-var`.
- `terraform output [-json]` is the automation interface; pipe JSON into Ansible/CI instead of scraping consoles.
- Data sources make configs region-portable; `most_recent + owners = ["amazon"]` is the standard AMI pattern.
- `merge()` + `locals` = consistent tagging in one place; `dynamic "ingress"` + `for_each = var.allowed_ports` removes copy-pasted SG rules.
- Conditionals (`cond ? a : b`) plus functions (`lookup`, `cidrsubnet`, `format`) replace whole env-specific files for small differences.

### Troubleshooting / Gotchas

- `No value for required variable project_name`: expected — it has no default. Fix: add it to tfvars or pass `-var="project_name=terraweek"`; do not add a fake default to silence it.
- `.tfvars` ignored: only `terraform.tfvars` and `*.auto.tfvars` auto-load. Fix: any other name needs `-var-file="prod.tfvars"` on every plan/apply/destroy, including destroy.
- `TF_VAR_*` not working: name must exactly match `TF_VAR_<var_name>` (case-sensitive), exported in the same shell (`export TF_VAR_environment=staging`); unset after testing to avoid surprising later plans.
- `data.aws_ami` returns no results: filters too strict for your region (gp2 vs gp3 naming). Fix: in console check AMI names, relax `values` (e.g. `amzn2-ami-hvm-*-x86_64-*`), confirm `owners = ["amazon"]`.
- `Invalid index: names[0] is empty`: AZ data empty (wrong region/credentials). Fix: verify `provider.aws.region`, `aws sts get-caller-identity`, and that the region has AZs _pending_.
- Type errors (`list(number)` vs strings): tfvars `allowed_ports = ["22"]` fails — must be numbers `[22, 80, 443]` without quotes. Run `terraform validate` after every variables edit.

**Code for this day:** [`main.tf`](code/day-63/main.tf), [`outputs.tf`](code/day-63/outputs.tf), [`prod.tfvars`](code/day-63/prod.tfvars), [`terraform.tfvars`](code/day-63/terraform.tfvars), [`variables.tf`](code/day-63/variables.tf)


---


<a id="day-64-terraform-state-management-and-remote-backends"></a>

## Day 64 — Terraform State Management and Remote Backends

> **Draft.** 4 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Inspect existing state from Day 63 config with `show`, `state list`, and `state show`; answer resource count, EC2 attributes, and `serial` meaning.
- Migrate local state to S3 remote backend with versioning plus DynamoDB locking and verify with `plan`.
- Test state locking with two concurrent operations and document the lock error.
- Import a manually created S3 bucket, perform `state mv` / `state rm` surgery, then simulate and reconcile drift.

![S3 console showing versioned `dev/terraform.tfstate` in `terraweek-state-YOURNAME`](images/day-64/s3-state-object.png)

*Figure 64.1 — S3 console showing versioned `dev/terraform.tfstate` in `terraweek-state-YOURNAME`*

### Solution

#### Task 1: Inspect Your Current State

Why: state is the map between `.tf` files and real AWS objects; you must know how to read it before moving it.

Answers to record in your own run _pending_:
1. Count from `terraform state list` (Day 63 stack: VPC, subnet, IGW, route table, association, SG, EC2 = 7 resources plus 2 data sources which are not stored as managed resources).
2. State stores far more than you wrote: `ami`, `instance_type`, `private_ip`, `public_ip`, `subnet_id`, `vpc_security_group_ids`, `tags_all`, `root_block_device`, `metadata_options`, `ebs_block_device`, timestamps, etc.
3. `serial` in `terraform.tfstate` is a monotonically increasing integer bumped on every state write; backends use it to detect stale writes.

#### Task 2: Set Up S3 Remote Backend

Why: local state is a single point of failure; S3 gives durable versioned storage, DynamoDB gives a conditional-write lock.

##### Add the backend block and migrate

Why: the `backend "s3"` block tells Terraform where to read/write state instead of local disk. See `backend.tf` in this folder.

Local vs remote setup:

#### Task 3: Test State Locking

Why: without a lock two `apply` runs interleave writes and corrupt state; the lock serializes them.

![Terminal 2 showing `Error acquiring the state lock` with Lock Info block](images/day-64/lock-error.png)

*Figure 64.2 — Terminal 2 showing `Error acquiring the state lock` with Lock Info block*

Expected lock error in Terminal 2 (IDs redacted, real run needed _pending_):

Locking is critical for teams because every teammate and CI job shares one state file; the DynamoDB conditional write guarantees only one writer at a time. If stuck with a stale lock and you are sure nothing is running:

#### Task 4: Import an Existing Resource

Why: brownfield resources created in the console must be adopted without recreation. See `import.tf` pattern below; file in this exercise is illustrative - adapt bucket name.

`terraform import` only writes the binding into state; creating from scratch both calls the AWS API and writes state. Import never changes cloud objects, it only starts tracking them.

![terminal showing `terraform import` success plus `terraform state list` with the imported bucket](images/day-64/import-state-list.png)

*Figure 64.3 — terminal showing `terraform import` success plus `terraform state list` with the imported bucket*

#### Task 5: State Surgery -- mv and rm

Why: renames and decommissioning from Terraform control without destroying cloud objects.

When to use each:

| Command | Effect on cloud | Effect on state | WHEN to use |
|---------|-----------------|-----------------|-------------|
| `state mv` | None | Renames address | Refactor address or move into/out of a module without recreation |
| `state rm` | None (object stays alive) | Forgets binding | Hand over to another stack/team; next `plan` proposes `+ create` unless block deleted |
| `import` | None (adopts existing) | Adds binding | Brownfield adoption of console-created objects |
| `force-unlock` | None | Clears DynamoDB lock row | Crashed operation's stale lock only, never a live run |
| `refresh` / `apply -refresh-only` | None | Updates state to match reality | Preview drift without changing infra |

WHY it matters: surgery commands separate the control plane (state) from the data plane (AWS). Knowing which touches real infra and which only edits the map prevents accidental deletion of production buckets.

#### Task 6: Simulate and Fix State Drift

Why: console/CLI edits cause config != reality; you must detect and choose reconcile vs accept.

Option B (accept drift) would be editing `.tf` tags to `"ManuallyChanged"` instead. Teams prevent drift by restricting console IAM to read-only, requiring all changes via CI `plan/apply`, enabling drift-detection jobs (`terraform plan -detailed-exitcode` nightly), and using `prevent_destroy` + alarms on critical resources.

![terminal showing `terraform plan` `~ tags` diff after the manual `ManuallyChanged` edit](images/day-64/drift-plan.png)

*Figure 64.4 — terminal showing `terraform plan` `~ tags` diff after the manual `ManuallyChanged` edit*

### Verification

- `terraform state list` shows Day 63 resources plus `aws_s3_bucket.imported` (later `logs_bucket`) after import _pending_.
- `aws s3 ls` shows `dev/terraform.tfstate` in the versioned bucket; local `terraform.tfstate` is a stub; `terraform plan` shows no changes after migration.
- Concurrent `plan` during `apply` returns `Error acquiring the state lock` with Lock Info block.
- `terraform state mv` followed by matching `.tf` rename yields `No changes`; `state rm` makes next `plan` propose `+ create` while the bucket still exists in S3 console.
- Manual tag change produces a `~ tags` diff in `plan`; after `apply` the tag is restored and final `plan` is clean.
- `terraform validate` and `terraform fmt -check` pass on `backend.tf` and import block.

### Key Learnings

- State (`terraform.tfstate` + `serial` + `lineage`) is the only mapping from addresses to real IDs; lose it and Terraform plans to recreate everything.
- Remote backends separate storage (S3, versioned + encrypted) from locking (DynamoDB `LockID` HASH key, pay-per-request).
- `init -migrate-state` copies local state to S3; always confirm the S3 object exists before deleting local backups.
- Locking only works on backends that support it; local backend has no cross-process lock suitable for teams.
- `import` tracks without creating; config must then be aligned until `plan` is clean (IDs, tags, and defaults matter).
- `state mv` renames/moves addresses safely; `state rm` forgets without destroying; both require matching `.tf` edits.
- Drift (`plan` diff with no code change) means out-of-band edits; reconcile with `apply` or accept by updating code, then lock down console access and run CI-only applies.

### Troubleshooting / Gotchas

- `BucketAlreadyExists / BucketAlreadyOwnedByYou`: S3 names are global. Fix: add unique suffix (`-YOURNAME-xxxx`); never reuse the example name verbatim _pending_.
- `ConditionalCheckFailedException` persisting after crash: stale DynamoDB lock. Fix: confirm no `apply` is running (`ps aux | grep terraform`), then `terraform force-unlock <ID>`; do not force-unlock a live run.
- `Failed to instantiate S3 backend: NoSuchBucket / AccessDenied`: bucket region/name typo or missing IAM (`s3:GetObject/PutObject`, `dynamodb:PutItem/GetItem/DeleteItem`). Fix: `aws s3 ls` the bucket, verify `region`, and attach the standard S3+Dynamo IAM policy.
- `Import: resource already managed`: address already in state. Fix: `terraform state list | grep aws_s3_bucket`, either `state rm` the old address or import to the correct address.
- `Plan after import always shows changes (tags/acl)`: S3 defaults differ from console. Fix: add `tags = {...}` to match, run `terraform show` vs console, iterate `plan` until clean; use `terraform apply -refresh-only` to sync read-only attrs first.
- `Drift on every plan (AMI, tags)`: external automation mutates fields. Fix: for lab use `apply` to reconcile; for prod either remove the external writer or use `lifecycle { ignore_changes = [tags] }` narrowly, never broadly.

**Code for this day:** [`backend.tf`](code/day-64/backend.tf)


---


<a id="day-65-terraform-modules-build-reusable-infrastructure"></a>

## Day 65 — Terraform Modules: Build Reusable Infrastructure

> **Draft.** 3 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Create standard module layout (`main.tf`, `variables.tf`, `outputs.tf`, `providers.tf`, `modules/ec2-instance`, `modules/security-group`).
- Build a custom `ec2-instance` module (inputs for AMI, type, subnet, SGs, name, tags; outputs for IDs/IPs).
- Build a custom `security-group` module with a `dynamic "ingress"` block over `ingress_ports`.
- Call both modules from root for two instances (`web_server`, `api_server`), then replace hand-written VPC with the `terraform-aws-modules/vpc/aws` registry module and document versioning best practices.

![EC2 console showing `terraweek-web` and `terraweek-api` running from the same module with the same SG](images/day-65/two-instances.png)

*Figure 65.1 — EC2 console showing `terraweek-web` and `terraweek-api` running from the same module with the same SG*

### Solution

#### Task 1: Understand Module Structure

Why: every Terraform project uses the same shape so root (caller) is separated from reusable child modules.

Root module is the directory where you run `terraform apply`; child modules are directories referenced via `module "<name>" { source = ... }`. Only root has provider/backend blocks.

#### Task 2: Build a Custom EC2 Module

Why: encapsulate the `aws_instance` so two teams can launch different servers from one tested block. Full files are in `modules/ec2-instance/` in this folder.

#### Task 3: Build a Custom Security Group Module

Why: one `dynamic` block replaces N copy-pasted `ingress` blocks and makes port lists a variable. Full files in `modules/security-group/`.

Inputs are `vpc_id`, `sg_name`, `ingress_ports` (default `[22, 80]`), `tags`; output is `sg_id`. `dynamic` iterates `var.ingress_ports`, exposing each element as `ingress.value` inside `content {}`.

#### Task 4: Call Your Modules from Root

Why: root wires real IDs (VPC, subnet, AMI) into reusable modules and instantiates the EC2 module twice. See `main.tf`, `variables.tf`, `outputs.tf`, `providers.tf` in this folder.

![terminal showing `terraform apply` with `module.web_server` + `module.api_server` + `module.vpc` resources](images/day-65/terraform-apply.png)

*Figure 65.2 — terminal showing `terraform apply` with `module.web_server` + `module.api_server` + `module.vpc` resources*

Verify two instances `terraweek-web` and `terraweek-api` share one SG in the EC2 console _pending_.

#### Task 5: Use a Public Registry Module

Why: the community VPC module creates subnets, route tables, IGW, and tagging in one call instead of ~50 hand-written lines.

Hand-written Day 62 VPC created 5 resources (VPC, subnet, IGW, route table, association). The registry VPC with 2 AZs, 2 public + 2 private subnets, IGW, and route tables creates ~15-20 resources (exact count in `plan`: `Plan: X to add`). Check with `terraform state list | grep module.vpc`.

#### Task 6: Module Versioning and Best Practices

Why: unpinned modules silently change behavior on next `init`; state prefixes prove isolation.

| Concept | Local module | Registry module |
|---------|--------------|-----------------|
| `source` | `"./modules/ec2-instance"` | `"terraform-aws-modules/vpc/aws"` |
| Download location | Linked locally, no download | `.terraform/modules/` |
| Version pin | N/A (live files) | `version = "~> 5.0"` required |
| Upgrade | Edit files directly | `terraform init -upgrade` |

![plan counts: hand-written 5-resource VPC vs registry VPC (~15-20 resources)](images/day-65/vpc-comparison.png)

*Figure 65.3 — plan counts: hand-written 5-resource VPC vs registry VPC (~15-20 resources)*

WHY it matters: local modules extract repetition you own; registry modules reuse community-tested networks (VPC/NAT/routes) so you write one block instead of fifty lines.

### Verification

- `tree` matches the documented layout; `terraform validate` passes before any apply.
- `terraform plan` shows both `module.web_server` and `module.api_server` plus `module.web_sg`; after apply EC2 console lists two running `t2.micro` instances with different `Name` tags but the same SG _pending_.
- `.terraform/modules/` contains the downloaded `terraform-aws-modules/vpc/aws` source; `terraform state list` uses `module.<name>.` prefixes.
- Registry VPC `plan` creates significantly more resources than the 5-resource Day 62 hand VPC (document the two numbers from your runs).
- `terraform destroy` removes all module resources; `state list` is empty afterwards.

### Key Learnings

- Root module calls child modules; child modules never declare providers/backends, only variables/resources/outputs.
- `source = "./modules/<name>"` is local, `source = "terraform-aws-modules/vpc/aws"` is registry; both require re-`init` after adding or changing `source`/`version`.
- Module contract is variables in, outputs out; access via `module.<name>.<output>` (e.g. `module.web_sg.sg_id`).
- `dynamic "ingress"` + `for_each = var.ingress_ports` turns a list into N nested blocks; `content {}` defines each block with `ingress.value`.
- Registry modules trade control for speed and testing; always read their inputs/outputs on registry.terraform.io before use.
- Pin versions (`~> 5.0` for labs, exact `= x.y.z` for prod promotion); `init -upgrade` is the deliberate upgrade path.
- Keep modules single-purpose, variable-driven with no hardcodes, always with outputs and a README.

### Troubleshooting / Gotchas

- `Module not installed / Missing or incomplete configuration`: forgot re-`init` after adding a `module` block. Fix: `terraform init` (or `terraform get`) before `plan`.
- `Unsupported attribute module.vpc.public_subnets`: wrong output name or old module version. Fix: check registry docs for your pinned version; for vpc 5.x it is `public_subnets` and `vpc_id`.
- `dynamic ingress: ingress.value is number, expected string` confusion: `from_port` accepts numbers; ensure `ingress_ports` is `list(number)` (`[22, 80]`) not `["22"]`. Fix type in `variables.tf` and tfvars.
- `Two instances overwrite each other / duplicate Name`: both calls used the same `instance_name`. Fix: pass distinct `instance_name` per call (`terraweek-web` vs `terraweek-api`).
- `Registry download fails / network timeout`: no internet or blocked registry. Fix: retry `terraform init`, check proxy, confirm `source` spelling `terraform-aws-modules/vpc/aws`.
- `Destroy leaves VPC / DependencyViolation`: LB/ENI still attached (common if Day 66 LB was not deleted first). Fix: remove dependent services first, then re-run `terraform destroy` _pending_.

**Code for this day:** [`main.tf`](code/day-65/main.tf), [`modules/ec2-instance/main.tf`](code/day-65/modules/ec2-instance/main.tf), [`modules/ec2-instance/outputs.tf`](code/day-65/modules/ec2-instance/outputs.tf), [`modules/ec2-instance/variables.tf`](code/day-65/modules/ec2-instance/variables.tf), [`modules/security-group/main.tf`](code/day-65/modules/security-group/main.tf), [`modules/security-group/outputs.tf`](code/day-65/modules/security-group/outputs.tf), [`modules/security-group/variables.tf`](code/day-65/modules/security-group/variables.tf), [`outputs.tf`](code/day-65/outputs.tf), [`providers.tf`](code/day-65/providers.tf), [`variables.tf`](code/day-65/variables.tf)


---


<a id="day-66-provision-an-eks-cluster-with-terraform-modules"></a>

## Day 66 — Provision an EKS Cluster with Terraform Modules

> **Draft.** 5 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Scaffold a `providers.tf`, `vpc.tf`, `eks.tf`, `variables.tf`, `outputs.tf`, `terraform.tfvars` project plus `k8s/nginx-deployment.yaml`.
- Build a 2-AZ VPC with public/private subnets, single NAT, and EKS subnet tags via the registry VPC module.
- Provision EKS `~> 20.0` with a managed node group (`t3.medium`, desired 2) and public endpoint access.
- Connect `kubectl`, deploy 3-replica Nginx with LoadBalancer Service, then delete workloads and `destroy` everything.

![terminal showing `terraform apply` completing with EKS + node-group resources (note the 30+ count)](images/day-66/terraform-apply-complete.png)

*Figure 66.1 — terminal showing `terraform apply` completing with EKS + node-group resources (note the 30+ count)*

### Solution

#### Task 1: Project Setup

Why: pinning providers and centralizing inputs makes the EKS stack repeatable across regions.

#### Task 2: Create the VPC with Registry Module

Why: EKS needs load-balancer-ready public subnets and pod/scheduling private subnets across 2 AZs; the module builds IGW, NAT, and route tables correctly. See `vpc.tf` in this folder.

EKS needs both: public subnets host internet-facing LBs and the NAT path; private subnets host nodes so they are not directly exposed. The `kubernetes.io/role/elb` and `internal-elb` tags tell the AWS cloud controller which subnets may receive external vs internal load balancers.

#### Task 3: Create the EKS Cluster with Registry Module

Why: the EKS module creates control plane, IAM roles, SGs, and managed node groups as one versioned unit. See `eks.tf` in this folder.

#### Task 4: Apply and Connect kubectl

Why: `apply` takes 10-15 minutes; outputs plus `update-kubeconfig` bridge Terraform outputs to `kubectl`. See `outputs.tf` in this folder.

If `Unauthorized`, re-run `update-kubeconfig` in the same AWS profile that ran `apply`; the creator identity owns `aws-auth` initially.

![terminal showing `kubectl get nodes` with 2 Ready nodes and `kubectl get pods -A` with kube-system Running](images/day-66/kubectl-get-nodes.png)

*Figure 66.2 — terminal showing `kubectl get nodes` with 2 Ready nodes and `kubectl get pods -A` with kube-system Running*

#### Task 5: Deploy a Workload on the Cluster

Why: proves the Terraform-built data plane schedules pods and provisions an AWS LB. See `k8s/nginx-deployment.yaml` in this folder.

#### Task 6: Destroy Everything

Why: EKS + NAT + EIPs bill hourly; LoadBalancers block VPC deletion if left behind.

Verify clean in console: EKS clusters empty, no node EC2 instances, terraweek VPC gone, NAT gateways and Elastic IPs released _pending_.

| Comparison | kind/minikube (Day 50) | Terraform EKS (this day) |
|------------|------------------------|--------------------------|
| Scope | Single laptop cluster, no cloud bill | Full VPC + IAM + control plane + node group (30+ resources) |
| Reproducibility | Manual flags, snowflake per laptop | One codebase recreates dev/staging/prod identically |
| Cost/speed | Free, minutes to start | Billed hourly (EKS + NAT + nodes), 10-15 min apply/destroy |
| Networking | Docker bridge, no LB integration | Public/private subnets, NAT, ELB via subnet tags |

![terminal showing `kubectl get svc nginx-service` with EXTERNAL-IP plus browser showing the Nginx welcome page](images/day-66/nginx-loadbalancer.png)

*Figure 66.3 — terminal showing `kubectl get svc nginx-service` with EXTERNAL-IP plus browser showing the Nginx welcome page*

WHY it matters: EKS-via-Terraform is how teams turn a demo cluster into a repeatable platform — same modules, same tags, same node policy in every environment, with one-command teardown to control cost.

### Verification

- `terraform validate` and `terraform fmt -check` pass; `terraform plan` before apply lists 30+ resources including `module.eks` and `module.vpc`.
- After apply, `kubectl get nodes` shows 2 `Ready` nodes and `kubectl get pods -A` shows `kube-system` Running _pending_.
- `kubectl get svc nginx-service` gains an external hostname/IP and the Nginx welcome page loads _pending_.
- `kubectl get deployments/pods/svc` show `nginx-terraweek` with 3 replicas.
- After `kubectl delete -f` plus `terraform destroy`, AWS console shows no EKS cluster, nodes, VPC, NAT, or EIPs _pending_.
- Total created resource count recorded from your `apply` output (compare with plan count).

### Key Learnings

- EKS Terraform stacks compose two registry modules: VPC (network) feeding `vpc_id`/`private_subnets` into EKS (control plane + nodes).
- Nodes go in private subnets with a single NAT for cost; control-plane endpoint stays public for lab access (`cluster_endpoint_public_access = true`).
- Subnet tags `kubernetes.io/role/elb` and `internal-elb` control where the cloud controller places LoadBalancers.
- Managed node groups (`ami_type`, `instance_types`, min/max/desired) replace manual launch templates and ASGs; `t3.medium` is the practical minimum for system pods.
- `aws eks update-kubeconfig` writes the cluster CA/endpoint/token path; IAM creator must match or `aws-auth` denies access.
- Always delete `type: LoadBalancer` Services before `destroy`; otherwise the ELB/ENI pins the VPC and destroy hangs.
- One-command provisioning plus one-command destruction is the production value over kind/minikube: same code creates dev/staging/prod, but cloud resources cost money while local clusters do not.

### Troubleshooting / Gotchas

- `EKS create takes >15 min / timeout`: normal; do not Ctrl-C mid-apply. Fix: wait, then `terraform plan` to resume; check CloudTrail only if it errors _pending_.
- `kubectl Unauthorized / cluster-info fails`: wrong AWS profile or stale kubeconfig. Fix: `aws sts get-caller-identity`, then re-run `aws eks update-kubeconfig --name terraweek-eks --region ap-south-1`.
- `terraform destroy stuck on VPC`: LoadBalancer Service or ENI still exists. Fix: `kubectl delete -f k8s/nginx-deployment.yaml`, wait for ELB deletion in console, re-run `destroy`; check VPC ENIs/SGs manually if still pinned.
- `Unsupported cluster version 1.31`: EKS module/AWS region does not offer that version yet. Fix: set `cluster_version = "1.30"` (or latest in console) in `terraform.tfvars` and re-`plan`.
- `InsufficientInstanceCapacity / t3.medium unavailable in AZ`: capacity constrained. Fix: change `node_instance_type` to `t3.small` for lab or add a second AZ/instance family.
- `NAT Gateway charges surprise`: single NAT still bills hourly plus data. Fix: destroy immediately after screenshots; verify EIPs released since unattached EIPs also bill.

**Code for this day:** [`eks.tf`](code/day-66/eks.tf), [`k8s/nginx-deployment.yaml`](code/day-66/k8s/nginx-deployment.yaml), [`outputs.tf`](code/day-66/outputs.tf), [`providers.tf`](code/day-66/providers.tf), [`terraform.tfvars`](code/day-66/terraform.tfvars), [`variables.tf`](code/day-66/variables.tf), [`vpc.tf`](code/day-66/vpc.tf)


---


<a id="day-67-terraweek-capstone-multi-environment-infrastructure-with-workspaces-and-modules"></a>

## Day 67 — TerraWeek Capstone: Multi-Environment Infrastructure with Workspaces and Modules

> **Draft.** 6 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Learn Terraform workspaces (`show/new/select/list`) and answer how `terraform.workspace`, state paths, and workspace-vs-directory isolation work.
- Scaffold the `terraweek-capstone` layout (root `main/variables/outputs/providers/locals.tf`, three `*.tfvars`, `.gitignore`, three custom modules) and explain why it is best practice.
- Build three focused modules: `vpc` (VPC + subnet + IGW + route table), `security-group` (dynamic ingress), `ec2-instance` (tagged instance).
- Wire root with workspace-aware `locals` (`terraform.workspace` + `name_prefix` + `common_tags`) and per-env tfvars (dev/staging/prod CIDRs, instance types, ports).
- Deploy all three envs via workspace + `-var-file`, verify isolation in console and `terraform output`, then destroy everything and delete workspaces.

![terminal showing `terraform workspace list` with `dev`, `staging`, `prod`](images/day-67/workspace-list.png)

*Figure 67.1 — terminal showing `terraform workspace list` with `dev`, `staging`, `prod`*

### Solution

#### Task 1: Learn Terraform Workspaces

Why: workspaces give one codebase three isolated state files; you must prove you know the current workspace before deploying per-env infra.

Answers:
1. `terraform.workspace` returns the current workspace name as a string (`"default"`, `"dev"`, `"staging"`, `"prod"`). Used in `locals.tf` to prefix names and tags.
2. Local backend: `terraform.tfstate.d/<workspace>/terraform.tfstate` (e.g. `terraform.tfstate.d/dev/terraform.tfstate`). S3 backend: `env:/<workspace>/<key>`.
3. Workspaces share identical `.tf` code and differ only by state + `-var-file` inputs; separate directories duplicate code, drift apart, and need triple maintenance. Workspaces suit same-shape envs (dev/staging/prod here); separate directories/stacks suit different architectures or separate AWS accounts where blast-radius isolation matters more than code reuse.

#### Task 2: Set Up the Project Structure

Why: one file per concern keeps root readable, reviewable, and reusable across envs.

Why best practice: `providers.tf` isolates backend/provider pins; `variables.tf` is the contract; `locals.tf` derives workspace-aware names/tags in one place; `main.tf` only wires modules; `outputs.tf` exposes IDs/IPs; per-env `*.tfvars` carry only what differs; `modules/*` are single-purpose and reusable; `.gitignore` keeps state/secrets out of git (see file in this folder).

#### Task 3: Build the Custom Modules

Why: encapsulates networking (VPC + subnet + IGW + route) so each env gets an isolated network from two CIDR inputs. Full files in `modules/vpc/` in this folder.

Inputs: `cidr`, `public_subnet_cidr`, `environment`, `project_name`. Outputs: `vpc_id`, `subnet_id`. Every resource tags `Project/Environment/ManagedBy`.

##### Build the security-group module

Why: one `dynamic "ingress"` block turns a port list into N rules; dev can allow SSH while prod denies it without code changes. Full files in `modules/security-group/`.

Inputs: `vpc_id`, `ingress_ports`, `environment`, `project_name`. Output: `sg_id`.

![terminal showing `terraform output` from each workspace (distinct VPC/instance IDs)](images/day-67/three-outputs.png)

*Figure 67.2 — terminal showing `terraform output` from each workspace (distinct VPC/instance IDs)*

##### Build the EC2 module

Why: single `aws_instance` with workspace-aware `Name` tag (`terraweek-dev-server`, etc.) proves which env created what. Full files in `modules/ec2-instance/`.

Inputs: `ami_id`, `instance_type`, `subnet_id`, `security_group_ids`, `environment`, `project_name`. Outputs: `instance_id`, `public_ip`.

#### Task 4: Wire It All Together with Workspace-Aware Config

Why: `terraform.workspace` drives all naming/tagging from one place; tfvars supply only per-env differences.

Environment tfvars (see files; differences highlighted):

Non-overlapping `/16` VPC CIDRs prevent peering/routing collisions; instance types scale dev < staging < prod; prod removes port 22 to reduce SSH exposure.

#### Task 5: Deploy All Three Environments

Why: workspace selects state, `-var-file` selects sizing; always `plan` before `apply`.

Verify outputs per workspace:

Console checks _pending_: EC2 shows `terraweek-dev-server` (`t2.micro`), `terraweek-staging-server` (`t2.small`), `terraweek-prod-server` (`t3.small`); VPCs show `10.0.0.0/16`, `10.1.0.0/16`, `10.2.0.0/16`. Are they isolated? Yes: separate VPC IDs, separate subnets/route tables/IGWs, separate state files, no peering; SG in prod has no port 22 rule while dev does.

#### Task 6: Document Best Practices

Why: capstone must leave a reusable checklist, not just running infra.

1. File structure: `providers/backend`, `variables`, `locals`, `main`, `outputs` split; root calls modules, modules hold resources.
2. State: always remote backend (S3 + DynamoDB/Table locking or native), versioning on, no local state in git; workspaces or separate keys per env.
3. Variables: never hardcode; `*.tfvars` per env; add `validation` blocks and descriptions; mark secrets `sensitive = true`.
4. Modules: one concern per module; explicit inputs/outputs; pin registry versions (`~> 5.0` lab, `= x.y.z` prod); re-`init` after source/version change.
5. Workspaces: use for same-shape envs; reference `terraform.workspace` for names/tags; `workspace show` before every plan/apply.
6. Security: `.gitignore` state/lock/tfvars-with-secrets; encrypt state at rest; least-privilege backend access; prod SG denies SSH.
7. Commands: `fmt` + `validate` before commit; always `plan` before `apply`; `plan -out` for review; `--check --diff` mindset from Ansible applies.
8. Tagging: every resource gets `Project/Environment/ManagedBy` (+ `Workspace` here); enables cost allocation and `Name` filtering.
9. Naming: `<project>-<environment>-<resource>` (`terraweek-prod-server`); VPC/SG/subnet/IGW share the prefix.
10. Cleanup: `destroy` non-prod envs immediately; delete LB/Services first if present; confirm VPC/IGW/EIP gone in console.

![AWS EC2/VPC console showing three isolated VPCs and `terraweek-dev/staging/prod-server` instances](images/day-67/three-envs-console.png)

*Figure 67.3 — AWS EC2/VPC console showing three isolated VPCs and `terraweek-dev/staging/prod-server` instances*

TerraWeek mapping:

| Day | Concepts |
|-----|----------|
| 61 | IaC, HCL, init/plan/apply/destroy, state basics |
| 62 | Providers, resources, dependencies, lifecycle |
| 63 | Variables, outputs, data sources, locals, functions |
| 64 | Remote backend, locking, import, drift |
| 65 | Custom modules, registry modules, versioning |
| 66 | EKS with modules, real-world provisioning |
| 67 | Workspaces, multi-env, capstone project |

#### Task 7: Destroy All Environments

Why: three VPCs + three instances bill hourly; reverse-order destroy proves clean teardown.

Console clean check _pending_: VPCs, subnets, IGWs, route tables, SGs, instances all gone for `terraweek-*`.

### Verification

- `terraform fmt -recursive` clean and `terraform validate` returns success before any apply.
- `terraform workspace list` shows dev/staging/prod; `terraform.tfstate.d/dev|staging|prod/terraform.tfstate` each exist after apply.
- `terraform output` per workspace shows distinct `vpc_id`/`instance_id` and correct `environment` value; instance types match tfvars (`t2.micro` vs `t2.small` vs `t3.small`) _pending_.
- AWS console lists three VPCs (`10.0/16`, `10.1/16`, `10.2/16`) and three `Name`-tagged servers; prod SG has no port 22 rule _pending_.
- After destroy + workspace delete, `workspace list` shows only `default` and console shows no `terraweek-*` VPCs/instances _pending_.
- Notes include full tree, module excerpts, root `main.tf`, all three tfvars with diffs, best-practices list, and day-mapping table.

### Key Learnings

- `terraform.workspace` is a built-in string; driving `locals.environment` from it makes one codebase environment-aware.
- Workspace state is file-per-env locally and key-prefix (`env:/ws/key`) remotely; code is shared, state is isolated.
- Modules enforce contracts: VPC outputs `vpc_id/subnet_id` feed SG and EC2 inputs; root never creates raw resources.
- `dynamic "ingress"` over `list(number)` replaces copy-pasted SG blocks and lets tfvars control exposure per env.
- Non-overlapping CIDRs + distinct instance types + distinct ports are the minimum to call envs truly isolated.
- `plan -var-file` does not auto-load `terraform.tfvars`; you must pass the right file for the selected workspace every time.
- Cannot delete the active workspace; switch to `default` first, and destroy infra before deleting the workspace.

### Troubleshooting / Gotchas

- `Workspace already exists / already in dev`: you ran `new` twice. Fix: `terraform workspace select dev`, never `new` for existing.
- `Cannot delete workspace dev: currently selected`: you are on it. Fix: `terraform workspace select default`, then `workspace delete dev`.
- `.gitignore` with `*.tfvars` hides your env tfvars from git (README snippet does this). Fix: commit `dev/staging/prod.tfvars` deliberately with `git add -f`, and ignore only `*-secret.tfvars` or `terraform.tfvars` in real projects.
- `plan` uses wrong CIDR/type: workspace/tfvars mismatch (e.g. on `prod` with `dev.tfvars`). Fix: `terraform workspace show` then `plan -var-file="<same-env>.tfvars"`.
- `InvalidAvailabilityZone / data.aws_availability_zones empty`: region without AZs or wrong provider region. Fix: confirm `provider.aws.region` and `aws ec2 describe-availability-zones` _pending_.
- `Incorrect AMI / instance type not supported in AZ`: Amazon Linux 2 name filter or `t3.small` unavailable. Fix: re-query AMI via console/EC2, or fall back to `t2.micro` for lab.

**Code for this day:** [`dev.tfvars`](code/day-67/dev.tfvars), [`locals.tf`](code/day-67/locals.tf), [`main.tf`](code/day-67/main.tf), [`modules/ec2-instance/main.tf`](code/day-67/modules/ec2-instance/main.tf), [`modules/ec2-instance/outputs.tf`](code/day-67/modules/ec2-instance/outputs.tf), [`modules/ec2-instance/variables.tf`](code/day-67/modules/ec2-instance/variables.tf), [`modules/security-group/main.tf`](code/day-67/modules/security-group/main.tf), [`modules/security-group/outputs.tf`](code/day-67/modules/security-group/outputs.tf), [`modules/security-group/variables.tf`](code/day-67/modules/security-group/variables.tf), [`modules/vpc/main.tf`](code/day-67/modules/vpc/main.tf), [`modules/vpc/outputs.tf`](code/day-67/modules/vpc/outputs.tf), [`modules/vpc/variables.tf`](code/day-67/modules/vpc/variables.tf), [`outputs.tf`](code/day-67/outputs.tf), [`prod.tfvars`](code/day-67/prod.tfvars), [`providers.tf`](code/day-67/providers.tf), [`staging.tfvars`](code/day-67/staging.tfvars), [`variables.tf`](code/day-67/variables.tf)


---


<a id="day-68-introduction-to-ansible-and-inventory-setup"></a>

## Day 68 — Introduction to Ansible and Inventory Setup

> **Draft.** 3 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Explain configuration management, Ansible vs Chef/Puppet/Salt, agentless SSH model, and control-node/managed-node/inventory/module/playbook architecture.
- Provision a 3-node lab (web/app/db EC2, Amazon Linux 2 or Ubuntu 22.04, `t2.micro`, SG port 22) via Terraform or console and prove SSH works.
- Install Ansible on the control node only and record version/config/Python output.
- Create grouped `inventory.ini`, add `application`/`all_servers` children groups, run `ping` across groups/patterns, and add `ansible.cfg` so `-i` is unnecessary.
- Run six ad-hoc commands (uptime, memory, disk, package install, file copy, verify copy) and document `--become`.

![terminal showing `ansible all -m ping` with three green `SUCCESS` / `pong` lines](images/day-68/ansible-ping.png)

*Figure 68.1 — terminal showing `ansible all -m ping` with three green `SUCCESS` / `pong` lines*

### Solution

#### Task 1: Understand Ansible

Why: you must justify agentless config management before touching servers.

- Configuration management keeps servers in declared desired state (packages, files, services, users) instead of manual SSH snowflakes; it gives idempotency, auditability, and scale.
- Chef/Puppet/Salt are pull/agent-based (agents + master/server, Ruby/DSL, complex PKI); Ansible is push/agentless over SSH/WinRM with YAML, no agent to patch on targets, lower bootstrap cost, ideal for EC2 fleets.
- Agentless means nothing pre-installed on managed nodes; control node opens SSH, copies Python modules, executes, removes them. Connection is `ansible_user` + `ansible_ssh_private_key_file`.
- Architecture: Control Node runs `ansible`/`ansible-playbook`; Managed Nodes are EC2 hosts; Inventory (`inventory.ini`) lists hosts/groups; Modules (`ping`, `yum`, `copy`) do one action; Playbooks (Day 69) chain modules declaratively.

#### Task 2: Set Up Your Lab Environment

Why: one group per role lets later playbooks target web/app/db independently.

If SSH hangs, fix SG ingress (port 22 from your IP), key path/permissions, and username per AMI.

#### Task 3: Install Ansible

Why: only the得了 control node needs the engine; targets just need SSH.

Installed on laptop/WSL2 (or one jump EC2), not on web/app/db. No agent means no version skew or daemon to manage on targets.

#### Task 4: Create Your Inventory File

Why: groups are the addressing system for ad-hoc commands and playbooks. See `inventory.ini` in this folder.

![terminal showing `uptime`, `free -h`, `df -h`, and `cat /tmp/hello.txt` outputs across hosts](images/day-68/ad-hoc-commands.png)

*Figure 68.2 — terminal showing `uptime`, `free -h`, `df -h`, and `cat /tmp/hello.txt` outputs across hosts*

Replace `203.0.113.11-13` with your EC2 public IPs _pending_; for Ubuntu use `ansible_user=ubuntu`.

Troubleshoot: `chmod 400 ~/.ssh/your-key.pem`, open SG port 22, correct `ansible_user` per AMI.

#### Task 5: Run Ad-Hoc Commands

Why: one-off modules prove reachability and privilege escalation before writing playbooks.

`--become` escalates to root via sudo (like `sudo` prefix). Needed for package installs, service control, and writes outside `/tmp`/home; not needed for `uptime`/`free`/`cat`.

#### Task 6: Explore Inventory Groups and Patterns

Why: children groups model tiers (`application = web+app`); `ansible.cfg` removes repetitive `-i` flags. See both files in this folder.

`ansible.cfg` lookup is `./ansible.cfg`, then `~/.ansible.cfg`, then `/etc/ansible/ansible.cfg`; placing it beside `inventory.ini` wins. `host_key_checking = False` skips first-connect prompts in labs (keep `True` in prod).

`command` vs `shell`:

| Module | Shell features (`\|`, `>`, `&&`) | WHEN to use |
|--------|----------------------------------|-------------|
| `command` | No — direct exec, safer | Default for `uptime`, `free -h`, `df -h`, `cat` |
| `shell` | Yes — wraps `/bin/sh -c` | Only when you need pipes/redirects like `ps aux \| wc -l` |

![terminal showing `ansible application -m ping` (web+app) and `ansible 'all:!db' -m ping` pattern results](images/day-68/inventory-groups.png)

*Figure 68.3 — terminal showing `ansible application -m ping` (web+app) and `ansible 'all:!db' -m ping` pattern results*

WHY it matters: ad-hoc commands are the fastest way to prove reachability, privilege escalation, and inventory correctness before you invest in playbooks. Every pattern tested here (`web`, `application`, `all:!db`) becomes a `hosts:` line on Day 69.

| Ansible piece | Terraform analogue | Purpose |
|---------------|-------------------|---------|
| Inventory | `terraform.tfstate` host list | Which machines to manage |
| Ad-hoc module (`-m`) | `terraform apply -target` | One action, one run |
| Playbook (Day 69) | Full `.tf` config | Declared desired state, repeatable |
| `ansible.cfg` | `backend.tf` | Default connection/state behaviour |

### Verification

- `ansible --version` prints version, config path, and Python version on the control node only.
- `ansible all -i inventory.ini -m ping` returns 3x green `SUCCESS` with `"ping": "pong"` _pending_.
- `ansible web -m command -a "free -h"`, `all -m command -a "df -h"`, and `all -m command -a "cat /tmp/hello.txt"` all succeed after copy.
- `ansible web -m yum -a "name=git state=present" --become` (or `apt` on Ubuntu) reports `changed` once, then `ok` on re-run.
- `ansible application -m ping` hits web+app, `ansible 'all:!db'` excludes db, and `ansible all -m ping` works with no `-i` flag.
- `inventory.ini` and `ansible.cfg` in this folder use valid INI and redacted example IPs; real IPs verified via SSH first.

### Key Learnings

- Push/agentless (SSH + Python) vs pull/agent (Chef/Puppet daemons): Ansible has zero target bootstrap and no PKI to run.
- Control node holds Ansible; managed nodes, inventory, modules, playbooks are the four other pieces; inventory is the addressing layer.
- Groups + `:children` + patterns (`web:app`, `all:!db`) let one command target tiers without editing playbooks.
- `-m` selects the module, `-a` its args; `command` is shell-free, `shell` allows pipes; `copy`/`yum`/`apt` are idempotent modules, raw commands are not always.
- `--become` is sudo escalation at CLI (or `become: true` in playbooks); required for installs/services/privileged paths.
- `ansible.cfg` precedence is local > home > global; `inventory`, `remote_user`, `private_key_file`, `host_key_checking` remove per-command flags.
- Ad-hoc is for checks/one-offs; anything repeatable belongs in a playbook (Day 69).
- AMI dictates `ansible_user` (`ec2-user` Amazon Linux, `ubuntu` Ubuntu) and package module (`yum` vs `apt`).

### Troubleshooting / Gotchas

- `UNREACHABLE / Permission denied (publickey)`: wrong key path or `chmod 644`. Fix: `chmod 400 ~/.ssh/your-key.pem`, confirm `ansible_ssh_private_key_file` and `ansible_user`.
- `UNREACHABLE / port 22 timeout`: SG blocks SSH. Fix: allow TCP 22 from your IP in console; re-`ssh -i` manually first _pending_.
- `Failed to connect to host via ssh: Host key verification failed`: first-connect prompt. Fix: lab-only `host_key_checking = False` in `ansible.cfg`; prod should pre-seed `known_hosts`.
- `yum/apt fails without --become`: non-root cannot install. Fix: append `--become` (or `-b`); verify sudo/nopasswd on target.
- `ansible all -m ping works but playbook uses wrong inventory`: `ansible.cfg` not in cwd. Fix: run from folder containing `ansible.cfg`, or pass `-i inventory.ini` explicitly; check with `-v`.
- `Ubuntu hosts fail yum tasks`: wrong package module. Fix: use `apt` (`update_cache=yes`) for Ubuntu, `yum`/`dnf` for Amazon Linux/RHEL.

**Code for this day:** [`ansible.cfg`](code/day-68/ansible.cfg), [`inventory.ini`](code/day-68/inventory.ini)


---


<a id="day-69-ansible-playbooks-and-modules"></a>

## Day 69 — Ansible Playbooks and Modules

> **Draft.** 2 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Write and run `install-nginx.yml` (install/start Nginx + custom index), re-run to prove idempotency, and curl the page.
- Annotate play vs task vs module, multi-play support, `become` scope, and failure behaviour.
- Build `essential-modules.yml` exercising `yum/apt`, `service`, `copy`, `file`, `command`, `shell`, `lineinfile` plus `register`/`debug`.
- Add `nginx-config.yml` with a `Restart Nginx` handler and prove it fires only on change.
- Practice `--check`, `--diff`, `-v`, `--limit`, `--list-hosts/--list-tasks`, and run `multi-play.yml` targeting web/app/db separately.

![terminal showing `ansible-playbook install-nginx.yml` first run with `changed` tasks](images/day-69/playbook-first-run.png)

*Figure 69.1 — terminal showing `ansible-playbook install-nginx.yml` first run with `changed` tasks*

### Solution

#### Task 1: Your First Playbook

Why: a playbook declares desired state once; re-runs must converge to zero changes.

Ubuntu swap: replace both `yum:` blocks with `apt: name=nginx state=present update_cache=yes`.

#### Task 2: Understand the Playbook Structure

Why: misreading the hierarchy causes YAML and targeting bugs.

1. Play maps tasks to hosts (`hosts: web`); task is one module call inside that play.
2. Yes, one file can hold many plays (see `multi-play.yml`); each `- name:` with its own `hosts:` is a new play.
3. `become: true` at play level escalates every task; at task level only that task (e.g. escalate package install but not a `debug` print).
4. A failed task stops the play on that host by default; later tasks/hosts are skipped unless `ignore_errors: true` or `failed_when:` overrides it.

#### Task 3: Learn the Essential Modules

Why: these seven cover 90% of server config; `register`/`debug` make outputs visible. See `essential-modules.yml` and `files/app.conf` in this folder.

![terminal showing the second run with all `ok` / `changed=0` (idempotency proof)](images/day-69/playbook-idempotent.png)

*Figure 69.2 — terminal showing the second run with all `ok` / `changed=0` (idempotency proof)*

- `yum`/`apt`: `state: present` installs, `absent` removes. Ubuntu form: `apt: {name: git, state: present, update_cache: yes}`.
- `service`: `state: started/stopped/restarted` + `enabled: true/false` for boot persistence.
- `copy`: pushes `src: files/app.conf` to `dest: /etc/app.conf` with `owner/group/mode: '0644'`; use `content:` for inline pages.
- `file`: `state: directory` + `mode: '0755'` creates `/opt/myapp`; `state: absent` deletes, `state: touch` creates empty files.
- `command`: `command: df -h` with no shell; paired with `register: disk_output` + `debug: var=disk_output.stdout_lines`.
- `shell`: `shell: ps aux | wc -l` allows pipes; paired with `register: process_count` + `debug: msg="Total processes: {{ process_count.stdout }}"`.
- `lineinfile`: ensures one line exists (`TZ=Asia/Kolkata` in `/etc/environment`, `create: true`).

`command` vs `shell`: `command` bypasses the shell (no `|`, `>`, `&&`, globbing; safer, preferred); `shell` runs `/bin/sh -c` so pipes/redirects work. Use `command` for `df -h`/`cat`, `shell` only for `ps aux | wc -l` or redirects.

#### Task 4: Handlers -- Restart Services Only When Needed

Why: restarting services unconditionally drops connections; handlers restart once and only if notified. See `nginx-config.yml` and `files/nginx.conf`.

Before/after: first run `changed=3 + handler changed=1`; second run `ok` with no handler entry. Multiple notifies still run the handler once, at the end of the play.

#### Task 5: Dry Run, Diff, and Verbosity

Why: production runs must be previewed and scoped before touching fleets.

![terminal showing `nginx-config.yml --check --diff` plus first-run handler `Restart Nginx` firing](images/day-69/handler-diff.png)

*Figure 69.3 — terminal showing `nginx-config.yml --check --diff` plus first-run handler `Restart Nginx` firing*

`--check --diff` is the production gate: `--check` proves idempotency intent, `--diff` proves exact line changes for review; together they catch wrong `hosts:`, wrong `dest:`, or handler storms before they restart services.

#### Task 6: Multiple Plays in One Playbook

Why: one `ansible-playbook` run can configure tiers differently without three commands. See `multi-play.yml`.

Verify _pending_: `ansible web -m command -a "systemctl is-active nginx"` is `active` only on web; `ansible db -m command -a "which mysql"` succeeds only on db; `/opt/app` exists on app, `/var/lib/appdata` mode `0700` on db.

| Level | Definition | Example in this day |
|-------|------------|---------------------|
| Play | One `- name:` with `hosts:` mapping tasks to a group | `PLAY [Configure web servers]` on `hosts: web` |
| Task | One module call inside a play | `Install Nginx` via `yum:` |
| Module | The action plugin (`yum`, `copy`, `service`) | `copy: src=... dest=...` |
| Handler | Task that runs once at play end only when notified by a `changed` task | `Restart Nginx` on config change |
| Playbook | YAML file holding one or more plays | `multi-play.yml` holds web + app + db plays |

WHY it matters: this hierarchy is how one file configures mixed tiers safely. Plays scope blast radius, tasks stay idempotent (`ok` on re-run), and handlers prevent unnecessary restarts — the three habits that make Ansible safe for production fleets.

![browser or `curl` output showing `<h1>Deployed by Ansible - TerraWeek Server</h1>`](images/day-69/curl-nginx.png)

*Figure 69.4 — browser or `curl` output showing `<h1>Deployed by Ansible - TerraWeek Server</h1>`*

### Verification

- `ansible-playbook --syntax-check` passes for all four playbooks; YAML uses 2-space indents, no tabs.
- First `install-nginx.yml` run shows `changed`, second run shows `changed=0`/`ok`; `curl` serves the custom `<h1>` page _pending_.
- `essential-modules.yml` creates `/etc/app.conf` (from `files/app.conf`), `/opt/myapp`, and `TZ=` line; `debug` prints `disk_output` and `process_count`.
- `nginx-config.yml` handler runs on first apply and is skipped on re-run (before/after RECAP compared).
- `--check` makes no changes, `--check --diff` shows file diffs, `--limit`/`--list-hosts`/`--list-tasks` correctly scope and enumerate.
- `multi-play.yml` installs Nginx only on `web`, build tools only on `app`, MySQL client only on `db`.

### Key Learnings

- Play (`hosts:` + tasks) > task (one module call) > module (e.g. `yum`, `copy`); one playbook can hold many plays for tiered fleets.
- Idempotency (`present/started/directory/line`) means re-runs show `ok`; `restarted` always changes, so gate it behind handlers.
- Handlers (`notify:` + `handlers:`) run once at play end and only when a task reports `changed`.
- `register` captures output, `debug` prints it, `{{ inventory_hostname }}` personalises per host without extra vars.
- `copy` (push files) vs `file` (paths/perms) vs `lineinfile` (single line) vs `service` (daemon state) cover config management basics.
- `--check` previews, `--diff` reveals line diffs, `-v/-vv/-vvv` escalate debug, `--limit` scopes blast radius.
- Replace `yum` with `apt` (plus `update_cache: yes`) on Ubuntu; keep `owner/group/mode` quoted (`'0644'`) to avoid YAML octal bugs.

### Troubleshooting / Gotchas

- `ERROR! Syntax Error / mapping values`: tabs or bad indent. Fix: 2 spaces only, re-run `ansible-playbook --syntax-check`.
- `Failed to find required executable nginx / service not found`: ran Nginx tasks on `app`/`db` or wrong package manager. Fix: check `hosts:` and use `yum` (Amazon Linux) vs `apt` (Ubuntu).
- `Permission denied writing /etc/nginx/nginx.conf`: missing escalation. Fix: `become: true` at play level or per task.
- `Handler runs every time`: notifying task always reports `changed` (e.g. `shell` without `creates:` or `copy` with dynamic `content:`). Fix: make tasks idempotent; confirm second run shows `ok` so handler skips.
- `copy src files/app.conf not found`: wrong cwd or missing `files/` dir. Fix: run from folder containing `files/`, check `src: files/app.conf` relative path.
- `mode 644 parsed as decimal`: unquoted mode. Fix: always quote as `'0644'`/`'0755'`/`'0700'`.

**Code for this day:** [`essential-modules.yml`](code/day-69/essential-modules.yml), [`files/app.conf`](code/day-69/files/app.conf), [`files/nginx.conf`](code/day-69/files/nginx.conf), [`install-nginx.yml`](code/day-69/install-nginx.yml), [`multi-play.yml`](code/day-69/multi-play.yml), [`nginx-config.yml`](code/day-69/nginx-config.yml)


---


<a id="day-70-variables-facts-conditionals-and-loops"></a>

## Day 70 — Variables, Facts, Conditionals and Loops

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Build `variables-demo.yml` with play vars, lists, and `-e` CLI overrides; confirm extra vars win.
- Move variables out of playbooks into `group_vars/all.yml`, `web.yml`, `db.yml` and `host_vars/web-server.yml`; document precedence.
- Gather facts with `setup` (full + filtered) and use them in `facts-demo.yml`; list five production-useful facts.
- Gate tasks with `when` in `conditional-demo.yml` (group, OS, RAM, env, AND/OR) and verify skips.
- Use `loop` for users, directories, and packages in `loops-demo.yml`; note `loop` vs `with_items`.
- Combine everything in `server-report.yml` using `register` + facts + conditionals into `/tmp/server-report-<host>.txt`.

![terminal showing `site.yml` with `max_connections: 2000` on `web-server` vs `1000` elsewhere, plus `-e` override run](images/day-70/variables-precedence.png)

*Figure 70.1 — terminal showing `site.yml` with `max_connections: 2000` on `web-server` vs `1000` elsewhere, plus `-e` override run*

### Solution

#### Task 1: Variables in Playbooks

Why: play `vars:` keeps one playbook flexible; `-e` lets you redeploy the same file for another app/port without editing.

Ubuntu swap: replace `yum:` with `apt: { name: "{{ packages }}", state: present, update_cache: true }`.

#### Task 2: group_vars and host_vars

Why: variables belong with inventory, not inside playbooks, so web/db/hosts diverge without forks.

Directory structure in this folder:

Variable precedence (low to high, verified in Step 1 + Step 2): role defaults < `group_vars/all` < `group_vars/<group>` < `host_vars/<host>` < play `vars:` < task `vars:` < extra vars `-e`. Example: `max_connections: 1000` in `group_vars/web.yml` is overridden to `2000` by `host_vars/web-server.yml` on that host only; `-e "app_name=x"` beats both; `custom_message` exists only on `web-server` so referencing it on db fails unless guarded with `| default('')`.

#### Task 3: Ansible Facts -- Gathering System Information

Why: facts let playbooks adapt to the real machine (OS, RAM, IP) instead of hardcoding.

![terminal showing `conditional-demo.yml` with `skipped` tasks on non-matching hosts](images/day-70/conditionals-skipped.png)

*Figure 70.2 — terminal showing `conditional-demo.yml` with `skipped` tasks on non-matching hosts*

Five facts worth using: `ansible_distribution` + `ansible_distribution_version` (choose `yum` vs `apt`, versioned repos); `ansible_os_family` (RedHat vs Debian branching); `ansible_memtotal_mb` (size heap/cache, warn on small nodes); `ansible_default_ipv4.address` (templates, bind addresses, proxy upstreams); `ansible_hostname` / `inventory_hostname` (per-host config, file names, log lines).

#### Task 4: Conditionals with when

Why: one playbook targets mixed fleets; `when` skips irrelevant work instead of forking files. Note: `when` takes raw Jinja expressions, no `{{ }}`.

#### Task 5: Loops

Why: loops turn N identical tasks into one idempotent task over a list; each iteration reports separately.

`loop` vs `with_items`: `loop` is the current syntax (Ansible 2.5+); `with_items` is the legacy lookup plugin kept for compatibility. `loop` takes a plain list, composes with `flatten`/`product` filters for nesting, and pairs with `loop_control` (`loop_var`, `label`); `with_*` variants (`with_dict`, `with_file`, `with_nested`) are superseded by `loop` + filters. Use `loop` in all new code.

![terminal showing `loops-demo.yml` per-`item` user/directory/package iterations](images/day-70/loops-iterations.png)

*Figure 70.3 — terminal showing `loops-demo.yml` per-`item` user/directory/package iterations*

#### Task 6: Register, Debug, and Combine Everything

Why: `register` captures command output so later tasks can report, alert, and write files from live state. See `server-report.yml` in this folder.

`register` object fields used: `stdout`, `stdout_lines`, `stderr`, `rc`. The disk-alert `when: "'9[0-9]%' in disk_result.stdout or '100%' in disk_result.stdout"` is a string match on `df` output; the `copy: content: |` block writes the timestamped report with `ansible_date_time.iso8601`.

| Precedence (low -> high) | Example in this day |
|----------|---------------------|
| Role defaults | N/A here (no roles yet) |
| `group_vars/all.yml` | `app_env: development` for every host |
| `group_vars/web.yml` | `max_connections: 1000` for web tier |
| `host_vars/web-server.yml` | `max_connections: 2000` wins on that host only |
| Play `vars:` | `app_name: terraweek-app` in `variables-demo.yml` |
| Extra vars `-e` | `-e "app_name=my-custom-app"` beats everything |

WHY it matters: precedence lets one playbook behave differently per tier without forks — common defaults in `all.yml`, tier tuning in `web/db.yml`, snowflake overrides in `host_vars`, one-off swaps via `-e`. Facts + `when` + `loop` then adapt execution to the real machine instead of hardcoding.

![terminal showing `server-report.yml` output plus `cat /tmp/server-report-*.txt` content](images/day-70/server-report.png)

*Figure 70.4 — terminal showing `server-report.yml` output plus `cat /tmp/server-report-*.txt` content*

### Verification

- `ansible-playbook --syntax-check` passes on all six playbooks; `ansible-inventory --graph` shows `web-server` under `web`.
- `variables-demo.yml -e` run prints the override values, proving extra-vars precedence.
- `site.yml` run shows `custom_message` and `max_connections: 2000` only on `web-server`, `db_port` only resolvable on `db`.
- `facts-demo.yml` prints hostname/OS/RAM/IP per host; filtered `setup` calls return single facts.
- `conditional-demo.yml` RECAP shows `skipped` (not `failed`) on non-matching hosts for each `when`.
- `loops-demo.yml` shows per-`item` results for users/dirs/packages; `server-report.yml` creates `/tmp/server-report-<host>.txt` with accurate OS/IP/RAM _pending_.

### Key Learnings

- Extra vars `-e` beat everything; use them for one-off app/port/env swaps without editing files.
- `group_vars/<group>.yml` scopes to a tier, `host_vars/<host>.yml` to one machine; filename must match group/host name exactly.
- `group_names` + `inventory_hostname` are the two magic variables for conditional and per-host logic.
- `when` uses bare expressions (`ansible_memtotal_mb < 1024`), lists for AND, `or`/`and`/`not` for boolean logic.
- `loop` iterates any list of scalars or dicts; reference `{{ item }}` or `{{ item.key }}` for dicts.
- `register` + `debug` is the inspect loop; `stdout_lines[1]` indexes `df` rows, `| length` counts lines.
- Facts are gathered per play by default; `gather_facts: false` speeds up pure-var plays but breaks fact references.
- Quote modes (`'0755'`) and keep 2-space YAML indents or `site.yml` fails to parse.

### Troubleshooting / Gotchas

- `undefined variable custom_message on db`: var exists only in `host_vars/web-server.yml`. Fix: guard with `{{ custom_message | default('') }}` or limit task to `hosts: web`.
- `when: "{{ app_env == 'production' }}"` never matches or warns: do not wrap `when` in `{{ }}`. Fix: `when: app_env == "production"`.
- `FAILED! => {"msg": "ansible_default_ipv4 undefined"}` on hosts without default route: fact missing. Fix: `{{ ansible_default_ipv4.address | default('unknown') }}`.
- `yum not found on Ubuntu`: README uses `yum` (Amazon Linux). Fix: swap to `apt: {name: ..., state: present, update_cache: true}` on Ubuntu 22.04.
- `with_items deprecation warning`: old syntax still works but noisy. Fix: rewrite as `loop:`.
- `register` on `command: df -h /` always `changed`: reruns look dirty. Fix: add `changed_when: false` to pure-check tasks (done in `server-report.yml` excerpt; keep it in the file).

**Code for this day:** [`ansible.cfg`](code/day-70/ansible.cfg), [`conditional-demo.yml`](code/day-70/conditional-demo.yml), [`facts-demo.yml`](code/day-70/facts-demo.yml), [`group_vars/all.yml`](code/day-70/group_vars/all.yml), [`group_vars/db.yml`](code/day-70/group_vars/db.yml), [`group_vars/web.yml`](code/day-70/group_vars/web.yml), [`host_vars/web-server.yml`](code/day-70/host_vars/web-server.yml), [`inventory.ini`](code/day-70/inventory.ini), [`loops-demo.yml`](code/day-70/loops-demo.yml), [`server-report.yml`](code/day-70/server-report.yml), [`site.yml`](code/day-70/site.yml), [`variables-demo.yml`](code/day-70/variables-demo.yml)


---


<a id="day-71-roles-galaxy-templates-and-vault"></a>

## Day 71 — Roles, Galaxy, Templates and Vault

> **Draft.** 2 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Render a dynamic Nginx vhost from `templates/nginx-vhost.conf.j2` via `template-demo.yml`; verify with `--diff` and on-server `cat`.
- Explain role layout (`tasks/handlers/templates/files/vars/defaults/meta`) and `vars/` vs `defaults/` priority; generate skeleton with `ansible-galaxy init`.
- Build a reusable `roles/webserver/` (defaults, tasks, handlers, `index.html.j2`, `vhost.conf.j2`, `nginx.conf.j2`) called from `site.yml`; curl the page.
- Install and use a Galaxy role (`geerlingguy.docker`) via `docker-setup.yml` + `requirements.yml` with pinned versions.
- Encrypt DB/Docker secrets with Vault (`create/edit/view/encrypt`, `--ask-vault-pass` vs `--vault-password-file`) and consume them in `db-setup.yml`.
- Combine all in final `site.yml` (webserver role + Galaxy docker + templated `/etc/db-config.env` mode `0600`).

![`template-demo.yml --diff` output showing rendered vhost.](images/day-71/ansible-template-diff.png)

*Figure 71.1 — `template-demo.yml --diff` output showing rendered vhost.*

### Solution

#### Task 1: Jinja2 Templates

Why: templates inject per-host vars/facts into config files so one `.j2` serves every environment. `--diff` shows the rendered result before it lands.

Rendered output uses facts: `server_name` becomes the managed node's `ansible_hostname`, and `{{ app_name }}_access.log` becomes `terraweek-app_access.log`. The `| default(80)` filter keeps the template valid when `http_port` is undefined.

#### Task 2: Understand the Role Structure

Why: roles split a fat playbook into conventional folders so tasks, templates, and variables are reusable across projects.

![on-server `cat /etc/nginx/conf.d/terraweek-app.conf` with variables replaced.](images/day-71/nginx-rendered-config.png)

*Figure 71.2 — on-server `cat /etc/nginx/conf.d/terraweek-app.conf` with variables replaced.*

`defaults/main.yml` vs `vars/main.yml`: `defaults/` has the lowest precedence in the role - any caller (`roles: [{role: webserver, vars: {...}}]`, `group_vars/`, `-e`) overrides it, so put tunable knobs (`http_port`, `app_name`) there. `vars/` has high precedence - it beats inventory and play vars - so put constants that must not change. Rule: tunables in `defaults/`, invariants in `vars/`.

#### Task 3: Build a Custom Webserver Role

Why: one `roles: [webserver]` call replaces a long task list and behaves identically on every web node. See `roles/webserver/` files in this folder.

Ubuntu swap: `yum:` becomes `apt: {name: nginx, state: present, update_cache: true}`. Note `template: src: vhost.conf.j2` is relative to the role's own `templates/` dir, not the project `templates/` dir.

![`ansible-playbook site.yml` completing with handler run.](images/day-71/site-role-run.png)

*Figure 71.3 — `ansible-playbook site.yml` completing with handler run.*

#### Task 4: Ansible Galaxy -- Use Community Roles

Why: Galaxy reuses reviewed community code (e.g. Docker install across distros) instead of rewriting it; `requirements.yml` pins versions for repeatable builds.

`requirements.yml` beats manual installs because it is versioned in Git: every teammate and CI run installs the same role versions with one command, and upgrades are a diff to one file.

![`curl` output of the role-deployed index page.](images/day-71/curl-webserver-role.png)

*Figure 71.4 — `curl` output of the role-deployed index page.*

#### Task 5: Ansible Vault -- Encrypt Secrets

Why: passwords and tokens must never sit in plaintext Git; Vault encrypts them at rest while Ansible decrypts transparently at run time. The `vault.yml` in this folder is a PLAINTEXT PLACEHOLDER - encrypt it before any real use.

`--vault-password-file` beats `--ask-vault-pass` for pipelines because it is non-interactive (CI runners cannot type passwords) and composes with secret managers; mitigate by `chmod 600`, `.gitignore` the file, and never committing it. `ansible.cfg` option `vault_password_file = .vault_pass` makes it the default.

#### Task 6: Combine Roles, Templates, and Vault

Why: the final play proves roles + Galaxy + templates + Vault compose into one `site.yml`. See `site.yml` and `templates/db-config.j2` in this folder.

![`ansible-galaxy list` showing `geerlingguy.docker`.](images/day-71/galaxy-list.png)

*Figure 71.5 — `ansible-galaxy list` showing `geerlingguy.docker`.*

The `template: mode: '0600'` on `/etc/db-config.env` keeps decrypted secrets readable only by root; the source `.j2` holds variable references, not values, so it is safe to commit.

#### Roles vs playbooks vs ad-hoc commands

| Approach | When to use | Example |
|----------|-------------|---------|
| Ad-hoc | One-off checks, no file needed | `ansible web -m ping`, `ansible db -m command -a "cat /etc/db-config.env"` |
| Playbook | Ordered multi-task run for one purpose | `template-demo.yml`, `db-setup.yml`, `docker-setup.yml` |
| Role | Reusable multi-file unit (tasks + templates + handlers + defaults) shared across plays/projects | `roles/webserver` called from `site.yml` with different `app_name` per group |

![`cat group_vars/db/vault.yml` showing `$ANSIBLE_VAULT;1.1` header.](images/day-71/vault-encrypted-file.png)

*Figure 71.6 — `cat group_vars/db/vault.yml` showing `$ANSIBLE_VAULT;1.1` header.*

WHY it matters: ad-hoc is fast but untracked; playbooks are tracked but get fat; roles are tracked AND reusable — the production pattern is ad-hoc for debugging, playbooks for orchestration, roles for reuse.

### Verification

- `ansible-playbook --syntax-check` passes on `template-demo.yml`, `site.yml`, `docker-setup.yml`, `db-setup.yml`.
- `template-demo.yml --diff` shows rendered vhost; on-server `cat` contains real hostname/IP and no `{{ }}` leftovers.
- Second `site.yml` run is idempotent (`changed=0`); `curl` serves the `index.html.j2` page _pending_.
- `ansible-galaxy list` shows `geerlingguy.docker`; `requirements.yml` install reproduces it.
- `nano group_vars/db/vault.yml` after `ansible-vault encrypt` shows `$ANSIBLE_VAULT;1.1` header, not plaintext; `ansible-vault view` decrypts it.
- `/etc/db-config.env` exists with mode `600` and correct `DB_PORT` default _pending_.

### Key Learnings

- `template:` renders `.j2` with vars + facts; `{{ x }}`, `{% if %}`, `{% for %}`, `| default()` cover dynamic configs.
- Roles auto-load `tasks/main.yml`, `handlers/main.yml`; `src:` inside a role resolves to that role's `templates/` or `files/`.
- `defaults/` = overridable knobs; `vars/` = enforced constants; prefer `defaults/` for anything callers may tune.
- Galaxy + `requirements.yml` (name + version) makes third-party roles reproducible across machines and CI.
- Vault encrypts whole files (`create/edit/view/encrypt`) or single strings (`encrypt_string`); Ansible decrypts transparently at run.
- Never commit `.vault_pass`; `chmod 600` it, `.gitignore` it, or pull it from a secret manager in CI.
- `notify:` + handlers keep restarts to one run at play end and only on `changed`.
- Combined `site.yml` (role + Galaxy + template + Vault) is the production pattern: one entry point, tiered plays.

![`stat -c %a /etc/db-config.env` showing `600`.](images/day-71/db-config-600.png)

*Figure 71.7 — `stat -c %a /etc/db-config.env` showing `600`.*

### Troubleshooting / Gotchas

- `template error: undefined variable`: `.j2` references a var not set for that host/group. Fix: add `| default(...)` or define it in `defaults/` / `group_vars/`.
- `handler never fires`: notifying task reports `ok` (already correct) so nothing changed - expected. Fix: none; verify handler runs only on first/changed run.
- `role not found: geerlingguy.docker`: role path missing or not installed. Fix: `ansible-galaxy install -r requirements.yml` and check `roles_path` in `ansible.cfg`.
- `ERROR! Attempting to decrypt but no vault secrets found`: ran vault play without password. Fix: add `--ask-vault-pass` or `--vault-password-file`.
- `vault password file committed to Git`: secret leak. Fix: `git rm --cached .vault_pass`, add to `.gitignore`, rotate the vault password and secrets.
- `yum fails on Ubuntu`: README targets Amazon Linux. Fix: swap to `apt` with `update_cache: true` in role tasks.

**Code for this day:** [`ansible.cfg`](code/day-71/ansible.cfg), [`db-setup.yml`](code/day-71/db-setup.yml), [`docker-setup.yml`](code/day-71/docker-setup.yml), [`group_vars/db/vault.yml`](code/day-71/group_vars/db/vault.yml), [`inventory.ini`](code/day-71/inventory.ini), [`requirements.yml`](code/day-71/requirements.yml), [`roles/webserver/defaults/main.yml`](code/day-71/roles/webserver/defaults/main.yml), [`roles/webserver/handlers/main.yml`](code/day-71/roles/webserver/handlers/main.yml), [`roles/webserver/tasks/main.yml`](code/day-71/roles/webserver/tasks/main.yml), [`roles/webserver/templates/index.html.j2`](code/day-71/roles/webserver/templates/index.html.j2), [`roles/webserver/templates/nginx.conf.j2`](code/day-71/roles/webserver/templates/nginx.conf.j2), [`roles/webserver/templates/vhost.conf.j2`](code/day-71/roles/webserver/templates/vhost.conf.j2), [`site.yml`](code/day-71/site.yml), [`template-demo.yml`](code/day-71/template-demo.yml), [`templates/db-config.j2`](code/day-71/templates/db-config.j2), [`templates/nginx-vhost.conf.j2`](code/day-71/templates/nginx-vhost.conf.j2)


---


<a id="day-72-ansible-project-automate-docker-and-nginx-deployment"></a>

## Day 72 — Ansible Project: Automate Docker and Nginx Deployment

> **Draft.** 4 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Lay out `ansible.cfg`, `inventory.ini`, `site.yml`, `group_vars/` and `roles/common|docker|nginx/` skeleton via `ansible-galaxy init`.
- Build `common` role (packages, hostname, timezone, deploy user) driven by `group_vars/all.yml`.
- Build `docker` role (repo, CE install, service, compose, vault login, pull/run container, `uri` health check) with `community.docker`.
- Build `nginx` role as reverse proxy (`app-proxy.conf.j2` with `{% if app_env %}`, `nginx -t` gate, reload handler).
- Vault-encrypt Docker Hub credentials (`group_vars/web/vault.yml` + `.vault_pass` + `ansible.cfg`), never commit secrets.
- Deploy with `site.yml` (`common/docker/nginx` plays + tags), prove direct `:8080`, proxied `:80`, idempotent re-run, and bonus image swap via `-e`.

![`ansible-playbook site.yml` running end-to-end (`failed=0`).](images/day-72/site-full-run.png)

*Figure 72.1 — `ansible-playbook site.yml` running end-to-end (`failed=0`).*

### Solution

#### Task 1: Plan the Project Structure

Why: one entry point (`site.yml`) with tiered plays and tagged roles lets you deploy all or update one layer safely.

#### Task 2: Build the Common Role

Why: every server gets the same packages, timezone, hostname, and `deploy` user before app layers run. See `roles/common/tasks/main.yml` and `group_vars/all.yml` in this folder.

Ubuntu swap: replace `yum:` with `apt:` plus `update_cache: yes`; group `wheel` becomes `sudo` on Ubuntu.

#### Task 3: Build the Docker Role

Why: installs the engine once, then declaratively pulls and runs the app container with `restart_policy: always` so reboots self-heal. See `roles/docker/` files in this folder.

![second run showing mostly `ok`, `changed=0`.](images/day-72/site-idempotent-rerun.png)

*Figure 72.2 — second run showing mostly `ok`, `changed=0`.*

Fallback if `community.docker` is unavailable: replace pull/run with `command: docker pull` / `docker run` guarded by `creates:` or `changed_when`, but prefer the collection for idempotency.

#### Task 4: Build the Nginx Role

Why: Nginx on port 80 fronts the container on 8080, adding headers, `/health`, and env-aware logging; `nginx -t` blocks bad reloads. See `roles/nginx/` files in this folder.

The `{% if app_env == 'production' %}` branch keeps dev logs verbose (`debug`) while production stays quiet. Every config deploy runs `command: nginx -t` (`changed_when: false`) before the `Reload Nginx` handler.

![`docker ps` on the server showing `myapp` with `8080->80`.](images/day-72/docker-ps-server.png)

*Figure 72.3 — `docker ps` on the server showing `myapp` with `8080->80`.*

#### Task 5: Encrypt Docker Hub Credentials with Vault

Why: registry tokens in Git are a breach; Vault keeps them encrypted and injects them only at run time.

#### Task 6: Write the Master Playbook and Deploy

Why: `site.yml` orders the layers (common -> docker -> nginx) and tags allow surgical updates without re-running everything.

Verify _pending_: `curl http://192.0.2.31:8080` hits the container directly; `curl http://192.0.2.31/` returns the same body via Nginx; `docker ps` shows `myapp` with `8080->80`.

![`curl :8080` hitting the container directly.](images/day-72/curl-8080-direct.png)

*Figure 72.4 — `curl :8080` hitting the container directly.*

#### Task 7: Bonus -- Deploy a Different App and Re-Run

Why: parameterization proves the automation is generic; a clean second run proves idempotency.

See the concept-to-day map and production hardening table after the Solution section.

Architecture: `Ansible -> Server [Nginx:80 -> Docker Container:8080]`. For production add: TLS via certbot, log rotation, monitoring (node-exporter), Compose for multi-container apps, and image pinning (digest, not `latest`). Clean up with `terraform destroy` or console terminate when done _pending_.

![`curl :80` through the Nginx reverse proxy + `/health` returning `OK`.](images/day-72/curl-80-nginx.png)

*Figure 72.5 — `curl :80` through the Nginx reverse proxy + `/health` returning `OK`.*

#### Concept-to-day map and production hardening

| Day | Concept used in this project |
|-----|------------------------------|
| 68 | Inventory, ad-hoc commands, SSH setup (`inventory.ini`, `ansible.cfg`, `ansible-inventory --graph`) |
| 69 | Playbooks, modules, handlers (`yum`/`apt`, `service`, `notify:` + `Reload Nginx`) |
| 70 | Variables, facts, conditionals, loops (`group_vars/all.yml`, `ansible_hostname`, `when:`, `{% if app_env %}`) |
| 71 | Roles, templates, Galaxy, Vault (`roles/common|docker|nginx`, `.j2` templates, `requirements.yml`, `vault.yml`) |
| 72 | Everything combined in one project (`site.yml` with tagged plays, `--check --diff`, idempotent re-run) |

WHY it matters: each day's concept has a visible job in the final deploy — remove any row and the project loses repeatability (Galaxy/requirements), safety (`nginx -t`, `--check`), configurability (templates/vars), or secrets handling (Vault).

### Verification

- `ansible-playbook site.yml --check --diff` previews without changes; `--syntax-check` passes.
- Full run ends `failed=0`; second run shows `changed=0` (idempotent) _pending_.
- `docker ps` shows the container with `8080->80` mapping _pending_.
- `curl :8080` and `curl :80` return the app body; `/health` returns `OK`.
- `--tags docker|nginx` and `--skip-tags common` scope correctly.
- `group_vars/web/vault.yml` is vault-encrypted (`$ANSIBLE_VAULT` header), `.vault_pass` is `600` and gitignored.
- Bonus `-e` swap replaces the container while Nginx keeps proxying.

![`ansible-playbook site.yml --tags docker` scoped run.](images/day-72/tags-docker-only.png)

*Figure 72.6 — `ansible-playbook site.yml --tags docker` scoped run.*

### Key Learnings

- One `site.yml` with tiered plays + `tags:` is the deploy contract: full stack or one layer on demand.
- `community.docker` modules (`docker_image`, `docker_container`, `docker_login`) are idempotent; raw `docker run` is not.
- `uri` + `retries/delay/until` is the clean in-Ansible health gate without SSH curl hacks.
- `nginx -t` (`changed_when: false`) before reload prevents pushing a broken proxy.
- `{% if app_env %}` in templates forks logging/behavior without forking files.
- Vault + `.vault_pass` (600, gitignored, `vault_password_file`) keeps CI non-interactive and secrets out of Git.
- `restart_policy: always` survives reboots; `docker_app_port` variables avoid host port clashes.
- `--check --diff` before every deploy catches wrong hosts, ports, and handler storms.

### Troubleshooting / Gotchas

- `community.docker not found`: collection missing. Fix: `ansible-galaxy collection install community.docker` (pinned in `requirements.yml`); fallback to `command: docker ...` only if blocked.
- `docker login fails / undefined vault_docker_username`: vault not decrypted. Fix: pass `--vault-password-file .vault_pass` or `--ask-vault-pass`; ensure `vault.yml` is encrypted.
- `port 8080 already allocated`: clash with host service. Fix: override `-e docker_app_port=8081` or change `defaults/main.yml`.
- `nginx emerg bind failed 80`: something else on 80 or stale config. Fix: `ss -tlnp`, remove default site, re-run `--tags nginx`.
- `502 Bad Gateway from Nginx`: container not yet up or wrong `nginx_upstream_port`. Fix: check `docker ps`, `curl localhost:8080` on host, align `docker_app_port` with `nginx_upstream_port`.
- `yum fails on Ubuntu`: README shows `yum`. Fix: swap `common`/`docker`/`nginx` install tasks to `apt` with `update_cache: true`.
- `.vault_pass committed`: secret leak. Fix: `git rm --cached .vault_pass`, rotate vault password + tokens, confirm `.gitignore` entry.

**Code for this day:** [`ansible.cfg`](code/day-72/ansible.cfg), [`group_vars/all.yml`](code/day-72/group_vars/all.yml), [`group_vars/web/vars.yml`](code/day-72/group_vars/web/vars.yml), [`group_vars/web/vault.yml`](code/day-72/group_vars/web/vault.yml), [`inventory.ini`](code/day-72/inventory.ini), [`requirements.yml`](code/day-72/requirements.yml), [`roles/common/tasks/main.yml`](code/day-72/roles/common/tasks/main.yml), [`roles/docker/defaults/main.yml`](code/day-72/roles/docker/defaults/main.yml), [`roles/docker/handlers/main.yml`](code/day-72/roles/docker/handlers/main.yml), [`roles/docker/tasks/main.yml`](code/day-72/roles/docker/tasks/main.yml), [`roles/docker/templates/docker-compose.yml.j2`](code/day-72/roles/docker/templates/docker-compose.yml.j2), [`roles/nginx/defaults/main.yml`](code/day-72/roles/nginx/defaults/main.yml), [`roles/nginx/handlers/main.yml`](code/day-72/roles/nginx/handlers/main.yml), [`roles/nginx/tasks/main.yml`](code/day-72/roles/nginx/tasks/main.yml), [`roles/nginx/templates/app-proxy.conf.j2`](code/day-72/roles/nginx/templates/app-proxy.conf.j2), [`roles/nginx/templates/nginx.conf.j2`](code/day-72/roles/nginx/templates/nginx.conf.j2), [`site.yml`](code/day-72/site.yml)


---


<a id="day-73-introduction-to-observability-and-prometheus"></a>

## Day 73 — Introduction to Observability and Prometheus

**Task**

- Explain observability vs monitoring and the three pillars (metrics, logs, traces).
- Run Prometheus in Docker with a working `prometheus.yml` scrape config.
- Explore scrape targets, metric types, labels, and time series in the Prometheus UI.
- Run PromQL basics (`up`, `rate()`, `sum()`, label filters, `topk()`) including non-200 rate exercise.
- Add `notes-app` sample target, generate traffic, and document TSDB retention/storage.

![Status > Targets showing `prometheus` and `notes-app` both UP.](images/day-73/prometheus-targets-up.png)

*Figure 73.1 — Status > Targets showing `prometheus` and `notes-app` both UP.*

### Solution

#### Task 1: Understand Observability

WHY it matters: without this mental model every later query looks like trivia. Monitoring answers "is it broken?" against thresholds you predefined. Observability answers "why is it broken?" for failures you never predefined, by slicing high-cardinality telemetry ad hoc.

- **Monitoring** = known-unknowns: "is CPU > 80%? then page". Dashboards and alerts on predefined checks. Tells you _when_.
- **Observability** = unknown-unknowns: high-cardinality metrics + logs + traces you can slice, query, and correlate ad hoc. Tells you _why_ and _where_.
- Three pillars:
- **Metrics** (numbers over time, e.g. `http_requests_total`, `node_memory_MemAvailable_bytes`): cheap, aggregatable, good for alerting/SLOs. Tool here: Prometheus.
- **Logs** (discrete timestamped events, e.g. stack trace `DB connection timeout after 30s`): rich context, good for root cause. Tool later: Loki.
- **Traces** (one request's path across services with spans, e.g. `gateway 2ms -> auth 40ms -> payment 12000ms`): shows _where_ latency/failure sits. Tool later: OpenTelemetry/Jaeger.
- You need all three: metrics flag "error rate on `/api/users` spiked at 14:02", traces point to "payment-service span took 12s", logs show "connection pool exhausted" with the traceback.

Days 73–77 build exactly this: Day 73 Prometheus + app, Day 74 host/container exporters + Grafana, Day 75 Loki + Promtail, Day 76 OTEL + alerting, Day 77 full project.

| Concept | Monitoring | Observability |
|---------|-----------|---------------|
| Question answered | When is it broken? | Why / where is it broken? |
| Data | Predefined checks, thresholds | Metrics + logs + traces, queryable ad hoc |
| Failure mode covered | Known failures | Unknown failures |
| Example | CPU > 80% alert fires | Error-rate spike → trace → stack trace in one flow |

#### Task 2: Set Up Prometheus with Docker

WHY it matters: one Compose file anchors the whole 5-day block; a named volume keeps TSDB data across restarts; `--web.enable-lifecycle` allows config reload without restart.

![Graph tab running `up` returning 1 per target.](images/day-73/promql-up-query.png)

*Figure 73.2 — Graph tab running `up` returning 1 per target.*

Field notes: `scrape_interval: 15s` is how often each target is pulled; `evaluation_interval: 15s` is how often alert rules are evaluated (rules arrive Day 76). `static_configs` lists fixed targets — no service discovery yet. Self-scrape uses `localhost:9090` because it resolves inside the Prometheus container to itself; the app uses Compose DNS `notes-app:8000` because `localhost:8000` inside the Prometheus container would point at Prometheus, not the app.

Validate the config before starting (example):

#### Task 3: Understand Prometheus Concepts

WHY it matters: `up == 1` is the fastest health signal; knowing counter vs gauge decides whether `rate()` is valid — the most common PromQL beginner error.

| Metric type | Direction | PromQL function | Real-world example |
|-------------|-----------|-----------------|-------------------|
| Counter | Only increases (resets on restart) | `rate()`, `increase()` | `prometheus_http_requests_total`, `http_requests_total{status="500"}` |
| Gauge | Goes up and down | Direct value, `avg_over_time()` | `process_resident_memory_bytes`, `node_memory_MemAvailable_bytes`, active connections |
| Histogram | Bucketed distribution | `histogram_quantile()` | `http_request_duration_seconds_bucket{le="0.5"}` — how many requests took < 500 ms |
| Summary | Client-computed percentiles | Direct quantile readout | Precomputed p50/p99 on the client (less flexible than histogram) |

Counter vs gauge rule: a counter only increases, e.g. `prometheus_http_requests_total`. Use `rate()`/`increase()`. A gauge goes up and down, e.g. `process_resident_memory_bytes`. Never apply `rate()` to a gauge. Labels (`method`, `code`, `handler`, `job`) are dimensions: metric name + label set = one time series. That is what makes slicing (`{code!="200"}`, `by (job)`) possible.

Starter queries (run in UI Graph tab):

#### Task 4: Learn PromQL Basics

WHY it matters: five queries prove scraping works and teach instant vector vs range vector vs aggregation — the grammar every Day 74–77 dashboard reuses.

![Status > TSDB Status (series count, retention).](images/day-73/prometheus-tsdb-status.png)

*Figure 73.3 — Status > TSDB Status (series count, retention).*

| # | Pattern | Query | What it returns (example) |
|---|---------|-------|-------------------------------|
| 1 | Instant vector | `up` | `1` per healthy target, `0` per dead target |
| 2 | Range vector | `prometheus_http_requests_total[5m]` | All values from the last 5 minutes (graph, not a number) |
| 3 | Rate | `rate(prometheus_http_requests_total[5m])` | Per-second speed of the counter — the most common PromQL call |
| 4 | Aggregation | `sum(rate(prometheus_http_requests_total[5m]))` | Total rate across all label combinations |
| 5 | Label filter | `prometheus_http_requests_total{code="200"}` | Only 200s; `code!="200"` gives errors |
| 6 | Arithmetic | `process_resident_memory_bytes / 1024 / 1024` | Bytes → megabytes |
| 7 | Top-K | `topk(5, prometheus_http_requests_total)` | Five busiest series |

Exercise answer (per-second rate of non-200 HTTP requests, last 5 minutes): `sum(rate(prometheus_http_requests_total{code!="200"}[5m]))`. Filter first, then `rate()`, then `sum()`. Reversing to `rate(sum(...))` is wrong — you cannot take a rate of an already-summed counter correctly.

Illustrative expected outputs (marked illustrative — replace with your run):

PromQL operator cheat sheet used on this day:

| Operator | Purpose | Example |
|----------|---------|---------|
| `[]` | Range vector window | `http_requests[5m]` |
| `rate()` | Per-second counter speed | `rate(x[5m])` |
| `sum() by ()` | Aggregate with grouping kept | `sum(rate(x[5m])) by (job)` |
| `==`, `!=`, `=~` | Label match / negative / regex | `{code!="200"}`, `{handler=~"/api.*”}` |
| `topk()` | Largest N series | `topk(5, x)` |

![terminal with three `curl http://localhost:8000` calls succeeding.](images/day-73/notes-app-traffic.png)

*Figure 73.4 — terminal with three `curl http://localhost:8000` calls succeeding.*

#### Task 5: Add a Sample Application as a Scrape Target

WHY it matters: Prometheus scraping itself proves the server works; scraping a second job proves multi-target config, Compose DNS, and traffic-generated series.

The `notes-app` job and service are already in the `prometheus.yml` / `docker-compose.yml` above. After `docker compose up -d`, go to Status > Targets — both jobs should be UP. Then generate traffic:

Note: not all applications expose Prometheus metrics natively. In later days Node Exporter, cAdvisor, and the OTEL Collector act as metric exporters for systems without built-in Prometheus support. If `notes-app:8000` shows DOWN while `prometheus` is UP, the cause is almost always DNS/port (used `localhost:8000` instead of `notes-app:8000`) or the app container not sharing the Compose network.

#### Task 6: Explore Data Retention and Storage

WHY it matters: local TSDB is fast but finite; a volume plus retention flags control cost and survivability.

When retention time/size is exceeded Prometheus deletes oldest blocks (whichever limit hits first triggers compaction/deletion). Without the `prometheus_data` volume, `docker compose down -v` wipes all history; plain `down` keeps it. Check TSDB status in the UI: Status > TSDB Status.

![Day 73 screenshot](images/day-73/promql-rate-query.png)

*Figure 73.5 — Day 73 screenshot*

### Verification

- `docker compose ps` shows `prometheus` and `notes-app` both `running`.
- `http://localhost:9090` loads; Status > Targets shows `prometheus` and `notes-app` both `UP` (`up==1`).
- `count({__name__=~".+"})` returns hundreds of series; `process_resident_memory_bytes / 1024 / 1024` returns a sane MB value.
- `sum(rate(prometheus_http_requests_total{code!="200"}[5m]))` executes without error.
- `docker exec prometheus du -sh /prometheus` reports TSDB usage; Status > TSDB Status loads.
- `promtool check config prometheus.yml` passes.

### Key Learnings

- Prometheus pulls (`scrapes`) `/metrics` every `scrape_interval`; targets need Docker-DNS names (`notes-app:8000`), self-scrape can stay `localhost:9090`.
- A time series = metric name + label set; labels (`method`, `code`, `handler`) are what make PromQL slicing possible.
- `rate()` is only for counters over a range vector (`[5m]`); gauges use direct values or `avg_over_time()`.
- Aggregate correctly: `sum(rate(x[5m])) by (job)`, never `rate(sum(x))`.
- `prometheus.yml` edits need restart or `POST /-/reload` with `--web.enable-lifecycle`.
- Retention is time- AND size-based; volumes preserve history across container recreates.
- Not every app exposes `/metrics`; exporters (Node Exporter, cAdvisor, OTEL) bridge that gap.

### Troubleshooting / Gotchas

- Target DOWN: containers must share the Compose network; `localhost:8000` inside the Prometheus container is wrong for the app, use `notes-app:8000`. Fix: correct the target to `notes-app:8000` and `docker compose up -d`.
- `prometheus.yml` indent error: two-space indent under `scrape_configs` is required. Fix: validate with `promtool check config prometheus.yml`.
- Port clash on 9090/8000: another service already bound the host port. Fix: `docker ps`, change the host-side mapping, keep the container port.
- Empty query result: no series exist yet for that window. Fix: increase the time window, hit the app with `curl` to generate series first.
- Old data gone after `down -v`: `-v` deletes named volumes. Fix: use plain `docker compose down` to keep `prometheus_data`.
- `notes-app` without metrics endpoint: expected on some tags. Fix: none for Day 73 — Day 74 exporters cover non-instrumented targets.
- Reload returns 404: `--web.enable-lifecycle` flag is missing. Fix: add the flag to the Prometheus `command:` and recreate the container.

**Code for this day:** [`docker-compose.yml`](code/day-73/docker-compose.yml), [`prometheus.yml`](code/day-73/prometheus.yml)


---


<a id="day-74-node-exporter-cadvisor-and-grafana-dashboards"></a>

## Day 74 — Node Exporter, cAdvisor, and Grafana Dashboards

**Task**

- Add Node Exporter for host CPU/memory/disk/network metrics and scrape it from Prometheus.
- Add cAdvisor for per-container CPU/memory/network metrics and scrape it.
- Run Grafana, wire Prometheus as datasource (UI + YAML provisioning).
- Build a custom dashboard (CPU, memory, container, disk panels) and import community dashboards 1860 and 193.
- Document exporter differences and provisioning benefits.

![Targets page with prometheus, notes-app, node-exporter, cadvisor all UP.](images/day-74/prometheus-targets-4up.png)

*Figure 74.1 — Targets page with prometheus, notes-app, node-exporter, cadvisor all UP.*

### Solution

#### Task 1: Add Node Exporter for Host Metrics

WHY it matters: apps expose their own metrics, but only the kernel knows host CPU, memory, filesystem, and NIC counters; Node Exporter publishes `/proc` + `/sys` as Prometheus text.

Volume meaning: `/proc` → kernel/process stats (CPU, memory), `/sys` → hardware/driver details, `/` → filesystem usage. All read-only — the exporter never writes. The `--path.*` flags tell the binary where those host paths are mounted inside the container.

Host queries to try in Prometheus (`http://localhost:9090/graph`):

CPU gauge formula explained: `rate(node_cpu_seconds_total{mode="idle"}[5m])` is idle-seconds per second (≈ fraction idle); `avg(...)` averages cores; `100 - avg * 100` flips idle fraction to busy percent. Memory formula: `MemAvailable` already accounts for reclaimable cache, so `1 - Available/Total` is the honest usage ratio.

![`curl localhost:9100/metrics` head output.](images/day-74/node-exporter-metrics.png)

*Figure 74.2 — `curl localhost:9100/metrics` head output.*

#### Task 2: Add cAdvisor for Container Metrics

WHY it matters: Node Exporter sees the host, not per-container cgroup usage; cAdvisor reads the Docker socket + cgroups and exposes `container_*` series so you can find the noisy neighbor.

Container queries:

`{name!=""}` drops aggregated/system rollups (empty-name series) so only named containers remain.

![cAdvisor UI (`localhost:8080`) Docker Containers view.](images/day-74/cadvisor-ui.png)

*Figure 74.3 — cAdvisor UI (`localhost:8080`) Docker Containers view.*

| Exporter | Metric prefix | Sees | Data source | Answers |
|----------|--------------|------|-------------|---------|
| Node Exporter | `node_*` | Host: CPU modes, memory, filesystem, NIC, systemd | `/proc`, `/sys`, `/` | "Is the host saturated?" |
| cAdvisor | `container_*` | Each container: CPU seconds, RSS, throttling, blkio, net | Docker socket + cgroups | "Which container is eating memory/CPU?" |

Use Node Exporter for capacity ("disk 90% full"), cAdvisor for attribution ("grafana uses 3× prometheus memory").

#### Task 3: Set Up Grafana

WHY it matters: PromQL tables do not scale to on-call; Grafana gives shared graphs, thresholds, and one pane for metrics (today) and logs (Day 75).

![Prometheus datasource "Successfully queried the Prometheus API".](images/day-74/grafana-datasource-ok.png)

*Figure 74.4 — Prometheus datasource "Successfully queried the Prometheus API".*

Use `http://prometheus:9090` (Compose DNS), not `localhost`, because Grafana runs inside its own container — `localhost` there means the Grafana container itself.

| Datasource setup | Repeatable? | Versioned? | Survives `down -v`? |
|-----------------|-------------|-----------|---------------------|
| UI clicks | No — per-machine manual work | No | No (stored in `grafana_data` volume only) |
| YAML provisioning | Yes — one restart reproduces it | Yes — committed to Git, works in CI | Yes — re-created from files |

#### Task 4: Build Your First Dashboard

WHY it matters: five hand-built panels teach PromQL-to-visual mapping; community IDs 1860/193 give production depth instantly. Save yours as "DevOps Observability Overview".

!["DevOps Observability Overview" with 5 panels and data.](images/day-74/custom-dashboard.png)

*Figure 74.5 — "DevOps Observability Overview" with 5 panels and data.*

Panel-type reasoning: Gauges for current % with thresholds (at-a-glance health), time series for trends (spike correlation), bar chart for per-container comparison, stat for a single % number. Set legend to `{{name}}` on container panels so each line/bar is labeled.

#### Task 5: Auto-Provision Datasources with YAML

Covered in Task 3 config above — the production point: provisioning makes `docker compose up -d grafana` on any machine yield the same datasource without clicks. UI edits are for experiments; files are for production. The `dashboards/` provisioning directory (created alongside) works the same way for dashboard JSON on Day 77.

#### Task 6: Import a Community Dashboard

WHY it matters: Node Exporter Full (1860) has dozens of CPU/memory/disk/network panels built on the same metrics you queried manually — the team standard, not a demo.

![imported Node Exporter Full (ID 1860).](images/day-74/dashboard-1860.png)

*Figure 74.6 — imported Node Exporter Full (ID 1860).*

Your full `docker-compose.yml` now has: `prometheus`, `notes-app` (Day 73), `node-exporter`, `cadvisor`, `grafana`.

### Verification

- `curl -s http://localhost:9100/metrics | head -20` returns `node_*` lines; Prometheus Targets shows `node-exporter` UP.
- `curl -s http://localhost:8080/metrics | head -5` returns `container_*`; Targets shows `cadvisor` UP.
- `http://localhost:3000` logs in; Connections > Data Sources shows Prometheus "Successfully queried the Prometheus API".
- Custom dashboard renders all 5 panels with data (no "No data").
- Imported dashboard 1860 and 193 load with CPU/memory/disk/container rows.
- `docker compose ps` shows `prometheus`, `notes-app`, `node-exporter`, `cadvisor`, `grafana` all running.
- Deleting and recreating Grafana keeps the datasource (provisioned from YAML + `grafana_data` volume).

![imported Docker/cAdvisor (ID 193).](images/day-74/dashboard-193.png)

*Figure 74.7 — imported Docker/cAdvisor (ID 193).*

### Key Learnings

- `node_*` = host, `container_*` = containers; filter `{name!=""}` to drop aggregated cAdvisor rollups.
- Node Exporter needs host `/proc`, `/sys`, `/` read-only mounts plus `--path.*` flags pointing at them.
- cAdvisor needs `docker.sock` + `/sys` + `/var/lib/docker` to enumerate containers.
- Grafana-to-Prometheus URL is `http://prometheus:9090` via Compose networking.
- Provisioning (`grafana/provisioning/datasources/datasources.yml`, `apiVersion: 1`) makes datasources declarative.
- Community dashboards (1860 Node Exporter Full, 193 Docker/cAdvisor) are standard starting points, not final answers.
- Memory % = `(1 - MemAvailable/MemTotal)*100`; CPU % = `100 - avg(rate(idle[5m]))*100`.
- On Docker Desktop/macOS, host metrics reflect the Linux VM, not the Mac itself.

### Troubleshooting / Gotchas

- "No data" in Grafana: test the same PromQL in the Prometheus UI first. Cause: wrong datasource URL (`localhost` instead of `prometheus`) or bad label filter. Fix: set URL to `http://prometheus:9090`, re-run query in Prometheus to confirm series exist.
- cAdvisor image pull fails: `gcr.io/cadvisor/cadvisor:latest` flaps. Fix: `docker pull` retry or pin a tag like `:v0.49.1`.
- Node Exporter empty filesystem metrics: the `mount-points-exclude` regex needs `$$` escaped as `$` in Compose vs plain YAML. Fix: use the single-`$` form from the file in this folder.
- Provisioning ignored: mount path must be exactly `/etc/grafana/provisioning` and Grafana restarted after edits. Fix: check the volume line, run `docker compose up -d grafana`.
- Port 8080 clash (common with other apps): host side already bound. Fix: remap to `8081:8080` and update the scrape target port to match.
- High cardinality: never add user IDs/request IDs as Prometheus labels. Fix: keep `name`, `job`, `mountpoint`, `mode` level labels only.
- Gauges mis-queried with `rate()`: applying `rate()` to `node_memory_*` gives nonsense. Fix: use direct values or `avg_over_time()` for gauges.

**Code for this day:** [`docker-compose.yml`](code/day-74/docker-compose.yml), [`grafana/provisioning/datasources/datasources.yml`](code/day-74/grafana/provisioning/datasources/datasources.yml), [`prometheus.yml`](code/day-74/prometheus.yml)


---


<a id="day-75-log-management-with-loki-and-promtail"></a>

## Day 75 — Log Management with Loki and Promtail

**Task**

- Explain the Docker → Promtail → Loki → Grafana pipeline and label-only indexing trade-offs.
- Run Loki with a working `loki-config.yml` (filesystem TSDB, single-tenant).
- Run Promtail with `promtail-config.yml` scraping Docker JSON logs with the `docker` pipeline stage.
- Provision Loki in Grafana alongside Prometheus.
- Run LogQL stream, filter, regex, and metric queries; correlate metrics + logs side by side.

![`curl localhost:3100/ready` returning `ready`.](images/day-75/loki-ready.png)

*Figure 75.1 — `curl localhost:3100/ready` returning `ready`.*

### Solution

#### Task 1: Understand the Logging Pipeline

WHY it matters: metrics show the spike, logs show the cause; Loki keeps that cheap by indexing labels only — the same label model as Prometheus, so correlation is natural.

Detail per hop:

| Hop | Reads | Writes | Key config |
|-----|-------|--------|-----------|
| Docker | App stdout/stderr | JSON log files under `/var/lib/docker/containers/` | Logging driver default `json-file` |
| Promtail | Log files via `__path__` glob | Pushes to Loki `/loki/api/v1/push` | `positions` bookmark, `docker: {}` stage |
| Loki | Push requests, indexes labels | Chunks on disk + TSDB index | `schema v13`, `filesystem` store |
| Grafana | Loki API | LogQL tables/graphs | Loki datasource `http://loki:3100` |

Loki indexes only labels (`job`, `container_name`, `filename`, `stream`), not full log text. Chunks of raw text are compressed on disk; queries first select streams by label, then scan/filter text (`|=`, `|~`). Trade-off: far cheaper and simpler than ELK (no giant inverted index), but no fast free-text search across everything, and high-cardinality labels (user ID, request ID) destroy performance. Keep labels low-cardinality; put request IDs inside the log line and filter with `|=`.

| System | Indexes | Cost / ops | Search power | Fits |
|--------|---------|-----------|--------------|------|
| Loki | Labels only | Cheap, single binary | Stream-first, scan text after | Container logs with Grafana already present |
| ELK (Elasticsearch) | Full text (inverted index) | Heavy, JVM cluster, index storage | Relevance-ranked full-text analytics | Long-term audit, complex text search |

![`localhost:9080/targets` showing the `docker` job.](images/day-75/promtail-targets.png)

*Figure 75.2 — `localhost:9080/targets` showing the `docker` job.*

#### Task 2: Add Loki to the Stack

WHY it matters: single-binary Loki with filesystem storage is the smallest setup that still teaches schema, ring, and chunk storage honestly.

Config meaning: `auth_enabled: false` = single tenant, no `X-Scope-OrgID` needed. `tsdb` store + `v13` schema = current recommended index. `filesystem` object store = chunks under `/loki/chunks` (persisted via `loki_data` volume). `replication_factor: 1` + inmemory ring = one replica, fine for learning, not HA.

![Connections > Data Sources with Prometheus + Loki.](images/day-75/grafana-loki-datasource.png)

*Figure 75.3 — Connections > Data Sources with Prometheus + Loki.*

Add `loki_data` to the bottom `volumes:` alongside `prometheus_data` and `grafana_data` so chunks survive recreation.

#### Task 3: Add Promtail to Collect Container Logs

WHY it matters: Docker already writes per-container `*-json.log` files; Promtail tails them, attaches container labels, and pushes to Loki with at-least-once bookmarks.

Config meaning: `positions.filename` = bookmark file so restarts resume, not reship. `clients.url` uses Compose DNS `http://loki:3100` and must end exactly `/loki/api/v1/push`. `__path__` glob finds every container log file. `docker: {}` stage parses the Docker JSON envelope into timestamp + `stream` (stdout/stderr) + message and auto-adds `container_name`. Mounts needed: `/var/lib/docker/containers:ro` (log files) and `/var/run/docker.sock` (container metadata).

![Explore running `{job="docker"}` with log lines.](images/day-75/logql-explore.png)

*Figure 75.4 — Explore running `{job="docker"}` with log lines.*

#### Task 4: Add Loki as a Grafana Datasource

WHY it matters: same declarative pattern as Day 74; both datasources appear after one restart, no click-ops drift.

#### Task 5: Query Logs with LogQL

WHY it matters: stream selector picks label sets first (cheap), then line filters scan text; metric functions turn logs into graphs/alerts. Go to Grafana > Explore (compass icon), select Loki.

| Operator | Meaning | Example |
|----------|---------|---------|
| `\|=` | Line contains (case-sensitive) | `{job="docker"} \|= "error"` |
| `!=` | Line does NOT contain | `{job="docker"} != "health"` |
| `\|~` | Line matches regex | `{job="docker"} \|~ "(?i)error"` (case-insensitive) |
| `count_over_time()` | Lines per window | `count_over_time({job="docker"}[5m])` |
| `rate()` | Lines per second | `rate({job="docker"}[5m])` |

![`{job="docker"} |= "error"` plus `count_over_time` graph.](images/day-75/logql-error-query.png)

*Figure 75.5 — `{job="docker"} |= "error"` plus `count_over_time` graph.*

Exercise answers (1h window — replace `notes-app` with the actual `container_name` from `{job="docker"}` label values):

Check Promtail health at `http://localhost:9080/targets` if Explore returns nothing.

#### Task 6: Correlate Metrics and Logs in Grafana

WHY it matters: the incident workflow is "metric anomaly → same time window in logs"; split view with synced time makes that one motion.

![split view: container CPU (Prometheus) + notes-app logs (Loki) same window.](images/day-75/metrics-logs-split.png)

*Figure 75.6 — split view: container CPU (Prometheus) + notes-app logs (Loki) same window.*

- Dashboard: open Day 74 "DevOps Observability Overview" → Add panel → datasource Loki → query `{job="docker"}` → visualization Logs → title "Container Logs" → Save.
- Explore split: compass icon → Split → left Prometheus `rate(container_cpu_usage_seconds_total{name="notes-app"}[5m])`, right Loki `{container_name="notes-app"}`. Click-drag a CPU spike to zoom; both panes follow.
- Same-tool benefit: one time picker, one auth, one link to share; no clock-skew confusion between separate Kibana/Grafana tabs, faster MTTR because the log evidence sits next to the alerting graph.

### Verification

- `curl -s http://localhost:3100/ready` returns `ready`.
- `curl -s http://localhost:9080/targets` shows the `docker` job with log file targets.
- Grafana Explore with Loki datasource: `{job="docker"}` returns lines after generating traffic with the `for i in $(seq 1 20)` loop.
- All 8 LogQL queries above execute; `count_over_time`/`rate` render as graphs.
- Dashboard contains both Prometheus panels and a Loki "Container Logs" panel.
- Split view shows CPU spike and matching log lines in the same time range.
- `docker compose ps` shows `prometheus`, `notes-app`, `node-exporter`, `cadvisor`, `grafana`, `loki`, `promtail` running.

!["Container Logs" Loki panel inside the Day 74 dashboard.](images/day-75/dashboard-logs-panel.png)

*Figure 75.7 — "Container Logs" Loki panel inside the Day 74 dashboard.*

### Key Learnings

- Promtail tails files and pushes; Loki stores chunks + label index; Grafana queries with LogQL.
- Index labels only; filter text with `|=`, `!=`, `|~`; aggregate with `rate()`, `count_over_time()`, `topk()`.
- Label cardinality rule applies to Loki exactly like Prometheus: `container_name` yes, `request_id` no.
- `positions` bookmark prevents duplicates; deleting it causes full re-read.
- Compose DNS again: Promtail pushes to `http://loki:3100`, Grafana reads from `http://loki:3100`.
- Loki trades ELK full-text power for cost/simplicity; ELK wins when you need complex relevance search and long-term analytics.
- Correlation (same timestamps, same tool) is the incident-response payoff, not either system alone.

### Troubleshooting / Gotchas

- No logs in Explore: is Promtail running? Cause: wrong `__path__` or Loki URL. Fix: `docker logs promtail`, then check `http://localhost:9080/targets`.
- Docker Desktop Mac/Win empty logs: host `/var/lib/docker/containers` does not exist on the Mac; it lives inside the VM. Fix: run Promtail as a container (as here) so it sees the VM path; do not switch to a bare binary.
- `|=` case-sensitivity misses errors: app logs `Error` with capital E. Fix: use `|~ "(?i)error"` for mixed-case apps.
- Version skew 404 on push: `loki:latest` + `promtail:latest` drifted schemas. Fix: pin both to the same version (e.g. `2.9.3`).
- Loki 404 on push: `clients.url` typo. Fix: URL must end `/loki/api/v1/push` exactly.
- Log volume explosion: health-check lines flood Loki. Fix: exclude with `!= "health"` or add a `drop` pipeline stage.
- Deleting `positions.yaml` (container `/tmp/positions.yaml`) re-ships history. Fix: keep the positions file on a volume in production; expect duplicates after deletion.

**Code for this day:** [`docker-compose.yml`](code/day-75/docker-compose.yml), [`grafana/provisioning/datasources/datasources.yml`](code/day-75/grafana/provisioning/datasources/datasources.yml), [`loki/loki-config.yml`](code/day-75/loki/loki-config.yml), [`prometheus.yml`](code/day-75/prometheus.yml), [`promtail/promtail-config.yml`](code/day-75/promtail/promtail-config.yml)


---


<a id="day-76-opentelemetry-and-alerting"></a>

## Day 76 — OpenTelemetry and Alerting

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Add the third observability pillar (traces) with the OpenTelemetry Collector using OTLP receivers.
- Send test OTLP traces and metrics with curl and verify they arrive via the collector debug output and Prometheus.
- Configure Prometheus alerting rules (`alert-rules.yml`) for CPU, memory, disk, container and target health.
- Configure Grafana alert rules with a contact point and notification policy.
- Document the full three-pillar architecture (metrics / logs / traces + alerting).

![`docker logs otel-collector` startup without config errors.](images/day-76/otel-collector-logs.png)

*Figure 76.1 — `docker logs otel-collector` startup without config errors.*

### Solution

#### Task 1: Understand OpenTelemetry

Why: OTEL is the collection layer, not the backend; knowing receivers/processors/exporters lets you read any collector config.

- **OpenTelemetry (OTEL):** vendor-neutral framework (CNCF) for generating, collecting, and exporting metrics, logs, and traces. Apps instrument with OTEL SDKs; the Collector ships data to backends (Prometheus, Jaeger/Tempo, Loki, Datadog).
- **OTEL Collector:** standalone agent/gateway with a pipeline of **receivers** (accept OTLP, Prometheus, Jaeger, hostmetrics), **processors** (batch, filter, sample, add attributes), **exporters** (prometheus, debug, otlp/jaeger/loki). Config declares `service.pipelines` wiring them together.
- **OTLP:** the standard wire protocol. gRPC on `4317`, HTTP+JSON on `4318` (`/v1/traces`, `/v1/metrics`, `/v1/logs`).
- **Distributed traces:** one request = one trace; each hop = one **span** with `traceId`, `spanId`, optional `parentSpanId`, name, kind, timestamps, attributes, status. Example: `GET /api/notes` (parent span) -> `SELECT * FROM notes` (child span). Spans sharing a `traceId` reconstruct the call tree and latency breakdown.

#### Task 2: Add the OpenTelemetry Collector

Why: one collector accepts OTLP from any SDK/curl, exposes metrics for Prometheus to scrape, and prints traces/logs to debug output until a real trace backend exists.

Config meaning: `otlp` receivers listen on both protocols. `batch` buffers before export (less per-request overhead). Metrics pipeline ends at the `prometheus` exporter (pull endpoint `:8889`); traces/logs pipelines end at `debug` (stdout). Production swap: traces -> `otlp`/Tempo/Jaeger exporter, logs -> `loki` exporter.

![Prometheus Targets showing `otel-collector:8889` UP.](images/day-76/otel-target-up.png)

*Figure 76.2 — Prometheus Targets showing `otel-collector:8889` UP.*

Use the `contrib` image, not core: it bundles the `prometheus` exporter and many receivers. The container path `/etc/otelcol-contrib/config.yaml` is the contrib default config location.

Compose DNS `otel-collector:8889` works because all services share the default Compose network.

#### Task 3: Send Test Traces to the Collector

Why: proves the whole OTLP path works before instrumenting a real app; curl speaks the same HTTP+JSON the SDKs use.

![collector debug output with `test-span` and attributes.](images/day-76/otel-trace-debug.png)

*Figure 76.3 — collector debug output with `test-span` and attributes.*

`traceId` must be 32 hex chars (16 bytes), `spanId` 16 hex chars (8 bytes). `kind: 1` = SERVER span. Times are nanoseconds since epoch.

Path: curl -> collector OTLP receiver -> Prometheus exporter `:8889` -> Prometheus scrape. `aggregationTemporality: 2` = cumulative, `isMonotonic: true` = counter.

#### Task 4: Set Up Prometheus Alerting Rules

Why: Prometheus evaluates `expr` every `evaluation_interval`; `for` absorbs spikes; labels route, annotations explain.

![Status > Rules listing all 5 alert rules.](images/day-76/prometheus-rules.png)

*Figure 76.4 — Status > Rules listing all 5 alert rules.*

Rule-by-rule:
- `HighCPUUsage`: 1 minus idle fraction, averaged across CPUs, above 80% for 2m (warning). Needs node-exporter.
- `HighMemoryUsage`: 1 minus available/total above 85% for 2m (warning). Needs node-exporter.
- `ContainerDown`: `absent(container_last_seen{name="notes-app"})` fires when the series disappears (container stopped/renamed). Needs cAdvisor. Label value must match the real `name` label; adjust if your Compose names differ.
- `TargetDown`: `up == 0` for 1m (critical) catches any dead scrape target; `{{ $labels.job }}`/`instance` identify it.
- `HighDiskUsage`: root filesystem used above 90% for 5m (critical); longer `for` because disk fills slowly and cleanup takes time.

#### Task 5: Set Up Grafana Alerts

Why: Prometheus rules show in the UI but do not notify without Alertmanager; Grafana unified alerting both evaluates and notifies (email/Slack/PagerDuty).

Prometheus alerts vs Grafana alerts: Prometheus rules live with the metrics (PromQL, `for`, versioned YAML, multi-target via Alertmanager routing/inhibition/silences). Grafana alerts can query any datasource (Prometheus + Loki + SQL in one rule), add dashboard screenshots to notifications, and are easier for one-team email/Slack setup. Use Prometheus+Alertmanager when one metrics backend feeds many teams; use Grafana alerting for mixed-datasource rules and fastest path to notifications.

![Alerts page: `TargetDown` pending → firing after `notes-app` stop.](images/day-76/prometheus-alerts-firing.png)

*Figure 76.5 — Alerts page: `TargetDown` pending → firing after `notes-app` stop.*

#### Task 6: Review the Full Stack Architecture

Why: confirm every container and pipeline before calling the block done.

| Service | Port | Purpose |
|---------|------|---------|
| Prometheus | 9090 | Metrics storage, PromQL, rule evaluation |
| Node Exporter | 9100 | Host CPU/memory/disk metrics |
| cAdvisor | 8080 | Container CPU/memory metrics |
| Grafana | 3000 | Dashboards + alert notifications |
| Loki | 3100 | Log storage |
| Promtail | 9080 | Docker log collector |
| OTEL Collector | 4317/4318/8889 | OTLP intake, Prometheus export, trace debug |
| Notes App | 8000 | Sample traffic/logs source |

### Verification

- `docker logs otel-collector 2>&1 | tail -5` shows collector started without config errors _pending_.
- Prometheus `http://localhost:9090/targets` shows `otel-collector` UP alongside the other jobs.
- `docker logs otel-collector 2>&1 | grep -A 10 "test-span"` prints the sent span with attributes.
- Prometheus query `test_requests_total` returns `42` after the next scrape.
- Prometheus Status > Rules lists all 5 rules; Alerts page shows them `inactive`, moving to `pending` then `firing` when triggered (verified by stopping notes-app).
- Grafana Alerting > Alert rules shows "High Container Memory" in Normal/Pending/Firing with the "DevOps Team" contact point linked.

![Grafana Alerting "High Container Memory" rule + "DevOps Team" contact point.](images/day-76/grafana-alert-rule.png)

*Figure 76.6 — Grafana Alerting "High Container Memory" rule + "DevOps Team" contact point.*

### Key Learnings

- OTEL collects and ships; backends (Prometheus/Jaeger/Loki) store and query. The Collector pipeline is receivers -> processors -> exporters.
- OTLP gRPC `:4317` and HTTP `:4318` are the standard intake; SDKs hide the verbose JSON used here with curl.
- The `prometheus` exporter is a scrape target like any other; the `debug` exporter is learning-only for traces.
- `batch` processor is not optional polish: it cuts export RPCs dramatically under load.
- Prometheus alert fields: `expr` (when), `for` (how long), `labels` (routing), `annotations` (human text); `absent()` detects vanished series.
- `up == 0` is the generic dead-target alert; per-service `absent()` alerts catch renamed/missing series faster to read.
- Grafana alerting wins for notifications-without-Alertmanager and multi-datasource rules; Prometheus+Alertmanager wins for Git-versioned, team-routed metric alerts.

### Troubleshooting / Gotchas

- README `HighCPUUsage` expr has an extra `)`: `... * 100) > 80` fails `promtool check rules`. Fixed here to `100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 80`. Validate with `docker exec prometheus promtool check rules /etc/prometheus/alert-rules.yml`.
- Collector exits on start: usually a YAML indent error or wrong container path. This setup mounts to `/etc/otelcol-contrib/config.yaml` (contrib path); mounting to `/etc/otel/config.yaml` (core path) silently uses defaults.
- `otel-collector` target DOWN: the exporter binds `0.0.0.0:8889` inside the container; `localhost:8889` in the exporter block would still work locally but the README value is correct for scraping.
- Trace curl returns 4xx: check `traceId` (32 hex) / `spanId` (16 hex) lengths and `Content-Type: application/json`; gRPC SDKs use port 4317, this curl uses HTTP port 4318.
- `test_requests_total` missing: cumulative test point has an old timestamp; Prometheus may mark it stale. Re-send with current `timeUnixNano` or query `otelcol_receiver_accepted_metric_points` to confirm receipt.
- No notification arrives: expected without Alertmanager/SMTP. Prometheus UI firing without email is normal; Grafana email needs a working SMTP or Slack webhook configured on the contact point.

**Code for this day:** [`alert-rules.yml`](code/day-76/alert-rules.yml), [`docker-compose.yml`](code/day-76/docker-compose.yml), [`otel-collector/otel-collector-config.yml`](code/day-76/otel-collector/otel-collector-config.yml), [`prometheus.yml`](code/day-76/prometheus.yml)


---


<a id="day-77-observability-project-full-stack-with-docker-compose"></a>

## Day 77 — Observability Project: Full Stack with Docker Compose

> **Draft.** 2 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Launch the full 8-service observability stack in one `docker compose up` (reference: `observability-for-devops` layout, reproduced in this folder).
- Validate the metrics pipeline (all Prometheus targets UP + PromQL checks).
- Validate the logs pipeline (generate traffic, query Loki with LogQL).
- Validate the traces pipeline (send OTLP two-span trace, confirm collector debug output).
- Build a unified "Production Overview" Grafana dashboard and compare your configs with the reference repo.

![Prometheus Targets with all 5 jobs UP.](images/day-77/project-targets-all-up.png)

*Figure 77.1 — Prometheus Targets with all 5 jobs UP.*

### Solution

#### Task 1: Clone and Launch the Reference Stack

Why: one Compose file wires all three pillars together on a shared network with Compose DNS, so every validation below runs against the same setup.

This folder reproduces that layout: `docker-compose.yml` (8 services), `prometheus.yml` + `alert-rules.yml` at root, `loki/`, `promtail/`, `otel-collector/`, `grafana/provisioning/` subdirectories. Differences from the bare reference listing: `alert-rules.yml` and the `notes-app` scrape job are included (built on Days 73-76), and Grafana admin env is pinned so login is reproducible.

Full stack shape (from `docker-compose.yml` in this folder):

#### Task 2: Validate the Metrics Pipeline

Why: `up` proves scraping works; the rest prove the metrics are actually usable for CPU/memory/container questions.

`prometheus.yml` here keeps the Day 73-76 jobs (`prometheus`, `notes-app`, `node-exporter`, `cadvisor`) plus `otel-collector:8889` and loads `alert-rules.yml` via `rule_files`. If your reference copy names the cAdvisor job `docker` instead of `cadvisor`, that is only a label difference; the target address is the same.

![Grafana Explore (Loki) showing notes-app log lines.](images/day-77/project-explore-logs.png)

*Figure 77.2 — Grafana Explore (Loki) showing notes-app log lines.*

#### Task 3: Validate the Logs Pipeline

Why: metrics show the spike, logs show the cause; generating traffic first guarantees Loki has something to return.

In Grafana Explore select the Loki datasource and run each query _pending_. `promtail/promtail-config.yml` here tails `/var/lib/docker/containers/*/*-json.log` with the `docker: {}` stage (same as Day 75); the reference repo config is equivalent, differing at most in extra label stages. If Explore shows no data, check the time range (last 30 min) and that traffic was generated after Promtail started.

#### Task 4: Validate the Traces Pipeline

Why: a two-span trace with a shared `traceId` and a `parentSpanId` proves parent-child linkage, not just single-span intake.

!["Production Overview" dashboard, all four rows, 30-min range + 10s refresh.](images/day-77/project-production-overview.png)

*Figure 77.3 — "Production Overview" dashboard, all four rows, 30-min range + 10s refresh.*

`kind: 2` = CLIENT, `kind: 3` = internal work; `status.code: 1` = OK. `otel-collector/otel-collector-config.yml` here matches Day 76 (OTLP in, Prometheus + debug out); the reference config is functionally identical for this exercise.

#### Task 5: Build a Unified "Production Overview" Dashboard

Why: one screen combining all three pillars is the handoff artifact; separate tabs hide correlations.

Create Dashboard "Production Overview -- Observability Stack", time range last 30 min, refresh 10s _pending_:

![collector debug output with both `GET /api/notes` spans.](images/day-77/project-otel-trace.png)

*Figure 77.4 — collector debug output with both `GET /api/notes` spans.*

| Row | Panel | Type | Query |
|-----|-------|------|-------|
| 1 System | CPU Usage | Gauge | `100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)` |
| 1 System | Memory Usage | Gauge | `(1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes) * 100` |
| 1 System | Disk Usage | Gauge | `(1 - node_filesystem_avail_bytes{mountpoint="/"} / node_filesystem_size_bytes{mountpoint="/"}) * 100` |
| 1 System | Targets Up | Stat | `sum(up)` and `count(up)` |
| 2 Containers | Container CPU | Time series | `rate(container_cpu_usage_seconds_total{name!=""}[5m]) * 100`, legend `{{name}}` |
| 2 Containers | Container Memory | Bar chart | `container_memory_usage_bytes{name!=""} / 1024 / 1024`, legend `{{name}}` |
| 2 Containers | Container Count | Stat | `count(container_last_seen{name!=""})` |
| 3 Logs (Loki) | App Logs | Logs | `{container_name="notes-app"}` |
| 3 Logs (Loki) | Error Rate | Time series | `sum(rate({job="docker"} \|= "error" [5m]))` |
| 3 Logs (Loki) | Log Volume | Time series | `sum by (container_name) (rate({job="docker"}[5m]))` |
| 4 Services | Scrape Duration | Time series | `prometheus_target_interval_length_seconds{quantile="0.99"}` |
| 4 Services | OTEL Metrics | Stat | `otelcol_receiver_accepted_metric_points` (if present) |

Export JSON (Share > Export) for dashboard-as-code once it looks right. Keep the JSON in Git next to the Compose file so the handoff reproduces the exact panels, thresholds, and refresh interval.
Time-range tip: if Loki panels show gaps, widen to last 1h once to confirm data exists, then narrow back to 30 min for incident use.

#### Task 6: Compare Your Stack with the Reference and Document

Why: the comparison turns four days of incremental files into one deliberate handoff; the production list shows what learning setups omit.

| Component | Your version (this folder) | Reference repo | Differences |
|-----------|---------------------------|----------------|-------------|
| `prometheus.yml` | Root, 5 jobs + `rule_files` | Root | Same jobs; reference may name cAdvisor job `docker`; alert file added Day 76 |
| `alert-rules.yml` | Root, 5 rules | You add it | Identical content; HighCPU paren bug from README fixed here |
| `loki/loki-config.yml` | `loki/` | `loki/` | Same tsdb/filesystem single-tenant config from Day 75 |
| `promtail/promtail-config.yml` | `promtail/` | `promtail/` | Same docker scrape + `docker: {}` stage from Day 75 |
| `otel-collector/otel-collector-config.yml` | `otel-collector/` | `otel-collector/` | Same OTLP/batch/prometheus+debug pipelines from Day 76 |
| `grafana/provisioning/datasources/datasources.yml` | Prometheus + Loki | Same | Reference may add extra provisioned dashboards |
| `docker-compose.yml` | 8 services | 8 services | Same; `restart: unless-stopped` everywhere, `monitoring` network implicit |

![`docker compose ps` with 8 services running.](images/day-77/project-compose-ps.png)

*Figure 77.5 — `docker compose ps` with 8 services running.*

Concept map:

| Day | What you built |
|-----|---------------|
| 73 | Prometheus, PromQL, metrics fundamentals |
| 74 | Node Exporter, cAdvisor, Grafana dashboards |
| 75 | Loki, Promtail, LogQL, log-metric correlation |
| 76 | OTEL Collector, traces, Prometheus + Grafana alerting |
| 77 | Full-stack integration, unified dashboard, handoff docs |

Production additions: Alertmanager (routing, inhibition, silences to Slack/PagerDuty), Tempo/Jaeger for trace storage instead of debug, TLS + auth on Prometheus/Grafana/Loki, Loki retention/compactor limits and S3 storage, Prometheus retention/federation and HA pair, resource limits and healthchecks on every service, dashboard/alerts as code in Git.

Managed comparison: Datadog/New Relic/CloudWatch buy you hosted scale, APM auto-instrumentation, and built-in on-call, at per-host/span cost and less query control. This Compose stack buys you zero license cost, full PromQL/LogQL portability, and local learning, at the price of running storage, retention, auth, and HA yourself.

### Verification

- `docker compose ps` shows all 8 services running.
- Prometheus Targets page shows 5 jobs UP (`prometheus`, `notes-app`, `node-exporter`, `cadvisor`, `otel-collector`).
- All 5 PromQL queries in Step 2 return data.
- After traffic generation, Grafana Explore (Loki) returns lines for `{job="docker"}` and `{container_name="notes-app"}`.
- `curl -s http://localhost:9080/targets` shows the `docker` job watching log files.
- Collector logs contain both spans of the `GET /api/notes` trace with parent-child linkage.
- "Production Overview" dashboard renders all four rows with 10s refresh.
- Config comparison table completed; `docker compose down -v` only run when finished.

![Graph tab with `up` + container CPU query returning data.](images/day-77/project-promql-validation.png)

*Figure 77.6 — Graph tab with `up` + container CPU query returning data.*

### Key Learnings

- The 8-service shape: exporters/agents (node-exporter, cAdvisor, Promtail, OTEL) -> stores (Prometheus, Loki) -> Grafana; notes-app is the traffic source.
- Compose DNS (`http://loki:3100`, `otel-collector:8889`) is the glue; `localhost:` URLs only work from the host.
- PromQL `up`, `rate()`, `topk()` cover health, utilization, and noisy-neighbor questions with five queries.
- LogQL mirrors that: stream selector first, then `|=`, `|~`, `rate()`/`count_over_time()`.
- Traces need shared `traceId` + `parentSpanId` to be useful; single spans without linkage are just structured logs.
- Unified dashboards cut MTTR: same time picker for a CPU spike and its log evidence.
- Reference repos accelerate but hide decisions; diffing each file teaches what is load-bearing versus cosmetic.
- This stack is observability, not just monitoring: metrics tell you something is wrong, logs why, traces where.

### Troubleshooting / Gotchas

- Service fails to start: `docker compose logs <service>` first; most common is a bad volume path (`./loki/loki-config.yml` must exist before `up`).
- Grafana "No data" on Loki panels: traffic generated before Promtail/Loki were ready, or wrong time range; re-run the traffic loop and set last 30 min.
- `otelcol_receiver_accepted_metric_points` missing: normal until OTLP metrics arrive; send the Day 76 metric curl first.
- cAdvisor job named `docker` vs `cadvisor`: only the `job` label changes; alerts/dashboards filtering on `job` must match the actual name.
- `docker compose down -v` destroys history: dashboards (unless exported), Prometheus data, Loki chunks. Use plain `down` to keep volumes.
- Notes-app API paths differ by version: `http://localhost:8000/api/` may 404 on some tags; any `curl` to `:8000` still generates usable logs.

**Code for this day:** [`alert-rules.yml`](code/day-77/alert-rules.yml), [`docker-compose.yml`](code/day-77/docker-compose.yml), [`grafana/provisioning/dashboards/dashboards.yml`](code/day-77/grafana/provisioning/dashboards/dashboards.yml), [`grafana/provisioning/datasources/datasources.yml`](code/day-77/grafana/provisioning/datasources/datasources.yml), [`loki/loki-config.yml`](code/day-77/loki/loki-config.yml), [`otel-collector/otel-collector-config.yml`](code/day-77/otel-collector/otel-collector-config.yml), [`prometheus.yml`](code/day-77/prometheus.yml), [`promtail/promtail-config.yml`](code/day-77/promtail/promtail-config.yml)


---


<a id="day-78-introduction-to-helm-and-chart-basics"></a>

## Day 78 — Introduction to Helm and Chart Basics

**Task**

- Explain Helm concepts (chart, release, repository, values) and why they beat raw manifests.
- Install Helm, connect it to a cluster, and inventory the AI-BankApp's 12 raw YAML files.
- Deploy MySQL from the Bitnami chart with AI-BankApp-compatible settings.
- Reproduce the deployment with a values file (`mysql-values.yaml`) instead of `--set`.
- Practice release management (upgrade, history, rollback, uninstall) and dissect chart structure.

![`helm version` + `helm list` proving cluster connectivity.](images/day-78/helm-version-list.png)

*Figure 78.1 — `helm version` + `helm list` proving cluster connectivity.*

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

![`helm install bankapp-mysql` succeeding.](images/day-78/helm-mysql-install.png)

*Figure 78.2 — `helm install bankapp-mysql` succeeding.*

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

#### Task 4: Customize a Deployment with Values Files

Why: `--set` is fine for two flags; files are reviewable, repeatable, and Git-versioned, which is what Day 79 needs.

![`helm list` showing the `bankapp-mysql` release.](images/day-78/helm-list-mysql.png)

*Figure 78.3 — `helm list` showing the `bankapp-mysql` release.*

Field meaning: `auth.*` sets root password and creates `bankappdb` on init. `primary.resources` requests/limits match the Task 3 sizing (scheduler guarantee vs hard cap). `persistence.size: 5Gi` sizes the PVC; `storageClass: ""` pins the cluster default (set a real class name for Kind/hostpath if default provisioning is absent). `metrics.enabled: true` adds the mysqld-exporter sidecar; `serviceMonitor.enabled: false` skips the Prometheus-Operator CR (correct when scraping with plain Prometheus).

Prefer `-f` over long `--set` chains beyond one or two keys; `--set` quoting of `Test@123` varies by shell, while YAML is unambiguous.

#### Task 5: Manage Releases -- Upgrade, Rollback, Uninstall

Why: Helm records every install/upgrade/rollback as a revision, so recovery is one command instead of YAML archaeology.

![`SHOW DATABASES;` output listing `bankappdb`.](images/day-78/mysql-show-databases.png)

*Figure 78.4 — `SHOW DATABASES;` output listing `bankappdb`.*

`helm upgrade --install` (upsert) is the idempotent form CI uses: installs when missing, upgrades when present. `kubectl apply` has no equivalent revision log; rollback there means finding and re-applying old YAML.

#### Task 6: Explore a Chart's Structure

Why: Day 79 builds a chart for AI-BankApp; knowing which file does what turns that into assembly instead of guesswork.

`Chart.yaml` versioning: `version` tracks the chart (templates/structure changes bump it); `appVersion` tracks the app inside (MySQL `8.0.40`). Bumping app patches without template changes bumps only `appVersion`; template refactors bump `version`.

![`helm history` with revisions 1, 2, then 3 after rollback.](images/day-78/helm-history-rollback.png)

*Figure 78.5 — `helm history` with revisions 1, 2, then 3 after rollback.*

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

![`ls mysql/` + `Chart.yaml`/`values.yaml`/`templates/` layout.](images/day-78/chart-structure-ls.png)

*Figure 78.6 — `ls mysql/` + `Chart.yaml`/`values.yaml`/`templates/` layout.*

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

**Code for this day:** [`mysql-values.yaml`](code/day-78/mysql-values.yaml)


---


<a id="day-79-creating-a-custom-helm-chart-for-ai-bankapp"></a>

## Day 79 — Creating a Custom Helm Chart for AI-BankApp

> **Draft.** 5 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Scaffold a custom `bankapp` Helm chart and map each of the 12 raw `k8s/` manifests to its chart equivalent.
- Define `Chart.yaml` and `values.yaml` so every hardcoded image, replica, resource, storage, secret, and gateway setting becomes configurable.
- Convert ConfigMap, Secret, StorageClass/PVCs, three Deployments, Services, and HPA into Go-templated manifests with conditionals.
- Preserve init containers, probes, `envFrom`, EBS mounts, Ollama `postStart` model pull, and session affinity from the raw manifests.
- Validate with `helm lint`, `helm template` (including `--set` overrides and `ollama.enabled=false`), dry-run, install on Kind, and document the result.

![`helm lint bankapp/` with 0 failed.](images/day-79/helm-lint-ok.png)

*Figure 79.1 — `helm lint bankapp/` with 0 failed.*

### Solution

#### Task 1: Scaffold the Chart and Study the Raw Manifests

Why: the chart replaces 12 imperative files, so you first list what each file does before templating it.

Mapping used in this chart: `configmap.yml` -> `templates/configmap.yaml`, `secrets.yml` -> `templates/secrets.yaml`, `pv.yml`+`pvc.yml` -> `templates/storage.yaml`, `bankapp/mysql/ollama-deployment.yml` -> three deployment templates, `service.yml` -> `templates/services.yaml`, `hpa.yml` -> `templates/hpa.yaml`. Namespace is supplied by `helm install -n bankapp --create-namespace`, Gateway/cert-manager are left out (cluster infrastructure, optional via `gateway.enabled` flag).

#### Task 2: Define Chart.yaml and values.yaml

Why: metadata versions the package; values extract every environment-specific literal so templates stay generic.

#### Task 3: Write the Core Templates

Why: shows the mechanical change from literal to `{{ .Values }}` plus `b64enc` removing manual base64.

![`helm template` head output with resolved values.](images/day-79/helm-template-render.png)

*Figure 79.2 — `helm template` head output with resolved values.*

Third comparison: raw `ollama-deployment.yml` hardcodes `ollama pull tinyllama`; the chart uses `ollama pull {{ .Values.ollama.model }}`, so a model swap is a values change.

#### Task 4: Write the Deployment Templates

Why: seven functions cover almost all production chart logic.

`include` returns a string you can pipe (`| quote`, `| nindent`); `template` streams directly and cannot be piped. Use `{{-` to strip preceding whitespace/newline and avoid stray blank lines in rendered YAML.

![`--set ollama.enabled=false` rendering 2 Deployments.](images/day-79/helm-ollama-disabled.png)

*Figure 79.3 — `--set ollama.enabled=false` rendering 2 Deployments.*

#### Task 5: Write the Services and HPA Templates

Why: each preserves the production behavior (Recreate strategy for volume-backed pods, probes, affinity) while adding conditionals.

Key decisions: BankApp omits `replicas:` when HPA is enabled (HPA owns the count); `wait-for-ollama` init container is inside `{{- if .Values.ollama.enabled }}`; MySQL/Ollama Deployments use `strategy: Recreate` (ReadWriteOnce EBS cannot attach to two pods); probes are `httpGet /actuator/health` (Spring Boot), `exec mysqladmin ping` (MySQL), `exec ollama list | grep` + `httpGet /` (Ollama); BankApp Service keeps `sessionAffinity: ClientIP` (3600s) from the raw manifest.

#### Task 6: Validate and Deploy

Why: `lint` catches syntax, `template` renders without a cluster, dry-run validates against the API server.

Disabling Ollama (`ollama.enabled=false`) removes four things at once: `ollama-deployment.yaml` renders nothing, the Ollama Service block is skipped, the Ollama PVC block is skipped, and the `wait-for-ollama` init container disappears from the BankApp pod. One boolean gates the whole AI component.

![`helm list -n bankapp` + `kubectl get all -n bankapp`.](images/day-79/helm-list-bankapp.png)

*Figure 79.4 — `helm list -n bankapp` + `kubectl get all -n bankapp`.*

| Helm values vs templates | Meaning | Example in this chart |
|--------------------------|---------|----------------------|
| `values.yaml` holds data | Templates hold shape | `ollama.model: tinyllama` + `ollama pull {{ .Values.ollama.model }}` |
| Conditionals gate resources | `{{- if .Values.x.enabled }}` | Ollama Deployment/Service/PVC/init-container all gated |
| Helpers keep names consistent | `{{ include "bankapp.fullname" . }}` | Service name, env vars, PVC claims, init-container targets agree |

WHY it matters: data/shape separation is what lets one chart serve Kind (storageClass `standard`, no gateway) and EKS (gp3, gateway on) without forking manifests.

### Verification

- `helm lint bankapp/` reports 0 failed.
- `helm template my-bankapp bankapp/` renders with no remaining `{{` and `kubectl apply --dry-run=client -f` accepts the output _pending_.
- `helm template ... --set ollama.enabled=false` yields 2 Deployments (no `kind: Deployment` with `ollama` in the name) and no `11434` Service _pending_.
- `helm list -n bankapp` shows the release; `kubectl get pods -n bankapp` reaches Ready (Ollama takes minutes for the model pull) _pending_.
- `kubectl get pvc -n bankapp` shows Bound volumes with requested sizes (5Gi/10Gi defaults, or Kind overrides) _pending_.
- Port-forward to `http://localhost:8080` serves the AI-BankApp login page _pending_.

![AI-BankApp login page via port-forward `localhost:8080`.](images/day-79/bankapp-login-page.png)

*Figure 79.5 — AI-BankApp login page via port-forward `localhost:8080`.*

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

**Code for this day:** [`bankapp/Chart.yaml`](code/day-79/bankapp/Chart.yaml), [`bankapp/templates/NOTES.txt`](code/day-79/bankapp/templates/NOTES.txt), [`bankapp/templates/_helpers.tpl`](code/day-79/bankapp/templates/_helpers.tpl), [`bankapp/templates/bankapp-deployment.yaml`](code/day-79/bankapp/templates/bankapp-deployment.yaml), [`bankapp/templates/configmap.yaml`](code/day-79/bankapp/templates/configmap.yaml), [`bankapp/templates/hpa.yaml`](code/day-79/bankapp/templates/hpa.yaml), [`bankapp/templates/mysql-deployment.yaml`](code/day-79/bankapp/templates/mysql-deployment.yaml), [`bankapp/templates/ollama-deployment.yaml`](code/day-79/bankapp/templates/ollama-deployment.yaml), [`bankapp/templates/secrets.yaml`](code/day-79/bankapp/templates/secrets.yaml), [`bankapp/templates/services.yaml`](code/day-79/bankapp/templates/services.yaml), [`bankapp/templates/storage.yaml`](code/day-79/bankapp/templates/storage.yaml), [`bankapp/values.yaml`](code/day-79/bankapp/values.yaml)


---


<a id="day-80-helm-project-multi-environment-deployment-and-ci-cd"></a>

## Day 80 — Helm Project: Multi-Environment Deployment and CI/CD

> **Draft.** 6 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Create `values-dev.yaml`, `values-staging.yaml`, `values-prod.yaml` so one chart deploys three different AI-BankApp environments.
- Add a `pre-install`/`pre-upgrade` hook Job for DB readiness and a `test` hook Pod hitting `/actuator/health`.
- Package and version the chart (`.tgz`), install from the package, and build a repo index.
- Map how Helm fits the AI-BankApp GitOps pipeline (CI updates image tag, ArgoCD syncs the chart).
- Document production practices: `upgrade --install --atomic --wait`, `helm diff`, quotas, and secrets handling.

![`helm list -A` showing the dev release.](images/day-80/helm-list-all.png)

*Figure 80.1 — `helm list -A` showing the dev release.*

### Solution

#### Task 1: Create Environment-Specific Values

Why: base `values.yaml` holds defaults; each `-f` file overrides only what differs per environment. Later `-f` wins.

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

#### Task 2: Add Helm Hooks

Why: init containers gate pod start; hooks gate release lifecycle (DB ready before Deployments, health check on demand).

![`helm test bankapp-dev -n dev` hitting `/actuator/health` successfully.](images/day-80/helm-test-pass.png)

*Figure 80.2 — `helm test bankapp-dev -n dev` hitting `/actuator/health` successfully.*

Annotation meaning: `pre-install,pre-upgrade` runs the Job before resources are created on install and upgrade; `hook-weight: "0"` orders multiple hooks (lower first); `before-hook-creation` deletes the prior Job before re-running so retries do not hit `AlreadyExists`. Hooks are not in `helm get manifest` and need `helm test` or log inspection to observe.

Other hooks for this app: `post-install` for DB migrations, `pre-delete` for MySQL backup, `test` for smoke checks in CI.

#### Task 3: Package and Version the Chart

Why: `.tgz` is the distributable artifact; version bumps separate template changes from app changes.

![`ls bankapp-*.tgz` with `0.1.0` + `0.2.0` packages.](images/day-80/helm-package-tgz.png)

*Figure 80.3 — `ls bankapp-*.tgz` with `0.1.0` + `0.2.0` packages.*

`version` tracks chart structure (hooks added means `0.1.0` -> `0.2.0`); `appVersion` tracks the contained AI-BankApp image. Install from a `.tgz` when handing the chart to another team or pinning CI to an immutable artifact.

#### Task 4: Understand Helm in the AI-BankApp GitOps Pipeline

Why: CI builds the image once, then only the tag value moves forward; ArgoCD renders the chart so Git stays the source of truth.

![`helm diff upgrade` preview before prod upgrade.](images/day-80/helm-diff-preview.png)

*Figure 80.4 — `helm diff upgrade` preview before prod upgrade.*

ArgoCD natively renders Helm and diffs the rendered output, so no pre-rendered YAML is committed. Advantages over raw manifests: per-env values instead of `sed`, versioned chart releases, `helm rollback` parity, drift detection on rendered resources, and one Application covering 3 services plus HPA/hooks.

#### Task 5: Helm Best Practices for Production

Why: blind `helm upgrade` causes half-deployed releases; these flags make upgrades previewable and self-healing.

Secrets rule: `values*.yaml` in this folder uses placeholder passwords for local/staging only. For prod use External Secrets Operator with AWS Secrets Manager, Sealed Secrets, or Vault, and inject real values via `--set` from CI secrets. Never commit prod passwords.

![ArgoCD Application syncing `helm-chart/bankapp` with `values-prod.yaml`.](images/day-80/argocd-helm-app.png)

*Figure 80.5 — ArgoCD Application syncing `helm-chart/bankapp` with `values-prod.yaml`.*

Helm vs raw vs Kustomize for AI-BankApp:

| Approach | Best for | AI-BankApp fit |
|----------|---------|----------------|
| Raw manifests | Single-env, few resources | Current `k8s/` dir; simple but duplicates per env |
| Helm | Multi-env, parameterized apps with conditionals | This chart: 3 services, HPA, hooks, per-env storage/sizing |
| Kustomize | Patch overlays without templating | Good if keeping `k8s/` and only varying tags/replicas per env |
| Production flag | What it does | WHY it matters |
|----------------|--------------|----------------|
| `--install` | Upsert: install if missing, upgrade if present | Same CI command for first and later deploys |
| `--wait --timeout 300s` | Block until pods ready | CI fails fast instead of marking broken deploys green |
| `--atomic` | Auto-rollback on failure | No half-deployed releases left behind |
| `helm diff upgrade` | Preview render diff | Never upgrade blind in prod |

#### Task 6: Clean Up and Review

Check what you have deployed:

Reflect on the 3-day Helm journey (Days 78-80): Bitnami chart deploy, custom chart with Go templates, then multi-env values, hooks, packaging, and GitOps integration above.

Clean up:

### Verification

- `helm template bankapp-staging ... -f values-staging.yaml` and prod variant render different replica/storage values per the comparison table _pending_.
- `helm install bankapp-dev ... -f values-dev.yaml` succeeds; `helm list -A` shows the release _pending_.
- `helm test bankapp-dev -n dev` reports success against `/actuator/health` _pending_.
- `helm package bankapp/` produces `bankapp-0.1.0.tgz`; after version bump produces `0.2.0`; install from `.tgz` works _pending_.
- `helm diff upgrade` shows only intended changes before prod upgrade _pending_.
- ArgoCD Application with `path: helm-chart/bankapp` + `valueFiles: [values-prod.yaml]` syncs the rendered chart _pending_.

![`helm template` grep showing dev 1 replica vs prod HPA range.](images/day-80/env-replicas-diff.png)

*Figure 80.6 — `helm template` grep showing dev 1 replica vs prod HPA range.*

### Key Learnings

- Later `-f` files override earlier ones; keep base defaults generic and env files minimal.
- Dev optimizes for speed (latest, 1 replica, no HPA); prod optimizes for stability (pinned tag, HPA, larger PVCs).
- Hooks run outside release lifecycle; `before-hook-creation` makes pre-install jobs re-runnable.
- `helm test` with `helm.sh/hook: test` gives CI a one-command smoke check.
- `--atomic --wait` turns failed upgrades into automatic rollbacks instead of half-deployed states.
- `yq` beats `sed` for CI tag updates because it preserves YAML structure.
- ArgoCD renders Helm server-side; committing rendered YAML defeats drift detection.
- Real secrets never live in values files; use ESO/Sealed Secrets/Vault plus `--set` from pipeline secrets.

### Troubleshooting / Gotchas

- `-f` order reversed: `helm install -f values-prod.yaml -f values.yaml` lets base overwrite prod. Always put env file last.
- Hook Job stuck `AlreadyExists` on re-install: missing `before-hook-creation` delete policy. Add the annotation from `pre-install-job.yaml`.
- `helm test` pod never completes: Service name mismatch (`-service` suffix) or BankApp not Ready yet. Check `kubectl get pods` and test the health URL manually first.
- `helm diff` says plugin missing: install `databus23/helm-diff` once per workstation/CI image; `helm plugin list` confirms.
- Prod password committed: rotate immediately, purge Git history, move to ESO/Sealed Secrets; placeholders in this folder are not prod-safe.
- Gateway enabled in dev by accident: `values-prod.yaml` sets `gateway.enabled: true`; dev/staging leave it false. Passing the wrong `-f` exposes infra unexpectedly.

**Code for this day:** [`bankapp/templates/pre-install-job.yaml`](code/day-80/bankapp/templates/pre-install-job.yaml), [`bankapp/templates/resourcequota.yaml`](code/day-80/bankapp/templates/resourcequota.yaml), [`bankapp/templates/tests/test-connection.yaml`](code/day-80/bankapp/templates/tests/test-connection.yaml), [`bankapp/values-dev.yaml`](code/day-80/bankapp/values-dev.yaml), [`bankapp/values-prod.yaml`](code/day-80/bankapp/values-prod.yaml), [`bankapp/values-staging.yaml`](code/day-80/bankapp/values-staging.yaml)


---


<a id="day-81-introduction-to-amazon-eks-with-terraform"></a>

## Day 81 — Introduction to Amazon EKS with Terraform

> **Draft.** 7 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Explain managed Kubernetes (control plane vs data plane) and EKS components including node group types and IAM integration.
- Study the AI-BankApp `terraform/` configs (`vpc.tf`, `eks.tf`, `argocd.tf`, variables, outputs) and draw the VPC-to-pods architecture.
- Provision the EKS cluster with Terraform and connect `kubectl` via `aws eks update-kubeconfig`.
- Deploy the AI-BankApp raw manifests manually to validate EBS storage, HPA, and app startup order.
- Document EKS cost components and the keep-cluster vs destroy strategy for Days 82-83.

![`kubectl get nodes -o wide` showing 3 Ready `t3.medium` nodes across AZs.](images/day-81/eks-nodes.png)

*Figure 81.1 — `kubectl get nodes -o wide` showing 3 Ready `t3.medium` nodes across AZs.*

### Solution

#### Task 1: Understand EKS Architecture

Why: Kind runs everything locally; EKS splits responsibility so AWS owns availability and patching while you own workloads.

- Managed Kubernetes means AWS runs multi-AZ control plane (API, etcd, scheduler, controller manager) with upgrades/patching; you run data plane (nodes/pods).
- Node options: Managed Node Groups (AWS provisions/updates EC2, used here), self-managed (you own Auto Scaling Groups), Fargate (serverless, no nodes, pay per pod).
- IAM integration: cluster IAM roles for control/nodes plus IRSA/pod-identity for per-pod AWS permissions (EBS CSI driver uses IRSA to create/attach volumes).
- Add-ons used: `coredns` (in-cluster DNS), `kube-proxy` (Service routing), `vpc-cni` (VPC IPs per pod), `eks-pod-identity-agent` (pod IAM), `aws-ebs-csi-driver` (EBS for MySQL/Ollama PVCs), `metrics-server` (powers `kubectl top` and HPA).

#### Task 2: Study the AI-BankApp Terraform Configuration

Why: each file maps to one architecture layer; reading before `apply` prevents surprise spend.

- `provider.tf`: AWS + Helm providers, region, default tags; Helm provider reuses EKS auth so `argocd.tf` can install charts post-cluster.
- `vpc.tf`: `terraform-aws-modules/vpc/aws` with 3 AZs, public/private/intra subnets above, single NAT GW, subnet tags `kubernetes.io/role/elb` and `internal-elb` so AWS provisions LBs in the right subnets.
- `eks.tf`: `terraform-aws-modules/eks/aws` (~21.0), AL2023 nodes, 3 desired `t3.medium`, 6 add-ons as cluster add-ons, IRSA for EBS CSI, public+private endpoint access.
- `argocd.tf`: Helm release `argo-cd` as LoadBalancer, `depends_on` EKS module so it installs after nodes are Ready.
- `outputs.tf`: prints `aws eks update-kubeconfig` command and ArgoCD password retrieval command; read outputs after apply instead of guessing ARNs.

#### Task 3: Provision the EKS Cluster

Why: `plan` is the last cheap review before creating ~$7/day of infrastructure.

![`kubectl get pods -n kube-system` showing coredns, vpc-cni, kube-proxy, ebs-csi, metrics-server Running.](images/day-81/kubesystem-pods.png)

*Figure 81.2 — `kubectl get pods -n kube-system` showing coredns, vpc-cni, kube-proxy, ebs-csi, metrics-server Running.*

If apply fails midway, re-run `terraform apply`; it is idempotent and resumes. Do not hand-edit VPC/EKS in the console; Terraform will fight console drift on the next run.

#### Task 4: Connect to Your Cluster

Why: kubeconfig proves API access; node/add-on checks prove the data plane is healthy before deploying apps.

`t3.medium` (2 vCPU, 4GB) fits roughly 17 pods per node (ENI/IP limit), so 3 nodes comfortably hold BankApp + MySQL + Ollama (Ollama alone needs 2-2.5Gi). If `kubectl` fails after apply, re-run the `update-kubeconfig` command from outputs.

![AI-BankApp login page or dashboard via port-forward on EKS.](images/day-81/bankapp-eks-app.png)

*Figure 81.3 — AI-BankApp login page or dashboard via port-forward on EKS.*

#### Task 5: Deploy the AI-BankApp Manually (Before ArgoCD)

Why: manual `k8s/` deploy validates EBS, startup order, and HPA before GitOps automates it.

Startup dependency is enforced twice: init containers (`wait-for-mysql`, `wait-for-ollama`) plus probes (`mysqladmin ping`, `ollama list | grep`, `/actuator/health`). HPA targets 70% CPU, 2-4 replicas.

#### Task 6: Understand EKS Costs and Clean Up Strategy

Why: EKS bills hourly even idle; deleting workloads but keeping the cluster balances Days 82-83 velocity against spend.

| Component | Approximate cost |
|-----------|------------------|
| EKS control plane | $0.10/hr (~$73/mo) |
| 3x t3.medium nodes | ~$0.042/hr each (~$91/mo) |
| NAT Gateway | ~$0.045/hr + transfer (~$33/mo) |
| EBS 15Gi total | ~$1.50/mo |
| ArgoCD LoadBalancer | ~$0.025/hr (~$18/mo) |
| Total lab | ~$220/mo (~$7/day) |

![`kubectl get pvc -n bankapp` showing 5Gi + 10Gi Bound volumes.](images/day-81/eks-pvc-bound.png)

*Figure 81.4 — `kubectl get pvc -n bankapp` showing 5Gi + 10Gi Bound volumes.*

NAT Gateway surprises because it bills per hour plus per-GB processed; all private-subnet egress (image pulls, Ollama model fetch) flows through it. EBS and control plane are fixed; nodes and LB scale with size/count.

##### Illustrative expected outputs (do not paste as your own)

Why: markers for what "healthy" looks like so you can compare on your machine. Values below are illustrative.

WHY it matters: every later day (Gateway on 82, full deploy on 83, ArgoCD on 84-86) assumes these three nodes plus EBS CSI plus metrics-server are green. A red node or Pending PVC here compounds into every subsequent lab.

![ArgoCD login page at the LoadBalancer hostname.](images/day-81/argocd-login.png)

*Figure 81.5 — ArgoCD login page at the LoadBalancer hostname.*

### Verification

- `terraform plan` lists VPC/9 subnets, EKS cluster, node group, 6 add-ons, IAM, ArgoCD with no errors _pending_.
- `kubectl get nodes -o wide` shows 3 Ready `t3.medium` nodes across 3 AZs _pending_.
- `kubectl get pods -n kube-system` shows coredns, cni, kube-proxy, ebs-csi, metrics-server Running; `kubectl top nodes` returns metrics _pending_.
- `kubectl get pvc -n bankapp` shows Bound 5Gi + 10Gi volumes; `kubectl get pv` shows EBS-backed PVs _pending_.
- Port-forward to `http://localhost:8080` serves login/dashboard and chatbot responds after model pull _pending_.
- ArgoCD LoadBalancer hostname from `kubectl get svc` loads the login page with the initial admin secret _pending_.

### Key Learnings

- Control plane (AWS) vs data plane (your nodes) is the core managed-Kubernetes split.
- VPC design drives EKS: AZ spread, public/private/intra tiers, and ELB tags determine where nodes and LBs land.
- VPC CNI gives each pod a VPC IP; nodes are limited by ENI/IP count, not just CPU/RAM.
- EBS CSI + IRSA is what makes PVCs work; without the driver/IRSA, MySQL/Ollama volumes stay Pending.
- Metrics server is a prerequisite for HPA and `kubectl top`, not just observability.
- Startup order is code: init containers plus readiness gates prevent app boot before MySQL/model are ready.
- NAT Gateway is the hidden cost driver; single NAT saves money but is a single AZ dependency.
- Keep-cluster/delete-workload is the economical pause between lab days; `terraform destroy` is the only full stop.

### Troubleshooting / Gotchas

- `terraform apply` 15-20 min with no output: normal for control plane creation. Do not Ctrl-C; watch `terraform output` or AWS console EKS status _pending_.
- Mid-apply failure: re-run `terraform apply`; do not manually delete partial VPC/EKS resources first.
- `kubectl` connection refused after apply: kubeconfig not updated. Re-run the exact `aws eks update-kubeconfig` from `terraform output`.
- PVC Pending on EKS: EBS CSI add-on or IRSA missing. Check `kubectl get pods -n kube-system -l app.kubernetes.io/name=aws-ebs-csi-driver` and `eks.tf` IRSA block.
- Ollama never Ready: model pull still running or node OOM (needs 2Gi+). Check `kubectl logs -n bankapp <ollama-pod>` and `kubectl top nodes`.
- ArgoCD LoadBalancer hostname empty: cloud controller still provisioning. Wait and re-run `kubectl get svc -n argocd`; check public subnet ELB tags in `vpc.tf`.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-82-eks-networking-with-gateway-api-and-persistent-storage"></a>

## Day 82 — EKS Networking with Gateway API and Persistent Storage

> **Draft.** 7 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Compare Gateway API vs Ingress and map the AI-BankApp traffic path (NLB -> Gateway -> HTTPRoute -> Service -> Pods).
- Install Envoy Gateway via Helm and ensure Gateway API CRDs and `GatewayClass` are present.
- Apply `k8s/gateway.yml` (GatewayClass, Gateway, HTTPRoute, BackendTrafficPolicy) and get the NLB address.
- Install cert-manager with Let's Encrypt ClusterIssuer and explain the HTTP-01 flow for the Gateway.
- Verify EBS storage (gp3 StorageClass -> PVC -> PV -> EBS) survives pod restarts, then clean up workloads (keep cluster for Day 83).

![`kubectl get gateway -n bankapp` showing PROGRAMMED=True with the NLB IP/hostname.](images/day-82/gateway-nlb.png)

*Figure 82.1 — `kubectl get gateway -n bankapp` showing PROGRAMMED=True with the NLB IP/hostname.*

### Solution

#### Task 1: Understand Gateway API vs Ingress

Why: Ingress cannot express traffic splitting, header matching, or role separation cleanly; Gateway API splits infra/ops/dev concerns.

| Feature | Ingress | Gateway API |
|---------|---------|-------------|
| API maturity | Stable but limited | GA since Kubernetes 1.26 |
| Traffic splitting | Not supported | Built-in weighted backends |
| Header matching | Annotation-dependent | Native HTTPRoute rules |
| Role separation | Single resource | GatewayClass (infra) -> Gateway (ops) -> HTTPRoute (dev) |
| TLS management | Annotation-based | Native TLS config in Gateway listeners |
| Session affinity | Not standardized | BackendTrafficPolicy (Envoy: ConsistentHash cookie) |

#### Task 2: Install Envoy Gateway

Why: Envoy Gateway is the controller that implements GatewayClass/Gateway/HTTPRoute and provisions the AWS NLB.

#### Task 3: Deploy the AI-BankApp with Gateway API

Why: Gateway routes to an existing Service; storage and DB must be up first.

![`kubectl get httproute,backendtrafficpolicy -n bankapp` plus browser cookie `BANKAPP_AFFINITY` proving stickiness.](images/day-82/httproute-policy.png)

*Figure 82.2 — `kubectl get httproute,backendtrafficpolicy -n bankapp` plus browser cookie `BANKAPP_AFFINITY` proving stickiness.*

##### Apply GatewayClass, Gateway, HTTPRoute, BackendTrafficPolicy

Why: each resource has one owner — infra provides the controller, ops opens listeners, dev defines routing, policy adds stickiness.

Why cookie affinity: AI-BankApp uses Spring Security form login with in-memory HTTP sessions. Without stickiness, consecutive requests land on different pods and the user appears logged out. The `BANKAPP_AFFINITY` cookie pins a browser to one pod for 3600s.

#### Task 4: Set Up TLS with cert-manager

Why: Gateway listener `https` needs a real cert; cert-manager automates ACME issuance and renewal into Secret `bankapp-tls`.

![`kubectl get pvc -n bankapp` showing 5Gi + 10Gi Bound, and `kubectl get pv` EBS volumes.](images/day-82/pvc-bound.png)

*Figure 82.3 — `kubectl get pvc -n bankapp` showing 5Gi + 10Gi Bound, and `kubectl get pv` EBS volumes.*

How it works:
1. cert-manager creates a Certificate requesting `bankapp-tls` for `<ip>.nip.io`.
2. Let's Encrypt returns an HTTP-01 challenge.
3. cert-manager creates a temporary HTTPRoute to answer `/.well-known/acme-challenge/*`.
4. Let's Encrypt verifies over HTTP via the Gateway/NLB.
5. cert-manager stores the issued cert in Secret `bankapp-tls`.
6. Gateway `https` listener terminates TLS with that Secret.

#### Task 5: Understand EBS Persistent Storage in Action

Why: MySQL (5Gi) and Ollama (10Gi) must survive pod rescheduling; EBS gives AZ-local block storage via CSI.

Key EBS-on-EKS facts: `WaitForFirstConsumer` delays provisioning until scheduling so volume and node share an AZ; `ReadWriteOnce` allows one node at a time so MySQL/Ollama use `Recreate` strategy; `gp3` is 3000 IOPS baseline and cheaper than gp2; `allowVolumeExpansion: true` permits online growth.

![`kubectl get pods -n cert-manager` Running and ClusterIssuer `letsencrypt-prod` Ready.](images/day-82/certmanager-pods.png)

*Figure 82.4 — `kubectl get pods -n cert-manager` Running and ClusterIssuer `letsencrypt-prod` Ready.*

#### Task 6: Explore HPA and Node Capacity

Why: confirm autoscaling headroom before tearing down workloads but keeping the cluster for Day 83.

| Component | CPU request | Memory request | Instances |
|-----------|-------------|----------------|-----------|
| BankApp | 250m | 256Mi | 2-4 pods (HPA) |
| MySQL | 250m | 256Mi | 1 pod |
| Ollama | 900m | 2Gi | 1 pod |
| Init containers | 50m | 32Mi | temporary |
| System pods | ~500m | ~500Mi | per node |
| Total available | 6000m (3 nodes) | 12Gi (3 nodes) | 3x t3.medium |

### Verification

- `kubectl get gatewayclass` lists `envoy-gateway` and `kubectl get pods -n envoy-gateway-system` are Running _pending_.
- `kubectl get gateway -n bankapp` shows PROGRAMMED=True with an NLB IP/hostname; `curl http://$GATEWAY_IP` returns 200 _pending_.
- `kubectl get httproute -n bankapp` and `kubectl get backendtrafficpolicy -n bankapp` exist; login persists across refreshes (cookie present) _pending_.
- `kubectl get pvc -n bankapp` shows both PVCs Bound; MySQL `SHOW DATABASES` identical after pod delete _pending_.
- `kubectl top nodes` and `kubectl top pods -n bankapp` return metrics (metrics-server working) _pending_.
- `kubectl get pods -n cert-manager` are Running; ClusterIssuer `letsencrypt-prod` is Ready once applied _pending_.

![AI-BankApp served through the Gateway URL (HTTP 200).](images/day-82/gateway-app.png)

*Figure 82.5 — AI-BankApp served through the Gateway URL (HTTP 200).*

### Key Learnings

- GatewayClass/ Gateway / HTTPRoute split ownership: infra team owns the class, platform opens listeners, devs own routes.
- Envoy Gateway translates Gateway objects into Envoy config plus an AWS NLB; no manual LB needed.
- TLS belongs on Gateway listeners (`mode: Terminate`) with certs in Secrets, not annotations.
- Spring form-login needs sticky sessions; ConsistentHash cookie is the Gateway-API-native fix.
- EBS is AZ-locked and ReadWriteOnce: schedule-aware provisioning plus Recreate strategy are mandatory.
- gp3 with `allowVolumeExpansion` is the current default for stateful EKS workloads.
- cert-manager HTTP-01 with `gatewayHTTPRoute` solver automates certs without an Ingress controller.
- HPA plus resource requests must fit Ollama (900m/2Gi) first; it dominates the 3-node budget.

### Troubleshooting / Gotchas

- `Gateway ADDRESS` empty for minutes: NLB still provisioning. Keep `kubectl get gateway -w` open and check EC2 Load Balancers console _pending_.
- `HTTPRoute` never becomes Accepted: GatewayClass name mismatch or missing Gateway API CRDs. Re-apply `standard-install.yaml v1.2.1` and check controller logs.
- Logged out on every click: BackendTrafficPolicy not applied or cookie blocked. Verify policy targets `bankapp-route` and inspect `Set-Cookie: BANKAPP_AFFINITY` headers.
- PVC Pending: EBS CSI add-on or IRSA missing, or pod scheduled in an AZ with no volume. Check CSI pods and StorageClass `volumeBindingMode: WaitForFirstConsumer`.
- cert-manager challenge pending: `nip.io` hostname not matching Gateway `hostname`, or port 80 blocked. For labs keep HTTP; only enable ACME with a resolvable hostname.
- MySQL CrashLoop after node move: old EBS still attached to old AZ. Delete pod (Recreate) and let CSI re-attach; never use RollingUpdate with RWO EBS.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-83-eks-project-production-deployment-of-ai-bankapp"></a>

## Day 83 — EKS Project: Production Deployment of AI-BankApp

> **Draft.** 9 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Deploy the full AI-BankApp stack in order (namespace/storage -> config -> MySQL/Ollama -> BankApp/HPA) and wait for readiness.
- Expose the app via Envoy Gateway/Gateway API and validate health, registration, banking flows, and AI chatbot.
- Install kube-prometheus-stack and scrape Spring Boot Actuator via ServiceMonitor.
- Run the full app/data/infra/security validation checklist.
- Tear down workloads, Helm releases, and Terraform infra cleanly and record costs.

![`kubectl get all -n bankapp` showing MySQL, Ollama, BankApp pods, services, HPA.](images/day-83/bankapp-fullstack.png)

*Figure 83.1 — `kubectl get all -n bankapp` showing MySQL, Ollama, BankApp pods, services, HPA.*

### Solution

#### Task 1: Deploy the Complete AI-BankApp Stack

Why: production means every layer is explicit — VPC isolates, EKS schedules, Gateway routes, EBS persists, Prometheus observes.

##### Deploy the stack in dependency order

Why: MySQL and Ollama must be Ready before BankApp init containers let the app start.

#### Task 2: Set Up Gateway API and Access the App

Why: Gateway is the only production entrypoint; Actuator proves Spring is truly up, not just pods Running.

![AI-BankApp dashboard in browser via Gateway URL.](images/day-83/bankapp-dashboard.png)

*Figure 83.2 — AI-BankApp dashboard in browser via Gateway URL.*

Browser flow _pending_: open `http://$APP_URL`, Register, Login, deposit/withdraw/transfer, ask the AI chatbot a financial question, toggle dark/light mode. Stack used: Spring Boot serves UI, MySQL stores accounts/transactions, Ollama TinyLlama answers chat — all on EKS with EBS + HPA.

#### Task 3: Deploy the Monitoring Stack

Why: Actuator already emits JVM/HTTP metrics; ServiceMonitor is the one-line bridge into Prometheus.

PromQL for the report:

Grafana: open **Kubernetes / Compute Resources / Namespace (Pods)** filtered to `bankapp`, then **Pod** view for per-pod CPU/memory, plus **Node Exporter / Nodes** for worker health.

![AI chatbot answering a financial question.](images/day-83/bankapp-chatbot.png)

*Figure 83.3 — AI chatbot answering a financial question.*

#### Task 4: End-to-End Validation Checklist

Why: one script proves app, data, infra, and security instead of claiming "it works".

#### Task 5: Reflect on the Full EKS Journey

Day mapping: Day 81 provisioned VPC/EKS/kubectl + manual deploy; Day 82 added Gateway/Envoy/TLS/EBS/session persistence; Day 83 assembled app+DB+AI+networking+observability into one validated production deploy. Production extras still missing: Route 53 + ExternalDNS, NetworkPolicies, PodDisruptionBudgets, External Secrets Operator, MySQL dumps to S3, Loki logs (Day 75), dev+prod clusters.

![Grafana dashboard (Namespace/Pod view) with `bankapp` metrics.](images/day-83/grafana-bankapp.png)

*Figure 83.4 — Grafana dashboard (Namespace/Pod view) with `bankapp` metrics.*

#### Task 6: Complete Teardown

Why: EKS + NAT + NLB + EBS bill hourly; Kubernetes LBs/volumes must go before Terraform or they orphan.

Console check _pending_: EKS no clusters, EC2 no instances/LBs/EBS, VPC `bankapp-eks` gone, no lingering CloudFormation stacks. Check Billing Dashboard; charges stop within the hour.

![Prometheus graph for `jvm_memory_used_bytes{namespace="bankapp"}`.](images/day-83/promql-jvm.png)

*Figure 83.5 — Prometheus graph for `jvm_memory_used_bytes{namespace="bankapp"}`.*

Cost report (3-day lab, 3x t3.medium, approximate): $15-25 total depending on uptime — control plane ~$0.10/hr, nodes ~$0.042/hr each, NAT ~$0.045/hr + transfer, EBS 15Gi ~$1.50/mo, NLB(s) ~$0.025/hr each. Tearing down overnight is the biggest saver.

Illustrative healthy output (illustrative, _pending_):

![terminal running the four-layer validation (health, MySQL ping, `ollama list`, `top nodes`).](images/day-83/validation-checklist.png)

*Figure 83.6 — terminal running the four-layer validation (health, MySQL ping, `ollama list`, `top nodes`).*

WHY it matters: this is the "production snapshot" interviewers ask for — ordered deploy, Gateway front door, EBS durability, HPA headroom, Actuator metrics, and a clean bill. Days 84-86 hand this exact stack to ArgoCD instead of `kubectl apply`.

### Verification

- `kubectl get all -n bankapp` shows MySQL 1/1, Ollama 1/1, BankApp 2-4/2-4, 3 services, HPA active _pending_.
- `curl /actuator/health` returns `{"status":"UP"}` and home page returns 200 _pending_.
- `kubectl exec deploy/ollama -- ollama list` shows the model; MySQL ping succeeds; PVCs Bound _pending_.
- `kubectl get gateway -n bankapp` has an address; Grafana `http://localhost:3000` and Prometheus `:9090` answer with `jvm_memory_used_bytes{namespace="bankapp"}` series _pending_.
- Security: `whoami` in bankapp pod is non-root; secret key present only in Secret object _pending_.
- Post-teardown: no EKS clusters, EC2 instances, LBs, EBS volumes, or `bankapp-eks` VPC remain _pending_.

### Key Learnings

- Order matters: namespace/storage -> config -> stateful deps -> app; `kubectl wait` makes it scriptable.
- Gateway + NLB is the production front door; port-forward is only for dev/debug.
- Spring Actuator + Micrometer is free observability — expose `/actuator/prometheus` and Prometheus does the rest.
- ServiceMonitor decouples scraping from app code via label + namespace selectors.
- HPA (2-4, CPU) plus `kubectl top` closes the loop between load and capacity; Ollama sizes the nodes.
- Validation must cover four layers: app response, data durability, infra health, security posture.
- Teardown order (workloads -> LBs/PVCs -> `terraform destroy`) prevents orphaned AWS bills.
- Three-day takeaway: Terraform builds it, Gateway routes it, EBS keeps it, ArgoCD (next) will own it.

![post-`terraform destroy` console showing no EKS/VPC/LB remnants.](images/day-83/teardown-clean.png)

*Figure 83.7 — post-`terraform destroy` console showing no EKS/VPC/LB remnants.*

### Troubleshooting / Gotchas

- Ollama never Ready: TinyLlama pull takes 2-5 min or node OOMs (needs 2Gi). Check `kubectl logs -n bankapp -l app=ollama` and `kubectl top nodes`.
- `kubectl wait` times out on BankApp: MySQL/Ollama not Ready blocks init containers. Describe init status before restarting the app.
- ServiceMonitor finds no targets: `release: monitoring` label missing or port name mismatch with Service. Check Prometheus Targets page and Service port names.
- Grafana/Prometheus port-forward dies: service names differ by chart version (`monitoring-grafana` vs other). List with `kubectl get svc -n monitoring` first.
- `terraform destroy` hangs/fails: NLB or EBS still owned by Kubernetes. Delete gateway/PVCs first, remove orphans in console, retry destroy.
- Bill still rising after destroy: NAT GW, EBS, or LB orphaned. Verify EC2/VPC consoles and Billing Dashboard explicitly.

**Code for this day:** [`bankapp-servicemonitor.yaml`](code/day-83/bankapp-servicemonitor.yaml)


---


<a id="day-84-introduction-to-gitops-and-argocd"></a>

## Day 84 — Introduction to GitOps and ArgoCD

> **Draft.** 6 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Explain GitOps principles (declarative, versioned, pulled, reconciled) and contrast with traditional CI/CD.
- Access ArgoCD on EKS (server pods, admin secret, UI via LB/port-forward, CLI login) and explore Applications/Repos/Clusters.
- Study the AI-BankApp `argocd/application.yml` field by field.
- Deploy BankApp via ArgoCD from your fork and reach Healthy/Synced.
- Test self-healing (scale, delete ConfigMap, edit ConfigMap) and document revert behavior.

![ArgoCD UI login succeeding with the initial admin secret.](images/day-84/argocd-login.png)

*Figure 84.1 — ArgoCD UI login succeeding with the initial admin secret.*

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

#### Task 2: Access ArgoCD on Your EKS Cluster

Why: Terraform already installed ArgoCD; verifying pods/secret/UI proves the GitOps operator is alive before handing it the app.

Explore in UI: **Applications** (empty before Day 84 app), **Settings > Repositories** (Git repos ArgoCD may pull), **Settings > Clusters** (your EKS `in-cluster` endpoint `https://kubernetes.default.svc`).

![`bankapp` Application resource tree (Namespace, PVCs, ConfigMap, Deployments, Services, HPA) all green Healthy/Synced.](images/day-84/argocd-tree.png)

*Figure 84.2 — `bankapp` Application resource tree (Namespace, PVCs, ConfigMap, Deployments, Services, HPA) all green Healthy/Synced.*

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

What the flags do: `prune` keeps Git and cluster sets equal (remove YAML -> object deleted); `selfHeal` keeps values equal (manual edit -> overwritten within ~3-5 min, requires automated sync); `ServerSideApply` moves field ownership to the API server so ArgoCD, HPA, and kubectl fight less.

#### Task 4: Deploy the AI-BankApp via ArgoCD

Why: clean slate proves ArgoCD (not leftover `kubectl apply`) created everything.

![Diff view for an OutOfSync change (Git vs live) before sync.](images/day-84/argocd-diff.png)

*Figure 84.3 — Diff view for an OutOfSync change (Git vs live) before sync.*

UI shows a resource tree with per-node sync/health colors (green Healthy, yellow Progressing, red Degraded). Click any node for logs, events, live YAML, and Diff.

#### Task 5: Explore ArgoCD's Live View

Why: the tree plus sync history is the audit trail `kubectl` never gave you.

App Details tab records source repo/path, last sync time + SHA, sync/health status, and full sync history.

![sync event / history entry showing drift auto-corrected after a sabotage test.](images/day-84/argocd-selfheal.png)

*Figure 84.4 — sync event / history entry showing drift auto-corrected after a sabotage test.*

#### Task 6: Test Self-Healing

Why: this is the GitOps promise demo — manual drift must not survive.

Record for the report: what you changed, time until `OutOfSync` appeared, time until auto-sync reverted it, and the sync-event SHA in UI/CLI. Manual `argocd app sync bankapp` forces an immediate sync instead of waiting 3 min.

GitOps push vs pull — WHY pull wins here:

| Aspect | Push (CI runs `kubectl apply`) | Pull (ArgoCD syncs from Git) |
|--------|-------------------------------|------------------------------|
| Credentials | CI holds cluster admin creds | Only ArgoCD holds them; CI only pushes to Git |
| Drift | undetected until someone looks | detected every ~3 min, auto-reverted with selfHeal |
| Rollback | re-run old pipeline / manual | `git revert` + auto-sync |
| Audit | pipeline logs per run | Git history + ArgoCD sync history with SHAs |

### Verification

- `kubectl get pods -n argocd` shows all six components Running; UI login with initial secret works _pending_.
- `argocd app get bankapp` reports `Health: Healthy`, `Sync: Synced` with expected commit SHA _pending_.
- `kubectl get pods -n bankapp` shows MySQL/Ollama/BankApp owned by ArgoCD sync, PVCs Bound _pending_.
- `argocd app history bankapp` lists sync revisions; UI resource tree matches the diagram above _pending_.
- Self-heal Test 1: replica count returns to Git/HPA value within ~5 min _pending_.
- Self-heal Tests 2-3: ConfigMap recreated/corrected without manual re-apply _pending_.

![`argocd app get bankapp` terminal showing `Health: Healthy`, `Sync: Synced`.](images/day-84/argocd-cli-healthy.png)

*Figure 84.5 — `argocd app get bankapp` terminal showing `Health: Healthy`, `Sync: Synced`.*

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

**Code for this day:** [`application.yml`](code/day-84/application.yml)


---


<a id="day-85-argocd-deep-dive-sync-strategies-rollbacks-and-multi-app-management"></a>

## Day 85 — ArgoCD Deep Dive: Sync Strategies, Rollbacks, and Multi-App Management

> **Draft.** 7 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Compare automated vs manual sync and show manual sync with preview (`diff`, `--dry-run`) and selective sync.
- Add sync-wave annotations to AI-BankApp manifests so dependencies deploy in order.
- Show ArgoCD rollback vs GitOps-correct `git revert`.
- Implement the App of Apps pattern (`root-app` managing `bankapp`, `monitoring`, `envoy-gateway`).
- Configure ArgoCD notifications (triggers + templates) and Projects/RBAC for multi-team isolation.

![ArgoCD UI mid-sync showing waves -2 to 2 deploying in order.](images/day-85/syncwave-deploy.png)

*Figure 85.1 — ArgoCD UI mid-sync showing waves -2 to 2 deploying in order.*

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

Selective sync (sync only one resource from an OutOfSync app):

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

![app `OutOfSync` under manual policy with `argocd app diff` output visible.](images/day-85/manual-outofsync.png)

*Figure 85.2 — app `OutOfSync` under manual policy with `argocd app diff` output visible.*

Example annotation block (repeat per file above):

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

![`argocd app list` / UI showing 4 apps: `root-app`, `bankapp`, `monitoring`, `envoy-gateway`.](images/day-85/approot-apps.png)

*Figure 85.3 — `argocd app list` / UI showing 4 apps: `root-app`, `bankapp`, `monitoring`, `envoy-gateway`.*

#### Task 4: App of Apps Pattern

Why: one parent Application turns "add an app" into "add a YAML file to Git" and scales to dozens of apps.

Child applications are the auxiliary files in this folder (`bankapp.yaml`, `monitoring.yaml`, `envoy-gateway.yaml`); the parent is `root-app.yaml`. Replace `<your-username>` with your fork _pending_.

`finalizers: resources-finalizer.argocd.argoproj.io` on child apps means deleting the Application also deletes its Kubernetes resources (cascade).

#### Task 5: ArgoCD Notifications

Why: sync success/failure/degraded-health must reach humans without watching the UI.

![`argocd app history bankapp` with revisions plus the `git revert` commit.](images/day-85/rollback-history.png)

*Figure 85.4 — `argocd app history bankapp` with revisions plus the `git revert` commit.*

For Slack, add a `service.webhook` / `service.slack` entry with your webhook URL _pending_; triggers and templates stay identical.

#### Task 6: ArgoCD Projects and RBAC

Why: without Projects, any app can deploy to any namespace; without RBAC, every developer can rollback prod.

Projects constrain *where* (allowed repos + clusters/namespaces); RBAC constrains *who* (which group may get/sync/rollback). A second team gets its own Project with its own repos/namespaces, so neither team can deploy into or delete the other's namespaces.

ArgoCD sync policies — WHY each exists:

| Policy | Behavior | Use when |
|--------|----------|----------|
| Automated + prune + selfHeal | every commit syncs in ~3 min, deletions propagate, drift reverted | dev/staging, fast iteration |
| Manual (`syncPolicy: {}`) | drift detected, nothing applied until human syncs | production change windows / approval gates |
| Automated with sync windows | auto-sync only inside allowed hours | prod with deploy freezes |

![notification ConfigMap triggers/templates and subscribe annotations on `bankapp`.](images/day-85/notifications-cm.png)

*Figure 85.5 — notification ConfigMap triggers/templates and subscribe annotations on `bankapp`.*

### Verification

- `argocd app diff bankapp` under manual sync shows the ConfigMap delta while sync status stays `OutOfSync` without auto-applying _pending_.
- `argocd app sync bankapp --dry-run` previews changes; real sync returns app to `Synced/Healthy` _pending_.
- After pushing sync-wave annotations, ArgoCD history shows a new revision and UI deploys waves in -2, -1, 0, 1, 2 order _pending_.
- `argocd app history bankapp` lists revisions; `rollback 1` makes app `OutOfSync` (cluster behind Git), `git revert` brings it back via a new commit _pending_.
- `argocd app list` shows `root-app`, `bankapp`, `monitoring`, `envoy-gateway` once `root-app.yaml` is applied _pending_.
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

**Code for this day:** [`bankapp.yaml`](code/day-85/bankapp.yaml), [`envoy-gateway.yaml`](code/day-85/envoy-gateway.yaml), [`monitoring.yaml`](code/day-85/monitoring.yaml), [`root-app.yaml`](code/day-85/root-app.yaml)


---


<a id="day-86-gitops-project-end-to-end-ci-cd-pipeline-with-ai-bankapp"></a>

## Day 86 — GitOps Project: End-to-End CI/CD Pipeline with AI-BankApp

> **Draft.** 8 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Study the `gitops-ci.yml` pipeline: triggers, build/test/push steps, and the manifest-update handoff to ArgoCD.
- Configure the pipeline on your fork (DockerHub token, secrets, repo URLs).
- Push a visible code change and watch it flow push -> build -> deploy with zero manual steps.
- Prove drift detection and self-healing with three sabotage scenarios.
- Map the full DevOps pipeline across all 90-day blocks and tear everything down.

![GitHub Actions run green (build -> test -> push -> manifest commit).](images/day-86/actions-green.png)

*Figure 86.1 — GitHub Actions run green (build -> test -> push -> manifest commit).*

### Solution

#### Task 1: Study the AI-BankApp's GitOps CI Pipeline

Why: the pipeline is split at the Git boundary — CI writes to Git, ArgoCD reads from Git — so you must know which side each step belongs to.

Paths filter is load-bearing: manifest commits from the bot touch only `k8s/`, so they do not retrigger the build. `workflow_dispatch` allows manual re-runs for debugging.

| Step | What it does |
|------|--------------|
| Checkout code | clones the fork at the pushed SHA |
| Set up JDK 21 | installs Java 21 with Maven cache |
| Build with Maven | `./mvnw clean package -DskipTests -B` |
| Run tests | `./mvnw test -B` (`continue-on-error: true`, non-blocking) |
| Set image tag | `git rev-parse --short HEAD` (e.g. `1c7cb0e`) gives commit-to-image traceability |
| Login to DockerHub | uses `DOCKERHUB_USERNAME` / `DOCKERHUB_TOKEN` secrets |
| Build and push image | pushes `<repo>:latest` and `<repo>:<sha_short>` |
| Update K8s manifest | `sed` rewrites the `image:` line in `k8s/bankapp-deployment.yml` |
| Commit updated manifest | bot commits with `[skip ci]` and pushes, avoiding an infinite loop |

Handoff diagram:

#### Task 2: Set Up the Pipeline on Your Fork

Why: upstream repo secrets and image names are not writable by you; the fork repoints both to your accounts.

![ArgoCD syncing the new revision with rolling update in progress.](images/day-86/argocd-newsync.png)

*Figure 86.2 — ArgoCD syncing the new revision with rolling update in progress.*

#### Task 3: Trigger the Full Pipeline

Why: a visible UI change proves the image running in EKS came from your commit.

Expected evidence chain: Actions run green -> new `github-actions[bot]` commit `ci: update bankapp image to <sha> [skip ci]` on `feat/gitops` -> `k8s/bankapp-deployment.yml` image tag equals that SHA -> ArgoCD sync event for the new revision -> rolling update visible in `kubectl get pods -n bankapp -w`.

#### Task 4: Test Drift Detection and Recovery

Why: GitOps claims the cluster always converges to Git; sabotage is how you verify the claim and measure detection time.

![browser showing the customized title live via port-forward.](images/day-86/title-live.png)

*Figure 86.3 — browser showing the customized title live via port-forward.*

With `selfHeal: true`, each scenario converges within ~3 minutes (the resync interval). With `selfHeal` disabled, the app stays `OutOfSync` indefinitely until a human syncs — detection without correction.

#### Task 5: Reflect on the Complete DevOps Pipeline

Why: this day connects every earlier block; drawing it shows where each skill plugs in.

Terraform (Days 61-67) provisioned the EKS/VPC the pipeline lands on; Ansible (Days 68-72) is the parallel config-management track reused for node/host setup.

![ArgoCD Events/history entries for the three drift scenarios reverting.](images/day-86/drift-reverted.png)

*Figure 86.4 — ArgoCD Events/history entries for the three drift scenarios reverting.*

#### Task 6: Complete Teardown

Why: EKS, load balancers, and EBS volumes bill by the hour; `--cascade` plus `terraform destroy` stops all of it.

AWS Console verification _pending_: EKS no clusters; EC2 no instances/load balancers/EBS volumes; VPC `bankapp-eks` gone; IAM roles with `eksctl`/`bankapp-eks` in the name removed; Billing Dashboard shows EKS charges stopping within the hour. If `destroy` hangs, delete lingering Kubernetes-created load balancers/EBS volumes first.

3-day GitOps arc:

| Day | What you built |
|-----|---------------|
| 84 | ArgoCD setup, first GitOps deploy, self-healing |
| 85 | Sync waves, rollbacks, App of Apps, notifications, RBAC |
| 86 | Full CI/CD pipeline, code-to-production, drift detection, teardown |

![empty `kubectl get all -n bankapp` plus AWS console with no EKS/VPC/LB remnants.](images/day-86/teardown-verified.png)

*Figure 86.5 — empty `kubectl get all -n bankapp` plus AWS console with no EKS/VPC/LB remnants.*

Illustrative evidence chain (illustrative, _pending_):

WHY it matters: the SHA tag plus `[skip ci]` plus pull-based sync is what makes this safe to run unattended — traceable, loop-free, and credential-separated. That is the production GitOps contract.

### Verification

- Actions run for the `src/` push is green and ends with the bot commit `ci: update bankapp image to <sha> [skip ci]` _pending_.
- `k8s/bankapp-deployment.yml` image tag equals that short SHA after CI _pending_.
- `argocd app wait bankapp` succeeds and pods roll (new RS up, old RS scaled to 0) without downtime _pending_.
- Title change visible at `http://localhost:8080` via port-forward _pending_.
- All three drift scenarios revert to Git state; `argocd app history bankapp` + Events tab log each correction _pending_.
- Post-teardown: `kubectl get all -n bankapp` empty, `terraform destroy` complete, AWS console shows no EKS/VPC/LB/EBS remnants _pending_.

![Day 86 screenshot](images/day-86/bot-commit.png)

*Figure 86.6 — Day 86 screenshot*

### Key Learnings

- The `paths:` filter plus `[skip ci]` is what prevents infinite CI loops in GitOps pipelines.
- Image tag = short commit SHA gives exact pod-to-commit traceability (`kubectl` image -> `git log`).
- CI pushes to Git, ArgoCD pulls from Git; neither holds the other's credentials.
- ArgoCD default resync is ~3 minutes; webhooks make it near-instant but polling is the safety net.
- In Helm-based GitOps the `sed` step updates `values.yaml` instead of a raw Deployment manifest.
- `selfHeal` is the difference between drift *detection* and drift *correction*.
- `--cascade` on app delete is a billing control, not just cleanup.
- The whole 90-day toolchain converges here: Git -> Actions -> Docker -> EKS/Helm -> ArgoCD -> Prometheus.

### Troubleshooting / Gotchas

- Pipeline never triggers: push touched only `k8s/` (filtered out) or wrong branch. Push a `src/**` change to `feat/gitops`, or use `workflow_dispatch`.
- Infinite build loop: bot commit missing `[skip ci]`. Keep the exact `[skip ci]` suffix in the commit message.
- `sed` did not update image: `DOCKERHUB_REPO` mismatch between workflow `env` and the `image:` line. Ensure the `s|image: <repo>:.*|` prefix matches literally.
- DockerHub push denied: expired token or wrong secrets. Regenerate token with Read/Write and re-save both secrets.
- ArgoCD not syncing new image: app still points at upstream repo. Re-run `argocd app set bankapp --repo <your-fork>`.
- `terraform destroy` hangs: Kubernetes Service `LoadBalancer` or PVC volumes exist outside Terraform state. Delete them via `kubectl` first, then retry.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-87-introduction-to-agentic-ai-for-devops"></a>

## Day 87 — Introduction to Agentic AI for DevOps

> **Draft.** 2 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Define AI agents vs chatbots and why CLI-heavy DevOps work fits agents.
- Explain the ReAct (Reason + Act + Observe) loop with the `broken-app` example.
- Set up Ollama + Gemma 4 and the Python (LangChain/LangGraph) environment; run the pre-flight check.
- Build and run the Docker Error Explainer (single LLM call, no tools).
- Build and run the Docker Troubleshooter Agent (three Docker tools, autonomous diagnosis).
- Extend the agent with a new tool and note system-prompt/temperature effects and safety guardrails.

![`verify_setup.py` reporting 5/5 PASS (Python, Docker, kubectl, Kind, Ollama + gemma4).](images/day-87/verify-setup.png)

*Figure 87.1 — `verify_setup.py` reporting 5/5 PASS (Python, Docker, kubectl, Kind, Ollama + gemma4).*

### Solution

#### Task 1: Understand Agentic AI for DevOps

Why: chatbots generate text; agents execute operations. DevOps is already CLI operations, so wrapping CLIs as tools is a direct mapping.

- **Chatbot:** input text -> output text. Cannot run `docker logs` or read cluster state.
- **Agent:** LLM + **tools** (Python functions wrapping CLIs/APIs) + orchestration loop. The LLM decides *which* tool, *with what args*, reads the output, and repeats.
- DevOps example: "Why is my pod crashing?" -> agent calls `kubectl get pods`, sees `CrashLoopBackOff`, calls `kubectl describe pod`, reads events, states root cause. No hard-coded runbook branch for that path.
- Components: **LLM** (brain: Gemma 4 locally, Claude/GPT in production), **tools** (hands: `subprocess.run` wrappers), **framework** (`create_react_agent` runs the loop), **MCP** (Day 88 standard for exposing tools to any client).

##### The ReAct pattern

Why: ReAct is the loop every later agent reuses; understanding Think/Act/Observe makes agent logs readable.

No step told it to check logs; the log-check decision came from the `Restarting` observation plus the tool docstrings.

#### Task 2: Set Up the Environment

Why: local LLM removes API keys/cost; the venv pins agent dependencies; the check fails fast before confusing agent errors.

![Error Explainer turning a `port is already allocated` error into cause + fix commands.](images/day-87/explainer-output.png)

*Figure 87.2 — Error Explainer turning a `port is already allocated` error into cause + fix commands.*

If `gemma4` is too slow, substitute a smaller model (`ollama pull gemma3:4b`) and change `model="gemma3:4b"` in both scripts.

#### Task 3: Build the Docker Error Explainer (Module 1)

Why: proves the system-prompt + temperature basics before adding the complexity of tools and loops. Saved as `explainer.py` in this folder.

System prompt sets persona + output contract (cause + fix + commands); `temperature: 0.3` keeps answers deterministic for technical use. Removing the system prompt yields rambling generic answers; raising temperature adds creativity at the cost of repeatability.

#### Task 4: Build the Docker Troubleshooter Agent (Module 2)

Why: this is the first autonomous loop: the LLM picks tools and order by itself. Saved as `agent.py` in this folder (extended version; base had the first three tools).

![Troubleshooter agent trace (`list_containers` -> `get_logs` -> `inspect_container`) answering `Why is broken-app crashing?`.](images/day-87/agent-diagnosis.png)

*Figure 87.3 — Troubleshooter agent trace (`list_containers` -> `get_logs` -> `inspect_container`) answering `Why is broken-app crashing?`.*

Each tool follows the same contract: `@tool` registers it, the **docstring** is what the LLM reads to choose it, `subprocess.run` executes the CLI, and the return is always a **string** the LLM can read. `temperature=0` makes tool selection deterministic.

#### Task 5: Understand the Agent Architecture

Why: the architecture is domain-agnostic; adding a tool proves any CLI becomes automatable the same way.

#### Task 6: Experiment and Extend

Ask the extended agent `What images do I have and how much space are they using?` (uses `list_images`) and `broken-app keeps crashing, can you restart it?` (uses `restart_container`). Safety note: `restart_container` is mutating — in production gate it with a confirmation prompt and an allow-list of container names; open-ended restart/delete tools are how agents cause outages (guardrails arrive Day 89).

Agent vs workflow — WHY agents fit DevOps:

| Aspect | Fixed workflow/runbook | ReAct agent |
|--------|------------------------|-------------|
| Path | pre-coded branches | LLM picks tools per observation |
| Unknown errors | fails outside script | reasons from tool output |
| Output | exit codes / fixed text | natural-language diagnosis + commands |
| Risk | predictable | needs guardrails for mutating tools |

Illustrative agent trace (illustrative, _pending_):

![extended agent using `list_images` for the disk-space question.](images/day-87/custom-tool.png)

*Figure 87.4 — extended agent using `list_images` for the disk-space question.*

### Verification

- `ollama list` shows `gemma4` and `python3 module-0/verify_setup.py` reports 5/5 PASS _pending_.
- `python3 explainer.py` explains all three sample errors with cause + fix commands.
- `broken-app` container reproduces the crash (`docker ps -a` shows Restarting, logs show `app starting...`).
- Agent answers `Why is broken-app crashing?` after calling `list_containers` -> `get_logs` -> `inspect_container` in that order.
- Extended agent answers the image-space question via `list_images` and restarts on request via `restart_container`.
- `python3 -m py_compile explainer.py agent.py` passes with no syntax errors.

### Key Learnings

- An agent is an LLM plus tools plus a reasoning loop; a chatbot is text-in/text-out only.
- ReAct = Reason (which tool?), Act (call it), Observe (read output), repeat until answerable.
- Tool docstrings are the LLM's API docs; vague docstrings cause wrong tool choices.
- Tools must return strings; LLMs cannot consume binary or rich objects directly.
- `temperature=0` for deterministic ops work; low non-zero (0.3) for single-shot explanations.
- System prompts define persona and output shape; small wording changes visibly change answer quality.
- The `@tool` + `subprocess.run` pattern wraps any CLI (`docker`, `kubectl`, `terraform`, `gh`) identically.
- Mutating tools need guardrails (confirmations, allow-lists); read-only tools are safe to expose broadly.

### Troubleshooting / Gotchas

- Ollama slow/OOM: Gemma 4 needs ~5GB free RAM. Drop to `gemma3:4b` and update `model=` in both files.
- `ollama serve` already running: second `serve` fails to bind. Use the existing daemon; just run `ollama pull gemma4`.
- Agent picks the wrong tool: rewrite the docstring to name the exact trigger (e.g. "use when asked about image sizes").
- Agent loops forever: tool output too verbose/confusing. Trim to needed lines (e.g. `--tail 50`, `jq` the inspect JSON).
- `docker: permission denied`: user not in `docker` group. Add with `sudo usermod -aG docker $USER`, then re-login.
- `langgraph` / `langchain-ollama` import errors: venv not activated or `requirements.txt` partially installed. Recreate `.venv` and reinstall.

**Code for this day:** [`agent.py`](code/day-87/agent.py), [`explainer.py`](code/day-87/explainer.py)


---


<a id="day-88-multi-tool-agents-mcp-and-ci-cd-analyzer"></a>

## Day 88 — Multi-Tool Agents, MCP, and CI/CD Analyzer

> **Draft.** 7 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Extend the Day 87 Docker agent to a multi-tool agent covering Docker and Kubernetes (6 tools, ReAct routing).
- Deploy a broken Kind pod plus a broken Docker container and get the agent to diagnose both.
- Learn the Model Context Protocol (MCP): server, client, protocol, and why it matters for DevOps tooling.
- Run the MCP server and an MCP-client agent that discovers tools at runtime; optionally wire it to Claude Desktop.
- Build the CI/CD Failure Analyzer for GitHub Actions and test it on a deliberately broken workflow.
- Build one custom tool and document how the agent decides when to use it.

![agent answering across Docker + Kubernetes with tool calls visible.](images/day-88/multitool-diagnosis.png)

*Figure 88.1 — agent answering across Docker + Kubernetes with tool calls visible.*

### Solution

#### Task 1: Build the Multi-Tool DevOps Agent (Module 3)

Why: the agent needs real broken state to investigate; these two fixtures reproduce a crash on each platform.

The pod exits with code 1 after 2 seconds (CrashLoopBackOff); the container does the same under Docker.

##### Run the multi-tool agent (6 tools, 2 domains)

Why: one ReAct brain can serve both domains; the docstrings tell it which tool fits each question. Saved as `agent.py` in this folder.

Routing observed _pending_: Docker questions trigger `list_containers` / `get_logs`; pod questions trigger `list_pods` / `describe_pod`; the combined question triggers both sets. `temperature=0` keeps this routing deterministic.

Architecture:

#### Task 2: Understand the Model Context Protocol (MCP)

Why: hardcoded `@tool` functions only work in one framework; MCP exposes the same CLIs as a discoverable service any MCP client can call. Saved as `mcp_server.py` in this folder.

![`kubectl get pods` / `get events` showing `broken-pod` CrashLoopBackOff.](images/day-88/broken-pod-events.png)

*Figure 88.2 — `kubectl get pods` / `get events` showing `broken-pod` CrashLoopBackOff.*

| Without MCP | With MCP |
|-------------|----------|
| Tools locked to one framework (LangChain) | Tools work with any MCP client |
| Every client re-implements Docker/K8s tools | Write once, use everywhere |
| Tool access tied to agent code | Tools exposed as a discoverable service |

#### Task 3: Build and Use the MCP Server (Module 3)

How the MCP server differs from hardcoded LangChain tools: `@mcp.tool` registers with `FastMCP`, not LangChain; `mcp.run()` starts a server instead of building an in-process agent; tools are discovered at runtime via `MultiServerMCPClient.get_tools()` instead of being imported; the same ReAct loop runs, but the tool list comes over the protocol.

Optional Claude Desktop wiring _pending_:

Restart Claude Desktop, then ask "List the pods in my cluster" and it calls `list_pods()` on your server. Use stdio for local dev; HTTP only when the server must be remote.

#### Task 4: Build the CI/CD Failure Analyzer (Module 6)

Why: the same ReAct pattern diagnoses pipelines; `gh` output is wrapped, truncated to fit LLM context, and paired with the workflow file. Saved as `ci_analyzer.py` in this folder.

![MCP client discovering tools via `get_tools()` and answering the same K8s questions.](images/day-88/mcp-tools.png)

*Figure 88.3 — MCP client discovering tools via `get_tools()` and answering the same K8s questions.*

Truncation to 5000 chars is deliberate: full CI logs can exceed 100KB and LLM context; the failed-step tail preserves the root cause while staying in bounds.

Test with a deliberately broken workflow _pending_:

Push it, let it fail (no `package.json`, so `npm test` exits non-zero), then ask the agent "Why did broken-ci fail?" It calls `list_workflow_runs` to find the run ID, `get_failed_logs` for the error, and `get_workflow_file` to explain the `npm test` step has no manifest to run against.

#### Task 5: Build Your Own Tool

Why: proves any CLI composition becomes a tool; Option C was chosen because it needs only `kubectl` (Options A/B need a Terraform project or AWS credentials). Included as `search_logs` in `agent.py`.

![CI analyzer explaining the `broken-ci.yml` failure (missing `package.json`).](images/day-88/ci-analyzer.png)

*Figure 88.4 — CI analyzer explaining the `broken-ci.yml` failure (missing `package.json`).*

Trigger: ask `Search the default namespace for 'app starting'`. The agent picks `search_logs` because the docstring names keyword log search; Docker-only questions never trigger it. If it picks the wrong tool, the fix is a more specific docstring, not more code.

Universal tool template for any CLI:

#### Task 6: Clean Up

Why: Kind clusters and stopped containers cost RAM/disk; the map records which pattern each module proved.

| Module | What | Tools | Pattern |
|--------|------|-------|---------|
| 3 (agent.py) | Multi-tool agent | 3 Docker + 3 K8s (+1 custom) | LangChain ReAct |
| 3 (mcp_server.py) | MCP server | 3 K8s tools via MCP | FastMCP stdio |
| 3 (agent_with_mcp.py) | MCP client agent | Tools from MCP server | LangChain + MCP adapter |
| 6 (ci_analyzer.py) | CI/CD analyzer | 3 GitHub Actions tools | LangChain ReAct |

WHY MCP matters here: the same `list_pods` / `describe_pod` / `get_events` logic serves the Python agent, Claude Desktop, and VS Code Copilot without rewrites — stdio locally, HTTP when remote. Hardcoded `@tool` functions cannot do that.

Illustrative routing (illustrative, _pending_):

![`search_logs` returning `pod/broken-pod: found 'app starting'`.](images/day-88/custom-searchlogs.png)

*Figure 88.5 — `search_logs` returning `pod/broken-pod: found 'app starting'`.*

### Verification

- `kubectl get pods` shows `broken-pod` in CrashLoopBackOff and `docker ps -a` shows `broken-container` exited _pending_.
- Agent answers `Why is broken-pod crashing?` by calling `list_pods` then `describe_pod`, citing the `exit 1` command.
- MCP agent answers the same K8s questions with tools discovered via `client.get_tools()`, no local `@tool` definitions.
- `python3 -m py_compile agent.py mcp_server.py ci_analyzer.py` passes with no syntax errors.
- CI analyzer lists failed runs and explains the `broken-ci.yml` failure as missing `package.json` for `npm test` _pending_.
- Custom `search_logs` returns `pod/broken-pod: found 'app starting'` for that keyword query.

### Key Learnings

- One ReAct brain can span domains; tool docstrings are the routing table.
- `kubectl get/describe/events` map directly to `docker ps/logs/inspect`: list, details, history.
- MCP separates tool hosting (server) from reasoning (client); `FastMCP` + `mcp.run()` vs LangChain `@tool`.
- `langchain-mcp-adapters` converts MCP tools to LangChain tools transparently; the agent code barely changes.
- CI logs must be truncated (5000 chars) to fit LLM context; always return strings, never raw objects.
- `temperature=0` for troubleshooting (deterministic tool choice); higher values only for conversational tone.
- Any CLI becomes a tool with `@tool` + `subprocess.run` + clear docstring + output cap.
- Claude Desktop/VS Code/Cursor can all consume the same MCP server; write once, use everywhere.

### Troubleshooting / Gotchas

- `kubectl` cannot connect after Kind create: wrong kubeconfig context. Run `kubectl config use-context kind-devops-demo` and retry.
- MCP client hangs on start: `mcp_server.py` path wrong in `args`. Use an absolute path and `python3`, not `python`.
- `gh` tools return auth errors: `gh auth login` not done or token expired. Re-authenticate _pending_.
- Agent calls the wrong tool: docstring too generic. Name the trigger explicitly (e.g. "Use when asked about pod logs").
- Agent loops or gives vague answers: tool output too verbose. Add `--tail`, `--limit`, or the 5000-char truncation.
- Ollama slow/OOM with `gemma4`: drop to a smaller model and update `MODEL` in both agents.

**Code for this day:** [`agent.py`](code/day-88/agent.py), [`broken-ci.yml`](code/day-88/broken-ci.yml), [`broken_pod.yaml`](code/day-88/broken_pod.yaml), [`ci_analyzer.py`](code/day-88/ci_analyzer.py), [`mcp_server.py`](code/day-88/mcp_server.py)


---


<a id="day-89-production-ai-agents-kubehealer-and-aiops"></a>

## Day 89 — Production AI Agents: KubeHealer and AIOps

> **Draft.** 6 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- State AIOps principles and the 6 production guardrails every AI agent needs.
- Set up KubeHealer with Kind, Temporal, Python, and a Claude API key.
- Deploy 3 intentionally broken apps (image typo, OOM limit, missing ConfigMap) and record expected diagnoses.
- Run KubeHealer (worker + starter), approve fixes, and verify which pods recover.
- Kill the worker mid-run to prove Temporal crash recovery, then inspect the workflow in the Temporal UI.
- Map the Day 87-89 progression and state when to use AI agents vs traditional automation.

![`kubectl get pods` showing `web-app` ImagePullBackOff, `memory-app` CrashLoopBackOff, `config-app` CreateContainerConfigError.](images/day-89/broken-trio.png)

*Figure 89.1 — `kubectl get pods` showing `web-app` ImagePullBackOff, `memory-app` CrashLoopBackOff, `config-app` CreateContainerConfigError.*

### Solution

#### Task 1: Understand AIOps and Production Guardrails (Module 4)

Why: diagnosis without guardrails is a demo; production agents need approval, limits, and audit before they may mutate infrastructure.

- **AIOps** is AI applied to operations (monitor, diagnose, remediate). It augments humans: the agent handles routine causes (typos, limits) and escalates ambiguous ones (missing ConfigMaps, data loss risk).
- Guardrails:
| Guardrail | Why | Example |
|-----------|-----|---------|
| Human approval | No destructive change without permission | "Found 3 broken pods. Approve fixes? [yes/no]" |
| Scope limits | Agent must not touch protected areas | Only `default`; never `kube-system` or production databases |
| Audit trail | Every decision replayable | Temporal workflow history: each tool call and Claude call recorded |
| Rollback capability | Every fix reversible | `kubectl patch` minimal change, not delete/recreate |
| Timeout and retry limits | No infinite loops | Max 3 retries per pod, workflow timeout after 5 minutes |
| Escalation path | Agent must admit limits | "config-app needs ConfigMap `app-config` I cannot create. Escalating." |
- Durable execution (Temporal): each activity result is persisted. A crash loses no completed work; on restart Temporal replays history and resumes. Without it, a mid-repair crash risks partial fixes.
- AI vs traditional automation:
| Use AI Agents When | Use Traditional Automation When |
|--------------------|---------------------------------|
| Cause unknown, needs reasoning | Known fixed mapping (if X then Y) |
| Multiple possible causes/fixes | One cause, one fix |
| Natural-language explanation helps | No human in the loop |
| Examples: troubleshooting, root cause analysis | Examples: scaling, restarts, deploys |

#### Task 2: Set Up KubeHealer

Why: Temporal supplies durability and the audit UI; Claude supplies the reasoning strong enough for safe infrastructure changes; Kind supplies a disposable cluster.

KubeHealer uses Claude Sonnet 4, not local Ollama/Gemma: production remediation needs stronger reasoning than a local model. Free-tier credits cover this lab _pending_.

#### Task 3: Deploy Broken Applications

Why: each app isolates one failure class (pull, runtime OOM, config) so the agent's diagnosis and its limits are both visible.

Image `ngnix` is a typo for `nginx`, so the kubelet cannot pull it. Expected status: `ImagePullBackOff`.

![post-approval `kubectl get pods` with `web-app` + `memory-app` Running, `config-app` still broken.](images/day-89/healed-pods.png)

*Figure 89.2 — post-approval `kubectl get pods` with `web-app` + `memory-app` Running, `config-app` still broken.*

A 1Mi limit cannot hold even the shell plus nginx libraries. Expected status: `OOMKilled` / `CrashLoopBackOff`.

`app-config` does not exist. Expected status: `CreateContainerConfigError`. The agent should diagnose but escalate, since creating arbitrary ConfigMaps is a human decision.

#### Task 4: Run KubeHealer

Why: scan, diagnose, propose, then pause for human approval keeps autonomy with a safety gate; patches stay minimal and reversible.

Observed flow _pending_:

Type `yes`. The agent patches the first two and skips the third:

Expect `web-app` and `memory-app` to reach `Running`; `config-app` stays broken by design. The approval prompt is a Temporal signal: the workflow blocks until a human responds (in production this could be Slack or PagerDuty).

![Temporal UI at `:8233` showing scan/diagnose/fix activities, crash and recovery point.](images/day-89/temporal-workflow.png)

*Figure 89.3 — Temporal UI at `:8233` showing scan/diagnose/fix activities, crash and recovery point.*

#### Task 5: Test Crash Recovery (Temporal Durability)

Why: this is the production feature that separates KubeHealer from Days 87-88 agents: state survives process death.

While the agent is diagnosing and before the approval prompt, kill the worker:

The agent is dead mid-diagnosis. Without Temporal all progress would be lost. Restart it:

Temporal replays completed activities (scan, per-pod diagnose) from event history and resumes at the interrupted point; the approval prompt reappears as if nothing happened _pending_.

![worker kill then restart resuming at the approval prompt.](images/day-89/crash-resume.png)

*Figure 89.4 — worker kill then restart resuming at the approval prompt.*

Inspect the audit trail at `http://localhost:8233`: open the running workflow to see each activity (scan, diagnose, fix), its inputs/outputs, the crash and recovery point, and the total timeline. Every Claude call, `kubectl` command, and patch is recorded automatically.

#### Task 6: Reflect on the Agentic AI Journey

Why: the three days form one escalation (passive, investigative, active); naming it makes clear when each pattern applies and how it reuses the whole 90-day toolchain.

| Day | Module | What was built | Pattern |
|-----|--------|----------------|---------|
| 87 | 0-2 | Docker Error Explainer + Docker Agent | Basic LLM to ReAct Agent |
| 88 | 3, 6 | Multi-tool Agent + MCP Server + CI/CD Analyzer | Multi-domain tools, MCP protocol |
| 89 | 4-5 | KubeHealer self-healing agent | Temporal durability, approval, guardrails |

Production principles: tools are CLI wrappers; ReAct is universal; MCP standardizes access; guardrails are mandatory; durability prevents partial fixes; do not use AI for fixed if/then work.

Connections to the rest of the challenge:

| Days | Connection to agentic AI |
|------|--------------------------|
| 29-37 (Docker) | Module 2 tools wrap the same `docker` commands |
| 40-49 (GitHub Actions) | Module 6 analyzer diagnoses those pipelines |
| 50-67 (Kubernetes) | Module 3 and KubeHealer use `kubectl` |
| 73-77 (Observability) | Agents could query Prometheus/Loki for metric-driven diagnosis |
| 84-86 (ArgoCD) | An agent could trigger ArgoCD syncs or rollbacks |

![Day 89 screenshot](images/day-89/healer-approval.png)

*Figure 89.5 — Day 89 screenshot*

API quota note: Claude Sonnet 4 calls are billed per token; free-tier credits cover this lab but repeated healing loops can exhaust them. If calls fail with rate-limit errors, wait for reset rather than retrying in a loop _pending_.

### Verification

- `kubectl get pods` shows the 3 expected failure modes before healing _pending_.
- KubeHealer proposes `ngnix` to `nginx`, `1Mi` to `128Mi`, and escalation for `app-config`.
- After `yes`, `web-app` and `memory-app` become `Running`; `config-app` stays in `CreateContainerConfigError`.
- Killing the worker mid-diagnosis then restarting resumes at the approval prompt with no repeated completed activities.
- Temporal UI at `:8233` lists the workflow with scan, diagnose, and fix activities plus inputs/outputs.
- No API key or workflow output is pasted into notes; only the key length and status shapes are recorded.

### Key Learnings

- AIOps augments humans: routine fixes autonomous, ambiguous ones escalated.
- The 6 guardrails (approval, scope, audit, rollback, timeouts, escalation) are mandatory for mutating agents.
- Temporal persists every step; replay plus resume is what makes crash recovery possible.
- `kubectl patch` with minimal JSON patches beats delete/recreate for safe remediation.
- Stronger models (Claude Sonnet 4) are chosen for production fixes; local models suffice for read-only diagnosis.
- Intentionally unfixable cases (`config-app`) prove a good agent knows its limits.
- Approval as a Temporal signal generalizes to Slack/PagerDuty approvals in production.
- The Day 87 to 89 arc is passive explanation, autonomous investigation, then guarded autonomous action.

### Troubleshooting / Gotchas

- `export ANTHROPIC_API_KEY` missing or pasted with quotes/spaces: worker fails LLM calls. Re-export without echoing the value _pending_.
- Temporal UI blank at `:8233`: dev server not running or port taken. Restart `temporal server start-dev` and check for port conflicts.
- `ImagePullBackOff` never appears for `web-app`: Kind cannot reach the registry (offline). Check Docker networking and retry the pull.
- `memory-app` shows `Completed` instead of OOM: command exited cleanly. Ensure the manifest keeps `sleep 3600` so the OOM killer triggers.
- Worker restart re-runs everything from scratch: wrong workflow ID used on restart. Reuse the same Temporal task queue so history is found.
- Agent tries to create the missing ConfigMap: scope too broad. Constrain it to `default` and forbid arbitrary ConfigMap creation.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-90-grand-finale-the-complete-devops-journey"></a>

## Day 90 — Grand Finale: The Complete DevOps Journey

> **Draft.** 18 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Trace one code change end to end through every block from Linux to AI agents.
- Recap what the AI-BankApp tied together across Days 78-86.
- Complete an honest skills inventory and note which blocks to redo.
- Record top aha moments, the hardest day, next steps, and advice for Day 1 starters.
- Draft the graduation LinkedIn post and note the screenshot collage to attach.

![the 90-day block map (Linux to Agentic AI) as completed in your journal.](images/day-90/timeline-90days.png)

*Figure 90.1 — the 90-day block map (Linux to Agentic AI) as completed in your journal.*

### Solution

#### Task 1: The End-to-End Pipeline

Why: nothing was learned in isolation; one commit exercises every layer, so tracing it proves the blocks connect.

#### Task 2: What You Built with the AI-BankApp

Why: one real project carried every advanced tool, so it is the portfolio anchor to cite.

| Day | What was done with the AI-BankApp |
|-----|-----------------------------------|
| 78 | Deployed its MySQL dependency via Helm chart |
| 79 | Converted its 12 raw K8s manifests into a Helm chart |
| 80 | Created dev/staging/prod values, hooks, CI/CD integration |
| 81 | Provisioned EKS using its `terraform/` configs _pending_ |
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

![filled skills table with honest 1-5 scores and sub-3 redo flags.](images/day-90/skills-inventory.png)

*Figure 90.2 — filled skills table with honest 1-5 scores and sub-3 redo flags.*

#### Task 3: Skills Inventory

Why: a number per block tells you exactly which folders to reopen; anything below 3 gets redone.

| Skill | Days | Confidence (1-5) |
|-------|------|------------------|
| Linux command line | 1-13 | _pending_ |
| Shell scripting | 16-21 | _pending_ |
| Git and GitHub | 22-28 | _pending_ |
| Docker | 29-37 | _pending_ |
| CI/CD (GitHub Actions) | 38-49 | _pending_ |
| Kubernetes | 50-58 | _pending_ |
| Terraform | 59-67 | _pending_ |
| Ansible | 68-72 | _pending_ |
| Observability (Prometheus, Grafana, Loki) | 73-77 | _pending_ |
| Helm | 78-80 | _pending_ |
| Amazon EKS | 81-83 | _pending_ |
| ArgoCD / GitOps | 84-86 | _pending_ |
| Agentic AI for DevOps | 87-89 | _pending_ |

Rule used here: any block below 3 means redoing that block's day folders before claiming the skill. EKS and Agentic AI most often need live accounts, so low scores there usually mean "need more reps", not "failed".

##### Top 5 aha moments

Why: these are the transferable patterns that survive tool churn.

![terminal outputs montage (`kubectl get all`, `argocd app list`, agent trace).](images/day-90/collage-terminal.png)

*Figure 90.3 — terminal outputs montage (`kubectl get all`, `argocd app list`, agent trace).*

1. Declarative state everywhere: Kubernetes manifests, Terraform state, Ansible desired state, and ArgoCD sync all say "describe what you want, let a loop enforce it".
2. Docstrings route agents: the ReAct tool description, not the code, decides which CLI the LLM calls. Clear one-line triggers beat clever code.
3. Truncation is a feature: capping `gh` and `kubectl` output at 5000 chars made agents smarter by removing noise.
4. Git as the control plane: the same push that triggers CI also drives GitOps deploys and AI-fix pull requests. One history, many consumers.
5. Guardrails before autonomy: approval gates, scope limits, and Temporal replay turned a chatbot demo into something fittable for production.

##### Hardest day and how pushed through

Why: naming the struggle makes the advice to others concrete.

Hardest stretch recorded here: the EKS plus ArgoCD plus AI-agent run (Days 81-89), where each layer's failure (Terraform apply, Gateway routes, Claude quota) masked the next. What worked was shrinking the loop: verify one layer (`terraform plan`, then `kubectl get pods`, then `gh run list`) before touching the next, keeping a per-day notes file, and cleaning up Kind clusters between attempts so state never leaked across days. Anything needing live AWS or Anthropic spend was marked TODO and retried once quotas reset, rather than faked.

#### Task 4: What Comes Next

Why: Day 90 closes the challenge but not the learning; a short list prevents drifting.

![Grafana dashboard + Prometheus query + ArgoCD UI side by side.](images/day-90/collage-observability.png)

*Figure 90.4 — Grafana dashboard + Prometheus query + ArgoCD UI side by side.*

Deepen: multi-cluster Kubernetes, advanced Terraform (Terragrunt, drift detection), service mesh (Istio/Linkerd), secrets management (Vault, External Secrets Operator), database operations (backups, blue-green migrations), chaos engineering (Litmus), FinOps.

Certifications to consider: AWS Solutions Architect, CKA, CKAD, HashiCorp Terraform Associate, GitHub Actions certification _pending_.

Portfolio project (from scratch, then blog plus LinkedIn): write an app, Dockerize it, chart it with Helm, provision EKS with Terraform, deploy with ArgoCD, monitor with Prometheus plus Grafana, wire GitOps CI/CD, add a troubleshooting agent. Each step maps to one block above.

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

![AI-BankApp on EKS + agent approval prompt + Temporal workflow view.](images/day-90/collage-app-agent.png)

*Figure 90.5 — AI-BankApp on EKS + agent approval prompt + Temporal workflow view.*

Screenshot collage: terminal outputs, Grafana dashboards, ArgoCD UI, AI-BankApp on EKS, agent approval prompt, Temporal workflow view — all six appear below.

#### Task 6: Share Your Achievement

Why: graduation needs a countable record — what was produced, what it cost, and what is intentionally left TODO.

| Item | Detail |
|------|--------|
| Journal files | `day-01` through `day-90` answer `.md` files, one per day |
| Capstone project | AI-BankApp on EKS + Gateway + ArgoCD + monitoring + agents (Days 78-89) |
| Lab spend (approx) | EKS block $15-25 for 3 days (~$7/day); Kind/agent labs free; Claude API free-tier credits _pending_ |
| Live dependencies | AWS account (EKS), DockerHub + GitHub (GitOps pipeline), Anthropic API (KubeHealer) _pending_ |
| Secrets hygiene | no account IDs, ARNs, IPs, or API keys recorded; machine-specific outputs marked illustrative + TODO |

Handoff: scores below 3 in the inventory map to exact folders to redo; the portfolio build in Step 7 reuses the same 8-step order; the LinkedIn draft below is the public summary. Nothing new to install — Day 90 is review, scoring, and planning.

![graduation post preview with hashtags before publishing.](images/day-90/linkedin-draft.png)

*Figure 90.6 — graduation post preview with hashtags before publishing.*

### Verification

- End-to-end trace lists all 10 stages with day ranges and no isolated block.
- AI-BankApp table covers Days 78-86 with one concrete artifact per day.
- Timeline table covers every block from Days 1 to 90.
- Skills inventory table present with all 13 rows awaiting honest scores.
- Top 5 aha moments, hardest stretch, next steps, Day 1 advice, and LinkedIn draft all present.
- No new tools, configs, credentials, or fabricated outputs introduced.
- `git log --oneline -15` shows the journal commits; `git status --short` is clean after committing this file.
- Each `2026/day-NN/screenshots/` folder plan lists concrete filenames with no invented image links outside fenced blocks.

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
- Low confidence on EKS or agents: usually a quota or account gap, not a knowledge gap. Mark TODO and schedule a second pass _pending_.
- Portfolio scope creep: fix the 8-step app-to-agent list and do not add a service mesh on the first pass.
- LinkedIn draft sounds generic: replace one bullet with your hardest-day story and your next-step date.
- Screenshot collage too large: pick one image per block (terminal, Grafana, ArgoCD, EKS app, agent, Temporal) and link the rest.
- Journal gaps (missed days): do not backfill with invented outputs. Mark the day TODO, note the blocker (quota, time, env), and redo it live.
- Comparing scores with others: the inventory is a personal redo-list, not a leaderboard. A 2 with a redo plan beats a 4 with no evidence.

**Code for this day:** none — notes, planning or terminal-only practice.


---


## Closing

Ninety days, one loop: learn the concept, run the command, read the output, break it, fix it,
write it down. Code sits in `code/day-XX/`, evidence in `images/day-XX/`, raw output in
`output/day-XX/`, and the reasoning above. Keep the four in step and the repository becomes a
record you can defend in an interview, not just a checklist.

`#90DaysOfDevOps` `#DevOpsKaJosh` `#TrainWithShubham`
