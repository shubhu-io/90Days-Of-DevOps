## Day 19 — Shell Scripting Project: Log Rotation, Backup & Crontab

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1 (Log Rotation): create `log_rotate.sh` that takes a log directory argument, gzips `.log` files older than 7 days, deletes `.gz` files older than 30 days, prints compressed/deleted counts, errors if the directory does not exist
- Task 2 (Server Backup): create `backup.sh` that takes source + destination arguments, creates a timestamped `.tar.gz`, verifies the archive, prints name + size, deletes backups older than 14 days, errors if the source does not exist
- Task 3 (Crontab): read `crontab -l`, understand the 5-field cron syntax, write entries for log rotation daily at 2 AM, backup Sundays at 3 AM, health check every 5 minutes
- Task 4 (Combine): create `maintenance.sh` that calls the rotation + backup functions, logs everything with timestamps to `/var/log/maintenance.log`, with a daily 1 AM cron entry

![Writing log_rotate.sh in nano - usage check, directory guard and the two find loops](images/01-log-rotate-nano.png)

*Figure 19.1 — Writing log_rotate.sh in nano - usage check, directory guard and the two find loops*

### Solution

#### Task 1: Log Rotation Script

**WHY it matters for DevOps:** unrotated logs fill disks and crash apps at 3 AM — the single most common "disk full" page. A rotation script plus cron is the cheapest monitoring there is.

Full script (matches `log_rotate.sh` in this folder — do not edit it):

Expected output (example — your values will differ):

After the run: `old-app.log` became `old-app.log.gz`, `ancient.log.gz` is gone, `fresh.log` untouched.

![Creating the old-app.log and ancient.log.gz fixtures in /tmp/fakelogs and the first run attempt](images/02-log-rotate-setup.png)

*Figure 19.2 — Creating the old-app.log and ancient.log.gz fixtures in /tmp/fakelogs and the first run attempt*

Concept table — the `find` flags doing the work:

| Flag | Meaning |
|------|---------|
| `-name "*.log"` | match by name (quote the glob so the shell does not expand it) |
| `-mtime +7` | modified **more than** 7×24h ago (`+7` = strictly older; `7` = exactly 7 days; `-7` = newer) |
| `-print0` + `read -r -d ''` | NUL-delimited streaming — filenames with spaces/newlines survive |
| `< <(find ...)` | process substitution — the `while` runs in the **current** shell so `compressed=$((...))` persists (a pipe `\| while` would lose it in a subshell) |
> `gzip file` **replaces** `file` with `file.gz` — the original is gone. `gzip -k` keeps it, but for rotation the replace behaviour is what you want.

#### Task 2: Server Backup Script

**WHY it matters for DevOps:** timestamped, verified, pruned archives are the difference between "we have backups" and "we can restore". The verify + prune steps are what make this production-shaped instead of a toy `tar`.

![Writing backup.sh in nano - argument checks, timestamped tar, verify and prune](images/03-backup-nano.png)

*Figure 19.3 — Writing backup.sh in nano - argument checks, timestamped tar, verify and prune*

Full script (matches `backup.sh` in this folder):

Expected output (illustrative — size varies _pending_):

Concept table — `tar` flags:

| Flag | Meaning |
|------|---------|
| `-c` | create a new archive |
| `-z` | filter through `gzip` (`.tar.gz`) |
| `-f FILE` | write to FILE (must be followed by the filename) |
| `-C DIR` | change to DIR before archiving — keeps paths relative (`myapp/index.html`, not `/tmp/myapp/...`) |
| `-t` / `-x` | list / extract (`tar -tzf` to verify without unpacking) |
> `-C "$(dirname "$SOURCE")" "$(basename "$SOURCE")"` is the portable idiom: the archive stores `myapp/...` regardless of where the source lives, so restores do not spray absolute paths.

![Running backup.sh on /tmp/myapp - backup created, size printed and archive verified with tar -tzf](images/04-backup-run-verify.png)

*Figure 19.4 — Running backup.sh on /tmp/myapp - backup created, size printed and archive verified with tar -tzf*

#### Task 3: Crontab

**WHY it matters for DevOps:** cron is still the default scheduler on every VM — rotation, backups, cert renewals, and health pings all live here until they graduate to systemd timers or Kubernetes CronJobs.

Cron syntax (5 time fields + command):

Entries for this day (write in markdown; apply with `crontab -e` only when sure):

Concept table — common schedules:

| Schedule | Meaning |
|----------|---------|
| `0 2 * * *` | daily at 02:00 |
| `0 3 * * 0` | Sundays at 03:00 |
| `*/5 * * * *` | every 5 minutes |
| `0 1 * * *` | daily at 01:00 (Task 4) |
| `0 0 1 * *` | first of every month at midnight |
> Cron runs with a **minimal `PATH` and no login environment**. Always use absolute script paths and absolute binary paths (or set `PATH=` + `SHELL=/bin/bash` at the top of the crontab).

![crontab -l is empty, cron is active, man 5 crontab explains the syntax and the redirect attempt is denied](images/06-crontab-syntax.png)

*Figure 19.5 — crontab -l is empty, cron is active, man 5 crontab explains the syntax and the redirect attempt is denied*

#### Task 4: Combine — Scheduled Maintenance Script

**WHY it matters for DevOps:** one wrapper script + one cron line = one place to monitor. Timestamped append-logging makes every run auditable without a log shipper.

Full script (matches `maintenance.sh` in this folder):

Cron entry — daily at 1 AM:

Safe local test (no root needed — override the production paths):

![Writing maintenance.sh in nano - timestamp function plus log rotation and backup stages](images/05-maintenance-nano.png)

*Figure 19.6 — Writing maintenance.sh in nano - timestamp function plus log rotation and backup stages*

Expected `maintenance.log` shape (example):

### Verification

- `bash -n` passes for `log_rotate.sh`, `backup.sh`, `maintenance.sh`
- `./log_rotate.sh` with no args prints `Usage: ... <log-directory>` and exits 1
- `./log_rotate.sh /nonexistent` prints `Error: ... is not a directory` and exits 1
- On `/tmp/fakelogs`: the 10-day-old `.log` became `.log.gz`, the 40-day-old `.gz` was deleted, `fresh.log` untouched, counts printed match
- `./backup.sh` with fewer than 2 args prints usage and exits 1; missing source prints `Error: source directory ... does not exist` and exits 1
- `./backup.sh /tmp/myapp /tmp/backups` creates `backup-YYYY-MM-DD.tar.gz`, prints name + size, `tar -tzf` lists contents without absolute paths
- A 15-day-old `backup-*.tar.gz` placed in the dest dir is removed on the next run (prune proof)
- `crontab -l` read; the three entries use correct fields (`0 2 * * *`, `0 3 * * 0`, `*/5 * * * *`)
- `maintenance.sh` contains `timestamp()` + three timestamped append blocks and the `|| ... failed` fallbacks
- The daily `0 1 * * * maintenance.sh` entry written down with absolute path and log redirect

### Key Learnings

- `find -name "*.log" -mtime +7` is the standard age filter: quote the glob, `+N` means strictly older than N days
- `-print0` + `while IFS= read -r -d ''` is the only space/newline-safe iteration; `< <(find ...)` (not a pipe) keeps counters in the current shell
- `gzip file` replaces the file with `file.gz`; the prune step targets `*.gz -mtime +30` — two ages, two extensions, one script
- `tar -czf ARCHIVE -C PARENT DIR` keeps archives relocatable; verify with `tar -tzf` before trusting a backup
- Cron fields are minute hour dom month dow — `*/5` in field 1 is "every 5 minutes", `0` in field 5 is Sunday
- Cron has a minimal environment: absolute paths everywhere, explicit `>> log 2>&1` on every entry, or output goes to local mail
- A maintenance wrapper with `echo "$(date ...) - stage" >> log` turns two silent cron jobs into one auditable run
- Test under `/tmp` with `touch -d '10 days ago'` fixtures before pointing anything at `/var/log`

![maintenance.sh denied on /var/log, then the safe /tmp test run creating a backup and listing files](images/07-maintenance-test-run.png)

*Figure 19.7 — maintenance.sh denied on /var/log, then the safe /tmp test run creating a backup and listing files*

### Troubleshooting / Gotchas

- **`./log_rotate.sh: find: missing argument to -mtime`** — cause: `-mtime + 7` with a space; `+7` is one token. Fix: `find "$DIR" -name "*.log" -mtime +7`.
- **Counters stay `0` even though files changed** — cause: `find ... | while read` runs the loop in a subshell, so increments are lost. Fix: use process substitution `< <(find ...)` as here, not a pipe.
- **`gzip: file already has .gz suffix -- unchanged`** — cause: re-running rotation over already-compressed files because the first `find` matched `*.log` that includes stale names, or `gzip` run twice. Fix: the `-name "*.log"` filter already excludes `.gz`; do not broaden it.
- **`tar: Removing leading '/' from member names`** — cause: archiving with an absolute source path. Fix: not an error (tar strips it deliberately), but prefer `-C parent base` so archives stay clean and restorable anywhere.
- **Cron entry never runs (`crontab -l` shows it, nothing happens)** — cause: cron daemon not running, or `%` unescaped in the command, or relative paths. Fix: `systemctl enable --now cron`, use absolute paths, escape `%` as `\%`, and check `/var/log/syslog | grep -i cron`.
- **`/var/log/maintenance.log: Permission denied` from cron** — cause: job runs as a user without write access to `/var/log`. Fix: `sudo touch /var/log/maintenance.log && sudo chown "$USER": /var/log/maintenance.log`, or run that entry from root's crontab (`sudo crontab -e`).
- **Backup filename collides (`backup-2026-10-04.tar.gz` overwritten)** — cause: `date +%Y-%m-%d` granularity is one day, so two runs same day overwrite. Fix: add time (`date +%Y-%m-%d-%H%M`) or check-and-skip if the archive exists.
- **Old backups never pruned** — cause: filename does not match `backup-*.tar.gz` or `-mtime +14` measured from mtime that `touch`/copy just refreshed. Fix: keep the exact `backup-` prefix and verify with `find "$DEST" -name "backup-*.tar.gz" -mtime +14 -print` before adding `-delete`.

**Code for this day:** [`backup.sh`](code/backup.sh), [`log_rotate.sh`](code/log_rotate.sh), [`maintenance.sh`](code/maintenance.sh)


---


<a id="day-20-bash-scripting-challenge-log-analyzer-and-report-generator"></a>
