## Day 64 — Terraform State Management and Remote Backends

> **Draft.** 4 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Inspect existing state from Day 63 config with `show`, `state list`, and `state show`; answer resource count, EC2 attributes, and `serial` meaning.
- Migrate local state to S3 remote backend with versioning plus DynamoDB locking and verify with `plan`.
- Test state locking with two concurrent operations and document the lock error.
- Import a manually created S3 bucket, perform `state mv` / `state rm` surgery, then simulate and reconcile drift.

![S3 console showing versioned `dev/terraform.tfstate` in `terraweek-state-YOURNAME`](images/s3-state-object.png)

*Figure 64.1 — S3 console showing versioned `dev/terraform.tfstate` in `terraweek-state-YOURNAME`*

### Solution

#### Task 1: Inspect Your Current State

Why: state is the map between `.tf` files and real AWS objects; you must know how to read it before moving it.

Answers to record in your own run _pending_:
1. Count from `terraform state list` (Day 63 stack: VPC, subnet, IGW, route table, association, SG, EC2 = 7 resources plus 2 data sources which are not stored as managed resources).
2. State stores far more than you wrote: `ami`, `instance_type`, `private_ip`, `public_ip`, `subnet_id`, `vpc_security_group_ids`, `tags_all`, `root_block_device`, `metadata_options`, `ebs_block_device`, timestamps, etc.
3. `serial` in `terraform.tfstate` is a monotonically increasing integer bumped on every state write; backends use it to detect stale writes.

#### Task 2: Set Up S3 Remote Backend

Why: local state is a single point of failure; S3 gives durable versioned storage, DynamoDB gives a conditional-write lock.

##### Add the backend block and migrate

Why: the `backend "s3"` block tells Terraform where to read/write state instead of local disk. See `backend.tf` in this folder.

Local vs remote setup:

#### Task 3: Test State Locking

Why: without a lock two `apply` runs interleave writes and corrupt state; the lock serializes them.

![Terminal 2 showing `Error acquiring the state lock` with Lock Info block](images/lock-error.png)

*Figure 64.2 — Terminal 2 showing `Error acquiring the state lock` with Lock Info block*

Expected lock error in Terminal 2 (IDs redacted, real run needed _pending_):

Locking is critical for teams because every teammate and CI job shares one state file; the DynamoDB conditional write guarantees only one writer at a time. If stuck with a stale lock and you are sure nothing is running:

#### Task 4: Import an Existing Resource

Why: brownfield resources created in the console must be adopted without recreation. Add the block below to a new `import.tf` only when you reach this task - if you `apply` it before importing, Terraform creates the bucket itself and there is nothing left to adopt. Adapt the bucket name.

`terraform import` only writes the binding into state; creating from scratch both calls the AWS API and writes state. Import never changes cloud objects, it only starts tracking them.

![terminal showing `terraform import` success plus `terraform state list` with the imported bucket](images/import-state-list.png)

*Figure 64.3 — terminal showing `terraform import` success plus `terraform state list` with the imported bucket*

#### Task 5: State Surgery -- mv and rm

Why: renames and decommissioning from Terraform control without destroying cloud objects.

When to use each:

| Command | Effect on cloud | Effect on state | WHEN to use |
|---------|-----------------|-----------------|-------------|
| `state mv` | None | Renames address | Refactor address or move into/out of a module without recreation |
| `state rm` | None (object stays alive) | Forgets binding | Hand over to another stack/team; next `plan` proposes `+ create` unless block deleted |
| `import` | None (adopts existing) | Adds binding | Brownfield adoption of console-created objects |
| `force-unlock` | None | Clears DynamoDB lock row | Crashed operation's stale lock only, never a live run |
| `refresh` / `apply -refresh-only` | None | Updates state to match reality | Preview drift without changing infra |

WHY it matters: surgery commands separate the control plane (state) from the data plane (AWS). Knowing which touches real infra and which only edits the map prevents accidental deletion of production buckets.

#### Task 6: Simulate and Fix State Drift

Why: console/CLI edits cause config != reality; you must detect and choose reconcile vs accept.

Option B (accept drift) would be editing `.tf` tags to `"ManuallyChanged"` instead. Teams prevent drift by restricting console IAM to read-only, requiring all changes via CI `plan/apply`, enabling drift-detection jobs (`terraform plan -detailed-exitcode` nightly), and using `prevent_destroy` + alarms on critical resources.

![terminal showing `terraform plan` `~ tags` diff after the manual `ManuallyChanged` edit](images/drift-plan.png)

*Figure 64.4 — terminal showing `terraform plan` `~ tags` diff after the manual `ManuallyChanged` edit*

### Verification

- `terraform state list` shows Day 63 resources plus `aws_s3_bucket.imported` (later `logs_bucket`) after import _pending_.
- `aws s3 ls` shows `dev/terraform.tfstate` in the versioned bucket; local `terraform.tfstate` is a stub; `terraform plan` shows no changes after migration.
- Concurrent `plan` during `apply` returns `Error acquiring the state lock` with Lock Info block.
- `terraform state mv` followed by matching `.tf` rename yields `No changes`; `state rm` makes next `plan` propose `+ create` while the bucket still exists in S3 console.
- Manual tag change produces a `~ tags` diff in `plan`; after `apply` the tag is restored and final `plan` is clean.
- `terraform validate` and `terraform fmt -check` pass on `backend.tf` and, once added, `import.tf`.

### Key Learnings

- State (`terraform.tfstate` + `serial` + `lineage`) is the only mapping from addresses to real IDs; lose it and Terraform plans to recreate everything.
- Remote backends separate storage (S3, versioned + encrypted) from locking (DynamoDB `LockID` HASH key, pay-per-request).
- `init -migrate-state` copies local state to S3; always confirm the S3 object exists before deleting local backups.
- Locking only works on backends that support it; local backend has no cross-process lock suitable for teams.
- `import` tracks without creating; config must then be aligned until `plan` is clean (IDs, tags, and defaults matter).
- `state mv` renames/moves addresses safely; `state rm` forgets without destroying; both require matching `.tf` edits.
- Drift (`plan` diff with no code change) means out-of-band edits; reconcile with `apply` or accept by updating code, then lock down console access and run CI-only applies.

### Troubleshooting / Gotchas

- `BucketAlreadyExists / BucketAlreadyOwnedByYou`: S3 names are global. Fix: add unique suffix (`-YOURNAME-xxxx`); never reuse the example name verbatim _pending_.
- `ConditionalCheckFailedException` persisting after crash: stale DynamoDB lock. Fix: confirm no `apply` is running (`ps aux | grep terraform`), then `terraform force-unlock <ID>`; do not force-unlock a live run.
- `Failed to instantiate S3 backend: NoSuchBucket / AccessDenied`: bucket region/name typo or missing IAM (`s3:GetObject/PutObject`, `dynamodb:PutItem/GetItem/DeleteItem`). Fix: `aws s3 ls` the bucket, verify `region`, and attach the standard S3+Dynamo IAM policy.
- `Import: resource already managed`: address already in state. Fix: `terraform state list | grep aws_s3_bucket`, either `state rm` the old address or import to the correct address.
- `Plan after import always shows changes (tags/acl)`: S3 defaults differ from console. Fix: add `tags = {...}` to match, run `terraform show` vs console, iterate `plan` until clean; use `terraform apply -refresh-only` to sync read-only attrs first.
- `Drift on every plan (AMI, tags)`: external automation mutates fields. Fix: for lab use `apply` to reconcile; for prod either remove the external writer or use `lifecycle { ignore_changes = [tags] }` narrowly, never broadly.

**Code for this day:** [`backend.tf`](code/backend.tf), [`main.tf`](code/main.tf), [`outputs.tf`](code/outputs.tf), [`prod.tfvars`](code/prod.tfvars), [`terraform.tfvars`](code/terraform.tfvars), [`variables.tf`](code/variables.tf)


---


<a id="day-65-terraform-modules-build-reusable-infrastructure"></a>
