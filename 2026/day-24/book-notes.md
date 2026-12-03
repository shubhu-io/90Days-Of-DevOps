## Day 24 — Advanced Git: Merge, Rebase, Stash & Cherry Pick

**Task**

- Task 1 — Git Merge Hands-On: `feature-login` fast-forward merge, `feature-signup` divergent merge commit, intentional same-line conflict; answer fast-forward vs merge commit vs conflict
- Task 2 — Git Rebase Hands-On: `feature-dashboard` with 2–3 commits rebased onto moved `master`; compare `--graph` vs merge; answer what rebase does, history difference, never-rebase-shared rule, rebase vs merge
- Task 3 — Squash vs Merge Commit: `feature-profile` (4–5 tiny commits) via `--squash` vs `feature-settings` regular merge; answer what squash does, when each, trade-off
- Task 4 — Git Stash Hands-On: uncommitted work blocks switch, `stash`/`pop`/`apply`/list/specific-stash; answer `pop` vs `apply` + real-world uses
- Task 5 — Cherry Picking: 3-commit `feature-hotfix`, pick only 2nd commit onto `master`; answer what/why/risks

![Fast-forward merge](images/ff-merge.png)

*Figure 24.1 — Fast-forward merge*

### Solution

#### Task 1: Git Merge — Hands-On

WHY it matters for DevOps: merges are what CI gates. Understanding fast-forward vs merge commit decides whether `master` stays linear (easy bisect) or records true parallelism (auditable).

Fast-forward case (`master` hasn't moved):

Expected output (example — your values will differ):

Divergent case (`master` moves too → merge commit):

Illustrative merge-commit graph:

Force a merge commit even when fast-forward is possible (keeps feature context):

Intentional conflict (same line, both branches):

Illustrative conflict markers:

Answers:

- **Fast-forward merge** — when `master` has no new commits since the branch forked, Git just slides the `master` pointer forward. No merge commit, no conflict possible, linear history.
- **When a merge commit** — when both sides advanced since the merge-base, Git creates a 2-parent merge commit joining the histories.
- **Merge conflict** — both sides changed the same lines (or one deleted what the other edited). Git halts with markers; human picks the result, stages, commits.
| Situation | Git does |
|-----------|----------|
| Branch ahead, target still | Fast-forward (pointer move) |
| Both ahead (diverged) | Merge commit (or conflict → manual resolve) |
| Same lines both edited | Conflict with `<<<<<<<` / `=======` / `>>>>>>>` |

![Merge commit](images/merge-commit.png)

*Figure 24.2 — Merge commit*

#### Task 2: Git Rebase — Hands-On

Rebase vs merge history shape:

| Integration | Graph shape | Hashes |
|-------------|-------------|--------|
| Merge | Fork + join, extra merge commit | Original commits keep hashes |
| Rebase | Single straight line | Replayed commits get NEW hashes |

Answers:

- **What rebase does** — replays your feature commits one-by-one onto the new `master` tip. Old branch commits are abandoned; new commits with identical diffs but different parents/hashes are created.
- **History vs merge** — rebase linearizes (as if the feature started after `master`'s new commit); merge preserves true branching with a join commit.
- **Never rebase pushed/shared commits** — rewriting hashes orphans everyone else's clones (duplicates, divergent pulls, forced pushes). Rebase only private, unpushed work.
- **Rebase vs merge** — rebase to clean up LOCAL history before opening a PR; merge to integrate SHARED branches where truthful topology matters.

#### Task 3: Squash Commit vs Merge Commit

WHY it matters for DevOps: `master` readability gates `git bisect`, release notes, and rollbacks. Squash keeps it tidy; full history keeps it debuggable.

![Rebased linear history](images/rebase-linear.png)

*Figure 24.3 — Rebased linear history*

Regular merge for comparison:

Answers:

- **Squash merging** — collapses all branch commits into a single new commit on the target. Branch history stays on the branch; target gets one clean entry.
- **When squash vs regular** — squash noisy WIP branches (typo/format churn) for a clean `master`; regular merge when each commit is meaningful, bisectable, or must stay attributable.
- **Trade-off** — squashing loses granularity on `master` (no per-step blame/bisect there) and the squashed commit is unlinked from the branch (deleting the branch loses the detailed trail unless the PR preserves it).
| Merge type | `master` gets | Best for |
|------------|-------------|----------|
| `--squash` | 1 commit, no merge commit | Noisy feature → tidy master |
| Default / `--no-ff` | All commits + merge commit | Meaningful steps, audit trail |

#### Task 4: Git Stash — Hands-On

WHY it matters for DevOps: urgent hotfix lands while your feature is half-done. Stash lets you park work, switch, fix, return — without junk commits.

![Squash merge](images/squash-merge.png)

*Figure 24.4 — Squash merge*

Expected output (example — your values will differ):

Multiple stashes with messages (recommended):

Answers:

- **`pop` vs `apply`** — both restore stashed changes; `pop` also deletes the stash entry, `apply` keeps it. Use `pop` normally; `apply` when the same snapshot must be reused (e.g. two branches).
- **Real-world use** — hotfix context-switch, `git pull` on a dirty tree, cleaning the tree before rebase, parking experiments.
| Stash command | Keeps entry? |
|---------------|--------------|
| `git stash pop` | No (apply + drop) |
| `git stash apply` | Yes |
| `git stash drop` | Deletes without applying |

#### Task 5: Cherry Picking

WHY it matters for DevOps: backport one fix to a release branch without dragging the whole feature line with it.

![Stash list](images/stash-list.png)

*Figure 24.5 — Stash list*

Answers:

- **What cherry-pick does** — copies ONE commit by hash onto the current branch as a new commit (new hash, same diff/author by default).
- **Real-project use** — hotfix backports (`master` → `release-1.2`), lifting a single fix from a stalled PR, replaying a commit onto a fresh branch.
- **What can go wrong** — conflicts when surrounding code differs; duplicate commits (old + copy) that later merge awkwardly; chains of dependent commits picked piecemeal break. Mitigate with `git cherry-pick -x` (records source hash in message) or merge the branch instead.

### Verification

- Fast-forward observed: straight-line graph, no merge commit after `feature-login`
- Merge commit observed: fork + join graph after divergent `feature-signup`
- Intentional conflict created, markers resolved, committed (or `--abort` path tried)
- Rebased `feature-dashboard` shows linear history vs pre-rebase fork
- Squash merge added exactly 1 commit to `master`; regular merge preserved commits + join
- `git stash list` showed entries mid-task, empty after `pop`; `apply` vs `pop` difference stated
- `git log master` contains only the cherry-picked hotfix commit (new hash), not its siblings
- `git-commands.md` updated with merge/rebase/stash/cherry-pick tables

### Key Learnings

- Fast-forward = pointer slide (no divergence); merge commit = 2-parent join (diverged).
- Conflict markers delimit both versions — resolve, stage, commit; `--abort` is always available.
- Rebase replays commits with new hashes into a line; merge preserves true topology.
- Never rebase pushed/shared history — it orphans collaborators' clones.
- Squash tidies `master` at the cost of granular bisect/blame there.
- Stash is a scratch stack: `pop` consumes, `apply` reuses, messages prevent mix-ups.
- Cherry-pick copies one commit (new hash) — ideal for backports, fragile for chains.
- `--graph --all` is the lens for reasoning about all four techniques.

![Cherry-picked commit](images/cherry-pick-log.png)

*Figure 24.6 — Cherry-picked commit*

### Troubleshooting / Gotchas

- Committed conflict markers (`<<<<<<<`) — cause: staged without cleaning markers; fix: `grep -rn '<<<<<<<' .` then edit, `git add`, continue.
- Stuck mid-rebase with no idea — cause: conflict paused the replay; fix: resolve, `git add`, `git rebase --continue`, or `git rebase --abort` to bail.
- Rebased a pushed branch, teammates broken — cause: rewrote shared hashes; fix: coordinate, they `git fetch && git reset --hard origin/branch`; prefer `--force-with-lease` over `--force` if you must push.
- `git stash pop` conflicted — cause: stashed context no longer applies cleanly; fix: resolve like a merge, `git add`, then `git stash drop` manually (pop didn't drop on conflict).
- Squash-merged branch still shows "ahead" — cause: squash creates an UNLINKED commit; fix: expected — delete the branch after verifying `master` has the content.
- `cherry-pick` says empty commit — cause: change already present on target; fix: `git cherry-pick --skip` or `--allow-empty` if intentional.
- Lost a branch after merge/delete — cause: deleted ref; fix: `git reflog`, find hash, `git switch -c recovered <hash>`.

**Code for this day:** none — notes, planning or terminal-only practice.

**Also in this folder:** [`git-commands.md`](../day-24/git-commands.md)


---


<a id="day-25-git-reset-vs-revert-branching-strategies"></a>
