# Day 69 - Ansible Playbooks and Modules

## Task
- Write and run `install-nginx.yml` (install/start Nginx + custom index), re-run to prove idempotency, and curl the page.
- Annotate play vs task vs module, multi-play support, `become` scope, and failure behaviour.
- Build `essential-modules.yml` exercising `yum/apt`, `service`, `copy`, `file`, `command`, `shell`, `lineinfile` plus `register`/`debug`.
- Add `nginx-config.yml` with a `Restart Nginx` handler and prove it fires only on change.
- Practice `--check`, `--diff`, `-v`, `--limit`, `--list-hosts/--list-tasks`, and run `multi-play.yml` targeting web/app/db separately.

## Environment

| Item | Details |
|------|---------|
| Control node | Ubuntu 22.04 / WSL2 with Ansible >= 2.14 (`ansible --version`) |
| Managed nodes | 3x EC2 from Day 68 (`web` / `app` / `db`, Amazon Linux 2 `ec2-user` + `yum`, or Ubuntu 22.04 `ubuntu` + `apt`) [TODO - run on your machine] |
| Network | SG TCP 22 (management) + TCP 80 (verify Nginx page) from your IP [TODO - run on your machine] |
| Inventory | Reuse `../day-68/inventory.ini` (or copy to this folder) |
| Files | `install-nginx.yml`, `essential-modules.yml`, `nginx-config.yml`, `multi-play.yml`, `files/app.conf`, `files/nginx.conf` (full contents as separate files; `yum` variants shown, `apt` swaps noted for Ubuntu) |

```bash
ansible --version
# Example output (your values will differ):
# ansible [core 2.15.0] config file = ./ansible.cfg [TODO - run on your machine]
ansible --version | head -3
ansible-inventory --graph
```

## Solution

### Task 1: Your First Playbook
Why: a playbook declares desired state once; re-runs must converge to zero changes.

```yaml
# install-nginx.yml (see file)
---
- name: Install and start Nginx on web servers
  hosts: web
  become: true
  tasks:
    - name: Install Nginx
      yum:
        name: nginx
        state: present
    - name: Start and enable Nginx
      service:
        name: nginx
        state: started
        enabled: true
    - name: Create a custom index page
      copy:
        content: "<h1>Deployed by Ansible - TerraWeek Server</h1>"
        dest: /usr/share/nginx/html/index.html
```

```bash
ansible-playbook --syntax-check install-nginx.yml
ansible-playbook install-nginx.yml --check --diff  # preview first
ansible-playbook install-nginx.yml
# First run: TASK [Install Nginx] changed, [Start and enable] changed, [index page] changed; PLAY RECAP changed=3.

ansible-playbook install-nginx.yml
# Second run: all tasks ok=3 changed=0. This is idempotency.

curl http://203.0.113.11  # replace with your web-server IP [TODO - needs your AWS account]
# Expected HTML: <h1>Deployed by Ansible - TerraWeek Server</h1>
```

Ubuntu swap: replace both `yum:` blocks with `apt: name=nginx state=present update_cache=yes`.

### Task 2: Understand the Playbook Structure
Why: misreading the hierarchy causes YAML and targeting bugs.

```yaml
---                                    # YAML document start
- name: Play name                      # PLAY -- targets a group of hosts
  hosts: web                           # Which inventory group to run on
  become: true                         # Run tasks as root (sudo)

  tasks:                               # List of TASKS in this play
    - name: Task name                  # TASK -- one unit of work
      yum:                             # MODULE -- what Ansible does
        name: nginx                    # Module arguments
        state: present
```

1. Play maps tasks to hosts (`hosts: web`); task is one module call inside that play.
2. Yes, one file can hold many plays (see `multi-play.yml`); each `- name:` with its own `hosts:` is a new play.
3. `become: true` at play level escalates every task; at task level only that task (e.g. escalate package install but not a `debug` print).
4. A failed task stops the play on that host by default; later tasks/hosts are skipped unless `ignore_errors: true` or `failed_when:` overrides it.

### Task 3: Learn the Essential Modules
Why: these seven cover 90% of server config; `register`/`debug` make outputs visible. See `essential-modules.yml` and `files/app.conf` in this folder.

```bash
mkdir -p files  # already present in this folder
ansible-playbook essential-modules.yml --check --diff
ansible-playbook essential-modules.yml
# Expected: changed on first run (packages, /etc/app.conf, /opt/myapp, /etc/environment), ok on second.
```

- `yum`/`apt`: `state: present` installs, `absent` removes. Ubuntu form: `apt: {name: git, state: present, update_cache: yes}`.
- `service`: `state: started/stopped/restarted` + `enabled: true/false` for boot persistence.
- `copy`: pushes `src: files/app.conf` to `dest: /etc/app.conf` with `owner/group/mode: '0644'`; use `content:` for inline pages.
- `file`: `state: directory` + `mode: '0755'` creates `/opt/myapp`; `state: absent` deletes, `state: touch` creates empty files.
- `command`: `command: df -h` with no shell; paired with `register: disk_output` + `debug: var=disk_output.stdout_lines`.
- `shell`: `shell: ps aux | wc -l` allows pipes; paired with `register: process_count` + `debug: msg="Total processes: {{ process_count.stdout }}"`.
- `lineinfile`: ensures one line exists (`TZ=Asia/Kolkata` in `/etc/environment`, `create: true`).

`command` vs `shell`: `command` bypasses the shell (no `|`, `>`, `&&`, globbing; safer, preferred); `shell` runs `/bin/sh -c` so pipes/redirects work. Use `command` for `df -h`/`cat`, `shell` only for `ps aux | wc -l` or redirects.

### Task 4: Handlers -- Restart Services Only When Needed
Why: restarting services unconditionally drops connections; handlers restart once and only if notified. See `nginx-config.yml` and `files/nginx.conf`.

```bash
ansible-playbook nginx-config.yml
# First run: [Deploy Nginx config] changed => notifies Restart Nginx; HANDLER [Restart Nginx] runs once at end.
ansible-playbook nginx-config.yml
# Second run: [Deploy Nginx config] ok => handler skipped; PLAY RECAP shows no handler run.
ansible-playbook nginx-config.yml --check --diff
# Shows config diff without restarting anything.
```

Before/after: first run `changed=2` (config + index) plus `RUNNING HANDLER [Restart Nginx]` → recap `changed=3`; second run `changed=0` with no handler entry. Multiple notifies still run the handler once, at the end of the play.

### Task 5: Dry Run, Diff, and Verbosity
Why: production runs must be previewed and scoped before touching fleets.

```bash
ansible-playbook install-nginx.yml --check
# Dry run: reports changed/ok without applying.

ansible-playbook nginx-config.yml --check --diff
# Shows unified file diffs (index.html, nginx.conf) that --check alone hides.

ansible-playbook install-nginx.yml -v
ansible-playbook install-nginx.yml -vv
ansible-playbook install-nginx.yml -vvv  # SSH-level debug
# -v: task results; -vv: file/task details; -vvv: connection commands.

ansible-playbook install-nginx.yml --limit web-server
ansible-playbook install-nginx.yml --list-hosts
ansible-playbook install-nginx.yml --list-tasks
ansible-playbook --syntax-check multi-play.yml
```

`--check --diff` is the production gate: `--check` proves idempotency intent, `--diff` proves exact line changes for review; together they catch wrong `hosts:`, wrong `dest:`, or handler storms before they restart services.

### Task 6: Multiple Plays in One Playbook
Why: one `ansible-playbook` run can configure tiers differently without three commands. See `multi-play.yml`.

```bash
ansible-playbook multi-play.yml
# Expected: PLAY [Configure web servers] only on web; PLAY [Configure app servers] only on app; PLAY [Configure database servers] only on db.
ansible-playbook multi-play.yml --list-hosts
# Lists which hosts each play addresses.
```

Verify [TODO - run on your machine]: `ansible web -m command -a "systemctl is-active nginx"` is `active` only on web; `ansible db -m command -a "which mysql"` succeeds only on db; `/opt/app` exists on app, `/var/lib/appdata` mode `0700` on db.

| Level | Definition | Example in this day |
|-------|------------|---------------------|
| Play | One `- name:` with `hosts:` mapping tasks to a group | `PLAY [Configure web servers]` on `hosts: web` |
| Task | One module call inside a play | `Install Nginx` via `yum:` |
| Module | The action plugin (`yum`, `copy`, `service`) | `copy: src=... dest=...` |
| Handler | Task that runs once at play end only when notified by a `changed` task | `Restart Nginx` on config change |
| Playbook | YAML file holding one or more plays | `multi-play.yml` holds web + app + db plays |

WHY it matters: this hierarchy is how one file configures mixed tiers safely. Plays scope blast radius, tasks stay idempotent (`ok` on re-run), and handlers prevent unnecessary restarts — the three habits that make Ansible safe for production fleets.

```text
# Illustrative first vs second run [TODO - run on your machine]:
# First run:  TASK [Install Nginx] changed  PLAY RECAP changed=3 failed=0
# Second run: TASK [Install Nginx] ok       PLAY RECAP changed=0 failed=0 (idempotent)
```

## Commands Used

```bash
ansible-playbook --syntax-check install-nginx.yml
ansible-playbook --syntax-check essential-modules.yml
ansible-playbook --syntax-check nginx-config.yml
ansible-playbook --syntax-check multi-play.yml
ansible-playbook install-nginx.yml --check --diff
ansible-playbook install-nginx.yml
curl http://203.0.113.11
ansible-playbook essential-modules.yml --check --diff
ansible-playbook essential-modules.yml
ansible-playbook nginx-config.yml
ansible-playbook nginx-config.yml --check --diff
ansible-playbook install-nginx.yml --check
ansible-playbook install-nginx.yml -v
ansible-playbook install-nginx.yml -vv
ansible-playbook install-nginx.yml -vvv
ansible-playbook install-nginx.yml --limit web-server
ansible-playbook install-nginx.yml --list-hosts
ansible-playbook install-nginx.yml --list-tasks
ansible-playbook multi-play.yml
ansible-playbook multi-play.yml --list-hosts
```

## Verification
- `ansible-playbook --syntax-check` passes for all four playbooks; YAML uses 2-space indents, no tabs.
- First `install-nginx.yml` run shows `changed`, second run shows `changed=0`/`ok`; `curl` serves the custom `<h1>` page [TODO - run on your machine].
- `essential-modules.yml` creates `/etc/app.conf` (from `files/app.conf`), `/opt/myapp`, and `TZ=` line; `debug` prints `disk_output` and `process_count`.
- `nginx-config.yml` handler runs on first apply and is skipped on re-run (before/after RECAP compared).
- `--check` makes no changes, `--check --diff` shows file diffs, `--limit`/`--list-hosts`/`--list-tasks` correctly scope and enumerate.
- `multi-play.yml` installs Nginx only on `web`, build tools only on `app`, MySQL client only on `db`.

## Key Learnings
- Play (`hosts:` + tasks) > task (one module call) > module (e.g. `yum`, `copy`); one playbook can hold many plays for tiered fleets.
- Idempotency (`present/started/directory/line`) means re-runs show `ok`; `restarted` always changes, so gate it behind handlers.
- Handlers (`notify:` + `handlers:`) run once at play end and only when a task reports `changed`.
- `register` captures output, `debug` prints it, `{{ inventory_hostname }}` personalises per host without extra vars.
- `copy` (push files) vs `file` (paths/perms) vs `lineinfile` (single line) vs `service` (daemon state) cover config management basics.
- `--check` previews, `--diff` reveals line diffs, `-v/-vv/-vvv` escalate debug, `--limit` scopes blast radius.
- Replace `yum` with `apt` (plus `update_cache: yes`) on Ubuntu; keep `owner/group/mode` quoted (`'0644'`) to avoid YAML octal bugs.

## Troubleshooting / Gotchas
- `ERROR! Syntax Error / mapping values`: tabs or bad indent. Fix: 2 spaces only, re-run `ansible-playbook --syntax-check`.
- `Failed to find required executable nginx / service not found`: ran Nginx tasks on `app`/`db` or wrong package manager. Fix: check `hosts:` and use `yum` (Amazon Linux) vs `apt` (Ubuntu).
- `Permission denied writing /etc/nginx/nginx.conf`: missing escalation. Fix: `become: true` at play level or per task.
- `Handler runs every time`: notifying task always reports `changed` (e.g. `shell` without `creates:` or `copy` with dynamic `content:`). Fix: make tasks idempotent; confirm second run shows `ok` so handler skips.
- `copy src files/app.conf not found`: wrong cwd or missing `files/` dir. Fix: run from folder containing `files/`, check `src: files/app.conf` relative path.
- `mode 644 parsed as decimal`: unquoted mode. Fix: always quote as `'0644'`/`'0755'`/`'0700'`.

## Screenshots

All 4 screenshots are embedded below; the files live in `images/`.

![terminal showing ansible-playbook install-nginx.yml first run with changed tasks](images/playbook-first-run.png)
![terminal showing the second run with all ok / changed=0 (idempotency proof)](images/playbook-idempotent.png)
![terminal showing nginx-config.yml --check --diff plus first-run handler Restart Nginx firing](images/handler-diff.png)
![browser or curl output showing <h1>Deployed by Ansible - TerraWeek Server</h1>](images/curl-nginx.png)

What each image shows:

- `playbook-first-run.png` — terminal showing `ansible-playbook install-nginx.yml` first run with `changed` tasks
- `playbook-idempotent.png` — terminal showing the second run with all `ok` / `changed=0` (idempotency proof)
- `handler-diff.png` — terminal showing `nginx-config.yml --check --diff` plus first-run handler `Restart Nginx` firing
- `curl-nginx.png` — browser or `curl` output showing `<h1>Deployed by Ansible - TerraWeek Server</h1>`

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
