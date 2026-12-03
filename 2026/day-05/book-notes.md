## Day 05 — Linux Troubleshooting Drill: CPU, Memory, and Logs

> **Draft.** 23 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Pick one running process/service and stick to it for the whole drill.
- Capture a quick health snapshot: CPU, memory, disk, network.
- Trace logs for that service (journal + file logs).
- Run and record output for at least 8 commands across required groups:
- Environment basics (2): `uname -a`, `cat /etc/os-release` (or `lsb_release -a`).
- Filesystem sanity (2): throwaway folder + file (`mkdir /tmp/runbook-demo`, `cp /etc/hosts ... && ls -l`).
- CPU / Memory (2): `top`/`ps -o pid,pcpu,pmem,comm -p <pid>`, `free -h`.
- Disk / IO (2): `df -h`, `du -sh /var/log` (+ `vmstat`/`iostat` if present).
- Network (2): `ss -tulpn`, `curl -I` / `ping`.
- Logs (2): `journalctl -u <service> -n 50`, `tail -n 50 /var/log/<file>.log`.
- Add a 1–2 line observation per command (what you saw, not just the command).
- End with an "If this worsens" section: 3 concrete next steps.
- Keep it concise and actionable (~1 page of core runbook; this file adds teaching detail around it).

![system-info](images/01-system-info.png)

*Figure 05.1 — system-info*

### Solution

#### Target service / process

**Service:** `ssh` (OpenSSH server).
**Why this one:** present on most Ubuntu systems, stable baseline (near-zero CPU when idle), predictable auth logs, safe to inspect without disrupting workloads. If your box has no `ssh.service`, substitute `cron`, `systemd-journald`, or `docker` and note it — the drill is identical.

#### Snapshot 1 — Environment basics

**Why:** every incident ticket starts with "what box is this?" Kernel + distro decide package paths, log locations, and unit names.

_Observation guide:_ `uname -a` gives kernel + arch (e.g. `x86_64` vs `aarch64` matters for binaries). `/etc/os-release` gives `NAME`/`VERSION_ID` (decides `auth.log` vs `secure`, `apt` vs `dnf`).

**Illustrative output (record yours):**

| Your machine | Value |
|--------------|-------|
| `uname -a` | _pending_ |
| `cat /etc/os-release` (NAME + VERSION_ID) | _pending_ |

#### Snapshot 2 — Filesystem sanity (throwaway demo)

**Why:** proves the filesystem is writable/readable before you blame the app. A full or read-only `/` mimics every other failure.

_Observation guide:_ `hosts-copy` should be a few KB with `-rw-r--r--`. If `mkdir`/`cp` fails here, stop — you have a disk/permissions problem, not an `ssh` problem.

![filesystem-sanity](images/02-filesystem-sanity.png)

*Figure 05.2 — filesystem-sanity*

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| `ls -l /tmp/runbook-demo` | _pending_ |
| `df -h /tmp` Use% | _pending_ |

#### Snapshot 3 — CPU / Memory

**Why:** separates "app is hot" from "box is starved." Per-process numbers go in tickets; box-wide numbers decide urgency.

_Observation guide:_ sshd master idles near 0% CPU; children appear per connection. `free -h`: read `available`, not `free` — `buff/cache` is reclaimable. `vmstat`: `us` (user CPU) vs `wa` (I/O wait) tells CPU-burn from disk-stall.

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| sshd master PID + %CPU/%MEM | _pending_ |
| `free -h` available vs total | _pending_ |
| `vmstat` us vs wa | _pending_ |

![cpu-memory](images/03-cpu-memory.png)

*Figure 05.3 — cpu-memory*

#### Snapshot 4 — Disk / IO

**Why:** the most common silent production killer is a full disk (usually logs). Check capacity (`df`) then find the hog (`du`).

_Observation guide:_ healthy `/` is well under 80%. If `Use%` ≥ 85%, treat as pre-incident. `journal/` or one giant `syslog` is the usual suspect.

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| `df -h` Use% for `/` | _pending_ |
| `du -sh /var/log` | _pending_ largest entry |

#### Snapshot 5 — Network

**Why:** proves the service is reachable and bound where you think. Two firewalls (host + cloud) sit in front of every port.

_Observation guide:_ expect LISTEN on `0.0.0.0:22` (+ `[::]:22` for IPv6) owned by `sshd`. `curl` to port 80 only makes sense if a web server runs — a `Connection refused` there is fine on an SSH-only box; document it as such.

![disk-io](images/04-disk-io.png)

*Figure 05.4 — disk-io*

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| sshd listen address/ports | _pending_ |
| `curl -I` result | _pending_ |

#### Snapshot 6 — Logs reviewed

**Why:** logs-before-restart is the habit. Capture the window around the symptom, filter to warnings+, and keep the raw bundle for escalation.

_Observation guide:_ healthy tail shows `Server listening` / occasional `Accepted` lines. Watch for `Failed password` storms (brute force), `error: PAM`, or restart loops (`Starting...` every minute = crash loop).

**Illustrative output:**

| Your machine | Value |
|--------------|-------|
| Last 3 journal lines | _pending_ paste |
| Failed-login / restart pattern seen? | _pending_ yes/no + sample |

#### Quick findings (fill with your real output)

- **Environment:** `_pending_` OS/version string from `/etc/os-release`.
- **Filesystem:** `_pending_` `mkdir` + `cp` to `/tmp` succeeded; `hosts-copy` size + mode.
- **CPU:** `_pending_` sshd master PID and its `%CPU`; note whether it climbs with an open session.
- **Memory:** `_pending_` paste `free -h`; compare `available` vs `total` (healthy idle is usually > 70% available).
- **Disk:** `_pending_` paste `df -h` `Use%` for `/` and `du -sh /var/log` total.
- **Network:** `_pending_` sshd listen address/port from `ss` (Ubuntu default: `0.0.0.0:22` + `[::]:22`).
- **Logs:** `_pending_` paste last few `journalctl -u ssh -n 50` lines; state failed logins / restarts / clean.

![network-service](images/05-network-service.png)

*Figure 05.5 — network-service*

Healthy-idle expectations (for comparison, not substitution):

- sshd master near 0% CPU, few MB RSS; children per connection.
- `buff/cache` holds memory — reclaimable, not leaked.
- `/` Use% well under 80%.
- Two LISTEN rows (IPv4 + IPv6) on default Ubuntu.
- Journal ends with `Accepted` or just `Server listening`.

#### If this worsens (next steps)

1. **Restart strategy (careful with SSH):** if the unit is `failed` or hung, `sudo systemctl restart ssh` — but never from your only session without console access. Prefer `reload` for config changes. Document the restart time so later logs make sense. Verify with `status` + `ss -tlnp | grep :22`.
2. **Increase log verbosity temporarily:** follow live with `journalctl -u ssh -f` in a second session while reproducing; check `LogLevel` in `/etc/ssh/sshd_config` (raise to `VERBOSE` briefly, validate with `sshd -t`, revert after). Never leave verbose logging on in production.
3. **Deeper diagnostics before escalation:** capture `ps aux --sort=-%cpu | head -15`, `vmstat 1 5`, `df -h`, full `journalctl -u ssh --since -1h --no-pager` into a file; short `sudo strace -p <pid> -c` only if you understand the risk (it slows the process). Escalate with the bundle, not a description.

**Why it matters:** runbooks turn panic into procedure. "Capture evidence before acting" is what separates a 5-minute recovery from a 2-hour mystery where nobody knows what changed.

![log-evidence](images/06-log-evidence.png)

*Figure 05.6 — log-evidence*

### Verification

- [ ] `uname -a` prints a Linux kernel string with no errors
- [ ] `cat /etc/os-release` prints `NAME=`, `VERSION_ID=`, `ID=`
- [ ] `ls -l /tmp/runbook-demo` lists `hosts-copy`
- [ ] `ps -o pid,pcpu,pmem,comm -p <sshd-pid>` returns one row (empty means the PID is gone — re-resolve with `pgrep`)
- [ ] `free -h` prints `Mem:` and `Swap:` rows; `available` recorded: _pending_
- [ ] `df -h` lists `/` and its `Use%` recorded: _pending_
- [ ] `ss -tulpn | grep -i ssh` returns at least one LISTEN row (or documented substitute service)
- [ ] `journalctl -u ssh -n 50 --no-pager | tail -5` returns lines (or a short journal — note it, don't fake it)
- [ ] Every command above has a 1–2 line observation next to it
- [ ] "If this worsens" lists 3 concrete next steps

### Key Learnings

- Evidence before action: a snapshot taken during the symptom beats memory every time.
- `ps -o pid,pcpu,pmem,comm -p <pid>` is the repeatable per-process reading to paste into tickets.
- `free -h`: `available` is the number that matters, not `free`; cache is reclaimable.
- `du -sh /var/log` catches the classic silent killer — disks filling with logs.
- `ss -tulpn` shows socket + owning PID in one shot; faster than legacy `netstat`.
- `journalctl -u <unit> -n 50` plus `--since`/`-p` filters is the fastest "what happened" path for any systemd service.
- A runbook is only useful if each command has an expected shape ("two LISTEN rows", "Use% < 80%") to compare against.

### Troubleshooting / Gotchas

- **`top -b -n 1 | head -15` truncates the COMMAND column:** Cause: batch width defaults to 80 cols. Fix: `COLUMNS=200 top -b -n 1 | head -15`, or use `ps aux --sort=-%cpu | head` for full command lines.
- **`ss -tulpn` / `pgrep` show nothing for other users:** Cause: need privilege to see others' sockets/processes. Fix: prefix `sudo`.
- **`du -sh /var/log/*` prints permission errors:** Cause: unreadable subdirs. Fix: keep `2>/dev/null` or run `sudo du -sh /var/log/* | sort -h | tail -5`.
- **`df -h` shows 100% but `du` finds nothing big:** Cause: deleted-but-open files still hold space. Fix: `sudo lsof +L1 | head -20`, then restart the holder or truncate via `/proc/<pid>/fd`.
- **`ping` blocked, misleading results:** Cause: firewalls drop ICMP. Fix: test the real port with `curl -I` or `nc -vz <host> <port>` instead.
- **`journalctl -f` blocks the terminal:** Cause: follow mode never exits. Fix: run in a second session; `Ctrl+C` to stop; prefer `--since -10m` captures for notes.
- **Unit name `ssh` vs `sshd`:** Cause: distro naming. Fix: `systemctl list-units --type=service | grep -i ssh` and use the real name throughout.
- **Restarting SSH from your only SSH session:** Cause: daemon restart can drop the connection mid-debug. Fix: ensure console/VPN access first, or use `reload` for config-only changes.

### Self-check

- [ ] Recorded output for at least 8 commands across all 6 categories (env, filesystem, CPU/mem, disk/IO, network, logs)
- [ ] Chose one target service and used it consistently throughout
- [ ] Added a 1–2 line interpretation for every command
- [ ] Covered CPU, memory, disk, network, and logs for that service
- [ ] Wrote an "If this worsens" section with 3 concrete next steps
- [ ] Filled every `_pending_` in Quick findings with real output from my own machine
- [ ] Confirmed the unit name matches mine (`ssh` vs `sshd`)
- [ ] Committed this file to the fork under `2026/day-05/`

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-06-linux-fundamentals-read-and-write-text-files"></a>
