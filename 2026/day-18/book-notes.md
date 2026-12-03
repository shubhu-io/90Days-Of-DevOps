## Day 18 — Shell Scripting: Functions & Intermediate Concepts

> **Draft.** 2 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1 (Basic Functions): create `functions.sh` with a `greet` function (takes a name, prints `Hello, <name>!`) and an `add` function (takes two numbers, prints their sum); call both from the script
- Task 2 (Functions with Return Values): create `disk_check.sh` with `check_disk` (disk usage of `/` via `df -h`) and `check_memory` (free memory via `free -h`); main section calls both and prints results
- Task 3 (Strict Mode): create `strict_demo.sh` with `set -euo pipefail`; show what undefined variable (`set -u`), a failing command (`set -e`), and a failing pipeline stage (`set -o pipefail`) do; document what each flag does
- Task 4 (Local Variables): create `local_demo.sh` showing `local` variables do not leak outside the function vs regular variables that do
- Task 5 (System Info Reporter): create `system_info.sh` using functions for everything — hostname+OS, uptime, top-5 disk usage, memory, top-5 CPU processes — plus a `main` function with section headers; use `set -euo pipefail`

![Writing functions.sh in nano - greet and add functions](images/01-functions-nano.png)

*Figure 18.1 — Writing functions.sh in nano - greet and add functions*

### Solution

#### Task 1: Basic Functions

**WHY it matters for DevOps:** functions turn copy-pasted blocks into named, testable units (`log`, `retry`, `deploy_service`). The `system_info.sh` in Task 5 is just five small functions plus `main`.

Full script (matches `functions.sh` in this folder — do not edit it):

Expected output (example — your values will differ):

Concept table — function syntax:

| Form | Example | Notes |
|------|---------|-------|
| `name() { ...; }` | `greet() { echo "Hello, $1!"; }` | POSIX-compatible, preferred in this course |
| `function name { ...; }` | `function greet { echo "Hello, $1!"; }` | bash-only keyword form, same effect |
| Call | `greet "Shubham"` | no parentheses at the call site — `greet("x")` is wrong |
| Args inside | `$1`, `$2`, `$#`, `$@` | function args **shadow** script args while inside |
| Return | `return 0` | exit status only (0-255); for text output use `echo` + command substitution |
> `$?` after `add 5 7` is `0` (the `echo` succeeded), not `12`. Functions return **statuses**; they print **values**.

![./functions.sh printing Hello, Shubham! and Sum: 12](images/02-functions-run.png)

*Figure 18.2 — ./functions.sh printing Hello, Shubham! and Sum: 12*

#### Task 2: Functions with Return Values

**WHY it matters for DevOps:** `df`/`free` wrappers are the smallest useful monitoring checks — the same two functions reappear inside cron jobs, health endpoints, and alerting scripts.

![Writing disk_check.sh in nano - check_disk and check_memory functions](images/03-disk-check-nano.png)

*Figure 18.3 — Writing disk_check.sh in nano - check_disk and check_memory functions*

Full script (matches `disk_check.sh` in this folder):

Expected output (illustrative — your sizes will differ _pending_):

Concept table — what each command actually reports:

| Command | Reports | Key column |
|---------|---------|------------|
| `df -h /` | filesystem size/used/avail for `/` | `Use%` — alert at 80%, page at 90% |
| `free -h` | RAM + swap | `available` (not `free`) — memory the kernel can actually hand out |
| `df -i /` | inode usage | `IUse%` — a full inode table fails writes at 60% disk `Use%` |

![./disk_check.sh printing the df -h and free -h sections](images/04-disk-check-run.png)

*Figure 18.4 — ./disk_check.sh printing the df -h and free -h sections*

#### Task 3: Strict Mode — `set -euo pipefail`

**WHY it matters for DevOps:** without strict mode a failed `aws s3 sync` or `kubectl apply` mid-script is silently ignored and the pipeline reports green. Strict mode is the one-line baseline for every production script.

Full script (matches `strict_demo.sh` in this folder):

Expected output (example — your values will differ):

What each flag does:

| Flag | Meaning | Demo in this day |
|------|---------|------------------|
| `set -e` | exit immediately if any command exits non-zero | add `false` or `ls /nonexistent` on the next line — the script stops there and never reaches `echo done` |
| `set -u` | treat unset variables as an error and exit | `echo "${MY_VAR}"` above aborts with `MY_VAR: unbound variable` instead of printing an empty string |
| `set -o pipefail` | a pipeline fails if **any** stage fails, not just the last | `false \| echo hello` exits 0 without pipefail (last stage won), non-zero with it |

![Writing strict_demo.sh in nano - set -euo pipefail](images/05-strict-demo-nano.png)

*Figure 18.5 — Writing strict_demo.sh in nano - set -euo pipefail*

Try each failure yourself (run in a scratch shell, not by editing the deliverable):

![./strict_demo.sh aborting on MY_VAR: unbound variable with exit=1](images/06-strict-demo-run.png)

*Figure 18.6 — ./strict_demo.sh aborting on MY_VAR: unbound variable with exit=1*

> Two exemptions to memorise: `set -e` is skipped inside `if` conditions and on either side of `&&`/`||`. That is why `grep -q x f || echo "not found"` and `if failing_cmd; then` do not abort strict scripts.

#### Task 4: Local Variables

**WHY it matters for DevOps:** library-style scripts source shared function files; a global `tmp` or `count` in one function silently corrupts another. `local` is the namespace hygiene that prevents it.

![Writing local_demo.sh in nano - local vs global scope](images/07-local-demo-nano.png)

*Figure 18.7 — Writing local_demo.sh in nano - local vs global scope*

Full script (matches `local_demo.sh` in this folder):

Expected output (example — your values will differ):

Concept table:

| Declaration | Scope | Use |
|-------------|-------|-----|
| `local x="v"` | current function only (bash-only, must be inside a function) | every temporary inside a function |
| `x="v"` | global (visible after the function returns) | return-by-variable, script-wide config |
| `local -r x="v"` | function-local + read-only | constants local to one function |
> `local` outside a function is itself an error (`local: can only be used in a function`). And `${secret:-<unset>}` — not `$secret` — is what keeps the probe line safe under `set -u`.

#### Task 5: Build a Script — System Info Reporter

**WHY it matters for DevOps:** this is the "first 30 seconds of any incident" script — host identity, uptime, disk, memory, hot processes — in one runnable file. The same structure (small functions + `main`) scales to full runbooks.

![./local_demo.sh showing <unset> for secret but the leaked global_var](images/08-local-demo-run.png)

*Figure 18.8 — ./local_demo.sh showing <unset> for secret but the leaked global_var*

Full script (matches `system_info.sh` in this folder):

Expected output (illustrative — every value is machine-specific _pending_):

### Verification

- `bash -n` passes for all 5 scripts
- `./functions.sh` prints `Hello, Shubham!` and `Sum: 12`
- `./disk_check.sh` prints a `=== Disk Usage (/) ===` section with a `df -h /` table and a `=== Free Memory ===` section with a `free -h` table
- `./strict_demo.sh` aborts with `MY_VAR: unbound variable` and exit 1 (the `set -u` proof)
- `bash -c 'set -e; false; echo reached'` never prints `reached` (the `set -e` proof)
- `bash -c 'set -o pipefail; false | echo hi'` exits non-zero (the `pipefail` proof; without it the exit is 0)
- `./local_demo.sh` prints `<unset>` for `secret` after the function but the leaked value for `global_var`
- `./system_info.sh` prints all 5 sections with `==========` headers, `main` is the last line, `set -euo pipefail` is line 2
- All scripts are executable and start with `#!/bin/bash`

![Writing system_info.sh in nano - main calling all five section functions](images/09-system-info-nano.png)

*Figure 18.9 — Writing system_info.sh in nano - main calling all five section functions*

### Key Learnings

- Functions take args as `$1`/`$2` (shadowing script args) and return **statuses** via `return`; text results go through `echo` + command substitution
- `name() { ...; }` is the portable definition form; call with `name args` — never `name(args)`
- `set -euo pipefail` is the production baseline: `-e` aborts on failure, `-u` aborts on unset variables, `-o pipefail` fails a pipeline if any stage fails
- `local` scopes temporaries to the function — without it every assignment leaks globally and collides across sourced files
- `${VAR:-default}` is the `set -u`-safe way to read optional variables; `$?` and `PIPESTATUS` are how you inspect what strict mode acted on
- `df -h` watches capacity, `df -i` watches inodes, `free -h`'s `available` column (not `free`) is the real memory signal
- Small functions + one `main` is the incident-script pattern: each section testable alone, the whole report runnable in one command

![./system_info.sh report - hostname/OS, uptime, disk usage and more](images/10-system-info-run.png)

*Figure 18.10 — ./system_info.sh report - hostname/OS, uptime, disk usage and more*

### Troubleshooting / Gotchas

- **`./strict_demo.sh: MY_VAR: unbound variable`** — cause: `set -u` doing its job on an unset variable (expected, not a bug). Fix: none for the demo; in real scripts use `${MY_VAR:-default}` for optional vars.
- **`local: can only be used in a function`** — cause: `local` at top level or in a subshell pipeline stage. Fix: move the declaration inside the function body.
- **Strict script dies on `grep -q` finding nothing** — cause: `grep` exits 1 on no match and `set -e` aborts. Fix: guard it — `grep -q x f || true`, or test inside `if grep -q ...; then`.
- **`add 5 seven` prints `Sum: 5`** — cause: `$((5 + seven))` treats the non-numeric word as a variable name with value 0 (no error). Fix: validate numeric input with `[[ $2 =~ ^-?[0-9]+$ ]]` before arithmetic.
- **Function sees the script's `$1` instead of its own** — cause: calling `greet` with no args while the script itself had args; `$1` inside falls back to nothing, not the script's `$1`. Fix: always pass explicitly (`greet "$name"`), and inside use `local name="${1:?usage: greet <name>}"`.
- **`du -sh /*` hangs or prints `Permission denied`** — cause: walking `/proc`/`/sys` pseudo-filesystems on a loaded box. Fix: redirect `2>/dev/null` (as here) and cap with `head`; for speed restrict to real mounts (`du -sh /var /usr /opt`).
- **`ps aux --sort=-%cpu` says `ERROR: Unsupported option`** — cause: macOS/BSD `ps`, which has no `aux`+`--sort`. Fix: this day targets Linux; on macOS use `ps -Ao pid,pcpu,comm | sort -rn | head`.
- **Sourced function file pollutes the shell (`global_var` visible after)** — cause: top-level assignments in the sourced file plus non-`local` function vars. Fix: `local` for all temporaries, and wrap executable code in `main` guarded by `if [[ "${BASH_SOURCE[0]}" == "$0" ]]`.

**Code for this day:** [`disk_check.sh`](code/disk_check.sh), [`functions.sh`](code/functions.sh), [`local_demo.sh`](code/local_demo.sh), [`strict_demo.sh`](code/strict_demo.sh), [`system_info.sh`](code/system_info.sh)


---


<a id="day-19-shell-scripting-project-log-rotation-backup-crontab"></a>
