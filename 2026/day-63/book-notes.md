## Day 63 — Variables, Outputs, Data Sources and Expressions

> **Draft.** 4 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Refactor Day 62 hardcoded config into `variables.tf` (8 variables: region, CIDRs, instance type, project, environment, ports, tags) and wire `var.*` through `main.tf`.
- Practice variable precedence: defaults, `terraform.tfvars`, `prod.tfvars`, `-var`, `TF_VAR_*`.
- Add `outputs.tf` (VPC, subnet, instance ID/IP/DNS, SG) and query via `terraform output`.
- Replace hardcoded AMI/AZ with `data "aws_ami"` + `data "aws_availability_zones"`, add `locals` for naming/tags, practice functions/conditionals in `terraform console`.

![terminal showing `terraform apply` tail with all six outputs plus `terraform output -json`](images/terraform-outputs.png)

*Figure 63.1 — terminal showing `terraform apply` tail with all six outputs plus `terraform output -json`*

### Solution

#### Task 1: Extract Variables

Why: variables turn a one-off config into a reusable module; changing region/env no longer means editing every resource.

Then replace hardcodes in `main.tf`: `region = var.region`, `cidr_block = var.vpc_cidr`, `instance_type = var.environment == "prod" ? "t3.small" : var.instance_type`, tags via `local.name_prefix` (Step 5).

Five Terraform variable types: `string` (text), `number` (numeric, no quotes), `bool` (`true`/`false`), `list(type)` (ordered sequence, e.g. `list(number)`), `map(type)` (key-value, e.g. `map(string)`). There are also `set(...)`, `object({...})`, and `tuple([...])` for stricter shapes, plus `any` to skip checking — but the five above cover this day.

#### Task 2: Variable Files and Precedence

Why: `.tfvars` files give per-environment values without editing code; flags/env vars give one-off overrides.

Precedence from lowest to highest (later wins):
1. Variable `default` in `variables.tf`
2. `TF_VAR_*` environment variables
3. `terraform.tfvars` (auto-loaded if present)
4. `terraform.tfvars.json` (auto-loaded if present)
5. `*.auto.tfvars` / `*.auto.tfvars.json` files, alphabetical (auto-loaded)
6. `-var-file` and `-var` CLI flags, in the order given (last wins)

Note: the Day 63 README hint lists `TF_VAR_*` above the CLI/file layers, but Terraform's documented load order puts environment variables *below* every file and flag source. Mnemonic: defaults < env < auto-loaded files < CLI. Verify with `TF_VAR_environment=staging terraform plan` while `terraform.tfvars` says `environment = "dev"` — plan shows `dev`; then add `-var="environment=prod"` and plan shows `prod`.

#### Task 3: Add Outputs

Why: outputs print IDs/IPs after apply so humans and scripts (CI, Ansible) can consume them without digging in state or console.

![side-by-side `terraform plan` (dev `10.0.x`) vs `terraform plan -var-file="prod.tfvars"` (`10.1.x`, `t3.small`)](images/dev-vs-prod-plan.png)

*Figure 63.2 — side-by-side `terraform plan` (dev `10.0.x`) vs `terraform plan -var-file="prod.tfvars"` (`10.1.x`, `t3.small`)*

Verify `terraform output instance_public_ip` matches the EC2 console public IPv4 for `terraweek-dev-server` _pending_.

#### Task 4: Use Data Sources

Why: `resource` creates/managers; `data` only reads existing information at plan time. AMI IDs differ per region/account, so a data lookup makes the config portable.

Wire into resources:

Difference: `resource "aws_instance"` tells AWS to create and then tracks/updates it; `data "aws_ami"` / `data "aws_availability_zones"` only query and expose read-only attributes during plan. Data sources never appear as `+ create` for infrastructure — they appear as `<= read`.

#### Task 5: Use Locals for Dynamic Values

Why: `locals` compute derived values once (prefixes, common tags) so every resource is named/tagged consistently without repeating interpolation.

Apply pattern per resource:

Result: VPC `terraweek-dev-vpc`, subnet `terraweek-dev-subnet`, SG `terraweek-dev-sg`, instance `terraweek-dev-server`, each also carrying `Project/Environment/ManagedBy` plus anything in `var.extra_tags`. Check Tags tab in VPC/EC2 consoles _pending_.

#### Task 6: Built-in Functions and Conditional Expressions

Why: functions transform values without external scripts; conditionals pick sizes/images per environment in one line.

Conditional in config (already in this folder's `main.tf`):

Five most useful functions here: `merge()` (tag maps), `lookup()` (env->size maps with default), `cidrsubnet()` (derive subnets from one CIDR), `join()`/`format()` (build names/ARNs), `length()`/`toset()` (validate/count collections like `allowed_ports`).

![`terraform console` evaluating `upper`, `join`, `cidrsubnet`, and the prod conditional](images/terraform-console.png)

*Figure 63.3 — `terraform console` evaluating `upper`, `join`, `cidrsubnet`, and the prod conditional*

Difference recap:

| Block | Direction | Settable from CLI | Purpose |
|-------|-----------|-------------------|---------|
| `variable` | Input into config | Yes (`-var`, `TF_VAR_*`, tfvars) | Caller-supplied contract with type/default |
| `local` | Derived inside config | No | Computed prefix/tags reused across resources |
| `output` | Exposed after apply | No (read via `terraform output`) | Public return for humans/scripts |
| `data` | Read-only query | No | Fetch existing objects (AMI, AZs) at plan time |

WHY it matters: this four-way split is what makes configs reusable — variables parameterize, locals deduplicate, data sources de-hardcode, outputs integrate with the next tool (Ansible/CI).

### Verification

- `terraform validate` passes; `terraform plan` without tfvars prompts for `project_name` (proves no-default works).
- `terraform plan` (dev) vs `terraform plan -var-file="prod.tfvars"` show different CIDRs (`10.0.x` vs `10.1.x`) and types (`t2.micro` vs `t3.small`).
- `-var="instance_type=t2.nano"` and `TF_VAR_environment="staging"` demonstrably override lower layers in plan diff.
- After apply, `terraform output` prints all six outputs; `terraform output instance_public_ip` matches EC2 console IP _pending_.
- Plan shows `<= read` for `data.aws_ami`/`data.aws_availability_zones` and `ami = data.aws_ami...` resolves per region — no hardcoded AMI left.
- Every resource carries `Project/Environment/ManagedBy` + correct `Name` (`<project>-<env>-<role>`); prod apply yields `t3.small` via conditional.
- `terraform console` expressions return documented values; `terraform destroy` cleans all resources.

### Key Learnings

- Parameterize everything callers might change: region, CIDRs, sizes, names, ports, tags — zero hardcodes is the goal.
- `variable` = input contract (type/default/description/validation); `local` = internal derivation; `output` = public return; `data` = read-only lookup.
- `terraform.tfvars` auto-loads; other env files need `-var-file`; keep one file per environment in Git (no secrets in them — use `TF_VAR_*`/vault for secrets).
- Precedence (low->high): default -> `TF_VAR_*` -> `terraform.tfvars` -> `*.auto.tfvars` -> `-var-file` -> `-var`.
- `terraform output [-json]` is the automation interface; pipe JSON into Ansible/CI instead of scraping consoles.
- Data sources make configs region-portable; `most_recent + owners = ["amazon"]` is the standard AMI pattern.
- `merge()` + `locals` = consistent tagging in one place; `dynamic "ingress"` + `for_each = var.allowed_ports` removes copy-pasted SG rules.
- Conditionals (`cond ? a : b`) plus functions (`lookup`, `cidrsubnet`, `format`) replace whole env-specific files for small differences.

### Troubleshooting / Gotchas

- `No value for required variable project_name`: expected — it has no default. Fix: add it to tfvars or pass `-var="project_name=terraweek"`; do not add a fake default to silence it.
- `.tfvars` ignored: only `terraform.tfvars` and `*.auto.tfvars` auto-load. Fix: any other name needs `-var-file="prod.tfvars"` on every plan/apply/destroy, including destroy.
- `TF_VAR_*` not working: name must exactly match `TF_VAR_<var_name>` (case-sensitive), exported in the same shell (`export TF_VAR_environment=staging`); unset after testing to avoid surprising later plans.
- `data.aws_ami` returns no results: filters too strict for your region (gp2 vs gp3 naming). Fix: in console check AMI names, relax `values` (e.g. `amzn2-ami-hvm-*-x86_64-*`), confirm `owners = ["amazon"]`.
- `Invalid index: names[0] is empty`: AZ data empty (wrong region/credentials). Fix: verify `provider.aws.region`, `aws sts get-caller-identity`, and that the region has AZs _pending_.
- Type errors (`list(number)` vs strings): tfvars `allowed_ports = ["22"]` fails — must be numbers `[22, 80, 443]` without quotes. Run `terraform validate` after every variables edit.

**Code for this day:** [`main.tf`](code/main.tf), [`outputs.tf`](code/outputs.tf), [`prod.tfvars`](code/prod.tfvars), [`terraform.tfvars`](code/terraform.tfvars), [`variables.tf`](code/variables.tf)


---


<a id="day-64-terraform-state-management-and-remote-backends"></a>
