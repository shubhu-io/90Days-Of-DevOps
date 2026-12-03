## Day 11 — File Ownership Challenge (chown & chgrp)

**Task**

- Read the owner/group columns of `ls -l` and explain what owner vs group actually control
- Change the **owner** of a file with `chown` (owner only, and owner+group in one command)
- Change the **group** of a file with `chgrp` and with `chown :group`
- Apply ownership changes **recursively** with `-R` across a directory tree
- Recreate the heist scenario end-to-end: users `tokyo`/`berlin`/`nairobi`, groups `heist-team`/`planners`/`vault-team`/`tech-team`, and the `bank-heist/` files

![users and groups created before any chown](images/00-users-groups-prerequisite.png)

*Figure 11.1 — users and groups created before any chown*

### Solution

#### Prerequisite - Users and groups must exist before you can chown to them

**Why:** `chown` resolves a **name** to a UID/GID by looking it up. If the name is unknown it fails with `invalid user` and changes nothing.

#### Task 1: Understanding Ownership (10 minutes)

**Why:** Column 3 and 4 of the long listing are the owner and the group. Everything else is mode, link count, size, mtime.

Anatomy of one line:

The owner is the single account that owns the file. The group is a *shared* identity: anyone whose
effective groups include that group gets the group's permission bits. A user can be in many groups but
owns a file with exactly one UID - and the kernel checks **all** of your groups against the file's group.

![`ls -l ~` with the owner and group columns identified](images/01-ls-l-home-annotated.png)

*Figure 11.2 — `ls -l ~` with the owner and group columns identified*

#### Task 2: Basic chown Operations (20 minutes)

**Why:** `chown NEWOWNER file` changes the user and **leaves the group untouched** - the most common source of surprise.

`Operation not permitted` (EPERM), not `Permission denied` (EACCES), is the signature of "you are not
root". Only root can give a file away; a normal user may only `chgrp` into a group they are a member of.

![`sudo chown tokyo` / `berlin` before/after and the EPERM refusal](images/02-chown-tokyo-proof.png)

*Figure 11.3 — `sudo chown tokyo` / `berlin` before/after and the EPERM refusal*

#### Task 3: Basic chgrp Operations (15 minutes)

**Why:** `chgrp` never touches the owner - that is its whole difference from `chown owner:group`.

The `2>/dev/null ||` guard is deliberate: `groupadd` exits non-zero with `group 'heist-team' already exists`
on a re-run, and in a `set -e` script that aborts everything.

![`chgrp heist-team` (and `chown :heist-team`) before/after](images/03-chgrp-heist-team.png)

*Figure 11.4 — `chgrp heist-team` (and `chown :heist-team`) before/after*

#### Task 4: Combined Owner & Group Change (15 minutes)

**Why:** `owner:group` is the production form - one syscall, one audit-log line, no window where owner and group disagree.

Gotcha: `ls -l dir` lists the **contents**; `ls -ld dir` lists the **directory itself**. Use `-d` when you
want the ownership of the directory.

![`sudo chown professor:heist-team project-config.yaml`](images/04-chown-owner-group.png)

*Figure 11.5 — `sudo chown professor:heist-team project-config.yaml`*

#### Task 5: Recursive Ownership (20 minutes)

**Why:** `-R` walks the whole tree. Permissions are checked per path component, so a directory tree only
works if the directories themselves are owned correctly too.

Before / after:

| Path | Before | Command | After |
|------|--------|---------|-------|
| `heist-project/` | `youruser:yourgroup` | `chown -R professor:planners heist-project/` | `professor:planners` |
| `heist-project/vault/` | `youruser:yourgroup` | (same command) | `professor:planners` |
| `heist-project/vault/gold.txt` | `youruser:yourgroup` | (same command) | `professor:planners` |
| `heist-project/plans/` | `youruser:yourgroup` | (same command) | `professor:planners` |
| `heist-project/plans/strategy.conf` | `youruser:yourgroup` | (same command) | `professor:planners` |

![`ls -ld app-logs` - ownership of the directory itself, not its contents](images/05-app-logs-ownership.png)

*Figure 11.6 — `ls -ld app-logs` - ownership of the directory itself, not its contents*

Verify every entry in one shot:

Safety rails worth knowing before any recursive chown:

#### Task 6: Practice Challenge (20 minutes)

**Why:** Three files, three different owner/group pairs - this is exactly the shape of a shared
deployment directory where the app user writes, the ops group reads, and nobody else touches it.

| File | Owner | Group | Command |
|------|-------|-------|---------|
| `access-codes.txt` | `tokyo` | `vault-team` | `chown tokyo:vault-team` |
| `blueprints.pdf` | `berlin` | `tech-team` | `chown berlin:tech-team` |
| `escape-plan.txt` | `nairobi` | `vault-team` | `chown nairobi:vault-team` |

![`ls -lR heist-project/` after `chown -R professor:planners` - every entry changed](images/06-recursive-heist-project.png)

*Figure 11.7 — `ls -lR heist-project/` after `chown -R professor:planners` - every entry changed*

Prove the ownership is real, not cosmetic - act as each user:

#### Bonus (Extra): Ownership is only half the question

**Why:** Changing the owner does not grant or revoke access. The mode bits (Day 10) decide what the new
owner can actually do - so ownership and permissions must be designed together.

![`ls -l bank-heist/` - three files, three different owner:group pairs](images/07-bank-heist-ls-l.png)

*Figure 11.8 — `ls -l bank-heist/` - three files, three different owner:group pairs*

### Files & Directories Created

| Path | Created with | Final owner:group |
|------|--------------|-------------------|
| `devops-file.txt` | `touch` | `berlin:` (original group) |
| `team-notes.txt` | `printf ... > team-notes.txt` | `<you>:heist-team` |
| `project-config.yaml` | heredoc | `professor:heist-team` |
| `app-logs/` | `mkdir -p` | `berlin:heist-team` |
| `heist-project/vault/gold.txt` | heredoc | `professor:planners` |
| `heist-project/plans/strategy.conf` | heredoc | `professor:planners` |
| `bank-heist/access-codes.txt` | heredoc | `tokyo:vault-team` |
| `bank-heist/blueprints.pdf` | placeholder text | `berlin:tech-team` |
| `bank-heist/escape-plan.txt` | heredoc | `nairobi:vault-team` |

### Ownership Changes

| File | Before | Command | After |
|------|--------|---------|-------|
| `devops-file.txt` | `<you>:<yourgroup>` | `sudo chown tokyo devops-file.txt` | `tokyo:<yourgroup>` |
| `devops-file.txt` | `tokyo:<yourgroup>` | `sudo chown berlin devops-file.txt` | `berlin:<yourgroup>` |
| `team-notes.txt` | `<you>:<yourgroup>` | `sudo chgrp heist-team team-notes.txt` | `<you>:heist-team` |
| `project-config.yaml` | `<you>:<yourgroup>` | `sudo chown professor:heist-team project-config.yaml` | `professor:heist-team` |
| `app-logs/` | `<you>:<yourgroup>` | `sudo chown berlin:heist-team app-logs` | `berlin:heist-team` |
| `heist-project/**` | `<you>:<yourgroup>` | `sudo chown -R professor:planners heist-project/` | `professor:planners` |
| `bank-heist/access-codes.txt` | `<you>:<yourgroup>` | `sudo chown tokyo:vault-team ...` | `tokyo:vault-team` |
| `bank-heist/blueprints.pdf` | `<you>:<yourgroup>` | `sudo chown berlin:tech-team ...` | `berlin:tech-team` |
| `bank-heist/escape-plan.txt` | `<you>:<yourgroup>` | `sudo chown nairobi:vault-team ...` | `nairobi:vault-team` |

![positive write tests as each user + the negative `Permission denied` for tokyo -> blueprints.pdf](images/08-negative-permission-denied.png)

*Figure 11.9 — positive write tests as each user + the negative `Permission denied` for tokyo -> blueprints.pdf*

### Verification

- `ls -l ~` shows two name columns after the link count - owner and group - and you can name both
- `sudo chown tokyo devops-file.txt` changed column 3 only; `ls -l` confirms the group did not move
- `sudo chgrp heist-team team-notes.txt` changed column 4 only; owner stayed the same
- `sudo chown professor:heist-team project-config.yaml` changed both columns in one command
- `ls -ld app-logs` shows `berlin heist-team` (the `-d` flag matters - `ls -l app-logs` shows contents)
- `find heist-project/ -printf '%u:%g %p\n' | sort` prints `professor:planners` on every line
- `ls -l bank-heist/` shows `tokyo/vault-team`, `berlin/tech-team`, `nairobi/vault-team`
- `sudo -u tokyo sh -c 'echo x >> bank-heist/blueprints.pdf'` fails with `Permission denied`
- `sudo -u tokyo touch /opt/devops-shared/t.txt` produced a file with group `planners` (setgid proof)

### Key Learnings

- Every inode stores exactly one **UID** and one **GID**; a user has many groups, and the kernel grants group rights if *any* of your groups matches the file's GID
- `chown user file` changes only the owner; `chown :group file` changes only the group; `chown user:group file` changes both; `chown user: file` also sets the group to the user's **login group** - write it explicitly instead of relying on that
- `chown` to another user needs root and fails with `Operation not permitted` (EPERM), not `Permission denied`; a normal user may only `chgrp` into a group they belong to
- `-R` changes directories **and** their contents; `ls -lR dir` and `find dir -printf '%u:%g %p\n'` are the two ways to prove it
- Ownership and mode are independent: `chown` can give you a file you still cannot write (`640` blocks the group, `600` blocks everyone else)
- `setgid` on a directory (`chmod 2775`) is what makes new files inherit the directory's group - without it, group ownership for team directories silently drifts back to each creator's own group
- A shared directory is useless if its parents are not traversable - `namei -l <path>` walks the whole chain and finds the component that blocks you

![setgid proof: `chmod 640 gold.txt` and a new file in a `2775` dir inheriting group `planners`](images/09-setgid-bonus.png)

*Figure 11.10 — setgid proof: `chmod 640 gold.txt` and a new file in a `2775` dir inheriting group `planners`*

### Troubleshooting / Gotchas

- **`chown: invalid user: 'tokyo'`** - the user does not exist. Create it first: `sudo useradd -m tokyo`. Same for groups: `getent group <name>` to check, `sudo groupadd <name>` to create.
- **`Operation not permitted` (EPERM)** - you are not root. Prefix with `sudo`. Only root can hand a file to another user.
- **`chown: changing ownership of 'x': Operation not permitted` from inside `sudo -u user`** - you combined `sudo -u` (drop to user) with `sudo` again in a confusing order. Root must be the *outer* identity: `sudo chown u:g file`.
- **`sudo groupadd planners` fails with `group 'planners' already exists`** - it is not an error, it means the lab is idempotent. Use `getent group planners >/dev/null || sudo groupadd planners`.
- **`ls -l app-logs` shows nothing useful** - it lists the directory's *contents*. Use `ls -ld app-logs` for the directory's own owner/group/mode.
- **`chown -R` followed the wrong symlink out of the tree** - `-R` follows symlinks to directories by default. Use `chown -R -h` to change links themselves, or `chown -R -P` to never traverse them. `-L` is the dangerous one.
- **`chown -R` on `/` or on `$HOME` silently rewrites your whole system** - dry-run first with `chown -R -c`, and keep `--preserve-root`.
- **WSL2 / NTFS mounts ignore Linux ownership** - `chmod` reports success but the mode never changes. Copy the file into the Linux filesystem (`~`, ext4) and it behaves normally.
- **A deleted user's files now show a raw UID instead of a name** - e.g. `-rw-r--r-- 1 1001 1001 ...`. That is `ls` telling you no name maps to UID 1001. Check `getent passwd 1001`.

**Code for this day:** [`bank-heist/access-codes.txt`](code/bank-heist/access-codes.txt), [`bank-heist/escape-plan.txt`](code/bank-heist/escape-plan.txt), [`devops-file.txt`](code/devops-file.txt), [`heist-project/plans/strategy.conf`](code/heist-project/plans/strategy.conf), [`heist-project/vault/gold.txt`](code/heist-project/vault/gold.txt), [`project-config.yaml`](code/project-config.yaml), [`team-notes.txt`](code/team-notes.txt)

**Output for this day:** [`app-logs/app.log`](output/app-logs/app.log)


---


<a id="day-12-breather-revision-days-01-11"></a>
