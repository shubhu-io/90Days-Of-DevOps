## Day 72 — Ansible Project: Automate Docker and Nginx Deployment

> **Draft.** 4 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Lay out `ansible.cfg`, `inventory.ini`, `site.yml`, `group_vars/` and `roles/common|docker|nginx/` skeleton via `ansible-galaxy init`.
- Build `common` role (packages, hostname, timezone, deploy user) driven by `group_vars/all.yml`.
- Build `docker` role (repo, CE install, service, compose, vault login, pull/run container, `uri` health check) with `community.docker`.
- Build `nginx` role as reverse proxy (`app-proxy.conf.j2` with `{% if app_env %}`, `nginx -t` gate, reload handler).
- Vault-encrypt Docker Hub credentials (`group_vars/web/vault.yml` + `.vault_pass` + `ansible.cfg`), never commit secrets.
- Deploy with `site.yml` (`common/docker/nginx` plays + tags), prove direct `:8080`, proxied `:80`, idempotent re-run, and bonus image swap via `-e`.

![`ansible-playbook site.yml` running end-to-end (`failed=0`).](images/site-full-run.png)

*Figure 72.1 — `ansible-playbook site.yml` running end-to-end (`failed=0`).*

### Solution

#### Task 1: Plan the Project Structure

Why: one entry point (`site.yml`) with tiered plays and tagged roles lets you deploy all or update one layer safely.

#### Task 2: Build the Common Role

Why: every server gets the same packages, timezone, hostname, and `deploy` user before app layers run. See `roles/common/tasks/main.yml` and `group_vars/all.yml` in this folder.

Ubuntu swap: replace `yum:` with `apt:` plus `update_cache: yes`; group `wheel` becomes `sudo` on Ubuntu.

#### Task 3: Build the Docker Role

Why: installs the engine once, then declaratively pulls and runs the app container with `restart_policy: always` so reboots self-heal. See `roles/docker/` files in this folder.

![second run showing mostly `ok`, `changed=0`.](images/site-idempotent-rerun.png)

*Figure 72.2 — second run showing mostly `ok`, `changed=0`.*

Fallback if `community.docker` is unavailable: replace pull/run with `command: docker pull` / `docker run` guarded by `creates:` or `changed_when`, but prefer the collection for idempotency.

#### Task 4: Build the Nginx Role

Why: Nginx on port 80 fronts the container on 8080, adding headers, `/health`, and env-aware logging; `nginx -t` blocks bad reloads. See `roles/nginx/` files in this folder.

The `{% if app_env == 'production' %}` branch keeps dev logs verbose (`debug`) while production stays quiet. Every config deploy runs `command: nginx -t` (`changed_when: false`) before the `Reload Nginx` handler.

![`docker ps` on the server showing `myapp` with `8080->80`.](images/docker-ps-server.png)

*Figure 72.3 — `docker ps` on the server showing `myapp` with `8080->80`.*

#### Task 5: Encrypt Docker Hub Credentials with Vault

Why: registry tokens in Git are a breach; Vault keeps them encrypted and injects them only at run time.

#### Task 6: Write the Master Playbook and Deploy

Why: `site.yml` orders the layers (common -> docker -> nginx) and tags allow surgical updates without re-running everything.

Verify _pending_: `curl http://192.0.2.31:8080` hits the container directly; `curl http://192.0.2.31/` returns the same body via Nginx; `docker ps` shows `myapp` with `8080->80`.

![`curl :8080` hitting the container directly.](images/curl-8080-direct.png)

*Figure 72.4 — `curl :8080` hitting the container directly.*

#### Task 7: Bonus -- Deploy a Different App and Re-Run

Why: parameterization proves the automation is generic; a clean second run proves idempotency.

See the concept-to-day map and production hardening table after the Solution section.

Architecture: `Ansible -> Server [Nginx:80 -> Docker Container:8080]`. For production add: TLS via certbot, log rotation, monitoring (node-exporter), Compose for multi-container apps, and image pinning (digest, not `latest`). Clean up with `terraform destroy` or console terminate when done _pending_.

![`curl :80` through the Nginx reverse proxy + `/health` returning `OK`.](images/curl-80-nginx.png)

*Figure 72.5 — `curl :80` through the Nginx reverse proxy + `/health` returning `OK`.*

#### Concept-to-day map and production hardening

| Day | Concept used in this project |
|-----|------------------------------|
| 68 | Inventory, ad-hoc commands, SSH setup (`inventory.ini`, `ansible.cfg`, `ansible-inventory --graph`) |
| 69 | Playbooks, modules, handlers (`yum`/`apt`, `service`, `notify:` + `Reload Nginx`) |
| 70 | Variables, facts, conditionals, loops (`group_vars/all.yml`, `ansible_hostname`, `when:`, `{% if app_env %}`) |
| 71 | Roles, templates, Galaxy, Vault (`roles/common|docker|nginx`, `.j2` templates, `requirements.yml`, `vault.yml`) |
| 72 | Everything combined in one project (`site.yml` with tagged plays, `--check --diff`, idempotent re-run) |

WHY it matters: each day's concept has a visible job in the final deploy — remove any row and the project loses repeatability (Galaxy/requirements), safety (`nginx -t`, `--check`), configurability (templates/vars), or secrets handling (Vault).

### Verification

- `ansible-playbook site.yml --check --diff` previews without changes; `--syntax-check` passes.
- Full run ends `failed=0`; second run shows `changed=0` (idempotent) _pending_.
- `docker ps` shows the container with `8080->80` mapping _pending_.
- `curl :8080` and `curl :80` return the app body; `/health` returns `OK`.
- `--tags docker|nginx` and `--skip-tags common` scope correctly.
- `group_vars/web/vault.yml` is vault-encrypted (`$ANSIBLE_VAULT` header), `.vault_pass` is `600` and gitignored.
- Bonus `-e` swap replaces the container while Nginx keeps proxying.

![`ansible-playbook site.yml --tags docker` scoped run.](images/tags-docker-only.png)

*Figure 72.6 — `ansible-playbook site.yml --tags docker` scoped run.*

### Key Learnings

- One `site.yml` with tiered plays + `tags:` is the deploy contract: full stack or one layer on demand.
- `community.docker` modules (`docker_image`, `docker_container`, `docker_login`) are idempotent; raw `docker run` is not.
- `uri` + `retries/delay/until` is the clean in-Ansible health gate without SSH curl hacks.
- `nginx -t` (`changed_when: false`) before reload prevents pushing a broken proxy.
- `{% if app_env %}` in templates forks logging/behavior without forking files.
- Vault + `.vault_pass` (600, gitignored, `vault_password_file`) keeps CI non-interactive and secrets out of Git.
- `restart_policy: always` survives reboots; `docker_app_port` variables avoid host port clashes.
- `--check --diff` before every deploy catches wrong hosts, ports, and handler storms.

### Troubleshooting / Gotchas

- `community.docker not found`: collection missing. Fix: `ansible-galaxy collection install community.docker` (pinned in `requirements.yml`); fallback to `command: docker ...` only if blocked.
- `docker login fails / undefined vault_docker_username`: vault not decrypted. Fix: pass `--vault-password-file .vault_pass` or `--ask-vault-pass`; ensure `vault.yml` is encrypted.
- `port 8080 already allocated`: clash with host service. Fix: override `-e docker_app_port=8081` or change `defaults/main.yml`.
- `nginx emerg bind failed 80`: something else on 80 or stale config. Fix: `ss -tlnp`, remove default site, re-run `--tags nginx`.
- `502 Bad Gateway from Nginx`: container not yet up or wrong `nginx_upstream_port`. Fix: check `docker ps`, `curl localhost:8080` on host, align `docker_app_port` with `nginx_upstream_port`.
- `yum fails on Ubuntu`: README shows `yum`. Fix: swap `common`/`docker`/`nginx` install tasks to `apt` with `update_cache: true`.
- `.vault_pass committed`: secret leak. Fix: `git rm --cached .vault_pass`, rotate vault password + tokens, confirm `.gitignore` entry.

**Code for this day:** [`ansible.cfg`](code/ansible.cfg), [`group_vars/all.yml`](code/group_vars/all.yml), [`group_vars/web/vars.yml`](code/group_vars/web/vars.yml), [`group_vars/web/vault.yml`](code/group_vars/web/vault.yml), [`inventory.ini`](code/inventory.ini), [`requirements.yml`](code/requirements.yml), [`roles/common/tasks/main.yml`](code/roles/common/tasks/main.yml), [`roles/docker/defaults/main.yml`](code/roles/docker/defaults/main.yml), [`roles/docker/handlers/main.yml`](code/roles/docker/handlers/main.yml), [`roles/docker/tasks/main.yml`](code/roles/docker/tasks/main.yml), [`roles/docker/templates/docker-compose.yml.j2`](code/roles/docker/templates/docker-compose.yml.j2), [`roles/nginx/defaults/main.yml`](code/roles/nginx/defaults/main.yml), [`roles/nginx/handlers/main.yml`](code/roles/nginx/handlers/main.yml), [`roles/nginx/tasks/main.yml`](code/roles/nginx/tasks/main.yml), [`roles/nginx/templates/app-proxy.conf.j2`](code/roles/nginx/templates/app-proxy.conf.j2), [`roles/nginx/templates/nginx.conf.j2`](code/roles/nginx/templates/nginx.conf.j2), [`site.yml`](code/site.yml)


---


<a id="day-73-introduction-to-observability-and-prometheus"></a>
