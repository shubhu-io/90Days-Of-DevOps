## Day 25 — Git Reset vs Revert & Branching Strategies

**Task**

- Task 1 — Git Reset Hands-On: commits A/B/C then `--soft` / `--mixed` / `--hard` back one commit; answer mode differences, which is destructive, when each, reset on pushed commits?
- Task 2 — Git Revert Hands-On: commits X/Y/Z, revert middle commit Y; answer reset vs revert, why revert is safer, when each
- Task 3 — Reset vs Revert Summary: comparison table (what it does / removes history? / safe for shared? / when to use)
- Task 4 — Branching Strategies: GitFlow, GitHub Flow, Trunk-Based Development — each with description, text diagram, usage, pros/cons; answer startup vs large-team vs open-source picks
- Task 5 — Git Commands Reference Update: consolidate Days 22–25 (Setup, Workflow, Branching, Remote, Merging/Rebasing, Stash/Cherry-pick, Reset/Revert)

![Reset modes](images/reset-modes.png)

*Figure 25.1 — Reset modes*

### Solution

#### Task 1: Git Reset — Hands-On

WHY it matters for DevOps: cleaning local history before a PR (squash WIP commits, drop debug lines) uses reset. Doing it on shared `main` breaks everyone's clones — so the rule set below.

Expected output (example — your values will differ):

Three modes, same starting point — observe index vs worktree:

| Mode | HEAD moves? | Index (staged)? | Worktree (files)? | Changes survive? |
|------|-------------|-----------------|-------------------|------------------|
| `--soft HEAD~1` | Yes, back 1 | Kept staged | Untouched | Yes, staged |
| `--mixed HEAD~1` (default) | Yes, back 1 | Unstaged | Untouched | Yes, unstaged |
| `--hard HEAD~1` | Yes, back 1 | Reset to target | Reset to target | No — discarded |

Recovery after a bad reset:

Illustrative reflog:

Answers:

- `--soft` — moves HEAD back; changes stay **staged**. Use to squash/reword the last commit without re-adding files.
- `--mixed` — default. Moves HEAD back; changes become **unstaged** but files remain. Use to redo a commit while re-choosing what to stage.
- `--hard` — moves HEAD back and **discards** index + worktree changes. Destructive — use only to truly throw work away.
- Destructive mode: `--hard` (loses uncommitted work; recoverable only via `reflog` before GC).
- Reset on pushed commits? **No** on shared branches — it rewrites public history, forcing divergent pulls and `--force`. Use `git revert` instead; coordinate a force-push only on a private throwaway branch.

#### Task 2: Git Revert — Hands-On

Expected output (example — your values will differ):

Reverting a merge commit needs a mainline parent:

Answers:

- `git revert` creates a **new commit that undoes** a previous commit; the original stays. `git reset` **removes** commits from the branch.
- Revert is safer for shared branches because history only grows — no force-push, no orphaned clones.
- Use **reset** for local/unpushed cleanup; **revert** for anything already pushed/shared, especially `main`.

![Hard reset and reflog](images/hard-reset-reflog.png)

*Figure 25.2 — Hard reset and reflog*

#### Task 3: Reset vs Revert — Summary

|  | `git reset` | `git revert` |
|---|---|---|
| What it does | Moves HEAD (branch pointer) back to an earlier commit | Creates a new commit that undoes a previous commit |
| Removes commit from history? | Yes (from the branch; reflog keeps it temporarily) | No (original stays, new "undo" commit added) |
| Safe for shared/pushed branches? | No — rewrites history, needs force-push | Yes — history only grows |
| Destroys work? | `--hard` destroys uncommitted work | Never destroys; always additive |
| When to use | Local cleanup of unpushed commits | Undoing shipped commits on shared branches |
| Recovery | `git reflog` + reset back to old hash | Revert the revert (`git revert <revert-hash>`) |

##### Deep dive: reset cookbook + decision tree

WHY it matters for DevOps: release branches must only grow (revert). Feature branches pre-PR may be reset for clean review. Branch type decides the tool.

#### Task 4: Branching Strategies

WHY it matters for DevOps: the strategy picks CI shape (how many deploy lines), release cadence, and on-call rollback paths. Small teams drown in GitFlow ceremony; regulated releases can't survive on trunk-only.

**1. GitFlow** — `main` (production) + `develop` (integration) + `feature/*` (from `develop`) + `release/*` (freeze cut from `develop`) + `hotfix/*` (from `main`, merged back to both `main` and `develop`).

![Reflog recovery](images/reflog-recovery.png)

*Figure 25.3 — Reflog recovery*

- Used by: versioned desktop/mobile/enterprise apps with scheduled releases (classic example: Magento, older Git-versioned products).
- Pros: structured; supports multiple release lines; clear branch roles; release freeze point for QA.
- Cons: complex; slow integration (long-lived `develop`); merge-heavy; poor fit for continuous deployment.

**2. GitHub Flow** — one long-lived `main` (always deployable) + short-lived `feature/*` branches via pull requests; merge to `main` = deploy (often with CI + required reviews).

- Used by: GitHub itself, most web/SaaS startups on continuous deployment.
- Pros: simple; fast; fewer conflicts; natural PR review + CI gate per change.
- Cons: single release line — no built-in old-version hotfix lanes; demands strong automated tests/CI and feature flags for big work.

![Revert lab history](images/revert-lab-history.png)

*Figure 25.4 — Revert lab history*

**3. Trunk-Based Development** — everyone commits to `main` (trunk) at least daily; branches live hours to ~2 days max, merge behind CI with feature flags hiding incomplete work.

- Used by: Google, Meta, high-velocity SaaS/Kubernetes-adjacent teams.
- Pros: smallest merges; forces frequent integration; enables true CD; scales to many engineers on one line.
- Cons: needs mature CI/CD + feature flags; strict discipline; large features must hide behind flags or split.

Strategy picks:

| Team | Recommendation | Why |
|------|----------------|-----|
| Startup shipping fast (5 devs, weekly) | **GitHub Flow** (Trunk-Based once CI matures) | Minimal ceremony, PR + CI per change, deploys on merge |
| Large team, scheduled releases | **GitFlow** | Release branches give QA a freeze point; hotfix lanes for prod |
| Favorite OSS example | Kubernetes: trunk-based (`main` + `release-x.y` cut branches); React: `main` + per-major release branches (GitHub-Flow-like) | Check any repo's Branches page + `CONTRIBUTING.md` to confirm |

#### Task 5: Git Commands Reference Update

`git-commands.md` in this folder now includes the Reset & Revert section covering Days 22–25 (Setup, Workflow, Branching, Merging/Rebasing, Stash/Cherry-pick, Remotes, Viewing, Reset/Revert).

![Reset and revert walkthrough](images/reset-revert-reflog.png)

*Figure 25.5 — Reset and revert walkthrough*

### Verification

- After `--soft`, `git status` shows changes as staged; after `--mixed` as unstaged; after `--hard` clean + file gone
- `git reflog` still lists the pre-reset hash — recovery path proven
- After `git revert <hashY>`, `git log --oneline` shows Y AND a `Revert "Y"` commit
- `nano f.txt` confirms only Y's line undone, X/Z intact
- Reset vs revert table filled (all 4 rows)
- All 3 strategies have description + text diagram + usage + pros/cons
- Startup / large-team / OSS picks answered with reasons
- `git-commands.md` contains Reset & Revert table and is committed

### Key Learnings

- Reset moves the branch pointer; revert appends a corrective commit.
- Only `--hard` destroys uncommitted work; `--soft`/`--mixed` preserve it differently.
- Never rewrite shared history — revert instead of resetting pushed commits.
- `git reflog` is the undo button for bad resets (act before GC prunes it).
- GitFlow = scheduled releases; GitHub Flow = continuous deployment; Trunk-Based = daily-to-trunk CD.
- Interactive cleanup (`reset --soft` + re-commit) tidies local PRs without new tools.
- Strategy choice is a deployment choice, not just a Git preference.

### Troubleshooting / Gotchas

- `git revert` on a merge says "is a merge but no -m option given" — cause: merge has 2 parents; fix: `git revert -m 1 <hash>` (keep mainline).
- Lost commit after `--hard`, can't find hash — cause: didn't check reflog; fix: `git reflog`, copy `HEAD@{n}` hash, `git reset --hard <hash>`.
- Revert conflicted — cause: later commits touched the same lines; fix: resolve markers, `git add`, `git revert --continue` (or `--abort`).
- Force-pushed after reset, teammates broken — cause: rewrote public history; fix: coordinate, they rebase/reset to new tip; avoid on shared branches entirely.
- `--soft` vs `--mixed` confusion — cause: both keep files; fix: `git status` tells truth (staged = soft, unstaged = mixed).
- `git reset --hard` didn't delete untracked files — cause: reset only tracks tracked paths; fix: `git clean -fd` (dry-run `-n` first) for untracked cleanup.
- Reverting a revert to redo the change — cause: over-correction; fix: `git revert <revert-hash>` reapplies original (valid workflow, not an error).

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`git-commands.md`](../day-25/git-commands.md)


---


<a id="day-26-github-cli-manage-github-from-your-terminal"></a>
