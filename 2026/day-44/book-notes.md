## Day 44 — Secrets, Artifacts & Running Real Tests in CI

**Task**

- **Task 1 — GitHub Secrets:** Settings → Secrets and Variables → Actions → create `MY_SECRET_MESSAGE`; workflow prints `The secret is set: true` (never the value); try printing `${{ secrets.MY_SECRET_MESSAGE }}` directly and observe masking; explain why secrets must never be printed.
- **Task 2 — Secrets as Environment Variables:** Pass a secret as step `env:` and use it without hardcoding; add `DOCKER_USERNAME` and `DOCKER_TOKEN` secrets (needed on Day 45).
- **Task 3 — Upload Artifacts:** Generate a file (test report/log), upload via `actions/upload-artifact`, download it from the Actions tab; verify visibility.
- **Task 4 — Download Artifacts Between Jobs:** Job 1 generates + uploads; Job 2 downloads + prints contents; explain when artifacts are used in real pipelines.
- **Task 5 — Run Real Tests in CI:** Add an earlier-days script to the repo; workflow checks out code, installs deps, runs the script, fails on non-zero exit; intentionally break it (red), fix it (green).
- **Task 6 — Caching:** Add `actions/cache` to a dependency-install workflow; run twice, note the time difference; explain what is cached and where.
- **Documentation deliverable:** `day-44-secrets-artifacts.md` with artifact-download + passing-test screenshots and secrets-management learnings.

![`Secrets Basics` run #1, manually triggered, `read-secret` green.](images/actions-secrets-green.png)

*Figure 44.1 — `Secrets Basics` run #1, manually triggered, `read-secret` green.*

### Solution

#### Task 1: GitHub Secrets

**Concept:** Secrets are encrypted at rest, injected at runtime, and *masked* (`***`) in logs. Masking is a safety net, not a guarantee — encoded exfiltration (`base64`, split output) can bypass it, so workflows must avoid echoing secrets at all.

**WHY it matters for DevOps:** Logs live forever on GitHub servers, get copy-pasted into tickets, and are visible to every repo reader. One printed token = rotate-everywhere incident.

Create the secret (UI or CLI):

`secrets.yml` pattern:

Actual logs from run #1 (`7d2b023`):

GitHub replaces the secret with `***` wherever it appears. Still: the second step is a *demo of masking only* — delete it from real pipelines and assert presence/length instead of printing.

![`MY_SECRET_MESSAGE: ***` in the env block, `echo "***"`, and `***` output.](images/logs-masked-secret.png)

*Figure 44.2 — `MY_SECRET_MESSAGE: ***` in the env block, `echo "***"`, and `***` output.*

#### Task 2: Use Secrets as Environment Variables

Pass secrets via `env:`, never inline in `run:` (quoting breaks on special characters like `$`, `!`, newlines):

Setup for Day 45:

Expected output (example — your values will differ):

The length is safe to print because it reveals nothing usable — the characters
never reach the log (masking turns any accidental echo into `***`).

![`Upload Artifact` run page with `test-report` (196 bytes) under Artifacts.](images/actions-artifact-download.png)

*Figure 44.3 — `Upload Artifact` run page with `test-report` (196 bytes) under Artifacts.*

`secrets-as-env.yml` in this folder follows exactly this shape. Same injection pattern will feed `docker/login-action` on Day 45 — no YAML edits needed when rotating tokens, just update the secret.

#### Task 3: Upload Artifacts

**Concept:** Runners are wiped after each job, so files must be *uploaded* to survive. Artifacts persist reports/binaries/logs on GitHub for download.

`artifacts.yml` pattern:

After the run: open the run page → scroll to **Artifacts** → download `test-report.zip`
(my run shows `test-report`, 196 bytes). The real file inside:

![`gh run download ... -n test-report` followed by the real `report.txt` contents.](images/logs-artifact-report.png)

*Figure 44.4 — `gh run download ... -n test-report` followed by the real `report.txt` contents.*

**WHY it matters for DevOps:** Test reports, coverage HTML, SBOMs, and release binaries must outlive the 10-minute VM that produced them — artifacts are that handoff to humans and later stages.

#### Task 4: Download Artifacts Between Jobs

Jobs run on *different* VMs with isolated filesystems — `needs:` orders them but shares nothing. Artifacts are the bridge.

![consumer job downloads `my-data` and prints `hello from job 1`.](images/logs-artifact-between-jobs.png)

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

![`Run Tests` #4 (`fix: back to green`) green on the good script.](images/actions-tests-green.png)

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

![run history: green, extra green break attempt, red `break: prove red (exit 1)`, then green fix.](images/actions-tests-red.png)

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

![`Cache Demo` run #2: `Cache hit for: Linux-pip-...`, `Cache restored successfully`, 1s install.](images/logs-cache-hit.png)

*Figure 44.8 — `Cache Demo` run #2: `Cache hit for: Linux-pip-...`, `Cache restored successfully`, 1s install.*

### Troubleshooting / Gotchas

- **Secret empty in workflow:** cause — created under an *environment* scope or typo'd name. Fix — use repo-level Secrets, match `${{ secrets.EXACT_NAME }}` case-sensitively, re-run (not re-try logs).
- **`Permission denied` running `./github.sh`:** cause — forgot `chmod +x` (git on Windows often drops the bit). Fix — `chmod +x github.sh && git update-index --chmod=+x github.sh`, commit.
- **Artifact missing in job 2:** cause — consumer lacks `needs: producer` so it races ahead of upload. Fix — add `needs:`, match `name:` exactly (`my-data`).
- **Secret with `$`/`!` breaks the script:** cause — inline interpolation mangles special chars. Fix — always route through `env:` and quote (`"$TOKEN"`).
- **Cache never hits:** cause — key hashes a file rewritten every run (regenerated lockfile/timestamp). Fix — hash a stable manifest (`requirements.txt`), use `restore-keys` fallback.
- **Workflow file ignored by GitHub:** cause — placed outside `.github/workflows/`. Fix — only that directory is scanned; move + push to your default branch (`master` here).
- **Artifact download empty/404 via `gh run download`:** cause — wrong run ID or artifact name. Fix — `gh run list`, then `gh run download <id> -n <exact-name>`.

**Code for this day:** [`artifacts-between-jobs.yml`](code/artifacts-between-jobs.yml), [`artifacts.yml`](code/artifacts.yml), [`cache.yml`](code/cache.yml), [`github.sh`](code/github.sh), [`run-tests.yml`](code/run-tests.yml), [`secrets-as-env.yml`](code/secrets-as-env.yml), [`secrets.yml`](code/secrets.yml)


---


<a id="day-45-docker-build-push-in-github-actions"></a>
