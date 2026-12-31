# Day 89 - Production AI Agents: KubeHealer and AIOps

## Task
- State AIOps principles and the 6 production guardrails every AI agent needs.
- Set up KubeHealer with Kind, Temporal, Python, and a Claude API key.
- Deploy 3 intentionally broken apps (image typo, OOM limit, missing ConfigMap) and record expected diagnoses.
- Run KubeHealer (worker + starter), approve fixes, and verify which pods recover.
- Kill the worker mid-run to prove Temporal crash recovery, then inspect the workflow in the Temporal UI.
- Map the Day 87-89 progression and state when to use AI agents vs traditional automation.

## Environment
| Tool | Version / value |
|------|-----------------|
| OS | Ubuntu VM or WSL2 + Docker Desktop [TODO - run on your machine] |
| Kind | cluster `kubehealer-demo` [TODO - run on your machine] |
| kubectl | cluster-admin on the Kind cluster |
| Temporal | `temporal server start-dev`, UI at `http://localhost:8233` [TODO - run on your machine] |
| Python | 3.10+, venv `.venv`, `pip install -r requirements.txt` (KubeHealer repo) |
| LLM | Claude Sonnet 4 via `ANTHROPIC_API_KEY` [TODO - needs your Anthropic account; never commit the key] |
| KubeHealer | `https://github.com/TrainWithShubham/kubehealer` (`worker.py`, `starter.py`) [TODO - run on your machine] |
| Namespaces | `default` for the demo; `kube-system` explicitly out of scope |

## Solution

### Task 1: Understand AIOps and Production Guardrails (Module 4)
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

### Task 2: Set Up KubeHealer
Why: Temporal supplies durability and the audit UI; Claude supplies the reasoning strong enough for safe infrastructure changes; Kind supplies a disposable cluster.

```bash
git clone https://github.com/TrainWithShubham/kubehealer.git
cd kubehealer
kind create cluster --name kubehealer-demo
```

```bash
temporal server start-dev
# UI: http://localhost:8233 [TODO - run on your machine]
```

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

```bash
export ANTHROPIC_API_KEY="your-api-key-here"  # [TODO - needs your Anthropic account]
echo "${#ANTHROPIC_API_KEY} chars set (do not echo the value itself)"
```

KubeHealer uses Claude Sonnet 4, not local Ollama/Gemma: production remediation needs stronger reasoning than a local model. Free-tier credits cover this lab [TODO - needs your Anthropic account].

### Task 3: Deploy Broken Applications
Why: each app isolates one failure class (pull, runtime OOM, config) so the agent's diagnosis and its limits are both visible.

```bash
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: web-app
  namespace: default
spec:
  containers:
    - name: web
      image: ngnix:latest
      ports:
        - containerPort: 80
EOF
```

Image `ngnix` is a typo for `nginx`, so the kubelet cannot pull it. Expected status: `ImagePullBackOff`.

```bash
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: memory-app
  namespace: default
spec:
  containers:
    - name: app
      image: nginx:alpine
      resources:
        limits:
          memory: "1Mi"
      command: ["sh", "-c", "echo 'starting' && sleep 3600"]
EOF
```

A 1Mi limit cannot hold even the shell plus nginx libraries. Expected status: `OOMKilled` / `CrashLoopBackOff`.

```bash
kubectl apply -f - <<'EOF'
apiVersion: v1
kind: Pod
metadata:
  name: config-app
  namespace: default
spec:
  containers:
    - name: app
      image: nginx:alpine
      envFrom:
        - configMapRef:
            name: app-config
EOF
```

`app-config` does not exist. Expected status: `CreateContainerConfigError`. The agent should diagnose but escalate, since creating arbitrary ConfigMaps is a human decision.

```bash
kubectl get pods
# Expect (example; restart counts vary) [TODO - run on your machine]:
# NAME         READY   STATUS                       RESTARTS
# web-app      0/1     ImagePullBackOff             0
# memory-app   0/1     CrashLoopBackOff             3
# config-app   0/1     CreateContainerConfigError   0
```

### Task 4: Run KubeHealer
Why: scan, diagnose, propose, then pause for human approval keeps autonomy with a safety gate; patches stay minimal and reversible.

```bash
source .venv/bin/activate
python3 worker.py
```

```bash
# second terminal, same venv:
python3 starter.py
```

Observed flow [TODO - run on your machine]:

```text
Found 3 broken pods.

Proposed fixes:
1. web-app: Fix image typo (ngnix -> nginx)
2. memory-app: Increase memory limit (1Mi -> 128Mi)
3. config-app: CANNOT FIX - needs manual ConfigMap creation

Approve all fixes? [yes/no]:
```

Type `yes`. The agent patches the first two and skips the third:

```bash
# what the agent effectively runs (minimal patches, not recreates):
kubectl patch pod web-app --type=json -p='[{"op":"replace","path":"/spec/containers/0/image","value":"nginx:latest"}]'
kubectl patch pod memory-app --type=json -p='[{"op":"replace","path":"/spec/containers/0/resources/limits/memory","value":"128Mi"}]'
```

```bash
kubectl get pods
kubectl describe pod web-app | grep -i "image:"
kubectl describe pod memory-app | grep -iA2 "limits:"
```

Expect `web-app` and `memory-app` to reach `Running`; `config-app` stays broken by design. The approval prompt is a Temporal signal: the workflow blocks until a human responds (in production this could be Slack or PagerDuty).

### Task 5: Test Crash Recovery (Temporal Durability)
Why: this is the production feature that separates KubeHealer from Days 87-88 agents: state survives process death.

```bash
kubectl delete pod web-app memory-app config-app
# re-apply the three manifests from Step 3
python3 worker.py &
python3 starter.py
```

While the agent is diagnosing and before the approval prompt, kill the worker:

```bash
kill %1
# or press Ctrl+C in the worker terminal
```

The agent is dead mid-diagnosis. Without Temporal all progress would be lost. Restart it:

```bash
python3 worker.py
```

Temporal replays completed activities (scan, per-pod diagnose) from event history and resumes at the interrupted point; the approval prompt reappears as if nothing happened [TODO - run on your machine].

Inspect the audit trail at `http://localhost:8233`: open the running workflow to see each activity (scan, diagnose, fix), its inputs/outputs, the crash and recovery point, and the total timeline. Every Claude call, `kubectl` command, and patch is recorded automatically.

```bash
kind delete cluster --name kubehealer-demo
# stop Temporal with Ctrl+C, then:
deactivate
```

### Task 6: Reflect on the Agentic AI Journey
Why: the three days form one escalation (passive, investigative, active); naming it makes clear when each pattern applies and how it reuses the whole 90-day toolchain.

| Day | Module | What was built | Pattern |
|-----|--------|----------------|---------|
| 87 | 0-2 | Docker Error Explainer + Docker Agent | Basic LLM to ReAct Agent |
| 88 | 3, 6 | Multi-tool Agent + MCP Server + CI/CD Analyzer | Multi-domain tools, MCP protocol |
| 89 | 4-5 | KubeHealer self-healing agent | Temporal durability, approval, guardrails |

```text
Day 87: LLM explains errors (passive)
   |
Day 88: Agent diagnoses across Docker/K8s/CI (autonomous investigation)
   |
Day 89: Agent diagnoses AND fixes with approval (autonomous action)
```

Production principles: tools are CLI wrappers; ReAct is universal; MCP standardizes access; guardrails are mandatory; durability prevents partial fixes; do not use AI for fixed if/then work.

Connections to the rest of the challenge:

| Days | Connection to agentic AI |
|------|--------------------------|
| 29-37 (Docker) | Module 2 tools wrap the same `docker` commands |
| 40-49 (GitHub Actions) | Module 6 analyzer diagnoses those pipelines |
| 50-67 (Kubernetes) | Module 3 and KubeHealer use `kubectl` |
| 73-77 (Observability) | Agents could query Prometheus/Loki for metric-driven diagnosis |
| 84-86 (ArgoCD) | An agent could trigger ArgoCD syncs or rollbacks |

API quota note: Claude Sonnet 4 calls are billed per token; free-tier credits cover this lab but repeated healing loops can exhaust them. If calls fail with rate-limit errors, wait for reset rather than retrying in a loop [TODO - needs your Anthropic account].

## Commands Used
```bash
git clone https://github.com/TrainWithShubham/kubehealer.git
kind create cluster --name kubehealer-demo
temporal server start-dev
python3 -m venv .venv; source .venv/bin/activate; pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-api-key-here"
kubectl apply -f web-app.yaml; kubectl apply -f memory-app.yaml; kubectl apply -f config-app.yaml
kubectl get pods
python3 worker.py
python3 starter.py
kubectl patch pod web-app --type=json -p='[{"op":"replace","path":"/spec/containers/0/image","value":"nginx:latest"}]'
kubectl describe pod web-app | grep -i "image:"
kubectl get pods; kubectl describe pod memory-app | grep -iA2 "limits:"
kill %1; python3 worker.py
kind delete cluster --name kubehealer-demo
```

## Verification
- `kubectl get pods` shows the 3 expected failure modes before healing [TODO - run on your machine].
- KubeHealer proposes `ngnix` to `nginx`, `1Mi` to `128Mi`, and escalation for `app-config`.
- After `yes`, `web-app` and `memory-app` become `Running`; `config-app` stays in `CreateContainerConfigError`.
- Killing the worker mid-diagnosis then restarting resumes at the approval prompt with no repeated completed activities.
- Temporal UI at `:8233` lists the workflow with scan, diagnose, and fix activities plus inputs/outputs.
- No API key or workflow output is pasted into notes; only the key length and status shapes are recorded.

## Key Learnings
- AIOps augments humans: routine fixes autonomous, ambiguous ones escalated.
- The 6 guardrails (approval, scope, audit, rollback, timeouts, escalation) are mandatory for mutating agents.
- Temporal persists every step; replay plus resume is what makes crash recovery possible.
- `kubectl patch` with minimal JSON patches beats delete/recreate for safe remediation.
- Stronger models (Claude Sonnet 4) are chosen for production fixes; local models suffice for read-only diagnosis.
- Intentionally unfixable cases (`config-app`) prove a good agent knows its limits.
- Approval as a Temporal signal generalizes to Slack/PagerDuty approvals in production.
- The Day 87 to 89 arc is passive explanation, autonomous investigation, then guarded autonomous action.

## Troubleshooting / Gotchas
- `export ANTHROPIC_API_KEY` missing or pasted with quotes/spaces: worker fails LLM calls. Re-export without echoing the value [TODO - needs your Anthropic account].
- Temporal UI blank at `:8233`: dev server not running or port taken. Restart `temporal server start-dev` and check for port conflicts.
- `ImagePullBackOff` never appears for `web-app`: Kind cannot reach the registry (offline). Check Docker networking and retry the pull.
- `memory-app` shows `Completed` instead of OOM: command exited cleanly. Ensure the manifest keeps `sleep 3600` so the OOM killer triggers.
- Worker restart re-runs everything from scratch: wrong workflow ID used on restart. Reuse the same Temporal task queue so history is found.
- Agent tries to create the missing ConfigMap: scope too broad. Constrain it to `default` and forbid arbitrary ConfigMap creation.

## Screenshots

All 5 screenshots are embedded below; the files live in `images/`.

![kubectl get pods showing web-app ImagePullBackOff, memory-app CrashLoopBackOff, config-app CreateContainerConfigError](images/broken-trio.png)
![agent proposing 3 fixes and asking Approve all fixes? [yes/no]](images/healer-approval.png)
![post-approval kubectl get pods with web-app + memory-app Running, config-app still broken](images/healed-pods.png)
![Temporal UI at :8233 showing scan/diagnose/fix activities, crash and recovery point](images/temporal-workflow.png)
![worker kill then restart resuming at the approval prompt](images/crash-resume.png)

What each image shows:

- `broken-trio.png` — `kubectl get pods` showing `web-app` ImagePullBackOff, `memory-app` CrashLoopBackOff, `config-app` CreateContainerConfigError.
- `healer-approval.png` — agent proposing 3 fixes and asking `Approve all fixes? [yes/no]`.
- `healed-pods.png` — post-approval `kubectl get pods` with `web-app` + `memory-app` Running, `config-app` still broken.
- `temporal-workflow.png` — Temporal UI at `:8233` showing scan/diagnose/fix activities, crash and recovery point.
- `crash-resume.png` — worker kill then restart resuming at the approval prompt.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
