## Day 62 — Providers, Resources and Dependencies

> **Draft.** 5 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Define AWS provider with version constraint (`~> 5.0`), run `init`, inspect installed version and `.terraform.lock.hcl`.
- Build VPC stack from scratch: VPC, subnet, internet gateway, route table, route-table association (5 resources).
- Explain implicit dependencies via `aws_vpc.main.id`-style references and list every one.
- Add security group + EC2 instance in the new subnet, add S3 log bucket with explicit `depends_on`, graph dependencies, apply lifecycle rules, then destroy in reverse order.

![terminal showing `terraform apply` creating the 5-resource VPC stack plus SG/instance/bucket](images/terraform-apply.png)

*Figure 62.1 — terminal showing `terraform apply` creating the 5-resource VPC stack plus SG/instance/bucket*

### Solution

#### Task 1: Explore the AWS Provider

Why: the `terraform` block pins a compatible provider range so every teammate installs the same major version; the `provider` block selects region/credentials.

What `~> 5.0` means: pessimistic constraint — allows `>= 5.0, < 6.0` (patch + minor updates, no major break). Versus `>= 5.0` (any version 5.0 or higher, including future 6.0/7.0 which may break) and `= 5.0.0` (exactly one patch, no updates at all). `~> 5.0` is the common lab/prod balance; `~> 5.30.0` would further pin to `>= 5.30.0, < 5.31.0`.

The lock file `.terraform.lock.hcl` records the exact installed version plus hashes per platform so `init` is reproducible and tamper-evident. Commit the lock file to Git (unlike `.terraform/` and `*.tfstate`).

#### Task 2: Build a VPC from Scratch

Why: a server needs a network path; VPC -> subnet -> IGW -> route table -> association is the minimal public network.

Verify in VPC console: one VPC `10.0.0.0/16`, one subnet `10.0.1.0/24` with auto-assign public IP, one IGW attached, one route table with `0.0.0.0/0 -> igw-xxx`, one association _pending_.

![AWS VPC console showing VPC, subnet, IGW, route table with `0.0.0.0/0`, and association linked](images/vpc-console.png)

*Figure 62.2 — AWS VPC console showing VPC, subnet, IGW, route table with `0.0.0.0/0`, and association linked*

#### Task 3: Understand Implicit Dependencies

Why: references like `aws_vpc.main.id` let Terraform build the correct create order automatically — no manual sequencing.

- Terraform knows to create the VPC before the subnet because the subnet config interpolates `aws_vpc.main.id`. During plan it builds a dependency graph; any reference `resource_type.name.attribute` is an edge. The VPC has no incoming edges, so it is created first; the subnet waits for the VPC ID output.
- If you tried to create the subnet before the VPC existed (e.g. hardcoded a fake `vpc-123`), AWS would reject it with `InvalidVpcID.NotFound`. With references this cannot happen in a single apply because Terraform orders it.
- Full implicit-dependency list in this config:
- `aws_subnet.public` -> `aws_vpc.main` (via `vpc_id`)
- `aws_internet_gateway.main` -> `aws_vpc.main` (via `vpc_id`)
- `aws_route_table.public` -> `aws_vpc.main` (via `vpc_id`) and -> `aws_internet_gateway.main` (via `gateway_id` in route)
- `aws_route_table_association.public` -> `aws_subnet.public` + `aws_route_table.public`
- `aws_security_group.web` -> `aws_vpc.main` (see Step 4)
- `aws_instance.main` -> `aws_subnet.public` (via `subnet_id`) + `aws_security_group.web` (via `vpc_security_group_ids`)
- `aws_s3_bucket.logs` -> `aws_instance.main` is explicit (Step 5), not implicit.

#### Task 4: Add a Security Group and EC2 Instance

Why: least-privilege network fence plus a reachable host proves the whole path works end to end.

Lab note: opening SSH `0.0.0.0/0` is for the exercise only; in real use restrict to your IP (`<your-ip>/32`).

#### Task 5: Explicit Dependencies with depends_on

Why: some ordering has no attribute reference (e.g. app must exist before its log bucket policy runs). `depends_on` forces order when the graph cannot infer it.

![rendered `terraform graph` output (via `dot` or webgraphviz.com) showing VPC -> subnet/IGW edges](images/dependency-graph.png)

*Figure 62.3 — rendered `terraform graph` output (via `dot` or webgraphviz.com) showing VPC -> subnet/IGW edges*

When to use `depends_on` in real projects (two examples): (1) an EKS `aws_eks_node_group` that needs an IAM policy attachment to finish first even though it only references role ARN strings; (2) a `null_resource` provisioner / log bucket / DNS validation record that must wait for an instance or certificate to be fully active, where no attribute is interpolated.

Prefer implicit references whenever possible; `depends_on` hides the real data flow and overuse makes graphs brittle.

#### Task 6: Lifecycle Rules and Destroy

Why: lifecycle meta-arguments control replacement safety and protect critical resources.

Three lifecycle arguments:

| Argument | Behaviour | WHEN to use |
|----------|-----------|-------------|
| `create_before_destroy = true` | Create replacement before deleting old (blue/green) | Instances, launch templates, ASGs where downtime is worse than brief duplication |
| `prevent_destroy = true` | `destroy` / replacement plans fail with an error | Prod databases, state buckets, irreplaceable data |
| `ignore_changes = [tags, ami]` | Ignore drift on listed attributes | Externally-managed fields (tags edited by another automation) — use narrowly |

WHY it matters: lifecycle rules encode replacement safety and blast-radius guards directly in code, so a routine AMI bump cannot silently delete a stateful resource.

![EC2 console showing `TerraWeek-Server` with public IP](images/ec2-console.png)

*Figure 62.4 — EC2 console showing `TerraWeek-Server` with public IP*

### Verification

- `terraform init` reports AWS provider `v5.x.x` installed; `.terraform.lock.hcl` pins `hashicorp/aws` with hashes.
- `terraform validate` succeeds; `terraform plan` shows 5 to add (network only), then more after SG/instance/bucket are added.
- VPC console shows VPC + subnet + IGW + route (`0.0.0.0/0 -> igw`) + association linked _pending_.
- EC2 console shows `TerraWeek-Server` (`t2.micro`) with public IP in `10.0.1.0/24`, SG allowing 22/80 _pending_.
- `terraform graph` output contains edges VPC -> subnet/IGW -> route -> association, and instance -> logs via `depends_on`.
- `terraform destroy` empties state (`terraform state list` empty) and consoles show no leftover VPC/EC2/S3.

### Key Learnings

- `terraform` block + lock file = reproducible provider versions; `~> 5.0` means `>= 5.0, < 6.0`.
- Resource address syntax is `type.name.attribute` (e.g. `aws_vpc.main.id`); every interpolation is a graph edge.
- Implicit dependencies (references) are preferred; Terraform parallelizes everything else automatically.
- Public subnet needs three things together: `map_public_ip_on_launch`, IGW, and `0.0.0.0/0` route — missing any one breaks reachability.
- Security groups are stateful VPC firewalls; instances reference them by ID, subnets by `subnet_id`.
- `depends_on` forces order with no data flow — for hidden operational ordering only.
- `create_before_destroy` gives zero-downtime replacement; `prevent_destroy` guards critical data; `ignore_changes` skips externally-managed fields.
- Destroy is reverse-apply; always destroy lab VPC stacks to avoid Elastic IP/NAT/instance charges.

### Troubleshooting / Gotchas

- `InvalidVpcID.NotFound` on subnet/SG: VPC ID wrong or in another region. Fix: use `aws_vpc.main.id` reference, ensure single `provider.aws.region`, run `terraform state list` to confirm VPC exists.
- No SSH/HTTP to instance: check in order — public IP assigned, route table has `0.0.0.0/0 -> IGW`, association links correct subnet, SG allows 22/80, NACLs default-allow _pending_.
- `InvalidAMIID.NotFound`: AMI is region-specific. Fix: copy AMI from your region's EC2 wizard or switch to `data "aws_ami"` (Day 63).
- `terraform graph | dot` says `dot: command not found`: Graphviz missing. Fix: install it (`sudo apt install -y graphviz`) or run bare `terraform graph` and render at webgraphviz.com.
- `BucketAlreadyExists`: log bucket name taken globally. Fix: add unique suffix; never hardcode a shared example name _pending_.
- `DependencyViolation` on VPC destroy: ENI/instance still attached. Fix: let `terraform destroy` finish in order; if interrupted, re-run `terraform destroy` (or manually terminate leaked instance, then retry) — do not delete the VPC in the console first.

**Code for this day:** [`main.tf`](code/main.tf), [`providers.tf`](code/providers.tf)


---


<a id="day-63-variables-outputs-data-sources-and-expressions"></a>
