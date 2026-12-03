## Day 46 — Reusable Workflows & Composite Actions

**Task**

- **Task 1 — Understand `workflow_call`:** Research and answer: what is a reusable workflow; what is the `workflow_call` trigger; how calling differs from a regular action (`uses:`); where reusable workflow files must live.
- **Task 2 — First Reusable Workflow:** Create `.github/workflows/reusable-build.yml` with `workflow_call`, inputs `app_name` (required string) + `environment` (required, default `staging`), secret `docker_token` (required); job checks out code, prints `Building <app_name> for <environment>`, prints `Docker token is set: true` (never the value).
- **Task 3 — Caller Workflow:** Create `.github/workflows/call-build.yml` triggered on push to `main`, job `uses: ./.github/workflows/reusable-build.yml` with `app_name: "my-web-app"`, `environment: "production"`, `docker_token: ${{ secrets.DOCKER_TOKEN }}`; push and verify the caller triggers the reusable workflow with inputs printed.
- **Task 4 — Outputs:** Extend `reusable-build.yml` with `outputs.build_version`; generate `v1.0-<short-sha>` inside, expose it; caller adds a second `needs:` job that reads/prints it; verify the version propagates.
- **Task 5 — Composite Action:** Create `.github/actions/setup-and-greet/action.yml` with inputs `name`, `language` (default `en`); steps print greeting, date + runner OS, set output `greeted=true`; consume via `uses: ./.github/actions/setup-and-greet` in a workflow (`greet.yml`); verify greeting prints.
- **Task 6 — Comparison:** Fill the 6-row table (triggered by / jobs? / steps? / lives where? / secrets? / best for).
- **Documentation deliverable:** `day-46-reusable-workflows.md` with both YAMLs, composite YAML, comparison table, caller screenshot.

![Actions tab: `Call Build` #12 green, with the inlined `build` job from the reusable workflow and the `report` job that consumes its output.](images/actions-call-build-green.png)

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

![logs proving `Building my-web-app for production`, `Docker token is set: true`, and `Reusable workflow produced version: v1.0-7c42e5e`.](images/logs-inputs-outputs.png)

*Figure 46.2 — logs proving `Building my-web-app for production`, `Docker token is set: true`, and `Reusable workflow produced version: v1.0-7c42e5e`.*

Key points: `inputs.*` are caller-supplied values; `secrets.*` are caller-supplied credentials (reusable workflows cannot read repo secrets unless the caller passes them or uses `secrets: inherit`); the job-level `outputs:` bridges the step output up to the workflow interface.

Two implementation details worth calling out:

- The secret is mapped to an `env:` variable and tested with `[ -n "$DOCKER_TOKEN" ]`. Injecting `${{ secrets.docker_token }}` straight into a `run:` script is the pattern behind script-injection findings; keep the value in `env:` and reference the shell variable instead.
- `${GITHUB_SHA::7}` is the shell-native way to slice the first 7 chars — no `echo | cut` subprocess needed.

Expected standalone behaviour (example): pushing this file alone produces **no runs** — correct, it waits for a caller.

![manual composite-action run: `Hello, Shubham!`, the date, `Runner OS: Linux`, and `Greeted: true`.](images/actions-greet-green.png)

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

![`reusable-build.yml` with `workflow_call` inputs/secrets/outputs and the version step highlighted.](images/workflow-yaml-reusable.png)

*Figure 46.4 — `reusable-build.yml` with `workflow_call` inputs/secrets/outputs and the version step highlighted.*

**WHY it matters for DevOps:** Version strings, image digests, and test verdicts computed once inside the shared workflow flow to every caller — no recompute, no drift, deploy manifests reference the exact tested artifact.

#### Task 5: Create a Composite Action

Composite actions bundle *steps* (not jobs): no `runs-on`, every `run:` needs `shell:`.

`.github/actions/setup-and-greet/action.yml` (saved in this folder as `action.yml`):

![`call-build.yml` with the `uses:` call, `secrets:` block and `needs:` report job highlighted.](images/workflow-yaml-caller.png)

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

![`action.yml` with `runs.using: composite`, per-step `shell: bash`, and the `greeted` output.](images/action-yaml-composite.png)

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

**Code for this day:** [`action.yml`](code/action.yml), [`call-build.yml`](code/call-build.yml), [`greet.yml`](code/greet.yml), [`reusable-build.yml`](code/reusable-build.yml)


---


<a id="day-47-advanced-triggers-pr-events-cron-schedules-event-driven-pipelines"></a>
