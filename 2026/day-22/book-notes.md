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
