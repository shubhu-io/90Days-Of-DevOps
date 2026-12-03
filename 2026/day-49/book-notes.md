## Day 49 — DevSecOps: Security in the Pipeline

DevSecOps means the pipeline checks security on every change, not weeks later. The same
pipeline that tests and deploys now also scans the image, reviews new dependencies, and
blocks a release when it finds something serious.

![Scan failed and deploy was skipped](images/actions-scan-blocked-deploy.png)

*Figure 49.1 — Scan failed and deploy was skipped*

- **Repo:** [github-actions-capstone](https://github.com/shubhu-io/github-actions-capstone)
- **Runs:** [Actions](https://github.com/shubhu-io/github-actions-capstone/actions)
- **Trivy report from the failed run:** [`trivy-report.txt`](output/trivy-report.txt)

### Basic steps (in order)

These are the minimum changes. The full files are in [`workflows/`](code/workflows).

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

![Secure main pipeline, all four jobs green](images/actions-main-pipeline-secure.png)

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

The full report is saved in [`trivy-report.txt`](output/trivy-report.txt).

**Workflow:** [`workflows/main-pipeline.yml`](code/workflows/main-pipeline.yml)

---

### Task 2: Secret scanning and push protection

Both are enabled on the repo (GitHub turns them on for new public repos):

![Dependency review failed on a critical advisory](images/pr-dependency-review-failed.png)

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

**Workflow:** [`workflows/pr-pipeline.yml`](code/workflows/pr-pipeline.yml)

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

![Dependency review passed after the package was removed](images/pr-dependency-review-passed.png)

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

**Code for this day:** [`workflows/health-check.yml`](code/workflows/health-check.yml), [`workflows/main-pipeline.yml`](code/workflows/main-pipeline.yml), [`workflows/pr-pipeline.yml`](code/workflows/pr-pipeline.yml), [`workflows/reusable-build-test.yml`](code/workflows/reusable-build-test.yml), [`workflows/reusable-docker.yml`](code/workflows/reusable-docker.yml)

**Output for this day:** [`trivy-report.txt`](output/trivy-report.txt)


---


<a id="day-50-kubernetes-architecture-and-cluster-setup"></a>
