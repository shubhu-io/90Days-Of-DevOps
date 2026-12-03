## Day 03 — Linux Commands Practice

> **Draft.** 7 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Build a Linux command cheat sheet covering Process Management, File System, and Networking Troubleshooting.
- Include at least 20 commands with one-line usage notes.
- Add at least 3 networking commands (`ping`, `ip addr`, `dig`, `curl`, etc.).
- Group commands by category; keep concise and readable for real troubleshooting.
- Only include commands you understand (no long copy-pasted lists).

![Day 03 screenshot](images/Screenshot%202026-10-06%20090943.png)

*Figure 03.1 — Day 03 screenshot*

### Solution

#### 1) Process management (inspect, control, monitor)

**Why:** "server is slow / app is down" always starts here. Snapshot first, then live view, then act on a precise PID.

**Illustrative output (run on your machine for real values):**

![Day 03 screenshot](images/Screenshot%202026-10-06%20091315.png)

*Figure 03.2 — Day 03 screenshot*

| Command | One-line usage | Notes |
|---------|---------------|-------|
| `ps aux` | All processes, detailed (user, PID, %CPU, %MEM, STAT, COMMAND) | Snapshot; pipe to `head`/`grep` |
| `ps -ef` | All processes, full format with PPID and start time | Hierarchy + age |
| `pstree -p` | Process tree with PIDs | See parent → child from PID 1 |
| `top` | Live CPU/MEM/process monitor | `q` quits; `-b -n 1` for captures |
| `htop` | Nicer live monitor (colours, filter, tree) | `sudo apt install htop` |
| `pgrep -a <name>` | Find PIDs by name, show full command | Avoids `ps \| grep grep` |
| `pidof <name>` | PIDs of a running program | Fast exact match |
| `ps -o pid,pcpu,pmem,comm -p <pid>` | Repeatable per-process CPU/mem line | Paste into tickets |
| `kill <PID>` | SIGTERM (graceful stop) | Default; lets app clean up |
| `kill -9 <PID>` | SIGKILL (force; last resort) | Uncatchable; may leave stale sockets/locks |
| `killall <name>` | Signal all processes by name | Dangerous — double-check name first |

#### 2) File system (navigate, inspect, search, measure)

**Why:** configs, logs, and deploy artifacts are all files. Half of DevOps debugging is "find the right file, read the right lines, check disk isn't full."

![Day 03 screenshot](images/Screenshot%202026-10-06%20091324.png)

*Figure 03.3 — Day 03 screenshot*

**Illustrative output:**

| Command | One-line usage | Notes |
|---------|---------------|-------|
| `pwd` | Print working directory | Orient before relative paths |
| `ls -la` | Long list incl. hidden, perms, sizes | `-lh` for human sizes |
| `cd <path>` | Change directory (`cd -` goes back) | Absolute paths in runbooks |
| `find <path> -name "*.log"` | Search files by name/size/time | Add `2>/dev/null` to hide denied |
| `locate <name>` | Fast indexed filename search | Run `sudo updatedb` first if stale |
| `grep -r "pattern" <dir>` | Recursive content search | `-i` case, `-n` lines, `-v` invert, `--include="*.log"` |
| `cat <file>` | Dump whole file | Small files only |
| `less <file>` | Paged view with search (`/`, `q`) | Large files |
| `head -n 20 <file>` | First N lines | Quick peek |
| `tail -n 50 <file>` | Last N lines | Log tails |
| `tail -f <file>` | Follow live growth | `Ctrl+C` stops |
| `stat <file>` | Inode, perms, mtime, size | Forensics |
| `du -sh *` | Disk usage per item, human-readable | Find space hogs |
| `df -h` | Filesystem free/used per mount | First command when disk alerts fire |
| `touch <file>` | Create empty file / bump mtime | Day 06/10 drill |
| `mkdir -p <dir>` | Create dirs incl. parents | Idempotent |
| `cp /etc/hosts /tmp/x` | Copy file | Sanity write test |
| `chmod 644 <file>` | Set perms (`rw-r--r--`) | Day 10 drill |
| `chown user:group <file>` | Change ownership | After uploads/copies as root |
| `rm -rf <dir>` | Recursive force delete — no undo | Triple-check path; never `/` |

![Day 03 screenshot](images/Screenshot%202026-10-06%20091328.png)

*Figure 03.4 — Day 03 screenshot*

#### 3) Networking troubleshooting (interfaces, DNS, HTTP, sockets)

**Why:** "works on the box, fails from the browser" is firewall/DNS/routing, not app code. These commands separate the layers in seconds.

![Day 03 screenshot](images/Screenshot%202026-10-06%20092008.png)

*Figure 03.5 — Day 03 screenshot*

**Illustrative output (yours will differ — record real values):**

![Day 03 screenshot](images/Screenshot%202026-10-06%20092021.png)

*Figure 03.6 — Day 03 screenshot*

| Command | One-line usage | Notes |
|---------|---------------|-------|
| `ip addr show` (`ip a`) | Interfaces, IPs, MAC, state | Replaces `ifconfig` |
| `ip route show` | Routing table + default gateway | No route = no internet |
| `ping -c 4 8.8.8.8` | ICMP reachability to an IP | Tests L3 without DNS |
| `ping -c 4 google.com` | Reachability + DNS in one | Fails here but IP works → DNS issue |
| `dig google.com +short` | Minimal DNS answer | Scriptable |
| `dig @8.8.8.8 google.com` | Query a specific resolver | Proves local resolver vs upstream |
| `nslookup google.com` | Simple DNS lookup | Ubiquitous, less detail than `dig` |
| `curl -I https://example.com` | HTTP headers only | Status/redirects/TLS fast check |
| `curl -L -v <url>` | Follow redirects, verbose | Debug TLS/redirect chains |
| `wget -O- <url> \| head -20` | Fetch body to stdout | `curl` alternative |
| `ss -tulnp` | Listening TCP/UDP sockets + owning PIDs | Replaces `netstat -tulnp` |
| `traceroute -I 8.8.8.8` / `tracepath` | Hop-by-hop path | Find where packets die |
| `nc -vz <host> <port>` | TCP port probe | `Connection refused` vs timeout tells a story |
| Your machine | Value |
|--------------|-------|
| Primary IP (`ip a`) | _pending_ |
| Default gateway (`ip route`) | _pending_ |
| `dig google.com +short` answer | _pending_ |
| Listening ports (`ss -tlnp`) | _pending_ |

#### 4) Logs, system info, misc (glue commands)

| Command | One-line usage | Notes |
|---------|---------------|-------|
| `uname -a` | Kernel/hostname/arch | Version pinning |
| `uptime` | Load averages + uptime | `1.2 0.8 0.4` = 1/5/15 min |
| `free -h` | Memory (watch `available`, not `free`) | Cache is reclaimable |
| `whoami` / `id` | Current user / UID/GID/groups | Permission context |
| `date -u` | UTC time | Correlate with cloud logs |
| `which <cmd>` | Binary path actually executed | PATH surprises |
| `man <cmd>` | Authoritative reference | `q` quits |
| `journalctl -u <svc> --since -1h` | Service logs, last hour | Incident window |
| `journalctl -b -p err` | Errors since boot | Boot failures |

![Day 03 screenshot](images/Screenshot%202026-10-06%20092031.png)

*Figure 03.7 — Day 03 screenshot*

**Why it matters:** interviews and incidents both reward the engineer who types `ss -tlnp`, `journalctl -u x --since -10m`, and `df -h` without thinking. This sheet is that muscle memory on paper.

![Day 03 screenshot](images/Screenshot%202026-10-06%20092325.png)

*Figure 03.8 — Day 03 screenshot*

### Verification

- [ ] `ps aux | head -5` prints columns USER/PID/%CPU/%MEM/COMMAND
- [ ] `ps aux --sort=-%cpu | head -3` shows the hottest process on top
- [ ] `find . -maxdepth 2 -name "*.md" 2>/dev/null | head -3` returns files without permission noise
- [ ] `grep -rn "TODO" . --include="*.md" 2>/dev/null | head -3` searches content correctly
- [ ] `df -h` and `free -h` print sane values (no errors)
- [ ] `ip a | grep -A1 "inet "` shows assigned IPs: _pending_ record yours
- [ ] `ping -c 2 8.8.8.8` gets replies (or document blocked ICMP): _pending_
- [ ] `dig google.com +short` returns IPs (or document DNS block): _pending_
- [ ] `curl -I https://example.com | head -1` returns a `HTTP/*` status line
- [ ] `ss -tulnp | head -10` lists listening sockets (may need `sudo` for process names)
- [ ] At least 20 commands above are ones you can explain without notes

![Day 03 screenshot](images/Screenshot%202026-10-06%20092334.png)

*Figure 03.9 — Day 03 screenshot*

### Key Learnings

- `ps` is a snapshot, `top`/`htop` are live; `ps --sort=-%cpu` is the paste-into-ticket form.
- `find` locates files, `grep -r` searches inside them; combine both to go from "disk full" to culprit file to culprit line.
- `tail -f` watches growth, `journalctl -u <svc>` scopes to one systemd unit with time filters.
- `ip` replaces `ifconfig`, `ss` replaces `netstat`; learn the modern pair first.
- `ping <IP>` vs `ping <name>` separates L3 reachability from DNS; `dig @8.8.8.8` isolates your resolver.
- `curl -I` checks the HTTP layer in one line; status codes (200/301/403/502) map to different owners.
- `df -h` (space) + `du -sh` (usage) + `lsof +L1` (deleted-open files) is the full disk triage trio.
- Destructive commands (`rm -rf`, `kill -9`, `killall`) need a re-verified target every time.

![Day 03 screenshot](images/Screenshot%202026-10-06%20092420.png)

*Figure 03.10 — Day 03 screenshot*

### Troubleshooting / Gotchas

- **`ping 8.8.8.8` works but `ping google.com` fails:** Cause: DNS broken, network fine. Fix: `cat /etc/resolv.conf`, then `dig @8.8.8.8 google.com` to prove upstream works.
- **`ss` shows nothing but app claims to listen:** Cause: ran without permission or grepped wrong port. Fix: `sudo ss -tlnp | grep -i <app>`; check container port mapping (`-p 8080:80`).
- **`netstat: command not found` on minimal images:** Cause: `net-tools` not installed. Fix: use `ss -tulnp` (preinstalled via `iproute2`).
- **`htop` / `dig` / `traceroute` missing:** Cause: minimal cloud image. Fix: `sudo apt-get install -y htop dnsutils traceroute`.
- **`locate` returns stale/missing results:** Cause: `mlocate.db` outdated. Fix: `sudo updatedb` then retry.
- **Huge output floods terminal (`cat` on a 2 GB log):** Cause: no pager/filter. Fix: `less`, `head/tail`, or `grep -n pattern file | head`.
- **`curl: (6) Could not resolve host`:** Cause: DNS or egress blocked (common in locked-down VPCs). Fix: `dig +short`, check security-group egress and proxy env vars (`env | grep -i proxy`).
- **Permission denied on `tail /var/log/*` or `ss -p`:** Cause: needs elevated read. Fix: prefix `sudo`, or scope to your own unit with `journalctl --user`.

### Self-check

- [ ] 20+ commands listed with one-line notes I understand
- [ ] 3+ networking commands included (`ping`, `ip addr`, `dig`/`curl`)
- [ ] Grouped into Process / File System / Networking (+ logs/misc)
- [ ] Can explain `ps` vs `top` and when each wins
- [ ] Can find listening ports (`ss -tlnp`) and test connectivity (`ping`, `nc`, `curl`)
- [ ] Can search files (`find`) and content (`grep -r`)
- [ ] Know SIGTERM (`kill`) vs SIGKILL (`kill -9`) and when force is justified
- [ ] Comfortable tailing logs (`tail -f`, `journalctl -u <svc>`)

![Day 03 screenshot](images/Screenshot%202026-10-06%20092727.png)

*Figure 03.11 — Day 03 screenshot*

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-04-linux-practice-processes-and-services"></a>
