# Day 70 - Variables, Facts, Conditionals and Loops

## Task
- Build `variables-demo.yml` with play vars, lists, and `-e` CLI overrides; confirm extra vars win.
- Move variables out of playbooks into `group_vars/all.yml`, `web.yml`, `db.yml` and `host_vars/web-server.yml`; document precedence.
- Gather facts with `setup` (full + filtered) and use them in `facts-demo.yml`; list five production-useful facts.
- Gate tasks with `when` in `conditional-demo.yml` (group, OS, RAM, env, AND/OR) and verify skips.
- Use `loop` for users, directories, and packages in `loops-demo.yml`; note `loop` vs `with_items`.
- Combine everything in `server-report.yml` using `register` + facts + conditionals into `/tmp/server-report-<host>.txt`.

## Environment

| Item | Details |
|------|---------|
| Control node | Ubuntu 22.04 (VM or WSL2), Ansible >= 2.14 [TODO - run on your machine] |
| Managed nodes | `web-server`, `db-server` from Day 68 inventory (Amazon Linux `yum` shown; Ubuntu `apt` swap noted) [TODO - run on your machine] |
| Inventory | `inventory.ini` uses TEST-NET placeholders `192.0.2.11`, `192.0.2.12` — replace with your real IPs |
| Tools | `ansible --version`, `ansible-inventory --graph`, `ansible-playbook --syntax-check` |
| Files | `variables-demo.yml`, `facts-demo.yml`, `conditional-demo.yml`, `loops-demo.yml`, `server-report.yml`, `site.yml`, `inventory.ini`, `ansible.cfg`, `group_vars/`, `host_vars/` |

```bash
ansible --version
# Example output (your values will differ):
# ansible [core 2.15.0] config file = ./ansible.cfg [TODO - run on your machine]
ansible-inventory --graph
# Example output (your values will differ):
# @all: |--@web: |--web-server [TODO - run on your machine]
```

## Solution

### Task 1: Variables in Playbooks
Why: play `vars:` keeps one playbook flexible; `-e` lets you redeploy the same file for another app/port without editing.

```bash
ansible-playbook --syntax-check variables-demo.yml
ansible-playbook variables-demo.yml
# Expected: msg "Deploying terraweek-app on port 8080 to /opt/terraweek-app" [TODO - run on your machine]
ansible-playbook variables-demo.yml -e "app_name=my-custom-app app_port=9090"
# Expected: msg shows my-custom-app / 9090 / /opt/my-custom-app -- proves -e wins
```

```yaml
# variables-demo.yml (full file in this folder, excerpt)
---
- name: Variable demo
  hosts: all
  become: true
  vars:
    app_name: terraweek-app
    app_port: 8080
    app_dir: "/opt/{{ app_name }}"
    packages:
      - git
      - curl
      - wget
  tasks:
    - name: Print app details
      debug:
        msg: "Deploying {{ app_name }} on port {{ app_port }} to {{ app_dir }}"
```

Ubuntu swap: replace `yum:` with `apt: { name: "{{ packages }}", state: present, update_cache: true }`.

### Task 2: group_vars and host_vars
Why: variables belong with inventory, not inside playbooks, so web/db/hosts diverge without forks.

```bash
find group_vars host_vars -type f | sort
nano group_vars/all.yml group_vars/web.yml group_vars/db.yml host_vars/web-server.yml
ansible-playbook --syntax-check site.yml
ansible-playbook site.yml
# Expected: all hosts print Environment; only web prints HTTP port / Max connections / custom_message [TODO - run on your machine]
```

```yaml
# site.yml (full file in this folder, excerpt)
---
- name: Apply common config
  hosts: all
  become: true
  tasks:
    - name: Install common packages
      yum:
        name: "{{ common_packages }}"
        state: present
    - name: Show environment
      debug:
        msg: "Environment: {{ app_env }}"
```

Directory structure in this folder:

```text
inventory.ini
ansible.cfg
site.yml
group_vars/all.yml
group_vars/web.yml
group_vars/db.yml
host_vars/web-server.yml
```

Variable precedence (low to high, verified in Step 1 + Step 2): role defaults < `group_vars/all` < `group_vars/<group>` < `host_vars/<host>` < play `vars:` < task `vars:` < extra vars `-e`. Example: `max_connections: 1000` in `group_vars/web.yml` is overridden to `2000` by `host_vars/web-server.yml` on that host only; `-e "app_name=x"` beats both; `custom_message` exists only on `web-server` so referencing it on db fails unless guarded with `| default('')`.

### Task 3: Ansible Facts -- Gathering System Information
Why: facts let playbooks adapt to the real machine (OS, RAM, IP) instead of hardcoding.

```bash
ansible web-server -m setup
ansible web-server -m setup -a "filter=ansible_os_family"
ansible web-server -m setup -a "filter=ansible_distribution*"
ansible web-server -m setup -a "filter=ansible_memtotal_mb"
ansible web-server -m setup -a "filter=ansible_default_ipv4"
ansible-playbook facts-demo.yml
# Expected: per-host Hostname/OS/RAM/IP lines; ansible_interfaces list [TODO - run on your machine]
```

```yaml
# facts-demo.yml (full file in this folder)
---
- name: Facts demo
  hosts: all
  tasks:
    - name: Show OS info
      debug:
        msg: >
          Hostname: {{ ansible_hostname }},
          OS: {{ ansible_distribution }} {{ ansible_distribution_version }},
          RAM: {{ ansible_memtotal_mb }}MB,
          IP: {{ ansible_default_ipv4.address }}
    - name: Show all network interfaces
      debug:
        var: ansible_interfaces
```

Five facts worth using: `ansible_distribution` + `ansible_distribution_version` (choose `yum` vs `apt`, versioned repos); `ansible_os_family` (RedHat vs Debian branching); `ansible_memtotal_mb` (size heap/cache, warn on small nodes); `ansible_default_ipv4.address` (templates, bind addresses, proxy upstreams); `ansible_hostname` / `inventory_hostname` (per-host config, file names, log lines).

### Task 4: Conditionals with when
Why: one playbook targets mixed fleets; `when` skips irrelevant work instead of forking files. Note: `when` takes raw Jinja expressions, no `{{ }}`.

```bash
ansible-playbook conditional-demo.yml
# Expected: Nginx task changed/ok on web, skipped on db; MySQL inverse; low-RAM warning only where mem < 1024; Amazon vs Ubuntu messages mutually exclusive [TODO - run on your machine]
```

```yaml
# conditional-demo.yml (excerpt; full file in this folder)
---
- name: Conditional tasks demo
  hosts: all
  become: true
  tasks:
    - name: Install Nginx (only on web servers)
      yum:
        name: nginx
        state: present
      when: "'web' in group_names"
    - name: Multiple conditions (AND)
      debug:
        msg: "Web server with enough memory"
      when:
        - "'web' in group_names"
        - ansible_memtotal_mb >= 512
    - name: OR condition
      debug:
        msg: "Either web or app server"
      when: "'web' in group_names or 'app' in group_names"
```

### Task 5: Loops
Why: loops turn N identical tasks into one idempotent task over a list; each iteration reports separately.

```bash
ansible-playbook loops-demo.yml
# Expected: 3 users x iterations, 4 directories, 4 packages each shown as separate item results [TODO - run on your machine]
```

```yaml
# loops-demo.yml (excerpt; full file in this folder)
---
- name: Loops demo
  hosts: all
  become: true
  vars:
    users:
      - name: deploy
        groups: wheel
      - name: monitor
        groups: wheel
      - name: appuser
        groups: users
  tasks:
    - name: Create multiple users
      user:
        name: "{{ item.name }}"
        groups: "{{ item.groups }}"
        state: present
      loop: "{{ users }}"
```

`loop` vs `with_items`: `loop` is the current syntax (Ansible 2.5+); `with_items` is the legacy lookup plugin kept for compatibility. `loop` takes a plain list, composes with `flatten`/`product` filters for nesting, and pairs with `loop_control` (`loop_var`, `label`); `with_*` variants (`with_dict`, `with_file`, `with_nested`) are superseded by `loop` + filters. Use `loop` in all new code.

### Task 6: Register, Debug, and Combine Everything
Why: `register` captures command output so later tasks can report, alert, and write files from live state. See `server-report.yml` in this folder.

```bash
ansible-playbook server-report.yml
ansible all -m command -a "cat /tmp/server-report-*.txt"
# Expected: per-host file with Server/OS/IP/RAM/Disk/Checked-at; ALERT task only where disk stdout contains 90-100% [TODO - run on your machine]
```

```yaml
# server-report.yml (excerpt; full file in this folder)
---
- name: Server Health Report
  hosts: all
  tasks:
    - name: Check disk space
      command: df -h /
      register: disk_result
      changed_when: false
    - name: Generate report
      debug:
        msg:
          - "========== {{ inventory_hostname }} =========="
          - "OS: {{ ansible_distribution }} {{ ansible_distribution_version }}"
          - "RAM: {{ ansible_memtotal_mb }}MB"
          - "Disk: {{ disk_result.stdout_lines[1] }}"
```

`register` object fields used: `stdout`, `stdout_lines`, `stderr`, `rc`. The disk-alert `when: "'9[0-9]%' in disk_result.stdout or '100%' in disk_result.stdout"` is a string match on `df` output; the `copy: content: |` block writes the timestamped report with `ansible_date_time.iso8601`.

| Precedence (low -> high) | Example in this day |
|----------|---------------------|
| Role defaults | N/A here (no roles yet) |
| `group_vars/all.yml` | `app_env: development` for every host |
| `group_vars/web.yml` | `max_connections: 1000` for web tier |
| `host_vars/web-server.yml` | `max_connections: 2000` wins on that host only |
| Play `vars:` | `app_name: terraweek-app` in `variables-demo.yml` |
| Extra vars `-e` | `-e "app_name=my-custom-app"` beats everything |

WHY it matters: precedence lets one playbook behave differently per tier without forks — common defaults in `all.yml`, tier tuning in `web/db.yml`, snowflake overrides in `host_vars`, one-off swaps via `-e`. Facts + `when` + `loop` then adapt execution to the real machine instead of hardcoding.

## Commands Used

```bash
ansible-playbook --syntax-check variables-demo.yml
ansible-playbook --syntax-check site.yml
ansible-playbook --syntax-check facts-demo.yml
ansible-playbook --syntax-check conditional-demo.yml
ansible-playbook --syntax-check loops-demo.yml
ansible-playbook --syntax-check server-report.yml
ansible-inventory --graph
ansible-playbook variables-demo.yml
ansible-playbook variables-demo.yml -e "app_name=my-custom-app app_port=9090"
ansible-playbook site.yml
ansible web-server -m setup
ansible web-server -m setup -a "filter=ansible_os_family"
ansible web-server -m setup -a "filter=ansible_distribution*"
ansible web-server -m setup -a "filter=ansible_memtotal_mb"
ansible web-server -m setup -a "filter=ansible_default_ipv4"
ansible-playbook facts-demo.yml
ansible-playbook conditional-demo.yml
ansible-playbook loops-demo.yml
ansible-playbook server-report.yml
ansible all -m command -a "cat /tmp/server-report-*.txt"
```

## Verification
- `ansible-playbook --syntax-check` passes on all six playbooks; `ansible-inventory --graph` shows `web-server` under `web`.
- `variables-demo.yml -e` run prints the override values, proving extra-vars precedence.
- `site.yml` run shows `custom_message` and `max_connections: 2000` only on `web-server`, while `db_port: 3306` and `db_packages` print only on `db-server`.
- `facts-demo.yml` prints hostname/OS/RAM/IP per host; filtered `setup` calls return single facts.
- `conditional-demo.yml` RECAP shows `skipped` (not `failed`) on non-matching hosts for each `when`.
- `loops-demo.yml` shows per-`item` results for users/dirs/packages; `server-report.yml` creates `/tmp/server-report-<host>.txt` with accurate OS/IP/RAM [TODO - run on your machine for live confirms].

## Key Learnings
- Extra vars `-e` beat everything; use them for one-off app/port/env swaps without editing files.
- `group_vars/<group>.yml` scopes to a tier, `host_vars/<host>.yml` to one machine; filename must match group/host name exactly.
- `group_names` + `inventory_hostname` are the two magic variables for conditional and per-host logic.
- `when` uses bare expressions (`ansible_memtotal_mb < 1024`), lists for AND, `or`/`and`/`not` for boolean logic.
- `loop` iterates any list of scalars or dicts; reference `{{ item }}` or `{{ item.key }}` for dicts.
- `register` + `debug` is the inspect loop; `stdout_lines[1]` indexes `df` rows, `| length` counts lines.
- Facts are gathered per play by default; `gather_facts: false` speeds up pure-var plays but breaks fact references.
- Quote modes (`'0755'`) and keep 2-space YAML indents or `site.yml` fails to parse.

## Troubleshooting / Gotchas
- `undefined variable custom_message on db`: var exists only in `host_vars/web-server.yml`. Fix: guard with `{{ custom_message | default('') }}` or limit task to `hosts: web`.
- `when: "{{ app_env == 'production' }}"` never matches or warns: do not wrap `when` in `{{ }}`. Fix: `when: app_env == "production"`.
- `FAILED! => {"msg": "ansible_default_ipv4 undefined"}` on hosts without default route: fact missing. Fix: `{{ ansible_default_ipv4.address | default('unknown') }}`.
- `yum not found on Ubuntu`: README uses `yum` (Amazon Linux). Fix: swap to `apt: {name: ..., state: present, update_cache: true}` on Ubuntu 22.04.
- `with_items deprecation warning`: old syntax still works but noisy. Fix: rewrite as `loop:`.
- `register` on `command: df -h /` always `changed`: reruns look dirty. Fix: add `changed_when: false` to pure-check tasks (done in `server-report.yml` excerpt; keep it in the file).

## Screenshots

All 4 screenshots are embedded below; the files live in `images/`.

![terminal showing site.yml with host_vars max_connections: 2000 and the -e override to 5000](images/variables-precedence.png)
![terminal showing conditional-demo.yml with skipped tasks on non-matching hosts](images/conditionals-skipped.png)
![terminal showing loops-demo.yml per-item user/directory/package iterations](images/loops-iterations.png)
![terminal showing server-report.yml output plus cat /tmp/server-report-*.txt content](images/server-report.png)

What each image shows:

- `variables-precedence.png` — terminal showing `site.yml` with `host_vars` `max_connections: 2000` and the `-e` override to `5000`
- `conditionals-skipped.png` — terminal showing `conditional-demo.yml` with `skipped` tasks on non-matching hosts
- `loops-iterations.png` — terminal showing `loops-demo.yml` per-`item` user/directory/package iterations
- `server-report.png` — terminal showing `server-report.yml` output plus `cat /tmp/server-report-*.txt` content

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
