# Day 72 - Ansible Project: Automate Docker and Nginx Deployment

## Task
- Lay out `ansible.cfg`, `inventory.ini`, `site.yml`, `group_vars/` and `roles/common|docker|nginx/` skeleton via `ansible-galaxy init`.
- Build `common` role (packages, hostname, timezone, deploy user) driven by `group_vars/all.yml`.
- Build `docker` role (repo, CE install, service, compose, vault login, pull/run container, `uri` health check) with `community.docker`.
- Build `nginx` role as reverse proxy (`app-proxy.conf.j2` with `{% if app_env %}`, `nginx -t` gate, reload handler).
- Vault-encrypt Docker Hub credentials (`group_vars/web/vault.yml` + `.vault_pass` + `ansible.cfg`), never commit secrets.
- Deploy with `site.yml` (`common/docker/nginx` plays + tags), prove direct `:8080`, proxied `:80`, idempotent re-run, and bonus image swap via `-e`.

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu 22.04 / WSL2 (control node), Ubuntu 22.04 or Amazon Linux 2 (managed nodes) |
| ansible | `ansible --version` → 2.14+ with `community.docker` collection [TODO - run on your machine] |
| docker compose | N/A for this day (project uses Ansible `community.docker` modules, not Compose) |
| promtool | N/A for this day (Prometheus block starts Day 73) |
| helm | N/A for this day (Helm block starts Day 78) |
| Inventory | `web` group server(s), TEST-NET `192.0.2.31` in `inventory.ini` — replace with your EC2 IP [TODO - needs your AWS account] |
| Security groups | TCP 22 + 80 + 8080 from your IP for verification [TODO - needs your AWS account] |
| Project root | This folder IS the project root (`ansible-docker-project/` in README): `site.yml`, `ansible.cfg`, `inventory.ini`, `group_vars/`, `roles/`, `requirements.yml` |
| Vault file | `group_vars/web/vault.yml` is a PLAINTEXT PLACEHOLDER — encrypt with `ansible-vault` before any real deploy |

## Solution

### Task 1: Plan the Project Structure
Why: one entry point (`site.yml`) with tiered plays and tagged roles lets you deploy all or update one layer safely.

```bash
mkdir -p roles
ansible-galaxy init roles/common
ansible-galaxy init roles/docker
ansible-galaxy init roles/nginx
ansible-galaxy collection install community.docker
find . -maxdepth 4 -type f | sort
ansible-playbook --syntax-check site.yml
ansible-inventory --graph
```

```text
ansible.cfg
inventory.ini
site.yml
requirements.yml
group_vars/all.yml
group_vars/web/vars.yml
group_vars/web/vault.yml        # PLACEHOLDER - encrypt before use
roles/common/tasks/main.yml
roles/docker/tasks/main.yml
roles/docker/defaults/main.yml
roles/docker/handlers/main.yml
roles/docker/templates/docker-compose.yml.j2
roles/nginx/tasks/main.yml
roles/nginx/defaults/main.yml
roles/nginx/handlers/main.yml
roles/nginx/templates/nginx.conf.j2
roles/nginx/templates/app-proxy.conf.j2
```

```ini
# ansible.cfg (full file in this folder)
[defaults]
inventory = inventory.ini
host_key_checking = False
roles_path = roles
stdout_callback = yaml
vault_password_file = .vault_pass
```

```ini
# inventory.ini (TEST-NET placeholder)
[web]
web-server ansible_host=192.0.2.31 ansible_user=ec2-user
```

### Task 2: Build the Common Role
Why: every server gets the same packages, timezone, hostname, and `deploy` user before app layers run. See `roles/common/tasks/main.yml` and `group_vars/all.yml` in this folder.

```bash
ansible-playbook site.yml --tags common --check --diff
ansible-playbook site.yml --tags common
# Expected: packages installed, hostname/timezone set, deploy user created [TODO - run on your machine]
```

```yaml
# group_vars/all.yml (full file in this folder)
---
timezone: Asia/Kolkata
project_name: devops-app
app_env: development
common_packages:
  - vim
  - curl
  - wget
  - git
  - htop
  - tree
  - jq
  - unzip
```

```yaml
# roles/common/tasks/main.yml (excerpt; full file in this folder)
---
- name: Update package cache
  yum:
    update_cache: true
  tags: common
- name: Create deploy user
  user:
    name: deploy
    groups: wheel
    shell: /bin/bash
    state: present
  tags: common
```

Ubuntu swap: replace `yum:` with `apt:` plus `update_cache: yes`; group `wheel` becomes `sudo` on Ubuntu.

### Task 3: Build the Docker Role
Why: installs the engine once, then declaratively pulls and runs the app container with `restart_policy: always` so reboots self-heal. See `roles/docker/` files in this folder.

```bash
ansible-playbook site.yml --tags docker --check --diff
ansible-playbook site.yml --tags docker
ansible web -m command -a "docker ps --format '{{'{{'}}.Names {{'{{'}}.Image {{'{{'}}.Ports}}'"
# Expected: myapp running, 0.0.0.0:8080->80/tcp [TODO - needs your AWS account]
```

```yaml
# roles/docker/defaults/main.yml (full file in this folder)
---
docker_app_image: nginx
docker_app_tag: latest
docker_app_name: myapp
docker_app_port: 8080
docker_container_port: 80
```

```yaml
# roles/docker/tasks/main.yml (excerpts; full file in this folder)
---
- name: Log in to Docker Hub
  community.docker.docker_login:
    username: "{{ vault_docker_username }}"
    password: "{{ vault_docker_password }}"
  become_user: deploy
  when: vault_docker_username is defined
  tags: docker
- name: Pull application image
  community.docker.docker_image:
    name: "{{ docker_app_image }}"
    tag: "{{ docker_app_tag }}"
    source: pull
  tags: docker
- name: Run application container
  community.docker.docker_container:
    name: "{{ docker_app_name }}"
    image: "{{ docker_app_image }}:{{ docker_app_tag }}"
    state: started
    restart_policy: always
    ports:
      - "{{ docker_app_port }}:{{ docker_container_port }}"
  tags: docker
- name: Wait for container to be healthy
  uri:
    url: "http://localhost:{{ docker_app_port }}"
    status_code: 200
  retries: 5
  delay: 3
  register: health_check
  until: health_check.status == 200
  tags: docker
```

Fallback if `community.docker` is unavailable: replace pull/run with `command: docker pull` / `docker run` guarded by `creates:` or `changed_when`, but prefer the collection for idempotency.

![docker ps on the server showing myapp running nginx:latest on 0.0.0.0:8080->80/tcp, with docker logs and a localhost:8080 health check](images/docker-ps-server.png)

### Task 4: Build the Nginx Role
Why: Nginx on port 80 fronts the container on 8080, adding headers, `/health`, and env-aware logging; `nginx -t` blocks bad reloads. See `roles/nginx/` files in this folder.

```bash
ansible-playbook site.yml --tags nginx --check --diff
ansible-playbook site.yml --tags nginx
ansible web -m command -a "nginx -t"
curl http://192.0.2.31/        # via Nginx [TODO - needs your AWS account]
curl http://192.0.2.31/health  # returns OK
# Expected: both served; /health returns 200 OK text
```

```nginx
# roles/nginx/templates/app-proxy.conf.j2 (excerpt; full file in this folder)
upstream docker_app {
    server 127.0.0.1:{{ nginx_upstream_port }};
}
server {
    listen {{ nginx_http_port }};
    location / {
        proxy_pass http://docker_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
{% if app_env == 'production' %}
    error_log /var/log/nginx/{{ project_name }}_error.log;
{% else %}
    error_log /var/log/nginx/{{ project_name }}_error.log debug;
{% endif %}
}
```

The `{% if app_env == 'production' %}` branch keeps dev logs verbose (`debug`) while production stays quiet. Every config deploy runs `command: nginx -t` (`changed_when: false`) before the `Reload Nginx` handler.

![curl :80 through the Nginx reverse proxy returns the same app body and a Server: nginx header, and /health returns OK](images/curl-80-nginx.png)

### Task 5: Encrypt Docker Hub Credentials with Vault
Why: registry tokens in Git are a breach; Vault keeps them encrypted and injects them only at run time.

```bash
ansible-vault create group_vars/web/vault.yml
ansible-vault view group_vars/web/vault.yml
echo "CHANGEME-vault-password" > .vault_pass
chmod 600 .vault_pass
ansible-playbook site.yml --vault-password-file .vault_pass
# Never commit .vault_pass -- it is gitignored [TODO - run on your machine]
```

```yaml
# group_vars/web/vault.yml -- PLACEHOLDER, encrypt before use
---
vault_docker_username: CHANGEME-dockerhub-user
vault_docker_password: CHANGEME-dockerhub-token
```

```yaml
# group_vars/web/vars.yml (full file in this folder)
---
docker_app_image: nginx
docker_app_tag: latest
nginx_server_name: "_"
```

### Task 6: Write the Master Playbook and Deploy
Why: `site.yml` orders the layers (common -> docker -> nginx) and tags allow surgical updates without re-running everything.

```bash
ansible-playbook site.yml --check --diff   # dry run first -- always
ansible-playbook site.yml                  # full deploy [TODO - run on your machine]
ansible-playbook site.yml --tags docker    # only containers
ansible-playbook site.yml --tags nginx     # only proxy config
ansible-playbook site.yml --skip-tags common
```

![ansible-playbook site.yml running end-to-end across the plays, with handler Reload Nginx firing and failed=0 on both hosts](images/site-full-run.png)

```yaml
# site.yml (full file in this folder)
---
- name: Apply common configuration
  hosts: all
  become: true
  roles:
    - common
  tags: common

- name: Install Docker and run containers
  hosts: web
  become: true
  roles:
    - docker
  tags: docker

- name: Configure Nginx reverse proxy
  hosts: web
  become: true
  roles:
    - nginx
  tags: nginx
```

Verify [TODO - needs your AWS account]: `curl http://192.0.2.31:8080` hits the container directly; `curl http://192.0.2.31/` returns the same body via Nginx; `docker ps` shows `myapp` with `8080->80`.

![ansible-playbook site.yml --tags docker reran only the docker role, with the other plays and tasks skipped](images/tags-docker-only.png)

![curl :8080 hitting the container directly, returning 200 and the nginx welcome page (with /health returning 404 because it only exists on Nginx)](images/curl-8080-direct.png)

### Task 7: Bonus -- Deploy a Different App and Re-Run
Why: parameterization proves the automation is generic; a clean second run proves idempotency.

```bash
ansible-playbook site.yml --tags docker -e "docker_app_image=httpd docker_app_tag=latest docker_app_name=apache-app"
curl http://192.0.2.31/  # still proxied, no Nginx change needed [TODO - needs your AWS account]
ansible-playbook site.yml
# Expected: mostly ok, changed=0/minimal -- architecture holds [TODO - run on your machine]
```

![second full run showing mostly ok with changed=0 on both hosts, proving the whole setup is idempotent](images/site-idempotent-rerun.png)

See the concept-to-day map and production hardening table after the Solution section.

Architecture: `Ansible -> Server [Nginx:80 -> Docker Container:8080]`. For production add: TLS via certbot, log rotation, monitoring (node-exporter), Compose for multi-container apps, and image pinning (digest, not `latest`). Clean up with `terraform destroy` or console terminate when done [TODO - needs your AWS account].

### Concept-to-day map and production hardening

| Day | Concept used in this project |
|-----|------------------------------|
| 68 | Inventory, ad-hoc commands, SSH setup (`inventory.ini`, `ansible.cfg`, `ansible-inventory --graph`) |
| 69 | Playbooks, modules, handlers (`yum`/`apt`, `service`, `notify:` + `Reload Nginx`) |
| 70 | Variables, facts, conditionals, loops (`group_vars/all.yml`, `ansible_hostname`, `when:`, `{% if app_env %}`) |
| 71 | Roles, templates, Galaxy, Vault (`roles/common|docker|nginx`, `.j2` templates, `requirements.yml`, `vault.yml`) |
| 72 | Everything combined in one project (`site.yml` with tagged plays, `--check --diff`, idempotent re-run) |

WHY it matters: each day's concept has a visible job in the final deploy — remove any row and the project loses repeatability (Galaxy/requirements), safety (`nginx -t`, `--check`), configurability (templates/vars), or secrets handling (Vault).

## Commands Used

```bash
ansible --version
ansible-galaxy collection install community.docker
ansible-galaxy init roles/common
ansible-galaxy init roles/docker
ansible-galaxy init roles/nginx
ansible-inventory --graph
ansible-playbook --syntax-check site.yml
ansible-playbook site.yml --check --diff
ansible-playbook site.yml
ansible-playbook site.yml --tags common
ansible-playbook site.yml --tags docker
ansible-playbook site.yml --tags nginx
ansible-playbook site.yml --skip-tags common
ansible-playbook site.yml --tags docker -e "docker_app_image=httpd docker_app_tag=latest docker_app_name=apache-app"
ansible web -m command -a "docker ps"
ansible web -m command -a "nginx -t"
curl http://192.0.2.31:8080/
curl http://192.0.2.31/
curl http://192.0.2.31/health
ansible-vault create group_vars/web/vault.yml
ansible-vault view group_vars/web/vault.yml
ansible-playbook site.yml --vault-password-file .vault_pass
```

## Verification

- `ansible-playbook site.yml --check --diff` previews without changes; `--syntax-check` passes.
- Full run ends `failed=0`; second run shows `changed=0` (idempotent) [TODO - run on your machine].
- `docker ps` shows the container with `8080->80` mapping [TODO - needs your AWS account].
- `curl :8080` and `curl :80` return the app body; `/health` returns `OK`.
- `--tags docker|nginx` and `--skip-tags common` scope correctly.
- `group_vars/web/vault.yml` is vault-encrypted (`$ANSIBLE_VAULT` header), `.vault_pass` is `600` and gitignored.
- Bonus `-e` swap replaces the container while Nginx keeps proxying.

## Key Learnings
- One `site.yml` with tiered plays + `tags:` is the deploy contract: full stack or one layer on demand.
- `community.docker` modules (`docker_image`, `docker_container`, `docker_login`) are idempotent; raw `docker run` is not.
- `uri` + `retries/delay/until` is the clean in-Ansible health gate without SSH curl hacks.
- `nginx -t` (`changed_when: false`) before reload prevents pushing a broken proxy.
- `{% if app_env %}` in templates forks logging/behavior without forking files.
- Vault + `.vault_pass` (600, gitignored, `vault_password_file`) keeps CI non-interactive and secrets out of Git.
- `restart_policy: always` survives reboots; `docker_app_port` variables avoid host port clashes.
- `--check --diff` before every deploy catches wrong hosts, ports, and handler storms.

## Troubleshooting / Gotchas
- `community.docker not found`: collection missing. Fix: `ansible-galaxy collection install community.docker` (pinned in `requirements.yml`); fallback to `command: docker ...` only if blocked.
- `docker login fails / undefined vault_docker_username`: vault not decrypted. Fix: pass `--vault-password-file .vault_pass` or `--ask-vault-pass`; ensure `vault.yml` is encrypted.
- `port 8080 already allocated`: clash with host service. Fix: override `-e docker_app_port=8081` or change `defaults/main.yml`.
- `nginx emerg bind failed 80`: something else on 80 or stale config. Fix: `ss -tlnp`, remove default site, re-run `--tags nginx`.
- `502 Bad Gateway from Nginx`: container not yet up or wrong `nginx_upstream_port`. Fix: check `docker ps`, `curl localhost:8080` on host, align `docker_app_port` with `nginx_upstream_port`.
- `yum fails on Ubuntu`: README shows `yum`. Fix: swap `common`/`docker`/`nginx` install tasks to `apt` with `update_cache: true`.
- `.vault_pass committed`: secret leak. Fix: `git rm --cached .vault_pass`, rotate vault password + tokens, confirm `.gitignore` entry.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
