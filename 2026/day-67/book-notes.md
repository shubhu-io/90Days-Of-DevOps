## Day 67 — TerraWeek Capstone: Multi-Environment Infrastructure with Workspaces and Modules

> **Draft.** 6 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Learn Terraform workspaces (`show/new/select/list`) and answer how `terraform.workspace`, state paths, and workspace-vs-directory isolation work.
- Scaffold the `terraweek-capstone` layout (root `main/variables/outputs/providers/locals.tf`, three `*.tfvars`, `.gitignore`, three custom modules) and explain why it is best practice.
- Build three focused modules: `vpc` (VPC + subnet + IGW + route table), `security-group` (dynamic ingress), `ec2-instance` (tagged instance).
- Wire root with workspace-aware `locals` (`terraform.workspace` + `name_prefix` + `common_tags`) and per-env tfvars (dev/staging/prod CIDRs, instance types, ports).
- Deploy all three envs via workspace + `-var-file`, verify isolation in console and `terraform output`, then destroy everything and delete workspaces.

![terminal showing `terraform workspace list` with `dev`, `staging`, `prod`](images/workspace-list.png)

*Figure 67.1 — terminal showing `terraform workspace list` with `dev`, `staging`, `prod`*

### Solution

#### Task 1: Learn Terraform Workspaces

Why: workspaces give one codebase three isolated state files; you must prove you know the current workspace before deploying per-env infra.

Answers:
1. `terraform.workspace` returns the current workspace name as a string (`"default"`, `"dev"`, `"staging"`, `"prod"`). Used in `locals.tf` to prefix names and tags.
2. Local backend: `terraform.tfstate.d/<workspace>/terraform.tfstate` (e.g. `terraform.tfstate.d/dev/terraform.tfstate`). S3 backend: `env:/<workspace>/<key>`.
3. Workspaces share identical `.tf` code and differ only by state + `-var-file` inputs; separate directories duplicate code, drift apart, and need triple maintenance. Workspaces suit same-shape envs (dev/staging/prod here); separate directories/stacks suit different architectures or separate AWS accounts where blast-radius isolation matters more than code reuse.

#### Task 2: Set Up the Project Structure

Why: one file per concern keeps root readable, reviewable, and reusable across envs.

Why best practice: `providers.tf` isolates backend/provider pins; `variables.tf` is the contract; `locals.tf` derives workspace-aware names/tags in one place; `main.tf` only wires modules; `outputs.tf` exposes IDs/IPs; per-env `*.tfvars` carry only what differs; `modules/*` are single-purpose and reusable; `.gitignore` keeps state/secrets out of git (see file in this folder).

#### Task 3: Build the Custom Modules

Why: encapsulates networking (VPC + subnet + IGW + route) so each env gets an isolated network from two CIDR inputs. Full files in `modules/vpc/` in this folder.

Inputs: `cidr`, `public_subnet_cidr`, `environment`, `project_name`. Outputs: `vpc_id`, `subnet_id`. Every resource tags `Project/Environment/ManagedBy`.

##### Build the security-group module

Why: one `dynamic "ingress"` block turns a port list into N rules; dev can allow SSH while prod denies it without code changes. Full files in `modules/security-group/`.

Inputs: `vpc_id`, `ingress_ports`, `environment`, `project_name`. Output: `sg_id`.

![terminal showing `terraform output` from each workspace (distinct VPC/instance IDs)](images/three-outputs.png)

*Figure 67.2 — terminal showing `terraform output` from each workspace (distinct VPC/instance IDs)*

##### Build the EC2 module

Why: single `aws_instance` with workspace-aware `Name` tag (`terraweek-dev-server`, etc.) proves which env created what. Full files in `modules/ec2-instance/`.

Inputs: `ami_id`, `instance_type`, `subnet_id`, `security_group_ids`, `environment`, `project_name`. Outputs: `instance_id`, `public_ip`.

#### Task 4: Wire It All Together with Workspace-Aware Config

Why: `terraform.workspace` drives all naming/tagging from one place; tfvars supply only per-env differences.

Environment tfvars (see files; differences highlighted):

Non-overlapping `/16` VPC CIDRs prevent peering/routing collisions; instance types scale dev < staging < prod; prod removes port 22 to reduce SSH exposure.

#### Task 5: Deploy All Three Environments

Why: workspace selects state, `-var-file` selects sizing; always `plan` before `apply`.

Verify outputs per workspace:

Console checks _pending_: EC2 shows `terraweek-dev-server` (`t2.micro`), `terraweek-staging-server` (`t2.small`), `terraweek-prod-server` (`t3.small`); VPCs show `10.10.0.0/16`, `10.20.0.0/16`, `10.30.0.0/16`. Are they isolated? Yes: separate VPC IDs, separate subnets/route tables/IGWs, separate state files, no peering; SG in prod has no port 22 rule while dev does.

#### Task 6: Document Best Practices

Why: capstone must leave a reusable checklist, not just running infra.

1. File structure: `providers/backend`, `variables`, `locals`, `main`, `outputs` split; root calls modules, modules hold resources.
2. State: always remote backend (S3 + DynamoDB/Table locking or native), versioning on, no local state in git; workspaces or separate keys per env.
3. Variables: never hardcode; `*.tfvars` per env; add `validation` blocks and descriptions; mark secrets `sensitive = true`.
4. Modules: one concern per module; explicit inputs/outputs; pin registry versions (`~> 5.0` lab, `= x.y.z` prod); re-`init` after source/version change.
5. Workspaces: use for same-shape envs; reference `terraform.workspace` for names/tags; `workspace show` before every plan/apply.
6. Security: `.gitignore` state/lock/tfvars-with-secrets; encrypt state at rest; least-privilege backend access; prod SG denies SSH.
7. Commands: `fmt` + `validate` before commit; always `plan` before `apply`; `plan -out` for review; `--check --diff` mindset from Ansible applies.
8. Tagging: every resource gets `Project/Environment/ManagedBy` (+ `Workspace` here); enables cost allocation and `Name` filtering.
9. Naming: `<project>-<environment>-<resource>` (`terraweek-prod-server`); VPC/SG/subnet/IGW share the prefix.
10. Cleanup: `destroy` non-prod envs immediately; delete LB/Services first if present; confirm VPC/IGW/EIP gone in console.

![AWS EC2/VPC console showing three isolated VPCs and `terraweek-dev/staging/prod-server` instances](images/three-envs-console.png)

*Figure 67.3 — AWS EC2/VPC console showing three isolated VPCs and `terraweek-dev/staging/prod-server` instances*

TerraWeek mapping:

| Day | Concepts |
|-----|----------|
| 61 | IaC, HCL, init/plan/apply/destroy, state basics |
| 62 | Providers, resources, dependencies, lifecycle |
| 63 | Variables, outputs, data sources, locals, functions |
| 64 | Remote backend, locking, import, drift |
| 65 | Custom modules, registry modules, versioning |
| 66 | EKS with modules, real-world provisioning |
| 67 | Workspaces, multi-env, capstone project |

#### Task 7: Destroy All Environments

Why: three VPCs + three instances bill hourly; reverse-order destroy proves clean teardown.

Console clean check _pending_: VPCs, subnets, IGWs, route tables, SGs, instances all gone for `terraweek-*`.

### Verification

- `terraform fmt -recursive` clean and `terraform validate` returns success before any apply.
- `terraform workspace list` shows dev/staging/prod; `terraform.tfstate.d/dev|staging|prod/terraform.tfstate` each exist after apply.
- `terraform output` per workspace shows distinct `vpc_id`/`instance_id` and correct `environment` value; instance types match tfvars (`t2.micro` vs `t2.small` vs `t3.small`) _pending_.
- AWS console lists three VPCs (`10.10/16`, `10.20/16`, `10.30/16`) and three `Name`-tagged servers; prod SG has no port 22 rule _pending_.
- After destroy + workspace delete, `workspace list` shows only `default` and console shows no `terraweek-*` VPCs/instances _pending_.
- Notes include full tree, module excerpts, root `main.tf`, all three tfvars with diffs, best-practices list, and day-mapping table.

### Key Learnings

- `terraform.workspace` is a built-in string; driving `locals.environment` from it makes one codebase environment-aware.
- Workspace state is file-per-env locally and key-prefix (`env:/ws/key`) remotely; code is shared, state is isolated.
- Modules enforce contracts: VPC outputs `vpc_id/subnet_id` feed SG and EC2 inputs; root never creates raw resources.
- `dynamic "ingress"` over `list(number)` replaces copy-pasted SG blocks and lets tfvars control exposure per env.
- Non-overlapping CIDRs + distinct instance types + distinct ports are the minimum to call envs truly isolated.
- `plan -var-file` does not auto-load `terraform.tfvars`; you must pass the right file for the selected workspace every time.
- Cannot delete the active workspace; switch to `default` first, and destroy infra before deleting the workspace.

### Troubleshooting / Gotchas

- `Workspace already exists / already in dev`: you ran `new` twice. Fix: `terraform workspace select dev`, never `new` for existing.
- `Cannot delete workspace dev: currently selected`: you are on it. Fix: `terraform workspace select default`, then `workspace delete dev`.
- `.gitignore` with `*.tfvars` hides your env tfvars from git (README snippet does this). Fix: commit `dev/staging/prod.tfvars` deliberately with `git add -f`, and ignore only `*-secret.tfvars` or `terraform.tfvars` in real projects.
- `plan` uses wrong CIDR/type: workspace/tfvars mismatch (e.g. on `prod` with `dev.tfvars`). Fix: `terraform workspace show` then `plan -var-file="<same-env>.tfvars"`.
- `InvalidAvailabilityZone / data.aws_availability_zones empty`: region without AZs or wrong provider region. Fix: confirm `provider.aws.region` and `aws ec2 describe-availability-zones` _pending_.
- `Incorrect AMI / instance type not supported in AZ`: Amazon Linux 2 name filter or `t3.small` unavailable. Fix: re-query AMI via console/EC2, or fall back to `t2.micro` for lab.

**Code for this day:** [`dev.tfvars`](code/dev.tfvars), [`locals.tf`](code/locals.tf), [`main.tf`](code/main.tf), [`modules/ec2-instance/main.tf`](code/modules/ec2-instance/main.tf), [`modules/ec2-instance/outputs.tf`](code/modules/ec2-instance/outputs.tf), [`modules/ec2-instance/variables.tf`](code/modules/ec2-instance/variables.tf), [`modules/security-group/main.tf`](code/modules/security-group/main.tf), [`modules/security-group/outputs.tf`](code/modules/security-group/outputs.tf), [`modules/security-group/variables.tf`](code/modules/security-group/variables.tf), [`modules/vpc/main.tf`](code/modules/vpc/main.tf), [`modules/vpc/outputs.tf`](code/modules/vpc/outputs.tf), [`modules/vpc/variables.tf`](code/modules/vpc/variables.tf), [`outputs.tf`](code/outputs.tf), [`prod.tfvars`](code/prod.tfvars), [`providers.tf`](code/providers.tf), [`staging.tfvars`](code/staging.tfvars), [`variables.tf`](code/variables.tf)


---


<a id="day-68-introduction-to-ansible-and-inventory-setup"></a>
