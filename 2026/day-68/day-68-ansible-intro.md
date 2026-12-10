# Day 68 - Introduction to Ansible and Inventory Setup

## Task
- Explain configuration management, Ansible vs Chef/Puppet/Salt, agentless SSH model, and control-node/managed-node/inventory/module/playbook architecture.
- Provision a 3-node lab (web/app/db EC2, Amazon Linux 2 or Ubuntu 22.04, `t2.micro`, SG port 22) via Terraform or console and prove SSH works.
- Install Ansible on the control node only and record version/config/Python output.
- Create grouped `inventory.ini`, add `application`/`all_servers` children groups, run `ping` across groups/patterns, and add `ansible.cfg` so `-i` is unnecessary.
- Run six ad-hoc commands (uptime, memory, disk, package install, file copy, verify copy) and document `--become`.

## Environment

| Item | Details |
|------|---------|
| Control node | Ubuntu 22.04 laptop or WSL2 (Ansible installed here only; managed nodes need only SSH + Python) |
| Managed nodes | 3x EC2 `t2.micro`, Amazon Linux 2 (`ansible_user=ec2-user`) or Ubuntu 22.04 (`ansible_user=ubuntu`) [TODO - run on your machine] |
| Network | SG inbound TCP 22 from your IP; key `~/.ssh/your-key.pem` with `chmod 400` [TODO - run on your machine] |
| Tools | Ansible >= 2.14 (`ansible --version`), OpenSSH client; Python3 on targets (`ansible_python_interpreter=/usr/bin/python3`) |
| Files | `inventory.ini`, `ansible.cfg` (full contents as separate files; replace `203.0.113.11-13` with your EC2 public IPs) |

```bash
ansible --version
# Example output (your values will differ):
# ansible [core 2.15.0] config file = ./ansible.cfg python version = 3.10 [TODO - run on your machine]
ansible --version | head -5
ssh -V
python3 --version
```

## Solution

### Task 1: Understand Ansible
Why: you must justify agentless config management before touching servers.

- Configuration management keeps servers in declared desired state (packages, files, services, users) instead of manual SSH snowflakes; it gives idempotency, auditability, and scale.
- Chef/Puppet/Salt are pull/agent-based by default (agents + master/server, Ruby or custom DSLs, PKI to manage); Ansible is push/agentless over SSH/WinRM with YAML, no agent to patch on targets, lower bootstrap cost, ideal for EC2 fleets.
- Agentless means nothing pre-installed on managed nodes; control node opens SSH, copies Python modules, executes, removes them. Connection is `ansible_user` + `ansible_ssh_private_key_file`.
- Architecture: Control Node runs `ansible`/`ansible-playbook`; Managed Nodes are EC2 hosts; Inventory (`inventory.ini`) lists hosts/groups; Modules (`ping`, `yum`, `copy`) do one action; Playbooks (Day 69) chain modules declaratively.

### Task 2: Set Up Your Lab Environment
Why: one group per role lets later playbooks target web/app/db independently.

```bash
# Option A: Terraform (uses TerraWeek skills) [TODO - needs your AWS account]
# Launch 3x t2.micro, Amazon Linux 2, SG allowing TCP 22 from your IP.
# Tag mentally: web-server, app-server, db-server. Note public IPs.

# Option B: console launch with same specs [TODO - needs your AWS account]

chmod 400 ~/.ssh/your-key.pem
ssh -i ~/.ssh/your-key.pem ec2-user@203.0.113.11 "uptime"  # replace with your IP-1 [TODO - needs your AWS account]
ssh -i ~/.ssh/your-key.pem ec2-user@203.0.113.12 "uptime"  # replace with your IP-2
ssh -i ~/.ssh/your-key.pem ec2-user@203.0.113.13 "uptime"  # replace with your IP-3
# For Ubuntu AMIs use ubuntu@ instead of ec2-user@.
```

If SSH hangs, fix SG ingress (port 22 from your IP), key path/permissions, and username per AMI.

### Task 3: Install Ansible
Why: only the control node needs the engine; targets just need SSH.

```bash
# Ubuntu/Debian (control node)
sudo apt update
sudo apt install ansible -y

# Amazon Linux / RHEL alternative
# sudo yum install ansible -y
# or: pip3 install ansible

# macOS alternative
# brew install ansible

ansible --version
# Expected: ansible [core >= 2.14], config file path, python version.
```

Installed on laptop/WSL2 (or one jump EC2), not on web/app/db. No agent means no version skew or daemon to manage on targets.

### Task 4: Create Your Inventory File
Why: groups are the addressing system for ad-hoc commands and playbooks. See [`code/inventory.ini`](code/inventory.ini).

```ini
# inventory.ini (see file)
[web]
web-server ansible_host=203.0.113.11

[app]
app-server ansible_host=203.0.113.12

[db]
db-server ansible_host=203.0.113.13

[all:vars]
ansible_user=ec2-user
ansible_ssh_private_key_file=~/.ssh/your-key.pem
```

Replace `203.0.113.11-13` with your EC2 public IPs [TODO - needs your AWS account]; for Ubuntu use `ansible_user=ubuntu`.

```bash
cd code   # inventory.ini and ansible.cfg live here

ansible all -i inventory.ini -m ping
# Expected (green SUCCESS per host):
# web-server | SUCCESS => {"changed": false, "ping": "pong"}
# app-server | SUCCESS => {"changed": false, "ping": "pong"}
# db-server  | SUCCESS => {"changed": false, "ping": "pong"}
```

Troubleshoot: `chmod 400 ~/.ssh/your-key.pem`, open SG port 22, correct `ansible_user` per AMI.

### Task 5: Run Ad-Hoc Commands
Why: one-off modules prove reachability and privilege escalation before writing playbooks.

```bash
# 1. Uptime everywhere
ansible all -i inventory.ini -m command -a "uptime"

# 2. Memory on web only
ansible web -i inventory.ini -m command -a "free -h"

# 3. Disk everywhere
ansible all -i inventory.ini -m command -a "df -h"

# 4. Install git on web (needs root)
ansible web -i inventory.ini -m yum -a "name=git state=present" --become
# Ubuntu hosts: ansible web -i inventory.ini -m apt -a "name=git state=present update_cache=yes" --become

# 5-6. Copy a file and verify
echo "Hello from Ansible" > hello.txt
ansible all -i inventory.ini -m copy -a "src=hello.txt dest=/tmp/hello.txt"
ansible all -i inventory.ini -m command -a "cat /tmp/hello.txt"
# Expected: each host prints "Hello from Ansible"
```

`--become` escalates to root via sudo (like `sudo` prefix). Needed for package installs, service control, and writes outside `/tmp`/home; not needed for `uptime`/`free`/`cat`.

### Task 6: Explore Inventory Groups and Patterns
Why: children groups model tiers (`application = web+app`); `ansible.cfg` removes repetitive `-i` flags. See [`code/inventory.ini`](code/inventory.ini) and [`code/ansible.cfg`](code/ansible.cfg).

```ini
# Append to inventory.ini (already present in code/inventory.ini)
[application:children]
web
app

[all_servers:children]
application
db
```

```bash
ansible application -i inventory.ini -m ping
ansible db -i inventory.ini -m ping
ansible all_servers -i inventory.ini -m ping
ansible 'web:app' -i inventory.ini -m ping
ansible 'all:!db' -i inventory.ini -m ping
# 'web:app' = web OR app; 'all:!db' = all except db.
```

```ini
# ansible.cfg (see file)
[defaults]
inventory = inventory.ini
host_key_checking = False
remote_user = ec2-user
private_key_file = ~/.ssh/your-key.pem
```

`ansible.cfg` lookup is `./ansible.cfg`, then `~/.ansible.cfg`, then `/etc/ansible/ansible.cfg`; placing it beside `inventory.ini` wins. `host_key_checking = False` skips first-connect prompts in labs (keep `True` in prod).

```bash
ansible all -m ping
# Expected: same green SUCCESS without -i flag. Verifies cfg is loaded.
ansible-inventory --graph
# Shows the resolved group tree (all, application, all_servers).
ansible --version | head -n 3
# Shows the loaded config file if a command is not picking up ansible.cfg.
```

`command` vs `shell`:

| Module | Shell features (`\|`, `>`, `&&`) | WHEN to use |
|--------|----------------------------------|-------------|
| `command` | No — direct exec, safer | Default for `uptime`, `free -h`, `df -h`, `cat` |
| `shell` | Yes — wraps `/bin/sh -c` | Only when you need pipes/redirects like `ps aux \| wc -l` |

WHY it matters: ad-hoc commands are the fastest way to prove reachability, privilege escalation, and inventory correctness before you invest in playbooks. Every pattern tested here (`web`, `application`, `all:!db`) becomes a `hosts:` line on Day 69.

```bash
# Illustrative ping output [TODO - run on your machine]:
# web-server | SUCCESS => {"changed": false, "ping": "pong"}
# app-server | SUCCESS => {"changed": false, "ping": "pong"}
# db-server  | SUCCESS => {"changed": false, "ping": "pong"}
```

| Ansible piece | Terraform analogue | Purpose |
|---------------|-------------------|---------|
| Inventory | `terraform.tfstate` host list | Which machines to manage |
| Ad-hoc module (`-m`) | `terraform apply -target` | One action, one run |
| Playbook (Day 69) | Full `.tf` config | Declared desired state, repeatable |
| `ansible.cfg` | `backend.tf` | Default connection/state behaviour |

## Commands Used

```bash
chmod 400 ~/.ssh/your-key.pem
ssh -i ~/.ssh/your-key.pem ec2-user@203.0.113.11 "uptime"
ansible --version
ansible all -i inventory.ini -m ping
ansible all -m ping
ansible-inventory --graph
ansible all -i inventory.ini -m command -a "uptime"
ansible web -i inventory.ini -m command -a "free -h"
ansible all -i inventory.ini -m command -a "df -h"
ansible web -i inventory.ini -m yum -a "name=git state=present" --become
ansible all -i inventory.ini -m copy -a "src=hello.txt dest=/tmp/hello.txt"
ansible all -i inventory.ini -m command -a "cat /tmp/hello.txt"
ansible application -i inventory.ini -m ping
ansible db -i inventory.ini -m ping
ansible all_servers -i inventory.ini -m ping
ansible 'web:app' -i inventory.ini -m ping
ansible 'all:!db' -i inventory.ini -m ping
```

## Verification
- `ansible --version` prints version, config path, and Python version on the control node only.
- `ansible all -i inventory.ini -m ping` returns 3x green `SUCCESS` with `"ping": "pong"` [TODO - run on your machine].
- `ansible web -m command -a "free -h"`, `all -m command -a "df -h"`, and `all -m command -a "cat /tmp/hello.txt"` all succeed after copy.
- `ansible web -m yum -a "name=git state=present" --become` (or `apt` on Ubuntu) reports `changed` once, then `ok` on re-run.
- `ansible application -m ping` hits web+app, `ansible 'all:!db'` excludes db, and `ansible all -m ping` works with no `-i` flag.
- `inventory.ini` and `ansible.cfg` in `code/` use valid INI and redacted example IPs; real IPs verified via SSH first.

## Key Learnings
- Push/agentless (SSH + Python) vs pull/agent (Chef/Puppet daemons): Ansible has zero target bootstrap and no PKI to run.
- Control node holds Ansible; managed nodes, inventory, modules, playbooks are the four other pieces; inventory is the addressing layer.
- Groups + `:children` + patterns (`web:app`, `all:!db`) let one command target tiers without editing playbooks.
- `-m` selects the module, `-a` its args; `command` is shell-free, `shell` allows pipes; `copy`/`yum`/`apt` are idempotent modules, raw commands are not always.
- `--become` is sudo escalation at CLI (or `become: true` in playbooks); required for installs/services/privileged paths.
- `ansible.cfg` precedence is local > home > global; `inventory`, `remote_user`, `private_key_file`, `host_key_checking` remove per-command flags.
- Ad-hoc is for checks/one-offs; anything repeatable belongs in a playbook (Day 69).
- AMI dictates `ansible_user` (`ec2-user` Amazon Linux, `ubuntu` Ubuntu) and package module (`yum` vs `apt`).

## Troubleshooting / Gotchas
- `UNREACHABLE / Permission denied (publickey)`: wrong key path or `chmod 644`. Fix: `chmod 400 ~/.ssh/your-key.pem`, confirm `ansible_ssh_private_key_file` and `ansible_user`.
- `UNREACHABLE / port 22 timeout`: SG blocks SSH. Fix: allow TCP 22 from your IP in console; re-`ssh -i` manually first [TODO - needs your AWS account].
- `Failed to connect to host via ssh: Host key verification failed`: first-connect prompt. Fix: lab-only `host_key_checking = False` in `ansible.cfg`; prod should pre-seed `known_hosts`.
- `yum/apt fails without --become`: non-root cannot install. Fix: append `--become` (or `-b`); verify sudo/nopasswd on target.
- `ansible all -m ping works but playbook uses wrong inventory`: `ansible.cfg` not in cwd. Fix: run from folder containing `ansible.cfg`, or pass `-i inventory.ini` explicitly; check with `-v`.
- `Ubuntu hosts fail yum tasks`: wrong package module. Fix: use `apt` (`update_cache=yes`) for Ubuntu, `yum`/`dnf` for Amazon Linux/RHEL.

## Screenshots

All 3 screenshots are embedded below; the files live in `images/`.

![terminal showing ansible all -m ping with three green SUCCESS / pong lines](images/ansible-ping.png)
![terminal showing uptime, free -h, df -h, and cat /tmp/hello.txt outputs across hosts](images/ad-hoc-commands.png)
![terminal showing ansible application -m ping (web+app) and ansible 'all:!db' -m ping pattern results](images/inventory-groups.png)

What each image shows:

- `ansible-ping.png` — terminal showing `ansible all -m ping` with three green `SUCCESS` / `pong` lines
- `ad-hoc-commands.png` — terminal showing `uptime`, `free -h`, `df -h`, and `cat /tmp/hello.txt` outputs across hosts
- `inventory-groups.png` — terminal showing `ansible application -m ping` (web+app) and `ansible 'all:!db' -m ping` pattern results

> Hostnames, IPs, and timestamps in these images are illustrative. Values from your own run will differ.
