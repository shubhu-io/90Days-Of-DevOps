## Day 30 — Docker Images & Container Lifecycle

**Task**

- Task 1 — Docker Images: pull `nginx`, `ubuntu`, `alpine`; list + compare sizes; why `alpine` is smaller; `docker inspect` an image; `docker rmi` one image
- Task 2 — Image Layers: `docker image history nginx`; what layers are, why 0B layers exist, why Docker uses layers
- Task 3 — Container Lifecycle: create → start → pause → unpause → stop → restart → kill → remove one container; `docker ps -a` state after each step
- Task 4 — Working with Running Containers: detached Nginx, `logs` + `logs -f`, `exec` in + one-off command, `docker inspect` (IP, ports, mounts)
- Task 5 — Cleanup: stop all in one command, remove all stopped in one command, prune unused images, `docker system df` disk check

![docker images showing nginx, ubuntu, alpine, and the Day 29 hello-world image](images/docker-images.png)

*Figure 30.1 — docker images showing nginx, ubuntu, alpine, and the Day 29 hello-world image*

### Solution

#### Task 1: Docker Images

WHY it matters for DevOps: image size = pull time = deploy speed + registry cost. Choosing `alpine`/slim variants on purpose (and knowing the musl trade-off) is a deploy-speed decision.

Observed output (sizes are Docker Desktop 29.9.2, linux/amd64):

| Image | Why this size |
|-------|---------------|
| `alpine` ~13 MB | musl libc + BusyBox minimal userspace — fewest packages, fastest pulls |
| `ubuntu` ~163 MB | Full glibc + Debian-style userland (bash, coreutils) — compatible default |
| `nginx` ~243 MB | Debian/Ubuntu base + Nginx + configs + default content (slim/alpine variants ~50 MB) |

Ubuntu vs Alpine: Alpine swaps glibc for musl and GNU tools for BusyBox — tiny and fast, but some prebuilt binaries (glibc-linked) misbehave. Prefer Alpine for Go/static/Rust/Python-slim-style builds you control; prefer Debian/Ubuntu-based for broad compatibility.

Inspect then remove:

What `docker inspect` reveals: repo tags, architecture/OS, env vars, `ExposedPorts`, `Entrypoint`/`Cmd`, `WorkingDir`, layer digests (`RootFS.Layers`), and size metadata.

![docker image history with sized build steps and 0B metadata layers](images/image-history.png)

*Figure 30.2 — docker image history with sized build steps and 0B metadata layers*

#### Task 2: Image Layers

Expected output (example — your values will differ):

What layers are: each Dockerfile instruction (`FROM`, `RUN`, `COPY`, `ADD`) produces a read-only filesystem diff stacked via overlayfs; a running container adds one thin writable layer on top. Metadata-only instructions (`ENV`, `EXPOSE`, `CMD`, `LABEL`) create `0B` layers — they change config, not files. Sized layers come from `RUN`/`COPY`/`ADD` that write files.

Why Docker uses layers:

- **Cache**: rebuilds re-run only changed instructions and below — unchanged top layers reuse cache.
- **Sharing**: two images from the same base store that base once on disk and pull it once.
- **Speed**: pushes/pulls transfer only missing layer blobs (content-addressed digests).

#### Task 3: Container Lifecycle

WHY it matters for DevOps: `stop` (graceful) vs `kill` (immediate) decides whether connections drain or drop. `pause` freezes without killing — handy for consistent filesystem snapshots.

State map observed via `docker ps -a` after each step:

| Step | `STATUS` shows |
|------|----------------|
| `create` | `Created` |
| `start` | `Up X seconds` |
| `pause` | `Up X seconds (Paused)` |
| `unpause` | `Up X seconds` again |
| `stop` | `Exited (0)` |
| `restart` | `Up X seconds` (new uptime) |
| `kill` | `Exited (137)` |
| `rm` | Row disappears |

![docker ps -a STATUS after each lifecycle step: Created, Up, Paused, Exited, 137, gone](images/lifecycle-states.png)

*Figure 30.3 — docker ps -a STATUS after each lifecycle step: Created, Up, Paused, Exited, 137, gone*

#### Task 4: Working with Running Containers

Inspect reveals: internal bridge IP (e.g. `172.17.0.2`), host→container port table (`80/tcp → 0.0.0.0:8080`), and volume mounts (empty unless `-v` used). Prefer the `-f` template over raw JSON grep — stable across daemon versions.

| Signal | Command | Behavior |
|--------|---------|----------|
| Graceful | `docker stop` | SIGTERM → app drains → SIGKILL after grace (`-t`) |
| Immediate | `docker kill` | SIGKILL now — connections drop, exit 137 |
| Freeze | `docker pause` / `unpause` | SIGSTOP/SIGCONT all processes — no shutdown |

#### Task 5: Cleanup

Observed numbers from this machine (build cache belongs to other projects):

Safe order: `stop` → `rm containers` → `prune images` → `df` to confirm. Never `prune --volumes` on a dev box with databases you care about unless backups exist.

![docker inspect reporting bridge IP 172.17.0.2, host-to-container port map, and empty mounts](images/inspect-ip.png)

*Figure 30.4 — docker inspect reporting bridge IP 172.17.0.2, host-to-container port map, and empty mounts*

##### Deep dive: layer-cache demo + prune safety matrix

| Prune command | Removes | Safe when |
|---------------|---------|-----------|
| `docker container prune` | All stopped containers | No stopped container holds needed logs/files |
| `docker image prune` | Dangling images only (<none> tags) | Almost always safe |
| `docker image prune -a` | All images unused by a container | You can re-pull (bandwidth/time OK) |
| `docker system prune` | Stopped containers + unused nets + dangling images | Dev box tidy-up, nothing precious stopped |
| `docker system prune -a --volumes` | Above + ALL unused volumes (DB data!) | Backups verified, or throwaway env |

WHY it matters for DevOps: CI runners fill disks with layers — scheduled `prune` (minus `--volumes` on stateful hosts) is the standard disk-hygiene cron job.

##### Size-vs-compat chooser + inspect template library

| Workload | Pick | Why |
|----------|------|-----|
| Static Go/Rust binary | `alpine` / `scratch` | Smallest pull, fastest cold start |
| Python/Node app you control | `-slim` variant | Balanced size + glibc compat |
| Legacy/unknown binaries | Full `ubuntu`/`debian` base | Fewest musl surprises |

WHY it matters for DevOps: pinning `nginx:1.27-alpine` (not `latest`) plus knowing entrypoint/cmd makes rollbacks deterministic and `docker run <img> <override-cmd>` debugging predictable.

![docker system df before and after removing the nginx and ubuntu images](images/system-df.png)

*Figure 30.5 — docker system df before and after removing the nginx and ubuntu images*

### Verification

- `docker images` lists `nginx` + `ubuntu` with plausible sizes; `alpine` removed via `rmi`
- `docker inspect nginx` output reviewed (env, exposed ports, entrypoint, layer digests)
- `docker image history nginx` pasted with `0B` metadata layers annotated
- Full lifecycle practiced in order; `docker ps -a` STATUS noted per step (Created → Up → Paused → Up → Exited → Up → Exited 137 → gone)
- `docker logs -f web` streams new lines when `curl localhost:8080` runs
- `docker exec` used interactively AND one-off (`nginx -T` / `ls`)
- `docker inspect -f` prints IP (e.g. `172.17.0.2`), port binding `80→8080`, mounts
- Cleanup done: `docker ps -a` empty, `docker system df` shows reclaimed space

### Key Learnings

- Image = immutable stacked read-only layers; container = image + thin writable layer + process.
- `0B` history rows are config-only instructions; sized rows wrote files.
- Layers give cache reuse + cross-image sharing + incremental pulls.
- Alpine trades size for musl/BusyBox — faster deploys, narrower compatibility.
- Lifecycle states (Created/Up/Paused/Exited) are always visible in `ps -a`.
- `stop` drains gracefully; `kill` drops immediately (exit 137) — prefer `stop`.
- `inspect -f` templates beat raw JSON grep for IP/ports/mounts.
- Secrets baked into layers persist even if deleted in a later layer — never `COPY` secrets.

### Troubleshooting / Gotchas

- `docker rm` says "container is running — stop it first" — cause: rm needs stopped state; fix: `docker stop <n> && docker rm <n>` or `docker rm -f <n>`.
- `docker stop $(docker ps -q)` errors with no containers — cause: empty substitution; fix: `docker ps -q | xargs -r docker stop` (`-r` skips empty).
- `docker logs` shows nothing for Nginx — cause: no requests yet; fix: `curl localhost:8080` first, then `docker logs --tail 20 web`.
- `docker exec -it web bash` fails — cause: slim/alpine images lack bash; fix: `docker exec -it web sh`.
- `docker image prune -a` wants to delete too much — cause: it targets ALL unused images; fix: review list first, drop `-a` for dangling-only, re-pull costs time.
- `docker system prune --volumes` wiped DB data — cause: volumes hold state; fix: prevention — never `--volumes` without backups; volumes survive container removal by design.
- HISTORY shows a secret (password in `RUN`/`ENV`) — cause: baked into a layer; fix: rotate the secret now; rebuild with `--secret`/`--build-arg` patterns that don't persist, not plain `ENV`.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-31-dockerfile-build-your-own-images"></a>
