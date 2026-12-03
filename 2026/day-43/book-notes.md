## Day 43 — Jobs, Steps, Env Vars & Conditionals

**Task**

- **Task 1 — Multi-Job Workflow:** Create `.github/workflows/multi-job.yml` with `build` ("Building the app"), `test` ("Running tests"), `deploy` ("Deploying"); chain `test` after `build`, `deploy` after `test`; verify the dependency graph in the Actions tab.
- **Task 2 — Environment Variables:** Use variables at 3 levels — workflow (`APP_NAME: myapp`), job (`ENVIRONMENT: staging`), step (`VERSION: 1.0.0`); print all three in one step; also print GitHub context values (commit SHA, actor).
- **Task 3 — Job Outputs:** Job 1 sets an output (e.g. today's date); Job 2 reads it via `outputs:` + `needs.<job>.outputs.<name>` and prints it; explain why outputs are passed between jobs.
- **Task 4 — Conditionals:** Branch-only step (`master` in this repo), failed-step-only step, push-only job (not on PRs), and a `continue-on-error: true` step with an explanation of what it does.
- **Task 5 — Putting It Together:** Create `.github/workflows/smart-pipeline.yml` triggered on push to any branch, with parallel `lint` + `test` jobs and a `summary` job that runs after both, printing master-vs-feature-branch status and the commit message.
- **Documentation deliverable:** `day-43-jobs-steps.md` with key snippets plus `needs:`/`outputs:` explained in your own words.

![real dependency graph `build → test → deploy`, all green.](images/actions-multi-job-graph.png)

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

![`APP_NAME/ENVIRONMENT/VERSION` plus commit SHA and actor.](images/logs-env-vars.png)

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

![job 2 printing the date passed from job 1 through `needs.set-date.outputs.date`.](images/logs-job-outputs.png)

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

![`lint` and `test` in parallel, `summary` after both.](images/actions-smart-pipeline.png)

*Figure 43.4 — `lint` and `test` in parallel, `summary` after both.*

Expected matrix of behaviour (matches run #4 on `master`):

What `continue-on-error: true` does: the step is still marked failed internally
(`steps.flaky.outcome == 'failure'`), the log shows an orange warning, but the
**job and workflow stay green** — so an optional/flaky check cannot block a merge.

**WHY it matters for DevOps:** Conditionals stop waste — docs-only pushes skip Docker builds, deploys run only on `master`, and flaky optional scanners warn instead of blocking every merge.

#### Task 5: Putting It Together

No `needs:` means parallel. `needs: [lint, test]` is the join gate.

![master-only step executed, `continue-on-error` warning, and the handled failure step. On a pull request, `push-only-job` is skipped by `if…](images/logs-conditionals.png)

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

![the actual `multi-job.yml` and `smart-pipeline.yml` with their `needs:` blocks highlighted.](images/workflow-yaml-needs.png)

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

**Code for this day:** [`conditionals.yml`](code/conditionals.yml), [`env-vars.yml`](code/env-vars.yml), [`job-outputs.yml`](code/job-outputs.yml), [`multi-job.yml`](code/multi-job.yml), [`smart-pipeline.yml`](code/smart-pipeline.yml)


---


<a id="day-44-secrets-artifacts-running-real-tests-in-ci"></a>
