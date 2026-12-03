## Day 23 — Git Branching & Working with GitHub

**Task**

- Task 1 — Understanding Branches: what is a branch, why not commit to `main`, what is `HEAD`, what happens to files on switch
- Task 2 — Branching Commands Hands-On: list branches, create `feature-1`, switch, single-command create+switch `feature-2`, `git switch` vs `checkout`, branch-only commit absent on `main`, delete a branch, update `git-commands.md`
- Task 3 — Push to GitHub: new empty GitHub repo (no README), connect `origin`, push `main` + `feature-1`, verify both visible, answer `origin` vs `upstream`
- Task 4 — Pull from GitHub: edit a file on GitHub web, pull locally, answer `fetch` vs `pull`
- Task 5 — Clone vs Fork: clone a public repo, fork + clone fork, answer clone vs fork / when each / fork sync via `upstream`

![`git symbolic-ref HEAD` resolves to refs/heads/master, then `git checkout --detach HEAD~1` moves HEAD onto commit 7fc55f0](images/15-symbolic-ref-and-detach.png)

*Figure 23.1 — `git symbolic-ref HEAD` resolves to refs/heads/master, then `git checkout --detach HEAD~1` moves HEAD onto commit 7fc55f0*

### Solution

#### Task 1: Understanding Branches

WHY it matters for DevOps: branches are how CI tests changes safely. `main` stays deployable; every PR is a branch that CI builds, tests, and gates before merge.

1. **What is a branch in Git?** — A lightweight movable pointer to a specific commit (a 41-byte ref file under `.git/refs/heads/`). Creating a branch copies no files; it just labels a commit you can advance independently.
2. **Why branches instead of committing to `main`?** — `main` should stay stable/deployable. Branches isolate features, fixes, and experiments so parallel work doesn't break releases, and each unit can be reviewed (PR), tested (CI), and reverted independently.
3. **What is `HEAD`?** — A symbolic reference to your current branch (e.g. `ref: refs/heads/main`, see `.git/HEAD`). New commits advance whichever branch `HEAD` points to. "Detached HEAD" means `HEAD` points directly at a commit hash instead of a branch — commits there are orphaned unless you create a branch.
4. **What happens to files when you switch branches?** — Git rewrites the working directory + index to match the target tip commit. Files unique to the old branch disappear from disk (still safe in history); uncommitted changes that conflict with the switch block it until you commit, stash, or discard.

![Recovering from detached HEAD: `git switch main` fails because this repo uses master, and `git switch master` restores the branch pointer](images/16-detached-head-recover-master.png)

*Figure 23.2 — Recovering from detached HEAD: `git switch main` fails because this repo uses master, and `git switch master` restores the branch pointer*

![Creating feature-1, switching to it, then creating and switching to feature-2 with `git switch -c`](images/17-branch-create-and-switch.png)

*Figure 23.3 — Creating feature-1, switching to it, then creating and switching to feature-2 with `git switch -c`*

Expected output (example — your values will differ):

| Concept | One-liner |
|---------|-----------|
| Branch | Named pointer to a commit |
| `HEAD` | "You are here" pointer (current branch or detached commit) |
| `main` | Conventional stable branch CI deploys from |
| Detached HEAD | Checked-out commit with no branch — don’t commit here casually |

![`git branch` and `git branch -a` show only master before feature-1 is created](images/18-branch-list-before-create.png)

*Figure 23.4 — `git branch` and `git branch -a` show only master before feature-1 is created*

![`git switch` and `git checkout` used side by side; `git checkout main` fails because the branch is master](images/19-switch-vs-checkout.png)

*Figure 23.5 — `git switch` and `git checkout` used side by side; `git checkout main` fails because the branch is master*

#### Task 2: Branching Commands — Hands-On

`git switch` vs `git checkout`:

| Command | Scope | Notes |
|---------|-------|-------|
| `git switch <branch>` | Branches only — unambiguous, safe | Prefer for navigation (Git ≥ 2.23) |
| `git checkout <branch>` | Branches + files + detached HEAD | Older all-in-one; `checkout -- <file>` restores files (now `git restore`) |
| `git switch -c <new>` | Create + switch | Equivalent to `checkout -b <new>` |

![Committing feature.txt on feature-1 (9efdd85) after switching branches](images/20-feature-commit.png)

*Figure 23.6 — Committing feature.txt on feature-1 (9efdd85) after switching branches*

![The commit exists on feature-1; the `git log --online` attempts fail because the flag is misspelled (`--oneline` is correct)](images/21-feature-branch-log-typo.png)

*Figure 23.7 — The commit exists on feature-1; the `git log --online` attempts fail because the flag is misspelled (`--oneline` is correct)*

Make a commit on `feature-1` and verify isolation:

Expected output (example — your values will differ):

Delete a branch you no longer need:

Add all branching commands to `git-commands.md` under a `## Branching` table, then commit:

![`git checkout main` fails, `git checkout master` works, and the feature commit is made while on feature-1](images/22-checkout-feature-commit.png)

*Figure 23.8 — `git checkout main` fails, `git checkout master` works, and the feature commit is made while on feature-1*

![Adding origin, verifying it with `git remote -v`, then pushing master](images/30-remote-add-origin.png)

*Figure 23.9 — Adding origin, verifying it with `git remote -v`, then pushing master*

#### Task 3: Push to GitHub

WHY it matters for DevOps: local history is invisible to CI/teammates. Pushing to a remote is what triggers pipelines, reviews, and deploys.

![First push of master to GitHub creates the remote branch; `git branch` lists feature-1, feature-2 and master](images/31-push-master-to-origin.png)

*Figure 23.10 — First push of master to GitHub creates the remote branch; `git branch` lists feature-1, feature-2 and master*

![Pushing feature-1 with `-u` sets its upstream and prints the "Create a pull request" link](images/32-push-feature-1.png)

*Figure 23.11 — Pushing feature-1 with `-u` sets its upstream and prints the "Create a pull request" link*

Expected output (example — your values will differ):

**`origin` vs `upstream`** — both are just remote nicknames. Convention: `origin` = the remote you cloned/push to by default (usually your fork or your own repo); `upstream` = a second remote pointing at the ORIGINAL project you forked from (read-only sync source). Verify with `git remote -v`; rename freely with `git remote rename`.

![`git branch -r` and `git log --all --oneline --graph` prove feature-1's commit is isolated from master/origin/master](images/25-push-branches-and-graph.png)

*Figure 23.12 — `git branch -r` and `git log --all --oneline --graph` prove feature-1's commit is isolated from master/origin/master*

![Repeated `git log --online` failures: the flag is `--oneline`; `git remote -v` is still empty at this point](images/23-online-typo-and-remote-empty.png)

*Figure 23.13 — Repeated `git log --online` failures: the flag is `--oneline`; `git remote -v` is still empty at this point*

| Remote | Points to | Typical use |
|--------|-----------|-------------|
| `origin` | Your copy (fork or own repo) | `git push origin feature-x`, open PRs from here |
| `upstream` | Original project repo | `git fetch upstream` to sync your fork |

![The same `--online` typo, plus the wrong `git remote -v <url>` form printing the remote usage text](images/24-remote-usage-and-log-typo.png)

*Figure 23.14 — The same `--online` typo, plus the wrong `git remote -v <url>` form printing the remote usage text*

![`git switch main` fails, then both pushes fail because origin does not exist yet](images/26-missing-origin-push-fails.png)

*Figure 23.15 — `git switch main` fails, then both pushes fail because origin does not exist yet*

#### Task 4: Pull from GitHub

Edit a file on GitHub web (repo → file → pencil icon → Commit changes), then bring it down both ways so you feel the difference:

![`git remote add <url>` without a remote name prints usage, and `git switch main` still fails](images/27-remote-add-usage-error.png)

*Figure 23.16 — `git remote add <url>` without a remote name prints usage, and `git switch main` still fails*

![`git help fetch` followed by the same missing-name error for `git remote add`](images/28-remote-add-missing-name.png)

*Figure 23.17 — `git help fetch` followed by the same missing-name error for `git remote add`*

**`git fetch` vs `git pull`**:

| Command | What it does | Working branch touched? |
|---------|--------------|--------------------------|
| `git fetch origin` | Updates remote-tracking refs only (`origin/main`) | No — safe to inspect first |
| `git pull` | `fetch` + auto-merge `origin/<branch>` into current | Yes — may create merge commit/conflict |

![`git remote -v` is empty; the wrong `git remote -v <url>` form and the missing-name error both print usage](images/29-remote-v-before-add.png)

*Figure 23.18 — `git remote -v` is empty; the wrong `git remote -v <url>` form and the missing-name error both print usage*

WHY it matters for DevOps: `fetch` first in scripts/CI lets you diff before merging; blind `pull` inside automation can inject unreviewed conflicts.

![`git init` in /d/temp/github; `ls -la .git` shows HEAD/config/objects/refs before git-commands.md exists](images/01-git-init-and-repo-layout.png)

*Figure 23.19 — `git init` in /d/temp/github; `ls -la .git` shows HEAD/config/objects/refs before git-commands.md exists*

![`git-commands.md` created with a heredoc, staged, and shown as a new file in `git status`](images/02-create-git-commands-file.png)

*Figure 23.20 — `git-commands.md` created with a heredoc, staged, and shown as a new file in `git status`*

#### Task 5: Clone vs Fork

| Action | Where it happens | Result |
|--------|------------------|--------|
| Clone | Local disk | Download + `.git/` history you can commit in (push only if you have rights) |
| Fork | GitHub servers | Server-side copy under YOUR account you can push branches/PRs from |
- **Clone vs fork** — clone downloads to your machine; fork creates your own GitHub-side copy of someone else's repo (needed when you lack write access to the original).
- **When clone vs fork** — clone when you own the repo or just need the code; fork when contributing to a project you don't own (then open PRs fork → original).
- **Keeping a fork in sync** — `git fetch upstream` → merge/rebase `upstream/main` into your `main` → `git push origin main` (or GitHub's "Sync fork" button).

![`git diff --cached` shows the four-line Git Commands Reference skeleton](images/03-stage-and-diff-cached.png)

*Figure 23.21 — `git diff --cached` shows the four-line Git Commands Reference skeleton*

![Root commit 7fc55f0 created; `git log --oneline` and a clean `git status`](images/04-initial-commit.png)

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

![An empty commit attempt, then "more tips" appended and committed as 2a9069a "Add blame and show examples"](images/05-second-commit.png)

*Figure 23.23 — An empty commit attempt, then "more tips" appended and committed as 2a9069a "Add blame and show examples"*

![Commit history with `--graph --all`, plus `git show HEAD --stat`](images/06-commit-history-graph.png)

*Figure 23.24 — Commit history with `--graph --all`, plus `git show HEAD --stat`*

WHY it matters for DevOps: stale forks open PRs against ancient bases — CI fails on conflicts that a 30-second sync would have prevented.

![The add → status → diff --cached → commit flow for the initial reference file](images/07-add-status-commit-flow.png)

*Figure 23.25 — The add → status → diff --cached → commit flow for the initial reference file*

![`git log --oneline --graph --all`, `git show HEAD --stat` and `git show HEAD --name-only --format=...`](images/08-log-show-config.png)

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

![The same history plus `git config --list --show-origin`, including the user.name/user.email source files](images/09-show-head-and-config-origin.png)

*Figure 23.27 — The same history plus `git config --list --show-origin`, including the user.name/user.email source files*

![`git show HEAD --name-only --format="%H %an %ae %ad %s"` followed by the full config list](images/10-show-head-name-only.png)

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

![Third line appended to notes.md and committed as 7a2d7e; `git show --stat` and `git log -p -1` confirm the diff](images/11-notes-third-line.png)

*Figure 23.29 — Third line appended to notes.md and committed as 7a2d7e; `git show --stat` and `git log -p -1` confirm the diff*

![notes.md commit history: 56e6110, 2918fcc, 7a2d7e, with the commit diffs](images/12-notes-commit-history.png)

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

![Detached HEAD at 7fc55f0; `git switch main` fails, `git switch master` recovers, then notes.md commits continue](images/13-detached-head-and-notes.png)

*Figure 23.31 — Detached HEAD at 7fc55f0; `git switch main` fails, `git switch master` recovers, then notes.md commits continue*

![Inspecting `.git/HEAD` and `git symbolic-ref HEAD`, detaching at HEAD~1, then recovering to master](images/14-head-file-and-detach.png)

*Figure 23.32 — Inspecting `.git/HEAD` and `git symbolic-ref HEAD`, detaching at HEAD~1, then recovering to master*

#### Actual errors captured during this run

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`git-commands.md`](../day-23/git-commands.md)


---


<a id="day-24-advanced-git-merge-rebase-stash-cherry-pick"></a>
