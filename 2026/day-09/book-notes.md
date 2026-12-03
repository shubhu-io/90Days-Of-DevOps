## Day 09 — Linux User & Group Management Challenge

**Task**

- Create users (`tokyo`, `berlin`, `professor`, later `nairobi`) with home directories and passwords
- Create groups (`developers`, `admins`, `project-team`)
- Assign users to one or more groups with `usermod -aG`
- Build shared directories owned by a group with `775` permissions and prove access works by writing files as those users

![Task 1 - useradd and passwd for tokyo, berlin, professor](images/create-users.png)

*Figure 09.1 — Task 1 - useradd and passwd for tokyo, berlin, professor*

### Solution

#### Task 0 - Set up a clean workspace

**Why:** These commands are not repeatable (a user already exists -> `useradd` fails), so keep the whole lab idempotent-ish and easy to inspect from one directory.

#### Task 1 - Create three users with home directories and passwords

**Why:** `-m` creates `/home/<user>` and copies the skeleton from `/etc/skel` - without it the user exists but has no home. `-s /bin/bash` avoids the Debian/Ubuntu default of `/bin/sh` (dash).

Batch alternative if you want to script it (no interactive prompts):

**Verify:**
Expected `/etc/passwd` fields: `tokyo:x:UID:GID::/home/tokyo:/bin/bash` (e.g. `tokyo:x:1002:1003::/home/tokyo:/bin/bash` in this run - your UID/GID will differ)
- field 1 = name, 2 = `x` (password lives in `/etc/shadow`), 3 = UID, 4 = primary GID, 7 = home, 8 = shell

![Task 1-2 - verify passwd entries, home dirs, and new groups](images/verify-users-create-groups.png)

*Figure 09.2 — Task 1-2 - verify passwd entries, home dirs, and new groups*

#### Task 2 - Create two groups

**Why:** Groups are how several humans share a directory or a resource without granting world access. `/etc/group` holds the membership list.

Expected: `developers:x:1006:` and `admins:x:1007:` in this run (your GIDs will differ, empty member list at this point)

![Task 1-2 - full scroll from user creation through group creation](images/create-users-groups-overview.png)

*Figure 09.3 — Task 1-2 - full scroll from user creation through group creation*

#### Task 3 - Assign users to groups

**Why:** `-aG` **appends** to the supplementary group list. Dropping `-a` (`usermod -G`) *replaces* the entire list and will silently wipe existing memberships - the single most common footgun here.

**Verify:**
Expected:
- `tokyo` -> `tokyo developers`
- `berlin` -> `berlin developers admins`
- `professor` -> `professor admins`

`getent group developers` should now list `berlin,tokyo` in the 4th field; `getent group admins` -> `berlin,professor`.

![Task 3 - usermod assignments and group membership verification](images/assign-groups-verify.png)

*Figure 09.4 — Task 3 - usermod assignments and group membership verification*

#### Task 4 - Shared directory `/opt/dev-project` (group `developers`, mode 775)

**Why:** This is the canonical Linux collaboration pattern: the directory is owned by the *group*, not by a person, so everyone in the group can create files and outsiders cannot.

Expected: `drwxrwxr-x developers developers /opt/dev-project`

![Task 4 - shared directory setup and file creation as tokyo and berlin](images/shared-dir-dev-project.png)

*Figure 09.5 — Task 4 - shared directory setup and file creation as tokyo and berlin*

**Test as the group members** (`sudo -u` runs a single command as another user without switching sessions):

> **Note from this run:** `build.log` ends up owned by `tokyo:tokyo` with mode `644`, so a second writer (`berlin >> build.log`) gets `Permission denied` even though both are in `developers`. That is expected **without setgid** - each new file inherits the creator's primary group, not the directory's group. Task 5 fixes this with `chmod 2775`. Do not append to another user's file here; give each user their own file instead.

**Negative test** - `professor` is not in `developers`:
That failure is the proof the permissions are actually doing something.

![Task 5 - professor denied on dev-project, nairobi user and project-team setup](images/negative-test-create-nairobi-team.png)

*Figure 09.6 — Task 5 - professor denied on dev-project, nairobi user and project-team setup*

#### Task 5 - Team workspace with `nairobi` and `project-team`

**Why:** Same pattern, second time, with a group that has members from different teams (`nairobi` + `tokyo`) - closest real-world analogue to a project repo shared by a squad.

Now the DevOps-grade version - setgid so files created by anyone inherit the group:
Without setgid, a file created by `nairobi` is group-owned by `nairobi`'s primary group and `tokyo` could not edit it - the classic "shared folder" bug.

![Task 5 - team workspace verification and setgid inheritance test](images/team-workspace-setgid.png)

*Figure 09.7 — Task 5 - team workspace verification and setgid inheritance test*

#### Task 6 - Full verification sweep

**Why:** One pass that prints the whole picture, useful as evidence in the write-up.

Expected summary table (yours should match):

| Item | Value |
|------|-------|
| Users | `tokyo`, `berlin`, `professor`, `nairobi` |
| Groups | `developers`, `admins`, `project-team` |
| `tokyo` groups | `tokyo developers project-team` |
| `berlin` groups | `berlin developers admins` |
| `professor` groups | `professor admins` |
| `nairobi` groups | `nairobi project-team` |
| `/opt/dev-project` | `drwxrwxr-x` - group `developers`, mode `775` |
| `/opt/team-workspace` | `drwxrwsr-x` group `project-team`, mode `2775` (setgid) |

#### Task 7 - Login-shell test (what `sudo -u` does not show)

**Why:** `sudo -u` inherits your current working directory and environment. A real login proves PAM sets up the supplementary groups and the home directory.

![Task 6 - verification sweep part 1, users and groups](images/verification-sweep-users-groups.png)

*Figure 09.8 — Task 6 - verification sweep part 1, users and groups*

Expect `uid=1002(tokyo)` (your UID may differ), the group list, and `/home/tokyo` as the cwd.

#### Task 8 - Cleanup / reset script

**Why:** You will re-run this lab. `userdel -r` removes the user *and* the home directory; `groupdel` removes the group (fails if the group is somebody's primary group, which is why users go first).

![Task 6 - verification sweep part 2, shared directories and files](images/verification-sweep-dirs-files.png)

*Figure 09.9 — Task 6 - verification sweep part 2, shared directories and files*

> Run each `userdel`/`groupdel` once. Re-running prints harmless `does not exist` / `mail spool not found` warnings (visible in the screenshot) - that just means the object is already gone.

### Users & Groups Created

- Users: `tokyo`, `berlin`, `professor`, `nairobi` (each with `/home/<user>` and a password in `/etc/shadow`)
- Groups: `developers`, `admins`, `project-team`

### Group Assignments

| User | Primary group | Supplementary groups |
|------|---------------|----------------------|
| `tokyo` | `tokyo` | `developers`, `project-team` |
| `berlin` | `berlin` | `developers`, `admins` |
| `professor` | `professor` | `admins` |
| `nairobi` | `nairobi` | `project-team` |

![Task 7 - login shell as tokyo proving home, groups, and PAM setup](images/login-shell-test-tokyo.png)

*Figure 09.10 — Task 7 - login shell as tokyo proving home, groups, and PAM setup*

### Directories Created

| Path | Owner | Group | Mode | Who can write |
|------|-------|-------|------|---------------|
| `/home/<user>` | `tokyo` etc. | `tokyo` etc. | `750` (`drwxr-x---`) | owner only |
| `/opt/dev-project` | root | `developers` | `775` (`drwxrwxr-x`) | owner + `developers` |
| `/opt/team-workspace` | root | `project-team` | `2775` (`drwxrwsr-x`) | owner + `project-team`, new files inherit the group |

### Verification

- `grep -E '^(tokyo|berlin|professor|nairobi):' /etc/passwd` shows 4 users with `/home/<user>` and `/bin/bash`
- `ls /home/` lists `tokyo berlin professor nairobi`
- `getent group developers admins project-team` shows the 3 groups
- `id -nG berlin` prints `berlin developers admins` (both groups, not just one)
- `ls -ld /opt/dev-project` prints `drwxrwxr-x ... developers developers`
- `sudo -u tokyo` and `sudo -u berlin` both successfully create files in `/opt/dev-project`
- `sudo -u professor touch /opt/dev-project/x` fails with `Permission denied`
- `sudo -u nairobi touch /opt/team-workspace/x` succeeds and the file's group is `project-team`

![Task 8 - idempotent cleanup of users, groups, and shared dirs](images/cleanup-reset.png)

*Figure 09.11 — Task 8 - idempotent cleanup of users, groups, and shared dirs*

### Key Learnings

- `/etc/passwd` is world-readable; the password hash is in `/etc/shadow` (root-only, mode `640`) - use `passwd`, never edit those files by hand
- `useradd -m` vs `useradd` without `-m`: the user account exists but has no home; `-m` also seeds dotfiles from `/etc/skel`
- **`usermod -aG` is mandatory.** `usermod -G grp` replaces all supplementary groups and will silently drop previous ones
- Each user gets a same-named primary group automatically on Ubuntu; `usermod -g` changes it, `-aG` only adds extras
- Group ownership on a shared directory (`chgrp` + `chmod 775`) is the standard way to give a team write access without world access
- Setgid (`chmod 2775`) is what makes shared directories actually work long term - without it every new file gets the creator's primary group
- `sudo -u user cmd` is the fast way to *test* a permission; `sudo -iu user` is the way to *simulate* a real session

### Troubleshooting / Gotchas

- **`groups user` does not show a group you just added.** The current login session caches the group list - log out and back in, or use `newgrp developers` to pick it up in the current shell.
- **`useradd: the user 'tokyo' already exists`.** Not an error to debug - either skip it or clean up first with Task 8.
- **`Permission denied` even though you are the owner.** Check every parent directory too: `/opt` must be searchable (`x`) by your user. `namei -l /opt/dev-project/file.txt` prints the whole path's permissions.
- **`sudo -u tokyo touch relative-file` fails or lands in your directory.** `sudo -u` does not change the working directory. Use absolute paths, or `sudo -iu tokyo` / `cd /home/tokyo`.
- **`groupdel: cannot remove the primary group of user tokyo`.** A group that is still somebody's primary group cannot be deleted. Fix: delete the users first (`userdel -r`), or `sudo usermod -g <other-group> <user>` to move them off it. To drop a single supplementary membership: `sudo gpasswd -d <user> <group>`.
- **WSL2:** users created with `useradd` behave oddly under `/mnt/c` (Windows drives ignore Linux ownership and modes). Keep everything under `~` (ext4) - `sudo chmod 775 /mnt/c/...` will not stick.
- **Docker containers:** you need `root` (or membership in the container's user) to write inside a running container, because the container's `root` is not your host `root`. That is a real-world bridge from this lab to Day 08.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-10-file-permissions-file-operations-challenge"></a>
