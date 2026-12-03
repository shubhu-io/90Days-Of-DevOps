## Day 47 — Advanced Triggers: PR Events, Cron Schedules & Event-Driven Pipelines

**Task**

- **Task 1 — PR Event Types:** Create `.github/workflows/pr-lifecycle.yml` on `pull_request` types `opened`, `synchronize`, `reopened`, `closed`; print event action, PR title, author, source/target branches; conditional step only when merged; test by open → update → merge.
- **Task 2 — PR Validation Workflow:** Create `.github/workflows/pr-checks.yml` gating PRs to `main` with `file-size-check` (fail >1 MB), `branch-name-check` (`feature/*`, `fix/*`, `docs/*` via `github.head_ref`), `pr-body-check` (warn on empty body); verify a badly named branch fails.
- **Task 3 — Scheduled Workflows:** Create `.github/workflows/scheduled-tasks.yml` with crons `'30 2 * * 1'` + `'0 */6 * * *'`, print `${{ github.event.schedule }}`, curl health check; answer weekday-9AM-IST + month-start crons + why schedules delay/skip; always add `workflow_dispatch`.
- **Task 4 — Path & Branch Filters:** Create `.github/workflows/smart-triggers.yml` with `paths: src/**, app/**`, a `paths-ignore` variant (`*.md`, `docs/**`), branch filters (`main`, `release/*`); test doc-only push skips; explain `paths` vs `paths-ignore`.
- **Task 5 — `workflow_run` Chaining:** `tests.yml` (push) + `deploy-after-tests.yml` on `workflow_run: workflows: ["Run Tests"], types: [completed]`, gated on `workflow_run.conclusion == 'success'`; verify ordering.
- **Task 6 — `repository_dispatch`:** `external-trigger.yml` on `repository_dispatch: types: [deploy-request]`, print `client_payload.environment`; fire via `gh api .../dispatches`; explain when external systems trigger pipelines.
- **Documentation deliverable:** `day-47-advanced-triggers.md` with YAMLs, Task 3 cron answers, PR-checks screenshot, `workflow_run` vs `workflow_call` explanation.

![Four PR Lifecycle runs for opened, synchronize, reopened and closed](images/actions-pr-lifecycle-4-runs.png)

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

![Merged PR log showing Event type: closed and PR was merged](images/logs-pr-merged.png)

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

![Task 2](images/pr-checks-failed-gate.png)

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

![Task 3](images/actions-scheduled-manual.png)

*Figure 47.4 — Task 3*

Never combine both on the same event — GitHub rejects the ambiguity. Branch globs: `release/*` matches one level (`release/1.0`); use `release/**` for nested (`release/a/b`).

**WHY it matters for DevOps:** Filters convert "CI runs on every typo" (minutes + money burned) into "CI runs when it matters" — faster queues, lower bills.

![Task 4](images/actions-paths-skipped.png)

*Figure 47.5 — Task 4*

#### Task 5: `workflow_run` — Chain Workflows Together

`tests.yml` (the upstream — its `name:` is the contract):

`deploy-after-tests.yml` (downstream — reacts to completion):

Caveat: `workflow_run` runs the **default branch's** copy of the downstream workflow, with the upstream's `conclusion`/`artifacts` available — ideal for deploy gates. Treat it as privileged: never check out untrusted PR code there, or a fork can reach your secrets.

`workflow_run` vs `workflow_call` in your own words: `workflow_call` is *reuse* — workflow A invokes workflow B as a function with inputs, inline in the same run. `workflow_run` is *reaction* — workflow B starts a brand-new run *after* workflow A finishes, reading its conclusion. Call = subroutine; run = event listener.

![Task 5](images/actions-workflow-run-chain.png)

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

![Task 6](images/logs-external-dispatch.png)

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

**Code for this day:** [`deploy-after-tests.yml`](code/deploy-after-tests.yml), [`external-trigger.yml`](code/external-trigger.yml), [`paths-ignore.yml`](code/paths-ignore.yml), [`pr-checks.yml`](code/pr-checks.yml), [`pr-lifecycle.yml`](code/pr-lifecycle.yml), [`scheduled-tasks.yml`](code/scheduled-tasks.yml), [`smart-triggers.yml`](code/smart-triggers.yml), [`tests.yml`](code/tests.yml)


---


<a id="day-48-github-actions-project-end-to-end-ci-cd-pipeline"></a>
