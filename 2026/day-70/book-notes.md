## Day 70 — Variables, Facts, Conditionals and Loops

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Build `variables-demo.yml` with play vars, lists, and `-e` CLI overrides; confirm extra vars win.
- Move variables out of playbooks into `group_vars/all.yml`, `web.yml`, `db.yml` and `host_vars/web-server.yml`; document precedence.
- Gather facts with `setup` (full + filtered) and use them in `facts-demo.yml`; list five production-useful facts.
- Gate tasks with `when` in `conditional-demo.yml` (group, OS, RAM, env, AND/OR) and verify skips.
- Use `loop` for users, directories, and packages in `loops-demo.yml`; note `loop` vs `with_items`.
- Combine everything in `server-report.yml` using `register` + facts + conditionals into `/tmp/server-report-<host>.txt`.

### Solution

#### Task 1: Variables in Playbooks

Why: play `vars:` keeps one playbook flexible; `-e` lets you redeploy the same file for another app/port without editing.

Ubuntu swap: replace `yum:` with `apt: { name: "{{ packages }}", state: present, update_cache: true }`.

#### Task 2: group_vars and host_vars

Why: variables belong with inventory, not inside playbooks, so web/db/hosts diverge without forks.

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

![terminal showing `site.yml` with host_vars `max_connections: 2000` and the `-e` override to `5000`](images/variables-precedence.png)

*Figure 70.1 — terminal showing `site.yml` with host_vars `max_connections: 2000` and the `-e` override to `5000`*

#### Task 3: Ansible Facts -- Gathering System Information

Why: facts let playbooks adapt to the real machine (OS, RAM, IP) instead of hardcoding.

Five facts worth using: `ansible_distribution` + `ansible_distribution_version` (choose `yum` vs `apt`, versioned repos); `ansible_os_family` (RedHat vs Debian branching); `ansible_memtotal_mb` (size heap/cache, warn on small nodes); `ansible_default_ipv4.address` (templates, bind addresses, proxy upstreams); `ansible_hostname` / `inventory_hostname` (per-host config, file names, log lines).

#### Task 4: Conditionals with when

Why: one playbook targets mixed fleets; `when` skips irrelevant work instead of forking files. Note: `when` takes raw Jinja expressions, no `{{ }}`.

![terminal showing `conditional-demo.yml` with `skipped` tasks on non-matching hosts](images/conditionals-skipped.png)

*Figure 70.2 — terminal showing `conditional-demo.yml` with `skipped` tasks on non-matching hosts*

#### Task 5: Loops

Why: loops turn N identical tasks into one idempotent task over a list; each iteration reports separately.

`loop` vs `with_items`: `loop` is the current syntax (Ansible 2.5+); `with_items` is the legacy lookup plugin kept for compatibility. `loop` takes a plain list, composes with `flatten`/`product` filters for nesting, and pairs with `loop_control` (`loop_var`, `label`); `with_*` variants (`with_dict`, `with_file`, `with_nested`) are superseded by `loop` + filters. Use `loop` in all new code.

![terminal showing `loops-demo.yml` per-`item` user/directory/package iterations](images/loops-iterations.png)

*Figure 70.3 — terminal showing `loops-demo.yml` per-`item` user/directory/package iterations*

#### Task 6: Register, Debug, and Combine Everything

Why: `register` captures command output so later tasks can report, alert, and write files from live state. See `server-report.yml` in this folder.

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

![terminal showing `server-report.yml` output plus `cat /tmp/server-report-*.txt` content](images/server-report.png)

*Figure 70.4 — terminal showing `server-report.yml` output plus `cat /tmp/server-report-*.txt` content*

### Verification

- `ansible-playbook --syntax-check` passes on all six playbooks; `ansible-inventory --graph` shows `web-server` under `web`.
- `variables-demo.yml -e` run prints the override values, proving extra-vars precedence.
- `site.yml` run shows `custom_message` and `max_connections: 2000` only on `web-server`, while `db_port: 3306` and `db_packages` print only on `db-server`.
- `facts-demo.yml` prints hostname/OS/RAM/IP per host; filtered `setup` calls return single facts.
- `conditional-demo.yml` RECAP shows `skipped` (not `failed`) on non-matching hosts for each `when`.
- `loops-demo.yml` shows per-`item` results for users/dirs/packages; `server-report.yml` creates `/tmp/server-report-<host>.txt` with accurate OS/IP/RAM _pending_.

### Key Learnings

- Extra vars `-e` beat everything; use them for one-off app/port/env swaps without editing files.
- `group_vars/<group>.yml` scopes to a tier, `host_vars/<host>.yml` to one machine; filename must match group/host name exactly.
- `group_names` + `inventory_hostname` are the two magic variables for conditional and per-host logic.
- `when` uses bare expressions (`ansible_memtotal_mb < 1024`), lists for AND, `or`/`and`/`not` for boolean logic.
- `loop` iterates any list of scalars or dicts; reference `{{ item }}` or `{{ item.key }}` for dicts.
- `register` + `debug` is the inspect loop; `stdout_lines[1]` indexes `df` rows, `| length` counts lines.
- Facts are gathered per play by default; `gather_facts: false` speeds up pure-var plays but breaks fact references.
- Quote modes (`'0755'`) and keep 2-space YAML indents or `site.yml` fails to parse.

### Troubleshooting / Gotchas

- `undefined variable custom_message on db`: var exists only in `host_vars/web-server.yml`. Fix: guard with `{{ custom_message | default('') }}` or limit task to `hosts: web`.
- `when: "{{ app_env == 'production' }}"` never matches or warns: do not wrap `when` in `{{ }}`. Fix: `when: app_env == "production"`.
- `FAILED! => {"msg": "ansible_default_ipv4 undefined"}` on hosts without default route: fact missing. Fix: `{{ ansible_default_ipv4.address | default('unknown') }}`.
- `yum not found on Ubuntu`: README uses `yum` (Amazon Linux). Fix: swap to `apt: {name: ..., state: present, update_cache: true}` on Ubuntu 22.04.
- `with_items deprecation warning`: old syntax still works but noisy. Fix: rewrite as `loop:`.
- `register` on `command: df -h /` always `changed`: reruns look dirty. Fix: add `changed_when: false` to pure-check tasks (done in `server-report.yml` excerpt; keep it in the file).

**Code for this day:** [`ansible.cfg`](code/ansible.cfg), [`conditional-demo.yml`](code/conditional-demo.yml), [`facts-demo.yml`](code/facts-demo.yml), [`group_vars/all.yml`](code/group_vars/all.yml), [`group_vars/db.yml`](code/group_vars/db.yml), [`group_vars/web.yml`](code/group_vars/web.yml), [`host_vars/web-server.yml`](code/host_vars/web-server.yml), [`inventory.ini`](code/inventory.ini), [`loops-demo.yml`](code/loops-demo.yml), [`server-report.yml`](code/server-report.yml), [`site.yml`](code/site.yml), [`variables-demo.yml`](code/variables-demo.yml)


---


<a id="day-71-roles-galaxy-templates-and-vault"></a>
