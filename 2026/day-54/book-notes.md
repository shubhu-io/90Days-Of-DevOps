## Day 54 — Kubernetes ConfigMaps and Secrets

**Task**

- Task 1: Create `app-config` from literals (`APP_ENV`, `APP_DEBUG`, `APP_PORT`) and inspect it.
- Task 2: Create `nginx-config` from `default.conf` with a `/health` endpoint.
- Task 3: Consume both ConfigMaps in Pods (`envFrom` + volume mount) and hit `/health`.
- Task 4: Create the `db-credentials` Secret and decode its base64 values.
- Task 5: Consume the Secret as a single env var and as a mounted volume; confirm plaintext files.
- Task 6: Patch `live-config` and watch the volume-mounted value change with no restart (env vars stay stale).
- Task 7: Clean up every Pod, ConfigMap and Secret.

![Task 1: `describe` showing the three plaintext keys](images/01-app-config.png)

*Figure 54.1 — Task 1: `describe` showing the three plaintext keys*

### Solution

#### ConfigMaps vs Secrets, and env vars vs volumes

A **ConfigMap** stores non-sensitive key-value data or whole config files. A **Secret** stores the same shape of data for credentials, tokens and keys. Both live in the API server and are mounted into Pods at runtime, so the image stays the same while config changes.

| | ConfigMap | Secret |
|---|---|---|
| Intended content | Non-sensitive config (URLs, flags, `nginx.conf`) | Passwords, tokens, certs, API keys |
| Stored value | Plaintext in etcd | base64-encoded in etcd (encoding, not encryption) |
| `kubectl describe` | Shows the values | Shows only byte counts |
| Extra protections | — | RBAC separation, tmpfs on nodes, optional encryption at rest |

Two delivery methods, with a big behavioural difference:

| | Environment variables | Volume mount |
|---|---|---|
| Granularity | One key (`env`) or all keys (`envFrom`) | One file per key |
| Best for | Simple settings read once at startup | Full config files, certs, anything reloadable |
| Updates after edit | Never — frozen at container start | Yes, kubelet syncs the volume (~30-60s) |
| Requires restart | Yes | No (unless the app caches the file) |

#### Task 1: Create a ConfigMap from Literals

`--from-literal` is for small values typed on the command line.

Actual output:

`describe` prints the values in the clear, and `APP_PORT` is a **string** (`"8080"`) even though it looks numeric — ConfigMap data is always string-to-string. This is exactly why ConfigMaps must never hold credentials.

**Verify:** all three key-value pairs were visible, as plaintext, in both `describe` and `-o yaml`.

![Task 2: `default.conf` stored as one ConfigMap key](images/02-nginx-config.png)

*Figure 54.2 — Task 2: `default.conf` stored as one ConfigMap key*

#### Task 2: Create a ConfigMap from a File

Full config files go in with `--from-file`. The form `key=path` sets the key name, and that key becomes the filename inside the Pod. `default.conf` (in this folder) adds a `/health` endpoint to the stock nginx config:

Actual output:

The entire file sits under `data.default.conf` — one ConfigMap key can hold a whole config file, newlines included.

**Verify:** `-o yaml` showed the full `default.conf` contents under the `default.conf` key.

#### Task 3: Use ConfigMaps in a Pod

**Pod 1 — every key as an env var** with `envFrom` (`configmap-env-pod.yaml`):

Actual output:

**Pod 2 — the config file mounted into nginx** with a volume (`nginx-config-pod.yaml`):

![Task 3: `envFrom` injecting all keys](images/03-env-pod-logs.png)

*Figure 54.3 — Task 3: `envFrom` injecting all keys*

Actual output:

The mounted key appears as `/etc/nginx/conf.d/default.conf`, and nginx serves `healthy` from the new `/health` route — proof the mounted file, not an image-baked config, is in use. `nginx:1.25` already contains `curl` at `/usr/bin/curl`, so the in-pod test works without installing anything.

**Verify:** the env Pod logged all three `APP_*` variables, and `curl` inside the nginx Pod returned `healthy`.

#### Task 4: Create a Secret

`kubectl create secret generic` works like a ConfigMap, except the values end up base64-encoded.

Actual output:

The stored value `czNjdXJlUEBzc3cwcmQ=` decodes back to `s3cureP@ssw0rd`, and re-encoding the plaintext produces the same string — a clean round trip. Note `kubectl describe secret` would show only `DB_PASSWORD: 14 bytes`, not the value, so `-o yaml` is how you inspect (and decode) it.

base64 is **encoding**: anyone who can read the Secret can decode it in one command. The real protections are RBAC (who may `get` Secrets), tmpfs on the node (so it is not written to disk), and optional encryption-at-rest in etcd. For production, enable a KMS provider and never commit Secret manifests with real values.

**Verify:** the password decoded back to `s3cureP@ssw0rd` and `echo -n ... | base64` reproduced the stored value.

![Task 3: mounted config serving `/health`](images/04-health-endpoint.png)

*Figure 54.4 — Task 3: mounted config serving `/health`*

#### Task 5: Use Secrets in a Pod

One key as an env var (`secretKeyRef`), plus the whole Secret mounted as files (`secret-pod.yaml`):

Actual output:

Each Secret key became a file, and the file contents are **decoded plaintext** — base64 exists only in the API representation. This is why a compromised Pod means compromised credentials regardless of the encoding.

**Verify:** `DB_USER` was injected as an env var, both mounted files existed, and `cat` returned `admin` / `s3cureP@ssw0rd` (not base64).

#### Task 6: Update a ConfigMap and Observe Propagation

Environment variables are snapshotted at container start; volume-mounted ConfigMaps are re-synced by the kubelet. This task proves both halves.

`live-reader.yaml` mounts `live-config` and prints the file every 5 seconds:

![Task 4: base64 values and the decode round trip](images/05-secret-decode.png)

*Figure 54.5 — Task 4: base64 values and the decode round trip*

Watching the mounted file every 5 seconds after the patch:

The value flipped `hello` → `world` after about **62 seconds**, and the Pod never restarted (`restartCount=0`, `startTime` unchanged at `2026-11-26T16:06:29Z`). The path is atomic: kubelet writes a new timestamped directory and repoints the `..data` symlink, so a reader never sees a half-written file.

Now the env-var side. `app-config` was patched to `APP_ENV=staging` while `config-env-pod` was running:

The ConfigMap says `staging`; the Pod still says `production`. Environment variables are set once when the container starts — picking up a change requires recreating the Pod (or `kubectl rollout restart deployment/...`).

**Verify:** the volume-mounted value changed to `world` without a restart, while the env-var consumer stayed on the old value.

#### Task 7: Clean Up

Actual output:

Only the auto-created `kube-root-ca.crt` ConfigMap remains — every object created today is gone.

![Task 6: mounted value changing `hello` → `world` without a restart](images/06-live-update.png)

*Figure 54.6 — Task 6: mounted value changing `hello` → `world` without a restart*

**Verify:** no Pods, no `app-config`/`nginx-config`/`live-config`, and no `db-credentials` Secret were left in `default`.

### Verification

- [x] `kubectl describe configmap app-config` showed `APP_ENV=production`, `APP_DEBUG=false`, `APP_PORT=8080`, all plaintext.
- [x] `kubectl get configmap nginx-config -o yaml` contained the whole `default.conf` under the `default.conf` key.
- [x] `kubectl logs config-env-pod` printed `APP_DEBUG`, `APP_PORT`, `APP_ENV` (via `envFrom`).
- [x] `kubectl exec nginx-config-pod -- curl -s http://localhost/health` returned `healthy`.
- [x] `kubectl get secret db-credentials -o yaml` showed both values base64-encoded; decoding returned `s3cureP@ssw0rd`.
- [x] `secret-pod` got `DB_USER=admin` from `secretKeyRef` and plaintext files under `/etc/db-credentials`.
- [x] After patching `live-config`, the mounted value flipped to `world` in ~62s with `restartCount=0`.
- [x] `config-env-pod` stayed on `APP_ENV=production` after `app-config` was patched to `staging`.
- [x] Cleanup left no Pods, no app ConfigMaps and no `db-credentials` Secret in `default`.

### Key Learnings

- ConfigMaps hold non-sensitive config, Secrets hold credentials — both decouple configuration from the image so you never rebuild to change a value.
- `--from-literal` is for small CLI values; `--from-file=key=path` embeds a whole file, and the key becomes the mounted filename.
- ConfigMap/Secret data is always string-to-string (`APP_PORT` became `"8080"`); Secret values are base64 in the API, decoded when mounted or injected.
- base64 is encoding, not encryption: `-o yaml` + `base64 --decode` recovers the plaintext instantly. RBAC, tmpfs and encryption-at-rest provide the actual protection.
- `envFrom` injects every key; `env` + `valueFrom` (or `secretKeyRef`) injects one key. Env vars are frozen at container start.
- Volume mounts create one file per key and auto-update (~30-60s) through the `..data` symlink swap; `subPath` mounts do not update.
- Mounted Secret files are plaintext, so anything that can read the volume already has the credential.
- Any ConfigMap update changes `resourceVersion`; apps that read config in a loop may still cache it, so "mounted" does not automatically mean "reloaded".
- `kubectl rollout restart deployment/<name>` is the standard way to pick up env-var or `envFrom` changes.
- `kubectl describe secret` hides values (byte counts only) and `describe configmap` shows them — a quick reminder of which object is meant for secrets.

### Troubleshooting / Gotchas

- `CreateContainerConfigError` on Pod start — cause: the referenced ConfigMap/Secret (or one key in `secretKeyRef`) is missing or misspelled. Fix: `kubectl describe pod <name>` shows the exact missing object, then check `kubectl get cm,secret`.
- `/health` returns 404 — cause: the file mounted at the wrong path or nginx still serving the default config. Fix: verify `mountPath: /etc/nginx/conf.d` and the key is `default.conf` (`kubectl exec ... -- ls -l /etc/nginx/conf.d`), then `nginx -T` to dump the loaded config.
- `curl: not found` inside the Pod — cause: slim/alpine images often lack curl. On `nginx:1.25` it exists at `/usr/bin/curl`; otherwise use `wget -qO-`, or test from a throwaway busybox Pod.
- Mounted value never updates — cause: you changed an env-var consumer (needs Pod recreate), used `subPath`, or checked within the sync window. Fix: wait 30-60s and confirm with `kubectl get cm <name> -o yaml` that the edit landed.
- `kubectl patch` fails with a JSON parse error — cause: PowerShell/cmd quoting of `-p '{"data":...}'`. Fix: run it from bash, or escape the quotes for your shell.
- A key is missing from the env — cause: `envFrom` silently skips keys that are not valid env var names (for example `my.key`). Fix: use `env` + `valueFrom` for those, or rename the key.
- ConfigMap edit rejected with `field is immutable` — cause: the ConfigMap was created with `immutable: true`. Fix: delete and recreate it (that is the point of immutable objects).
- Secret still shows old value after `kubectl apply` — cause: `apply` with a manifest that lacks the key leaves existing data in place, or the Pod was not restarted. Fix: patch explicitly and recreate/restart the consumer.
- base64 decode output looks corrupted — cause: the value was encoded with a trailing newline (`echo` instead of `echo -n`). Fix: always encode with `echo -n`, and append `; echo` only for display.

**Code for this day:** [`configmap-env-pod.yaml`](code/configmap-env-pod.yaml), [`default.conf`](code/default.conf), [`live-reader.yaml`](code/live-reader.yaml), [`nginx-config-pod.yaml`](code/nginx-config-pod.yaml), [`secret-pod.yaml`](code/secret-pod.yaml)


---


<a id="day-55-persistent-volumes-pv-and-persistent-volume-claims-pvc"></a>
