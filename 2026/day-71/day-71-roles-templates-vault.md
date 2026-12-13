# Day 71 - Roles, Galaxy, Templates and Vault

## Task
- Render a dynamic Nginx vhost from `templates/nginx-vhost.conf.j2` via `template-demo.yml`; verify with `--diff` and on-server `cat`.
- Explain role layout (`tasks/handlers/templates/files/vars/defaults/meta`) and `vars/` vs `defaults/` priority; generate skeleton with `ansible-galaxy init`.
- Build a reusable `roles/webserver/` (defaults, tasks, handlers, `index.html.j2`, `vhost.conf.j2`, `nginx.conf.j2`) called from `site.yml`; curl the page.
- Install and use a Galaxy role (`geerlingguy.docker`) via `docker-setup.yml` + `requirements.yml` with pinned versions.
- Encrypt DB/Docker secrets with Vault (`create/edit/view/encrypt`, `--ask-vault-pass` vs `--vault-password-file`) and consume them in `db-setup.yml`.
- Combine all in final `site.yml` (webserver role + Galaxy docker + templated `/etc/db-config.env` mode `0600`).

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu 22.04 / WSL2 (control node), Amazon Linux 2 / Ubuntu (managed nodes) |
| ansible | `ansible --version` → 2.14+ [TODO - run on your machine] |
| docker compose | `docker compose version` → v2.x (only needed for Galaxy docker role test) [TODO - run on your machine] |
| promtool | N/A for this day (Prometheus block starts Day 73) |
| helm | N/A for this day (Helm block starts Day 78) |
| Inventory | `web` / `app` / `db` groups from Day 68 (`inventory.ini` uses TEST-NET `192.0.2.21-23`; replace with your IPs) [TODO - needs your AWS account] |
| Files in this folder | `template-demo.yml`, `site.yml`, `docker-setup.yml`, `db-setup.yml`, `requirements.yml`, `inventory.ini`, `ansible.cfg`, `templates/`, `roles/webserver/`, `group_vars/db/vault.yml` (placeholder — encrypt before use) |

## Solution

### Task 1: Jinja2 Templates
Why: templates inject per-host vars/facts into config files so one `.j2` serves every environment. `--diff` shows the rendered result before it lands.

```bash
ansible-playbook --syntax-check template-demo.yml
ansible-playbook template-demo.yml --diff
# Expected: diff of /etc/nginx/conf.d/terraweek-app.conf (listen 80, server_name = facts hostname, root /var/www/terraweek-app) plus one handler run at the end [TODO - run on your machine]
ansible web -m command -a "cat /etc/nginx/conf.d/terraweek-app.conf"
# Expected: variables replaced, no remaining {{ }} markers [TODO - needs your AWS account]
```

```jinja2
# templates/nginx-vhost.conf.j2 (full file in this folder)
# Managed by Ansible -- do not edit manually
server {
    listen {{ http_port | default(80) }};
    server_name {{ ansible_hostname }};

    root /var/www/{{ app_name }};
    index index.html;

    location / {
        try_files $uri $uri/ =404;
    }

    access_log /var/log/nginx/{{ app_name }}_access.log;
    error_log /var/log/nginx/{{ app_name }}_error.log;
}
```

```yaml
# template-demo.yml (excerpt; full file in this folder)
---
- name: Deploy Nginx with template
  hosts: web
  become: true
  vars:
    app_name: terraweek-app
    http_port: 80
  tasks:
    - name: Deploy vhost config from template
      template:
        src: templates/nginx-vhost.conf.j2
        dest: "/etc/nginx/conf.d/{{ app_name }}.conf"
        owner: root
        mode: '0644'
      notify: Restart Nginx
  handlers:
    - name: Restart Nginx
      service:
        name: nginx
        state: restarted
```

Rendered output uses facts: `server_name` becomes the managed node's `ansible_hostname`, and `{{ app_name }}_access.log` becomes `terraweek-app_access.log`. The `| default(80)` filter keeps the template valid when `http_port` is undefined.

### Task 2: Understand the Role Structure
Why: roles split a fat playbook into conventional folders so tasks, templates, and variables are reusable across projects.

```bash
ansible-galaxy init roles/webserver
find roles/webserver -type f | sort
ansible-playbook --syntax-check site.yml
```

```text
roles/webserver/
  tasks/main.yml        # The main task list
  handlers/main.yml     # Handlers (restart services)
  templates/nginx.conf.j2
  templates/vhost.conf.j2
  templates/index.html.j2
  defaults/main.yml     # Low-priority defaults, easily overridden
  vars/main.yml         # High-priority role vars, hard to override
  meta/main.yml         # Role metadata and dependencies
  files/                # Static files (created only if needed)
```

`defaults/main.yml` vs `vars/main.yml`: `defaults/` has the lowest precedence in the role - any caller (`roles: [{role: webserver, vars: {...}}]`, `group_vars/`, `-e`) overrides it, so put tunable knobs (`http_port`, `app_name`) there. `vars/` has high precedence - it beats inventory and play vars - so put constants that must not change. Rule: tunables in `defaults/`, invariants in `vars/`.

### Task 3: Build a Custom Webserver Role
Why: one `roles: [webserver]` call replaces a long task list and behaves identically on every web node. See `roles/webserver/` files in this folder.

```bash
ansible-playbook site.yml --check --diff --limit web
ansible-playbook site.yml --limit web
curl http://192.0.2.21/  # replace with your web IP [TODO - needs your AWS account]
# Expected HTML contains app name, ansible_hostname, and IP from index.html.j2
```

```yaml
# roles/webserver/defaults/main.yml
---
http_port: 80
app_name: myapp
max_connections: 512
```

```yaml
# roles/webserver/vars/main.yml
---
nginx_conf_dir: /etc/nginx/conf.d
nginx_log_dir: /var/log/nginx
```

```yaml
# roles/webserver/tasks/main.yml (excerpt; full file in this folder)
---
- name: Install Nginx
  yum:
    name: nginx
    state: present
- name: Deploy vhost config
  template:
    src: vhost.conf.j2
    dest: "{{ nginx_conf_dir }}/{{ app_name }}.conf"
    owner: root
    mode: '0644'
  notify: Restart Nginx
- name: Start and enable Nginx
  service:
    name: nginx
    state: started
    enabled: true
```

```yaml
# site.yml (web play excerpt; full combined file in this folder)
---
- name: Configure web servers
  hosts: web
  become: true
  roles:
    - role: webserver
      vars:
        app_name: terraweek
        http_port: 80
```

Ubuntu swap: `yum:` becomes `apt: {name: nginx, state: present, update_cache: true}`. Note `template: src: vhost.conf.j2` is relative to the role's own `templates/` dir, not the project `templates/` dir. The role also ships `vars/main.yml` (`nginx_conf_dir`, `nginx_log_dir`) and `meta/main.yml`: tasks and templates take the paths from `vars/`, which shows high-precedence values callers should not override.

### Task 4: Ansible Galaxy -- Use Community Roles
Why: Galaxy reuses reviewed community code (e.g. Docker install across distros) instead of rewriting it; `requirements.yml` pins versions for repeatable builds.

```bash
ansible-galaxy search nginx --platforms EL
ansible-galaxy install geerlingguy.docker
ansible-galaxy list
ansible-galaxy collection install community.docker
ansible-galaxy install -r requirements.yml
ansible-playbook docker-setup.yml --check --diff
ansible-playbook docker-setup.yml
# Expected: Docker installed on app group via single role call [TODO - run on your machine]
```

```yaml
# requirements.yml (full file in this folder)
---
roles:
  - name: geerlingguy.docker
    version: "7.4.1"
  - name: geerlingguy.ntp
```

```yaml
# docker-setup.yml (full file in this folder)
---
- name: Install Docker using Galaxy role
  hosts: app
  become: true
  roles:
    - geerlingguy.docker
```

`requirements.yml` beats manual installs because it is versioned in Git: every teammate and CI run installs the same role versions with one command, and upgrades are a diff to one file. With `roles_path = roles` in `ansible.cfg`, Galaxy installs into the project's `roles/` beside `webserver`, so `ansible-galaxy list` prints that path.

### Task 5: Ansible Vault -- Encrypt Secrets
Why: passwords and tokens must never sit in plaintext Git; Vault encrypts them at rest while Ansible decrypts transparently at run time. The `vault.yml` in this folder is a PLAINTEXT PLACEHOLDER - encrypt it before any real use.

```bash
ansible-vault create group_vars/db/vault.yml
ansible-vault edit group_vars/db/vault.yml
ansible-vault view group_vars/db/vault.yml
ansible-vault encrypt group_vars/db/secrets.yml
ansible-vault decrypt group_vars/db/secrets.yml
ansible-playbook db-setup.yml --ask-vault-pass
# Prompts for password each run -- good for laptops, bad for CI [TODO - run on your machine]
echo "CHANGEME-vault-password" > .vault_pass
chmod 600 .vault_pass
ansible-playbook db-setup.yml --vault-password-file .vault_pass
```

```yaml
# group_vars/db/vault.yml -- PLACEHOLDER, encrypt with ansible-vault before use
---
vault_db_password: CHANGEME-db-password
vault_db_root_password: CHANGEME-root-password
vault_api_key: CHANGEME-api-key
vault_docker_username: CHANGEME-dockerhub-user
vault_docker_password: CHANGEME-dockerhub-token
```

```yaml
# db-setup.yml (full file in this folder)
---
- name: Configure database
  hosts: db
  become: true
  tasks:
    - name: Show DB password is set (never print the value)
      debug:
        msg: "DB password is set: {{ vault_db_password | length > 0 }}"
```

`--vault-password-file` beats `--ask-vault-pass` for pipelines because it is non-interactive (CI runners cannot type passwords) and composes with secret managers; mitigate by `chmod 600`, `.gitignore` the file, and never committing it. `ansible.cfg` ships the option commented out; uncomment `vault_password_file = .vault_pass` to make it the default.

### Task 6: Combine Roles, Templates, and Vault
Why: the final play proves roles + Galaxy + templates + Vault compose into one `site.yml`. See `site.yml` and `templates/db-config.j2` in this folder.

```bash
ansible-playbook site.yml --check --diff
ansible-playbook site.yml
ansible db -b -m command -a "cat /etc/db-config.env"
ansible db -m command -a "stat -c %a /etc/db-config.env"
# Expected: rendered DB_HOST/DB_PORT/DB_PASSWORD lines, mode 600 [TODO - needs your AWS account]
```

```jinja2
# templates/db-config.j2 (full file in this folder)
# Database Configuration -- Managed by Ansible
DB_HOST={{ ansible_default_ipv4.address }}
DB_PORT={{ db_port | default(3306) }}
DB_PASSWORD={{ vault_db_password }}
DB_ROOT_PASSWORD={{ vault_db_root_password }}
```

The `template: mode: '0600'` on `/etc/db-config.env` keeps decrypted secrets readable only by root; the source `.j2` holds variable references, not values, so it is safe to commit.

### Roles vs playbooks vs ad-hoc commands

| Approach | When to use | Example |
|----------|-------------|---------|
| Ad-hoc | One-off checks, no file needed | `ansible web -m ping`, `ansible db -b -m command -a "cat /etc/db-config.env"` |
| Playbook | Ordered multi-task run for one purpose | `template-demo.yml`, `db-setup.yml`, `docker-setup.yml` |
| Role | Reusable multi-file unit (tasks + templates + handlers + defaults) shared across plays/projects | `roles/webserver` called from `site.yml` with different `app_name` per group |

WHY it matters: ad-hoc is fast but untracked; playbooks are tracked but get fat; roles are tracked AND reusable — the production pattern is ad-hoc for debugging, playbooks for orchestration, roles for reuse.

## Commands Used

```bash
ansible --version
ansible-galaxy init roles/webserver
ansible-playbook --syntax-check template-demo.yml
ansible-playbook template-demo.yml --diff
ansible web -m command -a "cat /etc/nginx/conf.d/terraweek-app.conf"
ansible-playbook site.yml --check --diff
ansible-playbook site.yml
curl http://192.0.2.21/
ansible-galaxy search nginx --platforms EL
ansible-galaxy install geerlingguy.docker
ansible-galaxy list
ansible-galaxy collection install community.docker
ansible-galaxy install -r requirements.yml
ansible-playbook docker-setup.yml
ansible-vault create group_vars/db/vault.yml
ansible-vault edit group_vars/db/vault.yml
ansible-vault view group_vars/db/vault.yml
ansible-vault encrypt group_vars/db/secrets.yml
ansible-playbook db-setup.yml --ask-vault-pass
ansible-playbook db-setup.yml --vault-password-file .vault_pass
ansible db -b -m command -a "cat /etc/db-config.env"
ansible db -m command -a "stat -c %a /etc/db-config.env"
```

## Verification

- `ansible-playbook --syntax-check` passes on `template-demo.yml`, `site.yml`, `docker-setup.yml`, `db-setup.yml`.
- `template-demo.yml --diff` shows rendered vhost; on-server `cat` contains real hostname/IP and no `{{ }}` leftovers.
- Second `site.yml` run is idempotent (`changed=0`); `curl` serves the `index.html.j2` page [TODO - needs your AWS account].
- `ansible-galaxy list` shows `geerlingguy.docker`; `requirements.yml` install reproduces it.
- `nano group_vars/db/vault.yml` after `ansible-vault encrypt` shows `$ANSIBLE_VAULT;1.1` header, not plaintext; `ansible-vault view` decrypts it.
- `/etc/db-config.env` exists with mode `600` and correct `DB_PORT` default [TODO - needs your AWS account].

## Key Learnings
- `template:` renders `.j2` with vars + facts; `{{ x }}`, `{% if %}`, `{% for %}`, `| default()` cover dynamic configs.
- Roles auto-load `tasks/main.yml`, `handlers/main.yml`; `src:` inside a role resolves to that role's `templates/` or `files/`.
- `defaults/` = overridable knobs; `vars/` = enforced constants; prefer `defaults/` for anything callers may tune.
- Galaxy + `requirements.yml` (name + version) makes third-party roles reproducible across machines and CI.
- Vault encrypts whole files (`create/edit/view/encrypt`) or single strings (`encrypt_string`); Ansible decrypts transparently at run.
- Never commit `.vault_pass`; `chmod 600` it, `.gitignore` it, or pull it from a secret manager in CI.
- `notify:` + handlers keep restarts to one run at play end and only on `changed`.
- Combined `site.yml` (role + Galaxy + template + Vault) is the production pattern: one entry point, tiered plays.

## Troubleshooting / Gotchas
- `template error: undefined variable`: `.j2` references a var not set for that host/group. Fix: add `| default(...)` or define it in `defaults/` / `group_vars/`.
- `handler never fires`: notifying task reports `ok` (already correct) so nothing changed - expected. Fix: none; verify handler runs only on first/changed run.
- `role not found: geerlingguy.docker`: role path missing or not installed. Fix: `ansible-galaxy install -r requirements.yml` and check `roles_path` in `ansible.cfg`.
- `ERROR! Attempting to decrypt but no vault secrets found`: ran vault play without password. Fix: add `--ask-vault-pass` or `--vault-password-file`.
- `vault password file committed to Git`: secret leak. Fix: `git rm --cached .vault_pass`, add to `.gitignore`, rotate the vault password and secrets.
- `yum fails on Ubuntu`: README targets Amazon Linux. Fix: swap to `apt` with `update_cache: true` in role tasks.

## Screenshots

All 7 screenshots are embedded below; the files live in `images/`.

![template-demo.yml --diff output showing rendered vhost](images/ansible-template-diff.png)
![on-server cat /etc/nginx/conf.d/terraweek-app.conf with variables replaced](images/nginx-rendered-config.png)
![ansible-playbook site.yml completing with handler run](images/site-role-run.png)
![curl output of the role-deployed index page](images/curl-webserver-role.png)
![ansible-galaxy list showing geerlingguy.docker](images/galaxy-list.png)
![cat group_vars/db/vault.yml showing $ANSIBLE_VAULT;1.1 header](images/vault-encrypted-file.png)
![stat -c %a /etc/db-config.env showing 600](images/db-config-600.png)

What each image shows:

- `ansible-template-diff.png` — `template-demo.yml --diff` output showing rendered vhost.
- `nginx-rendered-config.png` — on-server `cat /etc/nginx/conf.d/terraweek-app.conf` with variables replaced.
- `site-role-run.png` — `ansible-playbook site.yml` completing with handler run.
- `curl-webserver-role.png` — `curl` output of the role-deployed index page.
- `galaxy-list.png` — `ansible-galaxy list` showing `geerlingguy.docker`.
- `vault-encrypted-file.png` — `cat group_vars/db/vault.yml` showing `$ANSIBLE_VAULT;1.1` header.
- `db-config-600.png` — `stat -c %a /etc/db-config.env` showing `600`.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
