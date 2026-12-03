## Day 26 — GitHub CLI: Manage GitHub from Your Terminal

**Task**

- Task 1 — Install and Authenticate: install `gh`, `gh auth login`, verify active account, answer supported auth methods
- Task 2 — Working with Repositories: create `my-test-repo` (public + README), `gh repo clone`, `gh repo view`, `gh repo list`, `gh repo view --web`; keep it for Task 4, delete it after the PR merge
- Task 3 — Issues: use `shubhu-io/devops-notes`; confirm the `documentation` label exists, create issue #1 (title/body/label), list open issues, view it by number, comment/edit, close/reopen; answer scripting/automation uses
- Task 4 — Pull Requests: `cd my-test-repo` and branch from `main` → change → push → `gh pr create` (PR #1); list/view/checks/merge; answer merge methods + `gh` review flow
- Task 5 — GitHub Actions & Workflows Preview: list runs and workflows on `cli/cli`, view one run; answer `gh run`/`gh workflow` CI/CD uses
- Task 6 — Useful `gh` Tricks: `gh api`, `gh gist`, `gh release`, `gh alias`, `gh search repos` — try each, keep useful ones in `git-commands.md`

![gh version, login, and auth status](images/01-gh-version-auth-status.png)

*Figure 26.1 — gh version, login, and auth status*

### Solution

#### Task 1: Install and Authenticate

WHY it matters for DevOps: browser clicks don't scale. `gh` turns repos, PRs, issues, releases, and workflow runs into scriptable commands CI and cron can drive.

Expected output (this machine):

Answers — supported authentication methods:

1. **Browser / device flow** — `gh auth login` opens a browser/device code; no manual token handling (best interactive default).
2. **Personal Access Token (PAT)** — paste a classic/fine-grained token or pipe via `--with-token`; env vars `GH_TOKEN` / `GITHUB_TOKEN` pick it up unattended (standard for scripts/CI).
3. **Git credential + SSH bootstrap** — post-login `gh` can configure git credential helper (`gh auth setup-git`) and upload SSH keys, so `git push`/`pull` reuse the same auth.

| Method | Best for | Secret lives in |
|--------|----------|-----------------|
| Browser flow | Daily interactive use | System keyring |
| `GH_TOKEN` PAT | Scripts, cron, CI runners | Env var / secret store |
| SSH key via `gh` | `git@github.com:` push/pull | `~/.ssh/` + GitHub account |

![Create a repository with gh](images/02-gh-repo-create.png)

*Figure 26.2 — Create a repository with gh*

#### Task 2: Working with Repositories

Steps 1–5 (step 6, deletion, runs at the end of Task 4 because the repo is reused for the PR):

If `my-test-repo` already exists, skip `gh repo create` and start from the clone. Deleting needs the `delete_repo` scope; without it the command fails even though `repo` is granted:

![View and list repositories with gh](images/03-gh-repo-view-list.png)

*Figure 26.3 — View and list repositories with gh*

Expected output (fresh clone; on this machine the folder already existed, so `gh repo clone` printed `destination path ... already exists`):

![my-test-repo on GitHub](images/13-github-repo-page.png)

*Figure 26.4 — my-test-repo on GitHub*

| Flag | Effect |
|------|--------|
| `--public` / `--private` / `--internal` | Visibility |
| `--add-readme` | Seed with README so clone isn't empty |
| `--description` | One-line GitHub description (Day 27 hygiene) |
| `--gitignore Python` | Seed ignore template at creation |

#### Task 3: Issues

WHY it matters for DevOps: the issue tracker is the audit trail for incidents, change requests, and follow-up work. `gh issue` makes that trail scriptable — CI can open an incident on a failed deploy, cron can retire stale tickets, and nothing requires a browser tab.

![Create and list issues with gh](images/04-gh-issue-create-list.png)

*Figure 26.5 — Create and list issues with gh*

Use one long-lived notes repo for Task 3 (create it once if it does not exist):

Labels must exist before `--label` accepts them. `documentation` is a **default label** on new repos, so check first — `gh label create` fails with "already exists" if you skip this:

![Issue #1 on GitHub](images/14-github-issue-page.png)

*Figure 26.6 — Issue #1 on GitHub*

Full issue lifecycle from the terminal:

Expected output (fresh repo; on this machine issue #1 already exists, so reuse it):

The captures include two real errors: `gh issue create` before `devops-notes` existed (fixed by creating the repo first) and `view 3` / `comment 2` when only #1 exists (issue numbers are per repo).

![View issue comments and open in the browser](images/05-gh-issue-view-comments.png)

*Figure 26.7 — View issue comments and open in the browser*

`gh issue create` flags:

| Flag | Effect |
|------|--------|
| `--title` / `--body` | Issue content; use `--body-file <file>` for long markdown bodies |
| `--label` | Attach existing labels (repeatable / comma-separated) |
| `--assignee @me` | Assign yourself (or `owner`/`org/team`) |
| `--milestone` / `--project` | Attach to a milestone or Projects board |
| `--template` | Start from `.github/ISSUE_TEMPLATE/*` |
| `--web` | Open the browser form instead of passing flags |

![Close the issue, then branch, commit, and push](images/06-gh-issue-close-branch-push.png)

*Figure 26.8 — Close the issue, then branch, commit, and push*

Issue command map:

| Command | Does |
|---------|------|
| `gh issue create` | Open an issue |
| `gh issue list` | List issues (open by default; `--state all` also shows closed) |
| `gh issue view <n>` | Show one issue; `--comments`, `--web`, `--json` |
| `gh issue comment <n>` | Add a comment |
| `gh issue edit <n>` | Change title/body/labels/assignees/milestone |
| `gh issue close <n>` | Close (`--reason completed`, or `--reason "not planned"`) |
| `gh issue reopen <n>` | Reopen |
| `gh issue transfer <n> <repo>` | Move the issue to another repo |

Answer — scripting/automation uses of `gh issue`:

- **Nightly hygiene** — list one label, close each ticket from cron without pagination by hand:
- **CI incident triage** — when a deploy fails, open one issue with the run URL and logs attached:
- **Release checklist** — create one issue per release from a template file, then close it after the tag ships:
`gh issue create --title "Release v1.2.0" --body-file checklist.md --label release`.
- **SLA reporting** — `gh issue list --json number,title,createdAt,labels -q ...` feeds a dashboard/standup without scraping HTML; `--repo owner/repo` works from any directory.
- **PR ↔ issue linking** — in a repo where the PR closes an issue, put `Closes #1` in the PR body and GitHub closes it on merge; `gh issue view 1 --comments` confirms the link.

![PR create fails when the branch has no common history with main](images/07-gh-pr-create-error.png)

*Figure 26.9 — PR create fails when the branch has no common history with main*

#### Task 4: Pull Requests

Full terminal-only PR loop. The `cd` matters: `--repo` targets the API, but `git` commands act on the **current folder**. Branch from the cloned `my-test-repo`, not from `90Days-Of-DevOps`:

Expected output after recreating the branch from `main` (the first attempt failed with the unrelated-history error covered below):

![List and inspect workflow runs](images/08-gh-run-list-view.png)

*Figure 26.10 — List and inspect workflow runs*

If `gh pr create` says "No commits between main and feature-gh-notes" or the compare page shows no common ancestor, the branch was created from the wrong folder. Recreate it from `main` (this deletes only the throwaway branch):

Answers:

- `gh pr merge` methods: `--merge` (3-way merge commit, preserves all commits), `--squash` (one commit on base, tidy `main`), `--rebase` (replay commits linearly). Add `--delete-branch` to clean up, `--admin` to bypass protection (needs rights — avoid in normal flow).
- Reviewing someone else's PR entirely in terminal:
| Merge flag | `main` gets |
|------------|-------------|
| `--merge` | Merge commit + all branch commits |
| `--squash` | Single commit |
| `--rebase` | Replayed commits, no merge commit |

![List and view workflows](images/09-gh-workflow-list-view.png)

*Figure 26.11 — List and view workflows*

#### Task 5: GitHub Actions & Workflows (Preview)

Use a public repo that actually runs Actions — `devops-notes` has no workflows:

Expected output (this machine):

Answer — CI/CD uses:

- Gate deploys on tests: `gh run view $RUN_ID --exit-status` returns non-zero while tests fail — release scripts abort instead of shipping red builds.
- Debug without browser: `gh run watch` streams logs in the terminal where the engineer already works.
- ChatOps/releases: `gh workflow run "deploy.yml" --ref v1.2.0` triggers a dispatch from a release script; `enable/disable` toggles pipelines per environment.

![Show a workflow's YAML](images/10-gh-workflow-yaml.png)

*Figure 26.12 — Show a workflow's YAML*

#### Task 6: Useful `gh` Tricks

| Trick | DevOps use |
|-------|------------|
| `gh api + --jq` | Any REST endpoint becomes a script (releases, issues, checks) |
| `gh gist` | Share snippets/logs privately with teammates |
| `gh release` | Cut releases from CI after tags pass tests |
| `gh alias` | Shorten long repeated invocations |
| `gh search repos` | Discover base images/actions without leaving terminal |

![gh api and gist](images/11-gh-api-gist.png)

*Figure 26.13 — gh api and gist*

### Verification

- `gh --version` shows `2.103.3`; `gh auth status` shows `shubhu-io` with `repo`/`workflow` (and `delete_repo` after the refresh)
- `gh repo list shubhu-io` prints repos (API auth proven); `my-test-repo` is created, used for the PR, then deleted
- `gh issue list` / `gh pr list` return tables (number, title, state)
- Issue lifecycle done in `devops-notes`: `documentation` label confirmed → issue #1 created (title/body/label) → list (open/all/filtered) → view by number → comment/edit → close with reason → reopen
- PR flow in `my-test-repo`: branch from `main` → push → `gh pr create`; the first attempt hit the unrelated-history error, and the branch-recreate fix is documented above
- After the fix, `gh pr checks 1` → `gh pr merge 1 --squash --delete-branch`; `git log origin/main` shows the squashed commit and the remote branch is deleted
- `gh run list --repo cli/cli` prints run statuses; one `gh run view` inspected
- Each Task 6 trick tried once; useful ones appended to `git-commands.md`

### Key Learnings

- `gh` keeps PR/issue/release/workflows in the terminal where automation lives.
- `--repo owner/repo` targets any repo without `cd`-ing into it.
- PAT via `GH_TOKEN` is the unattended standard; browser flow is the interactive default.
- `--json` + `--jq` makes every `gh` command machine-readable for `jq`/scripts.
- `pr create --fill` derives title/body from commits — fast, consistent PRs.
- `merge --squash/--merge/--rebase` mirrors the web UI options exactly.
- `gh api` exposes the entire REST API; `run watch` + `workflow run` close the CI loop.
- Default labels (`documentation`, `bug`, ...) already exist on new repos — check `gh label list` before `gh label create`.
- `--repo` only redirects API calls; `git switch`/`git push` still use the folder you are in, so `cd` into the clone first.
- Issue/PR numbers are per repo: issue #1 in `devops-notes` does not make the first PR in `my-test-repo` #2.
- `delete_repo` is a separate scope from `repo`; refresh it before deleting a repo.
- Issue create/list/view/comment/close are plain commands — the whole lifecycle fits in cron or CI.

![gh release and alias](images/12-gh-release-alias.png)

*Figure 26.14 — gh release and alias*

### Troubleshooting / Gotchas

- `gh: command not found` after install — cause: PATH not refreshed; fix: restart terminal (Windows) or `hash -r` / new shell (Linux).
- `401 Unauthorized` / `403` on create/push — cause: token lacks scope; fix: `gh auth refresh -s repo,workflow` then retry; check `gh auth status`.
- `gh repo delete` fails with "missing delete_repo scope" — cause: `repo` does not include deletion; fix: `gh auth refresh -h github.com -s delete_repo`, then rerun with `--yes`.
- `gh repo delete` fails because the command still says `yourname/my-test-repo` — cause: placeholder copied literally; fix: `gh api user --jq '.login'` and use `shubhu-io`.
- `gh label create documentation` fails with "already exists" — cause: every new repo ships default labels; fix: skip creation or use `gh label list` first.
- `gh pr create` says "No commits between main and feature-gh-notes" / compare shows no common ancestor — cause: branch was created in the wrong folder (for example `90Days-Of-DevOps` instead of `my-test-repo`); fix: `cd my-test-repo`, recreate the branch from `main` (see Task 4), then push.
- `gh pr checks 1` prints "no checks" — cause: the fresh test repo has no CI workflows; not an error, continue to merge.
- `gh pr merge` blocked by "protected branch" — cause: required reviews/checks unmet; fix: get approvals + green CI; `--admin` only with admin rights (don't bypass casually).
- `gh run view` says run not found — cause: passed workflow NAME not numeric run ID; fix: copy ID from `gh run list` first.
- `gh gist create` shared secrets publicly — cause: forgot default is secret vs `--public` choice; fix: keep sensitive gists secret; rotate anything leaked.
- `GH_TOKEN` ignored — cause: wrong var name or expired token; fix: `echo ${#GH_TOKEN}` non-zero, re-export, `gh auth status` to confirm.
- `gh issue create --label` fails with "label not found" — cause: the repo has no such label; fix: create it once with `gh label create <name>`, then attach.
- `gh issue close 1` on an already closed issue — cause: the lifecycle was run before; fix: `gh issue reopen 1` first, then close again.
- `gh issue close` on a number from another repo — cause: `--repo` omitted, so `gh` used the current directory's repo; fix: always pass `--repo owner/repo` in scripts.
- `gh repo delete` wrong target — cause: typo in `owner/name`; fix: no undo — triple-check name, prefer archive for anything non-trivial.

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`git-commands.md`](../day-26/git-commands.md)


---


<a id="day-27-github-profile-makeover-build-your-developer-identity"></a>
