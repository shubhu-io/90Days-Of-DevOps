## Day 65 — Terraform Modules: Build Reusable Infrastructure

> **Draft.** 3 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Create standard module layout (`main.tf`, `variables.tf`, `outputs.tf`, `providers.tf`, `modules/ec2-instance`, `modules/security-group`).
- Build a custom `ec2-instance` module (inputs for AMI, type, subnet, SGs, name, tags; outputs for IDs/IPs).
- Build a custom `security-group` module with a `dynamic "ingress"` block over `ingress_ports`.
- Call both modules from root for two instances (`web_server`, `api_server`), then replace hand-written VPC with the `terraform-aws-modules/vpc/aws` registry module and document versioning best practices.

![EC2 console showing `terraweek-web` and `terraweek-api` running from the same module with the same SG](images/two-instances.png)

*Figure 65.1 — EC2 console showing `terraweek-web` and `terraweek-api` running from the same module with the same SG*

### Solution

#### Task 1: Understand Module Structure

Why: every Terraform project uses the same shape so root (caller) is separated from reusable child modules.

Root module is the directory where you run `terraform apply`; child modules are directories referenced via `module "<name>" { source = ... }`. Only root has provider/backend blocks.

#### Task 2: Build a Custom EC2 Module

Why: encapsulate the `aws_instance` so two teams can launch different servers from one tested block. Full files are in `modules/ec2-instance/` in this folder.

#### Task 3: Build a Custom Security Group Module

Why: one `dynamic` block replaces N copy-pasted `ingress` blocks and makes port lists a variable. Full files in `modules/security-group/`.

Inputs are `vpc_id`, `sg_name`, `ingress_ports` (default `[22, 80]`), `tags`; output is `sg_id`. `dynamic` iterates `var.ingress_ports`, exposing each element as `ingress.value` inside `content {}`.

#### Task 4: Call Your Modules from Root

Why: root wires real IDs (VPC, subnet, AMI) into reusable modules and instantiates the EC2 module twice. See `main.tf`, `variables.tf`, `outputs.tf`, `providers.tf` in this folder.

![terminal showing `terraform apply` with `module.web_server` + `module.api_server` + `module.vpc` resources](images/terraform-apply.png)

*Figure 65.2 — terminal showing `terraform apply` with `module.web_server` + `module.api_server` + `module.vpc` resources*

Verify two instances `terraweek-web` and `terraweek-api` share one SG in the EC2 console _pending_.

#### Task 5: Use a Public Registry Module

Why: the community VPC module creates subnets, route tables, IGW, and tagging in one call instead of ~50 hand-written lines.

Hand-written Day 62 VPC created 5 resources (VPC, subnet, IGW, route table, association). The registry VPC with 2 AZs, 2 public + 2 private subnets, IGW, route tables, and default SG/NACL/route-table management plans 17 resources with v5.8.1 (NAT and flow logs disabled). Check with `terraform state list | grep module.vpc`.

#### Task 6: Module Versioning and Best Practices

Why: unpinned modules silently change behavior on next `init`; state prefixes prove isolation.

| Concept | Local module | Registry module |
|---------|--------------|-----------------|
| `source` | `"./modules/ec2-instance"` | `"terraform-aws-modules/vpc/aws"` |
| Download location | Linked locally, no download | `.terraform/modules/` |
| Version pin | N/A (live files) | `version = "~> 5.0"` required |
| Upgrade | Edit files directly | `terraform init -upgrade` |

![plan counts: hand-written 5-resource VPC vs registry VPC (17 resources)](images/vpc-comparison.png)

*Figure 65.3 — plan counts: hand-written 5-resource VPC vs registry VPC (17 resources)*

WHY it matters: local modules extract repetition you own; registry modules reuse community-tested networks (VPC/NAT/routes) so you write one block instead of fifty lines.

### Verification

- `tree` matches the documented layout; `terraform validate` passes before any apply.
- `terraform plan` shows both `module.web_server` and `module.api_server` plus `module.web_sg`; after apply EC2 console lists two running `t2.micro` instances with different `Name` tags but the same SG _pending_.
- `.terraform/modules/` contains the downloaded `terraform-aws-modules/vpc/aws` source; `terraform state list` uses `module.<name>.` prefixes.
- Registry VPC `plan` creates significantly more resources than the 5-resource Day 62 hand VPC (document the two numbers from your runs).
- `terraform destroy` removes all module resources; `state list` is empty afterwards.

### Key Learnings

- Root module calls child modules; child modules never declare providers/backends, only variables/resources/outputs.
- `source = "./modules/<name>"` is local, `source = "terraform-aws-modules/vpc/aws"` is registry; both require re-`init` after adding or changing `source`/`version`.
- Module contract is variables in, outputs out; access via `module.<name>.<output>` (e.g. `module.web_sg.sg_id`).
- `dynamic "ingress"` + `for_each = var.ingress_ports` turns a list into N nested blocks; `content {}` defines each block with `ingress.value`.
- Registry modules trade control for speed and testing; always read their inputs/outputs on registry.terraform.io before use.
- Pin versions (`~> 5.0` for labs, exact `= x.y.z` for prod promotion); `init -upgrade` is the deliberate upgrade path.
- Keep modules single-purpose, variable-driven with no hardcodes, always with outputs and a README.
- Registry VPC v5 defaults `map_public_ip_on_launch` to `false`; set it `true` when instances must get public IPs.

### Troubleshooting / Gotchas

- `Module not installed / Missing or incomplete configuration`: forgot re-`init` after adding a `module` block. Fix: `terraform init` (or `terraform get`) before `plan`.
- `Unsupported attribute module.vpc.public_subnets`: wrong output name or old module version. Fix: check registry docs for your pinned version; for vpc 5.x it is `public_subnets` and `vpc_id`.
- `dynamic ingress: ingress.value is number, expected string` confusion: `from_port` accepts numbers; ensure `ingress_ports` is `list(number)` (`[22, 80]`) not `["22"]`. Fix type in `variables.tf` and tfvars.
- `Two instances overwrite each other / duplicate Name`: both calls used the same `instance_name`. Fix: pass distinct `instance_name` per call (`terraweek-web` vs `terraweek-api`).
- `Registry download fails / network timeout`: no internet or blocked registry. Fix: retry `terraform init`, check proxy, confirm `source` spelling `terraform-aws-modules/vpc/aws`.
- `Destroy leaves VPC / DependencyViolation`: a load balancer or ENI is still attached (common if a later day's LB was not deleted first). Fix: remove dependent services first, then re-run `terraform destroy` _pending_.

**Code for this day:** [`main.tf`](code/main.tf), [`modules/ec2-instance/main.tf`](code/modules/ec2-instance/main.tf), [`modules/ec2-instance/outputs.tf`](code/modules/ec2-instance/outputs.tf), [`modules/ec2-instance/variables.tf`](code/modules/ec2-instance/variables.tf), [`modules/security-group/main.tf`](code/modules/security-group/main.tf), [`modules/security-group/outputs.tf`](code/modules/security-group/outputs.tf), [`modules/security-group/variables.tf`](code/modules/security-group/variables.tf), [`outputs.tf`](code/outputs.tf), [`providers.tf`](code/providers.tf), [`variables.tf`](code/variables.tf)


---


<a id="day-66-provision-an-eks-cluster-with-terraform-modules"></a>
