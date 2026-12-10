## Day 68 — Introduction to Ansible and Inventory Setup

> **Draft.** 3 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Explain configuration management, Ansible vs Chef/Puppet/Salt, agentless SSH model, and control-node/managed-node/inventory/module/playbook architecture.
- Provision a 3-node lab (web/app/db EC2, Amazon Linux 2 or Ubuntu 22.04, `t2.micro`, SG port 22) via Terraform or console and prove SSH works.
- Install Ansible on the control node only and record version/config/Python output.
- Create grouped `inventory.ini`, add `application`/`all_servers` children groups, run `ping` across groups/patterns, and add `ansible.cfg` so `-i` is unnecessary.
- Run six ad-hoc commands (uptime, memory, disk, package install, file copy, verify copy) and document `--become`.

![terminal showing `ansible all -m ping` with three green `SUCCESS` / `pong` lines](images/ansible-ping.png)

*Figure 68.1 — terminal showing `ansible all -m ping` with three green `SUCCESS` / `pong` lines*

### Solution

#### Task 1: Understand Ansible

Why: you must justify agentless config management before touching servers.

- Configuration management keeps servers in declared desired state (packages, files, services, users) instead of manual SSH snowflakes; it gives idempotency, auditability, and scale.
- Chef/Puppet/Salt are pull/agent-based by default (agents + master/server, Ruby or custom DSLs, PKI to manage); Ansible is push/agentless over SSH/WinRM with YAML, no agent to patch on targets, lower bootstrap cost, ideal for EC2 fleets.
- Agentless means nothing pre-installed on managed nodes; control node opens SSH, copies Python modules, executes, removes them. Connection is `ansible_user` + `ansible_ssh_private_key_file`.
- Architecture: Control Node runs `ansible`/`ansible-playbook`; Managed Nodes are EC2 hosts; Inventory (`inventory.ini`) lists hosts/groups; Modules (`ping`, `yum`, `copy`) do one action; Playbooks (Day 69) chain modules declaratively.

#### Task 2: Set Up Your Lab Environment

Why: one group per role lets later playbooks target web/app/db independently.

If SSH hangs, fix SG ingress (port 22 from your IP), key path/permissions, and username per AMI.

#### Task 3: Install Ansible

Why: only the control node needs the engine; targets just need SSH.

Installed on laptop/WSL2 (or one jump EC2), not on web/app/db. No agent means no version skew or daemon to manage on targets.

#### Task 4: Create Your Inventory File

Why: groups are the addressing system for ad-hoc commands and playbooks. See [`code/inventory.ini`](code/inventory.ini).

![terminal showing `uptime`, `free -h`, `df -h`, and `cat /tmp/hello.txt` outputs across hosts](images/ad-hoc-commands.png)

*Figure 68.2 — terminal showing `uptime`, `free -h`, `df -h`, and `cat /tmp/hello.txt` outputs across hosts*

Replace `203.0.113.11-13` with your EC2 public IPs _pending_; for Ubuntu use `ansible_user=ubuntu`.

Troubleshoot: `chmod 400 ~/.ssh/your-key.pem`, open SG port 22, correct `ansible_user` per AMI.

#### Task 5: Run Ad-Hoc Commands

Why: one-off modules prove reachability and privilege escalation before writing playbooks.

`--become` escalates to root via sudo (like `sudo` prefix). Needed for package installs, service control, and writes outside `/tmp`/home; not needed for `uptime`/`free`/`cat`.

#### Task 6: Explore Inventory Groups and Patterns

Why: children groups model tiers (`application = web+app`); `ansible.cfg` removes repetitive `-i` flags. See [`code/inventory.ini`](code/inventory.ini) and [`code/ansible.cfg`](code/ansible.cfg).

`ansible.cfg` lookup is `./ansible.cfg`, then `~/.ansible.cfg`, then `/etc/ansible/ansible.cfg`; placing it beside `inventory.ini` wins. `host_key_checking = False` skips first-connect prompts in labs (keep `True` in prod).

`command` vs `shell`:

| Module | Shell features (`\|`, `>`, `&&`) | WHEN to use |
|--------|----------------------------------|-------------|
| `command` | No — direct exec, safer | Default for `uptime`, `free -h`, `df -h`, `cat` |
| `shell` | Yes — wraps `/bin/sh -c` | Only when you need pipes/redirects like `ps aux \| wc -l` |

![terminal showing `ansible application -m ping` (web+app) and `ansible 'all:!db' -m ping` pattern results](images/inventory-groups.png)

*Figure 68.3 — terminal showing `ansible application -m ping` (web+app) and `ansible 'all:!db' -m ping` pattern results*

WHY it matters: ad-hoc commands are the fastest way to prove reachability, privilege escalation, and inventory correctness before you invest in playbooks. Every pattern tested here (`web`, `application`, `all:!db`) becomes a `hosts:` line on Day 69.

| Ansible piece | Terraform analogue | Purpose |
|---------------|-------------------|---------|
| Inventory | `terraform.tfstate` host list | Which machines to manage |
| Ad-hoc module (`-m`) | `terraform apply -target` | One action, one run |
| Playbook (Day 69) | Full `.tf` config | Declared desired state, repeatable |
| `ansible.cfg` | `backend.tf` | Default connection/state behaviour |

### Verification

- `ansible --version` prints version, config path, and Python version on the control node only.
- `ansible all -i inventory.ini -m ping` returns 3x green `SUCCESS` with `"ping": "pong"` _pending_.
- `ansible web -m command -a "free -h"`, `all -m command -a "df -h"`, and `all -m command -a "cat /tmp/hello.txt"` all succeed after copy.
- `ansible web -m yum -a "name=git state=present" --become` (or `apt` on Ubuntu) reports `changed` once, then `ok` on re-run.
- `ansible application -m ping` hits web+app, `ansible 'all:!db'` excludes db, and `ansible all -m ping` works with no `-i` flag.
- `inventory.ini` and `ansible.cfg` in `code/` use valid INI and redacted example IPs; real IPs verified via SSH first.

### Key Learnings

- Push/agentless (SSH + Python) vs pull/agent (Chef/Puppet daemons): Ansible has zero target bootstrap and no PKI to run.
- Control node holds Ansible; managed nodes, inventory, modules, playbooks are the four other pieces; inventory is the addressing layer.
- Groups + `:children` + patterns (`web:app`, `all:!db`) let one command target tiers without editing playbooks.
- `-m` selects the module, `-a` its args; `command` is shell-free, `shell` allows pipes; `copy`/`yum`/`apt` are idempotent modules, raw commands are not always.
- `--become` is sudo escalation at CLI (or `become: true` in playbooks); required for installs/services/privileged paths.
- `ansible.cfg` precedence is local > home > global; `inventory`, `remote_user`, `private_key_file`, `host_key_checking` remove per-command flags.
- Ad-hoc is for checks/one-offs; anything repeatable belongs in a playbook (Day 69).
- AMI dictates `ansible_user` (`ec2-user` Amazon Linux, `ubuntu` Ubuntu) and package module (`yum` vs `apt`).

### Troubleshooting / Gotchas

- `UNREACHABLE / Permission denied (publickey)`: wrong key path or `chmod 644`. Fix: `chmod 400 ~/.ssh/your-key.pem`, confirm `ansible_ssh_private_key_file` and `ansible_user`.
- `UNREACHABLE / port 22 timeout`: SG blocks SSH. Fix: allow TCP 22 from your IP in console; re-`ssh -i` manually first _pending_.
- `Failed to connect to host via ssh: Host key verification failed`: first-connect prompt. Fix: lab-only `host_key_checking = False` in `ansible.cfg`; prod should pre-seed `known_hosts`.
- `yum/apt fails without --become`: non-root cannot install. Fix: append `--become` (or `-b`); verify sudo/nopasswd on target.
- `ansible all -m ping works but playbook uses wrong inventory`: `ansible.cfg` not in cwd. Fix: run from folder containing `ansible.cfg`, or pass `-i inventory.ini` explicitly; check with `-v`.
- `Ubuntu hosts fail yum tasks`: wrong package module. Fix: use `apt` (`update_cache=yes`) for Ubuntu, `yum`/`dnf` for Amazon Linux/RHEL.

**Code for this day:** [`ansible.cfg`](code/ansible.cfg), [`inventory.ini`](code/inventory.ini)


---


<a id="day-69-ansible-playbooks-and-modules"></a>
