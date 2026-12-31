## Day 89 — Production AI Agents: KubeHealer and AIOps

**Task**

- State AIOps principles and the 6 production guardrails every AI agent needs.
- Set up KubeHealer with Kind, Temporal, Python, and a Claude API key.
- Deploy 3 intentionally broken apps (image typo, OOM limit, missing ConfigMap) and record expected diagnoses.
- Run KubeHealer (worker + starter), approve fixes, and verify which pods recover.
- Kill the worker mid-run to prove Temporal crash recovery, then inspect the workflow in the Temporal UI.
- Map the Day 87-89 progression and state when to use AI agents vs traditional automation.

![`kubectl get pods` showing `web-app` ImagePullBackOff, `memory-app` CrashLoopBackOff, `config-app` CreateContainerConfigError.](images/broken-trio.png)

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

KubeHealer uses Claude Sonnet 4, not local Ollama/Gemma: production remediation needs stronger reasoning than a local model. Free-tier credits cover this lab.

#### Task 3: Deploy Broken Applications

Why: each app isolates one failure class (pull, runtime OOM, config) so the agent's diagnosis and its limits are both visible.

Image `ngnix` is a typo for `nginx`, so the kubelet cannot pull it. Expected status: `ImagePullBackOff`.

![post-approval `kubectl get pods` with `web-app` + `memory-app` Running, `config-app` still broken.](images/healed-pods.png)

*Figure 89.2 — post-approval `kubectl get pods` with `web-app` + `memory-app` Running, `config-app` still broken.*

A 1Mi limit cannot hold even the shell plus nginx libraries. Expected status: `OOMKilled` / `CrashLoopBackOff`.

`app-config` does not exist. Expected status: `CreateContainerConfigError`. The agent should diagnose but escalate, since creating arbitrary ConfigMaps is a human decision.

#### Task 4: Run KubeHealer

Why: scan, diagnose, propose, then pause for human approval keeps autonomy with a safety gate; patches stay minimal and reversible.

Observed flow:

Type `yes`. The agent patches the first two and skips the third:

Expect `web-app` and `memory-app` to reach `Running`; `config-app` stays broken by design. The approval prompt is a Temporal signal: the workflow blocks until a human responds (in production this could be Slack or PagerDuty).

![Temporal UI at `:8233` showing scan/diagnose/fix activities, crash and recovery point.](images/temporal-workflow.png)

*Figure 89.3 — Temporal UI at `:8233` showing scan/diagnose/fix activities, crash and recovery point.*

#### Task 5: Test Crash Recovery (Temporal Durability)

Why: this is the production feature that separates KubeHealer from Days 87-88 agents: state survives process death.

While the agent is diagnosing and before the approval prompt, kill the worker:

The agent is dead mid-diagnosis. Without Temporal all progress would be lost. Restart it:

Temporal replays completed activities (scan, per-pod diagnose) from event history and resumes at the interrupted point; the approval prompt reappears as if nothing happened.

![worker kill then restart resuming at the approval prompt.](images/crash-resume.png)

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

![Day 89 screenshot](images/healer-approval.png)

*Figure 89.5 — Day 89 screenshot*

API quota note: Claude Sonnet 4 calls are billed per token; free-tier credits cover this lab but repeated healing loops can exhaust them. If calls fail with rate-limit errors, wait for reset rather than retrying in a loop.

### Verification

- `kubectl get pods` shows the 3 expected failure modes before healing.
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

- `export ANTHROPIC_API_KEY` missing or pasted with quotes/spaces: worker fails LLM calls. Re-export without echoing the value.
- Temporal UI blank at `:8233`: dev server not running or port taken. Restart `temporal server start-dev` and check for port conflicts.
- `ImagePullBackOff` never appears for `web-app`: Kind cannot reach the registry (offline). Check Docker networking and retry the pull.
- `memory-app` shows `Completed` instead of OOM: command exited cleanly. Ensure the manifest keeps `sleep 3600` so the OOM killer triggers.
- Worker restart re-runs everything from scratch: wrong workflow ID used on restart. Reuse the same Temporal task queue so history is found.
- Agent tries to create the missing ConfigMap: scope too broad. Constrain it to `default` and forbid arbitrary ConfigMap creation.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-90-grand-finale-the-complete-devops-journey"></a>
