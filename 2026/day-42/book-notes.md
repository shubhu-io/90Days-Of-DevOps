## Day 42 — Runners: GitHub-Hosted & Self-Hosted

**Task**

- **Task 1 — GitHub-Hosted Runners:** Create a workflow with 3 jobs on `ubuntu-latest`, `windows-latest`, `macos-latest`; each prints OS name, runner hostname, current user; watch all 3 run in parallel; define in notes what a GitHub-hosted runner is and who manages it.
- **Task 2 — Explore What's Pre-installed:** On `ubuntu-latest` print Docker, Python, Node, Git versions; look up the full pre-installed list in GitHub docs; explain why pre-installed tools matter.
- **Task 3 — Set Up a Self-Hosted Runner:** Via repo Settings → Actions → Runners → New self-hosted runner (Linux), download/configure on local machine or cloud VM, start it, verify **Idle** with green dot.
- **Task 4 — Use Your Self-Hosted Runner:** Create `.github/workflows/self-hosted.yml` with `runs-on: self-hosted`; print hostname (your machine), working directory, create a file and verify it on the machine after the run.
- **Task 5 — Labels:** Add label `my-linux-runner`, update workflow to `runs-on: [self-hosted, my-linux-runner]`, verify pickup; explain why labels are useful with multiple runners.
- **Task 6 — GitHub-Hosted vs Self-Hosted:** Fill the 5-row comparison table (who manages / cost / pre-installed tools / good for / security concern).
- **Documentation deliverable:** `day-42-runners.md` with Idle screenshot, job-on-self-hosted screenshot, and the comparison table.

![runner `online`, `busy=false`, labels `self-hosted, Linux, X64, my-linux-runner` (CLI view; the Settings page is owner-only).](images/runners-idle-green.png)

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

![`ubuntu`, `windows`, and `macos` jobs all green.](images/actions-multi-os-parallel.png)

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

![`Self-Hosted Job` green on `local-linux-runner`.](images/actions-selfhosted-green.png)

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

![real job log with the runner hostname, workspace path, and marker file.](images/logs-hostname-marker.png)

*Figure 42.4 — real job log with the runner hostname, workspace path, and marker file.*

#### Task 5: Labels

Add the label in the runner's GitHub settings (or at `./config.sh --labels` time), then target it:

GitHub routes the job only to an *idle online* runner carrying **all** listed labels. With several runners (`gpu`, `arm64`, `prod-vpc`) each job lands on the right hardware:

| Setup | `runs-on` | Picks |
|---|---|---|
| Any self-hosted | `self-hosted` | First idle self-hosted runner |
| Pinned host | `[self-hosted, my-linux-runner]` | Only your VM |
| GPU fleet | `[self-hosted, linux, gpu]` | GPU-tagged runners |

![the marker file on the runner after the job.](images/vm-marker-file.png)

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

![`ubuntu-latest` tool inventory.](images/logs-tool-versions.png)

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

**Code for this day:** [`run.sh`](code/run.sh), [`self-hosted.yml`](code/self-hosted.yml), [`svc.sh`](code/svc.sh)


---


<a id="day-43-jobs-steps-env-vars-conditionals"></a>
