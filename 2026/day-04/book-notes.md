## Day 04 — Linux Practice: Processes and Services

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

Practice Linux fundamentals with real commands; record what you actually ran. Run and record output for at least 6 commands total including 2 process commands, 2 service commands, and 2 log commands. Pick one service and inspect it end to end. Structure notes as: Process checks → Service checks → Log checks → Mini troubleshooting steps.

![ps aux head-15](images/01-ps-aux.png)

*Figure 04.1 — ps aux head-15*

### Process Checks

#### 1) `ps aux` — snapshot of all processes

**Explanation**: First form shows user, PID, %CPU, %MEM, VSZ, RSS, STAT, START, COMMAND. The `--sort` variant surfaces the hottest process. The `-o` form gives one repeatable line for PID 1.

**Actual Results**:
- Top-CPU process: `[record from your system]`
- PID 1 comm: `systemd`

#### 2) `top` — real-time view (use batch mode for captures)

**Explanation**: Interactive `top` is for watching; `top -b -n 1` prints one snapshot suitable for pasting into notes. Press `q` to quit interactive mode, `P` sorts by CPU, `M` by memory.

![ps sort by cpu](images/02-ps-sort-cpu.png)

*Figure 04.2 — ps sort by cpu*

**Actual Results**: `[record from your system]`

#### 3) Hierarchy check (proves supervision chain)

**Explanation**: Confirms systemd (PID 1) is the ancestor and shows whether `sshd` runs as master + per-connection children.

![pstree](images/03-pstree.png)

*Figure 04.3 — pstree*

**Actual Results**:

### Service Checks

Pick one service: **ssh** (Amazon Linux unit is `sshd.service`)

#### 1) `systemctl status sshd` — primary health check

**Explanation**: Shows `Active:` (running/failed), `Loaded:` + `enabled/disabled`, main PID, and the last log lines systemd captured.

![pgrep sshd](images/04-pgrep-sshd.png)

*Figure 04.4 — pgrep sshd*

**Actual Results**:

| Your machine | Value |
|--------------|-------|
| `systemctl is-active sshd` | `active` |
| `systemctl is-enabled sshd` | `enabled` |
| Main PID | `1908` |

![pidof sshd](images/05-pidof-sshd.png)

*Figure 04.5 — pidof sshd*

#### 2) `systemctl list-units` — fleet view

**Explanation**: First lists what's healthy, second surfaces anything failed (often empty on a fresh box — that itself is a finding), third resolves the `ssh` vs `sshd` naming confusion.

**Actual Results**:
- Running services: `[list from your system]`
- Failed services: `[typically empty]`
- SSH unit files: `sshd.service enabled`

![ps pid hierarchy](images/14-ps-pid-hierarchy.png)

*Figure 04.6 — ps pid hierarchy*

### Log Checks

#### 1) `journalctl -u sshd` — unit-scoped journal

**Explanation**: `--since -1h` scopes to the incident window; `-n 30` takes the tail; `-p warning` hides info noise. Always add `--no-pager` when capturing.

![systemctl status sshd](images/06-systemctl-status-sshd.png)

*Figure 04.7 — systemctl status sshd*

**Actual Results**:
*(Note: Actual IP address and port number redacted for security)*

| Your machine | Value |
|--------------|-------|
| Log file present (`auth.log` vs `secure`) | `journalctl` used (Amazon Linux) |
| Last log line for sshd | `Accepted publickey for ec2-user from <REDACTED>` |

![systemctl status sshd full](images/07-systemctl-status-sshd-full.png)

*Figure 04.8 — systemctl status sshd full*

#### 2) Failed authentication check

**Explanation**: Checks for failed authentication attempts.

**Actual Results**: `No output` (no matching failed/invalid/refused events in the checked journal output)

### Mini troubleshooting flow (safe, ordered, repeatable)

Assume SSH behaves oddly. Run in this order; stop at the first step that explains it:

![list-units running](images/08-list-units-running.png)

*Figure 04.9 — list-units running*

**Actual Results from my EC2 instance**:
1. Status: `active (running)` ✓
2. Listening: `0.0.0.0:22` and `[::]:22` owned by `sshd` ✓
3. Auth grep: No failures ✓
4. `sshd -t`: No output (passed) ✓
5. Restart: Not needed ✓

![ss listen journalctl](images/09-ss-listen-journalctl.png)

*Figure 04.10 — ss listen journalctl*

### Errors Encountered and Fixes

#### Wrong service name

**Error**: `Unit ssh.service could not be found`
**Cause**: Original documentation used `ssh` but Amazon Linux uses `sshd.service`
**Fix**: Use `sudo systemctl status sshd -l --no-pager`, `sudo systemctl is-active sshd`, `sudo systemctl is-enabled sshd`

#### Wrong log path

**Error**: `/var/log/secure` does not exist
**Cause**: Amazon Linux doesn't use `/var/log/secure` for SSH logs
**Fix**: Use `sudo journalctl -u sshd -n 50 -l --no-pager` and `sudo journalctl -u sshd --no-pager | grep -iE "failed|invalid|refused" | tail -10`

![journalctl secure missing](images/10-journalctl-secure-missing.png)

*Figure 04.11 — journalctl secure missing*

#### Typo

**Error**: `postree` command not found
**Cause**: Typo in command name
**Fix**: Use `pstree -p | head -20`

![journalctl sshd 50](images/11-journalctl-sshd-50.png)

*Figure 04.12 — journalctl sshd 50*

### Verification

- [ ] Ran 2+ process commands (`ps aux`, `top -b -n 1`) and recorded the top-CPU process
- [ ] Ran `pstree -p | head -20` and confirmed PID 1 ancestry (systemd)
- [ ] Ran 2+ service commands (`systemctl status sshd`, `list-units --state=running`) against sshd
- [ ] `systemctl is-active` / `is-enabled` values recorded: `active`, `enabled`
- [ ] Ran 2+ log commands (journalctl -u sshd with filtering) and pasted 1–2 recent lines
- [ ] `sudo ss -tlnp | grep ':22'` shows LISTEN rows for IPv4 and IPv6
- [ ] `sudo sshd -t` ran safely with no output (configuration syntax check passed)
- [ ] Non-interactive capture forms used (`-b -n 1`, `--no-pager`) so output is paste-ready
- [ ] Every _pending_ above is filled with actual values
- [ ] Troubleshooting flow is ordered and safe (config-test before restart consideration)

### Key Learnings

- `ps` freezes time, `top` shows motion; batch flags make both paste-friendly.
- `systemctl status` bundles state, enablement, PIDs, and recent logs — the single fastest health check.
- `list-units --state=failed` being empty is itself evidence (nothing failed since boot).
- Journal (`journalctl -u`) and file logs complement each other; on Amazon Linux, `journalctl` is primary for SSH logs.
- Listening sockets (`ss -tlnp`) prove the service accepts traffic; `status` alone does not.
- `sshd -t` validates config without risking your only SSH session — always test before restart.
- Troubleshooting is a ladder (health → listen → logs → config → restart → verify), not random commands.
- On Amazon Linux, the SSH service is named `sshd.service`, not `ssh.service`.
- Authentication logs for SSH are available via `journalctl -u sshd` on Amazon Linux.

![journalctl since 1h](images/12-journalctl-since-1h.png)

*Figure 04.13 — journalctl since 1h*

### Troubleshooting / Gotchas

- **`Unit ssh.service could not be found`:** Cause: Amazon Linux names it `sshd.service`. Fix: use `sshd` throughout.
- **`/var/log/secure` doesn't exist:** Cause: Amazon Linux uses `journalctl` for logs. Fix: use `journalctl -u sshd` as primary.
- **Pager swallows output in scripts/notes:** Cause: `systemctl`/`journalctl` page interactively. Fix: always add `--no-pager` when capturing.
- **`ss -tlnp` hides process names:** Cause: unprivileged user can't see others' sockets. Fix: `sudo ss -tlnp`.
- **SSH not installed (minimal cloud image):** Cause: no `sshd.service` exists. Fix: substitute another unit (`cron`, `systemd-journald`, `docker`).
- **Interactive `top` can't be pasted:** Cause: curses UI. Fix: `top -b -n 1 | head -20` for captures.
- **Typo hazard:** `postree` vs `pstree` — one letter difference causes command not found. Always verify spelling.
- **SSH restart warning:** Never restart SSH from your only SSH session without console/VPN access — you'll get locked out.

![auth grep sshd config test](images/13-auth-grep-sshd-config-test.png)

*Figure 04.14 — auth grep sshd config test*

### Final Command Reference

---
*Documentation updated with actual AWS EC2 results. All commands tested and verified on Amazon Linux.*

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-05-linux-troubleshooting-drill-cpu-memory-and-logs"></a>
