## Day 71 — Roles, Galaxy, Templates and Vault

> **Draft.** 2 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Render a dynamic Nginx vhost from `templates/nginx-vhost.conf.j2` via `template-demo.yml`; verify with `--diff` and on-server `cat`.
- Explain role layout (`tasks/handlers/templates/files/vars/defaults/meta`) and `vars/` vs `defaults/` priority; generate skeleton with `ansible-galaxy init`.
- Build a reusable `roles/webserver/` (defaults, tasks, handlers, `index.html.j2`, `vhost.conf.j2`, `nginx.conf.j2`) called from `site.yml`; curl the page.
- Install and use a Galaxy role (`geerlingguy.docker`) via `docker-setup.yml` + `requirements.yml` with pinned versions.
- Encrypt DB/Docker secrets with Vault (`create/edit/view/encrypt`, `--ask-vault-pass` vs `--vault-password-file`) and consume them in `db-setup.yml`.
- Combine all in final `site.yml` (webserver role + Galaxy docker + templated `/etc/db-config.env` mode `0600`).

![`template-demo.yml --diff` output showing rendered vhost.](images/ansible-template-diff.png)

*Figure 71.1 — `template-demo.yml --diff` output showing rendered vhost.*

### Solution

#### Task 1: Jinja2 Templates

Why: templates inject per-host vars/facts into config files so one `.j2` serves every environment. `--diff` shows the rendered result before it lands.

Rendered output uses facts: `server_name` becomes the managed node's `ansible_hostname`, and `{{ app_name }}_access.log` becomes `terraweek-app_access.log`. The `| default(80)` filter keeps the template valid when `http_port` is undefined.

#### Task 2: Understand the Role Structure

Why: roles split a fat playbook into conventional folders so tasks, templates, and variables are reusable across projects.

![on-server `cat /etc/nginx/conf.d/terraweek-app.conf` with variables replaced.](images/nginx-rendered-config.png)

*Figure 71.2 — on-server `cat /etc/nginx/conf.d/terraweek-app.conf` with variables replaced.*

`defaults/main.yml` vs `vars/main.yml`: `defaults/` has the lowest precedence in the role - any caller (`roles: [{role: webserver, vars: {...}}]`, `group_vars/`, `-e`) overrides it, so put tunable knobs (`http_port`, `app_name`) there. `vars/` has high precedence - it beats inventory and play vars - so put constants that must not change. Rule: tunables in `defaults/`, invariants in `vars/`.

#### Task 3: Build a Custom Webserver Role

Why: one `roles: [webserver]` call replaces a long task list and behaves identically on every web node. See `roles/webserver/` files in this folder.

Ubuntu swap: `yum:` becomes `apt: {name: nginx, state: present, update_cache: true}`. Note `template: src: vhost.conf.j2` is relative to the role's own `templates/` dir, not the project `templates/` dir. `vars/main.yml` holds the layout paths (`nginx_conf_dir`, `nginx_log_dir`) that tasks and templates read; `meta/main.yml` carries the Galaxy metadata.

![`ansible-playbook site.yml` completing with handler run.](images/site-role-run.png)

*Figure 71.3 — `ansible-playbook site.yml` completing with handler run.*

#### Task 4: Ansible Galaxy -- Use Community Roles

Why: Galaxy reuses reviewed community code (e.g. Docker install across distros) instead of rewriting it; `requirements.yml` pins versions for repeatable builds.

`requirements.yml` beats manual installs because it is versioned in Git: every teammate and CI run installs the same role versions with one command, and upgrades are a diff to one file. `roles_path = roles` sends installs into the project's `roles/` beside `webserver`.

![`curl` output of the role-deployed index page.](images/curl-webserver-role.png)

*Figure 71.4 — `curl` output of the role-deployed index page.*

#### Task 5: Ansible Vault -- Encrypt Secrets

Why: passwords and tokens must never sit in plaintext Git; Vault encrypts them at rest while Ansible decrypts transparently at run time. The `vault.yml` in this folder is a PLAINTEXT PLACEHOLDER - encrypt it before any real use.

`--vault-password-file` beats `--ask-vault-pass` for pipelines because it is non-interactive (CI runners cannot type passwords) and composes with secret managers; mitigate by `chmod 600`, `.gitignore` the file, and never committing it. `ansible.cfg` ships `vault_password_file = .vault_pass` commented out; uncomment it to make the file the default.

#### Task 6: Combine Roles, Templates, and Vault

Why: the final play proves roles + Galaxy + templates + Vault compose into one `site.yml`. See `site.yml` and `templates/db-config.j2` in this folder.

![`ansible-galaxy list` showing `geerlingguy.docker`.](images/galaxy-list.png)

*Figure 71.5 — `ansible-galaxy list` showing `geerlingguy.docker`.*

The `template: mode: '0600'` on `/etc/db-config.env` keeps decrypted secrets readable only by root; the source `.j2` holds variable references, not values, so it is safe to commit.

#### Roles vs playbooks vs ad-hoc commands

| Approach | When to use | Example |
|----------|-------------|---------|
| Ad-hoc | One-off checks, no file needed | `ansible web -m ping`, `ansible db -b -m command -a "cat /etc/db-config.env"` |
| Playbook | Ordered multi-task run for one purpose | `template-demo.yml`, `db-setup.yml`, `docker-setup.yml` |
| Role | Reusable multi-file unit (tasks + templates + handlers + defaults) shared across plays/projects | `roles/webserver` called from `site.yml` with different `app_name` per group |

![`cat group_vars/db/vault.yml` showing `$ANSIBLE_VAULT;1.1` header.](images/vault-encrypted-file.png)

*Figure 71.6 — `cat group_vars/db/vault.yml` showing `$ANSIBLE_VAULT;1.1` header.*

WHY it matters: ad-hoc is fast but untracked; playbooks are tracked but get fat; roles are tracked AND reusable — the production pattern is ad-hoc for debugging, playbooks for orchestration, roles for reuse.

### Verification

- `ansible-playbook --syntax-check` passes on `template-demo.yml`, `site.yml`, `docker-setup.yml`, `db-setup.yml`.
- `template-demo.yml --diff` shows rendered vhost; on-server `cat` contains real hostname/IP and no `{{ }}` leftovers.
- Second `site.yml` run is idempotent (`changed=0`); `curl` serves the `index.html.j2` page _pending_.
- `ansible-galaxy list` shows `geerlingguy.docker`; `requirements.yml` install reproduces it.
- `nano group_vars/db/vault.yml` after `ansible-vault encrypt` shows `$ANSIBLE_VAULT;1.1` header, not plaintext; `ansible-vault view` decrypts it.
- `/etc/db-config.env` exists with mode `600` and correct `DB_PORT` default _pending_.

### Key Learnings

- `template:` renders `.j2` with vars + facts; `{{ x }}`, `{% if %}`, `{% for %}`, `| default()` cover dynamic configs.
- Roles auto-load `tasks/main.yml`, `handlers/main.yml`; `src:` inside a role resolves to that role's `templates/` or `files/`.
- `defaults/` = overridable knobs; `vars/` = enforced constants; prefer `defaults/` for anything callers may tune.
- Galaxy + `requirements.yml` (name + version) makes third-party roles reproducible across machines and CI.
- Vault encrypts whole files (`create/edit/view/encrypt`) or single strings (`encrypt_string`); Ansible decrypts transparently at run.
- Never commit `.vault_pass`; `chmod 600` it, `.gitignore` it, or pull it from a secret manager in CI.
- `notify:` + handlers keep restarts to one run at play end and only on `changed`.
- Combined `site.yml` (role + Galaxy + template + Vault) is the production pattern: one entry point, tiered plays.

![`stat -c %a /etc/db-config.env` showing `600`.](images/db-config-600.png)

*Figure 71.7 — `stat -c %a /etc/db-config.env` showing `600`.*

### Troubleshooting / Gotchas

- `template error: undefined variable`: `.j2` references a var not set for that host/group. Fix: add `| default(...)` or define it in `defaults/` / `group_vars/`.
- `handler never fires`: notifying task reports `ok` (already correct) so nothing changed - expected. Fix: none; verify handler runs only on first/changed run.
- `role not found: geerlingguy.docker`: role path missing or not installed. Fix: `ansible-galaxy install -r requirements.yml` and check `roles_path` in `ansible.cfg`.
- `ERROR! Attempting to decrypt but no vault secrets found`: ran vault play without password. Fix: add `--ask-vault-pass` or `--vault-password-file`.
- `vault password file committed to Git`: secret leak. Fix: `git rm --cached .vault_pass`, add to `.gitignore`, rotate the vault password and secrets.
- `yum fails on Ubuntu`: README targets Amazon Linux. Fix: swap to `apt` with `update_cache: true` in role tasks.

**Code for this day:** [`ansible.cfg`](code/ansible.cfg), [`db-setup.yml`](code/db-setup.yml), [`docker-setup.yml`](code/docker-setup.yml), [`group_vars/db/vault.yml`](code/group_vars/db/vault.yml), [`inventory.ini`](code/inventory.ini), [`requirements.yml`](code/requirements.yml), [`roles/webserver/defaults/main.yml`](code/roles/webserver/defaults/main.yml), [`roles/webserver/handlers/main.yml`](code/roles/webserver/handlers/main.yml), [`roles/webserver/meta/main.yml`](code/roles/webserver/meta/main.yml), [`roles/webserver/tasks/main.yml`](code/roles/webserver/tasks/main.yml), [`roles/webserver/templates/index.html.j2`](code/roles/webserver/templates/index.html.j2), [`roles/webserver/templates/nginx.conf.j2`](code/roles/webserver/templates/nginx.conf.j2), [`roles/webserver/templates/vhost.conf.j2`](code/roles/webserver/templates/vhost.conf.j2), [`roles/webserver/vars/main.yml`](code/roles/webserver/vars/main.yml), [`site.yml`](code/site.yml), [`template-demo.yml`](code/template-demo.yml), [`templates/db-config.j2`](code/templates/db-config.j2), [`templates/nginx-vhost.conf.j2`](code/templates/nginx-vhost.conf.j2)


---


<a id="day-72-ansible-project-automate-docker-and-nginx-deployment"></a>
