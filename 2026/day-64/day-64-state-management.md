# Day 64 - Terraform State Management and Remote Backends

## Task
- Inspect existing state from Day 63 config with `show`, `state list`, and `state show`; answer resource count, EC2 attributes, and `serial` meaning.
- Migrate local state to S3 remote backend with versioning plus DynamoDB locking and verify with `plan`.
- Test state locking with two concurrent operations and document the lock error.
- Import a manually created S3 bucket, perform `state mv` / `state rm` surgery, then simulate and reconcile drift.

## Environment

| Item | Details |
|------|---------|
| OS | Ubuntu 22.04 VM or WSL2 |
| Tools | Terraform >= 1.0 (`terraform --version`), AWS CLI v2 (`aws --version`) with credentials [TODO - run on your machine] |
| Region | `ap-south-1` |
| Starting config | This folder's Day 63 stack (`main.tf`, `variables.tf`, `outputs.tf`, `terraform.tfvars`) applied once, or a minimal VPC + EC2 config |

```bash
terraform --version
# Example output (your values will differ):
# Terraform v1.9.0 on linux_amd64
aws --version
# Example output (your values will differ):
# aws-cli/2.15.0 Python/3.11 Linux/5.15 exe/x86_64
```

## Solution

### Task 1: Inspect Your Current State
Why: state is the map between `.tf` files and real AWS objects; you must know how to read it before moving it.

```bash
terraform apply
terraform show
terraform state list
terraform state show aws_instance.main
terraform state show aws_vpc.main
```

Answers to record in your own run [TODO - needs your AWS account to apply]:
1. Count from `terraform state list` (Day 63 stack: VPC, subnet, IGW, route table, association, SG, EC2 = 7 resources plus 2 data sources which are not stored as managed resources).
2. State stores far more than you wrote: `ami`, `instance_type`, `private_ip`, `public_ip`, `subnet_id`, `vpc_security_group_ids`, `tags_all`, `root_block_device`, `metadata_options`, `ebs_block_device`, timestamps, etc.
3. `serial` in `terraform.tfstate` is a monotonically increasing integer bumped on every state write; backends use it to detect stale writes.

```bash
cat terraform.tfstate | grep -E '"serial"|"lineage"|"version"'
```

### Task 2: Set Up S3 Remote Backend
Why: local state is a single point of failure; S3 gives durable versioned storage, DynamoDB gives a conditional-write lock.

```bash
# Replace YOURNAME with a globally unique suffix [TODO - needs your AWS account]
export STATE_BUCKET="terraweek-state-YOURNAME"

aws s3api create-bucket \
  --bucket "$STATE_BUCKET" \
  --region ap-south-1 \
  --create-bucket-configuration LocationConstraint=ap-south-1

aws s3api put-bucket-versioning \
  --bucket "$STATE_BUCKET" \
  --versioning-configuration Status=Enabled

aws dynamodb create-table \
  --table-name terraweek-state-lock \
  --attribute-definitions AttributeName=LockID,AttributeType=S \
  --key-schema AttributeName=LockID,KeyType=HASH \
  --billing-mode PAY_PER_REQUEST \
  --region ap-south-1
```

#### Add the backend block and migrate
Why: the `backend "s3"` block tells Terraform where to read/write state instead of local disk. See `backend.tf` in this folder.

```hcl
# backend.tf - full file in this folder
terraform {
  backend "s3" {
    bucket         = "terraweek-state-YOURNAME"
    key            = "dev/terraform.tfstate"
    region         = "ap-south-1"
    dynamodb_table = "terraweek-state-lock"
    encrypt        = true
  }
}
```

```bash
terraform init -migrate-state
# Prompt: "Do you want to copy existing state to the new backend?" -> yes

aws s3 ls s3://terraweek-state-YOURNAME/dev/ --region ap-south-1
terraform plan
# Expected: "No changes. Your infrastructure matches the configuration."
```

Local vs remote setup:

```
Local state:                  Remote state:
main.tf -> terraform.tfstate  main.tf -> S3 (terraweek-state-YOURNAME/dev/terraform.tfstate)
single laptop                 + DynamoDB (terraweek-state-lock, LockID) for mutex
no locking, no versioning     versioned, encrypted, shared, locked
```

### Task 3: Test State Locking
Why: without a lock two `apply` runs interleave writes and corrupt state; the lock serializes them.

```bash
# Terminal 1:
terraform apply
# Terminal 2 (while Terminal 1 waits for approval):
terraform plan
```

Expected lock error in Terminal 2 (IDs redacted, real run needed [TODO - needs your AWS account]):

```text
Error: Error acquiring the state lock
Error message: ConditionalCheckFailedException: The conditional request failed
Lock Info:
  ID:        <lock-id>
  Path:      terraweek-state-YOURNAME/dev/terraform.tfstate
  Operation: OperationTypePlan
  Who:       user@host
  Created:   2026-01-01 00:00:00 +0000 UTC
```

Locking is critical for teams because every teammate and CI job shares one state file; the DynamoDB conditional write guarantees only one writer at a time. If stuck with a stale lock and you are sure nothing is running:

```bash
terraform force-unlock <LOCK_ID>
```

### Task 4: Import an Existing Resource
Why: brownfield resources created in the console must be adopted without recreation. Add the block below to a new `import.tf` only when you reach this task - if you `apply` it before importing, Terraform creates the bucket itself and there is nothing left to adopt. Adapt the bucket name.

```hcl
resource "aws_s3_bucket" "imported" {
  bucket = "terraweek-import-test-YOURNAME"
}
```

```bash
# Create bucket out of band [TODO - needs your AWS account]:
aws s3api create-bucket \
  --bucket terraweek-import-test-YOURNAME \
  --region ap-south-1 \
  --create-bucket-configuration LocationConstraint=ap-south-1

terraform import aws_s3_bucket.imported terraweek-import-test-YOURNAME
terraform plan
# If "No changes": config matches reality.
# If diff (e.g. tags, acl): edit config to match, re-plan until clean.
terraform state list
```

`terraform import` only writes the binding into state; creating from scratch both calls the AWS API and writes state. Import never changes cloud objects, it only starts tracking them.

### Task 5: State Surgery -- mv and rm
Why: renames and decommissioning from Terraform control without destroying cloud objects.

```bash
terraform state list
terraform state mv aws_s3_bucket.imported aws_s3_bucket.logs_bucket
# Then rename the resource block in .tf from "imported" to "logs_bucket"
terraform plan
# Expected: No changes

terraform state rm aws_s3_bucket.logs_bucket
terraform plan
# Now plans "+ create" for the bucket: Terraform forgot it, but it still exists in AWS.

terraform import aws_s3_bucket.logs_bucket terraweek-import-test-YOURNAME
terraform plan
# Expected: No changes again
```

When to use each:

| Command | Effect on cloud | Effect on state | WHEN to use |
|---------|-----------------|-----------------|-------------|
| `state mv` | None | Renames address | Refactor address or move into/out of a module without recreation |
| `state rm` | None (object stays alive) | Forgets binding | Hand over to another stack/team; next `plan` proposes `+ create` unless block deleted |
| `import` | None (adopts existing) | Adds binding | Brownfield adoption of console-created objects |
| `force-unlock` | None | Clears DynamoDB lock row | Crashed operation's stale lock only, never a live run |
| `refresh` / `apply -refresh-only` | None | Updates state to match reality | Preview drift without changing infra |

WHY it matters: surgery commands separate the control plane (state) from the data plane (AWS). Knowing which touches real infra and which only edits the map prevents accidental deletion of production buckets.

```bash
terraform refresh
terraform apply -refresh-only
```

### Task 6: Simulate and Fix State Drift
Why: console/CLI edits cause config != reality; you must detect and choose reconcile vs accept.

```bash
terraform apply
# Then in AWS console change EC2 Name tag to "ManuallyChanged" [TODO - run on your machine]
terraform plan
# Example output (your values will differ):
# ~ tags.Name "terraweek-dev-server" -> "ManuallyChanged" [TODO - run on your machine]

terraform apply
# Option A: force reality back to config; tags restored.
terraform plan
# Expected: No changes. Your infrastructure matches the configuration.
```

Option B (accept drift) would be editing `.tf` tags to `"ManuallyChanged"` instead. Teams prevent drift by restricting console IAM to read-only, requiring all changes via CI `plan/apply`, enabling drift-detection jobs (`terraform plan -detailed-exitcode` nightly), and using `prevent_destroy` + alarms on critical resources.

## Commands Used

```bash
terraform apply
terraform show
terraform state list
terraform state show aws_instance.main
terraform state show aws_vpc.main
terraform init -migrate-state
terraform plan
terraform force-unlock <LOCK_ID>
terraform import aws_s3_bucket.imported terraweek-import-test-YOURNAME
terraform state mv aws_s3_bucket.imported aws_s3_bucket.logs_bucket
terraform state rm aws_s3_bucket.logs_bucket
terraform import aws_s3_bucket.logs_bucket terraweek-import-test-YOURNAME
terraform refresh
terraform apply -refresh-only
aws s3api create-bucket --bucket terraweek-state-YOURNAME --region ap-south-1
aws s3api put-bucket-versioning --bucket terraweek-state-YOURNAME --versioning-configuration Status=Enabled
aws s3 ls s3://terraweek-state-YOURNAME/dev/ --region ap-south-1
```

## Verification
- `terraform state list` shows Day 63 resources plus `aws_s3_bucket.imported` (later `logs_bucket`) after import [TODO - run on your machine].
- `aws s3 ls` shows `dev/terraform.tfstate` in the versioned bucket; local `terraform.tfstate` is a stub; `terraform plan` shows no changes after migration.
- Concurrent `plan` during `apply` returns `Error acquiring the state lock` with Lock Info block.
- `terraform state mv` followed by matching `.tf` rename yields `No changes`; `state rm` makes next `plan` propose `+ create` while the bucket still exists in S3 console.
- Manual tag change produces a `~ tags` diff in `plan`; after `apply` the tag is restored and final `plan` is clean.
- `terraform validate` and `terraform fmt -check` pass on `backend.tf` and, once added, `import.tf`.

## Key Learnings
- State (`terraform.tfstate` + `serial` + `lineage`) is the only mapping from addresses to real IDs; lose it and Terraform plans to recreate everything.
- Remote backends separate storage (S3, versioned + encrypted) from locking (DynamoDB `LockID` HASH key, pay-per-request).
- `init -migrate-state` copies local state to S3; always confirm the S3 object exists before deleting local backups.
- Locking only works on backends that support it; local backend has no cross-process lock suitable for teams.
- `import` tracks without creating; config must then be aligned until `plan` is clean (IDs, tags, and defaults matter).
- `state mv` renames/moves addresses safely; `state rm` forgets without destroying; both require matching `.tf` edits.
- Drift (`plan` diff with no code change) means out-of-band edits; reconcile with `apply` or accept by updating code, then lock down console access and run CI-only applies.

## Troubleshooting / Gotchas
- `BucketAlreadyExists / BucketAlreadyOwnedByYou`: S3 names are global. Fix: add unique suffix (`-YOURNAME-xxxx`); never reuse the example name verbatim [TODO - needs your AWS account].
- `ConditionalCheckFailedException` persisting after crash: stale DynamoDB lock. Fix: confirm no `apply` is running (`ps aux | grep terraform`), then `terraform force-unlock <ID>`; do not force-unlock a live run.
- `Failed to instantiate S3 backend: NoSuchBucket / AccessDenied`: bucket region/name typo or missing IAM (`s3:GetObject/PutObject`, `dynamodb:PutItem/GetItem/DeleteItem`). Fix: `aws s3 ls` the bucket, verify `region`, and attach the standard S3+Dynamo IAM policy.
- `Import: resource already managed`: address already in state. Fix: `terraform state list | grep aws_s3_bucket`, either `state rm` the old address or import to the correct address.
- `Plan after import always shows changes (tags/acl)`: S3 defaults differ from console. Fix: add `tags = {...}` to match, run `terraform show` vs console, iterate `plan` until clean; use `terraform apply -refresh-only` to sync read-only attrs first.
- `Drift on every plan (AMI, tags)`: external automation mutates fields. Fix: for lab use `apply` to reconcile; for prod either remove the external writer or use `lifecycle { ignore_changes = [tags] }` narrowly, never broadly.

## Screenshots

All 4 screenshots are embedded below; the files live in `images/`.

![S3 console showing versioned dev/terraform.tfstate in terraweek-state-YOURNAME](images/s3-state-object.png)
![Terminal 2 showing Error acquiring the state lock with Lock Info block](images/lock-error.png)
![terminal showing terraform import success plus terraform state list with the imported bucket](images/import-state-list.png)
![terminal showing terraform plan ~ tags diff after the manual ManuallyChanged edit](images/drift-plan.png)

What each image shows:

- `s3-state-object.png` — S3 console showing versioned `dev/terraform.tfstate` in `terraweek-state-YOURNAME`
- `lock-error.png` — Terminal 2 showing `Error acquiring the state lock` with Lock Info block
- `import-state-list.png` — terminal showing `terraform import` success plus `terraform state list` with the imported bucket
- `drift-plan.png` — terminal showing `terraform plan` `~ tags` diff after the manual `ManuallyChanged` edit

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
