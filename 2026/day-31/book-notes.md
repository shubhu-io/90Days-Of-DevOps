## Day 31 — Dockerfile: Build Your Own Images

**Task**

- Task 1: Your First Dockerfile — create folder `my-first-image`, Dockerfile with `ubuntu` base, install `curl`, default command printing `"Hello from my custom image!"`; build and tag `my-ubuntu:v1`, run a container from it
- Task 2: Dockerfile Instructions — new Dockerfile using ALL of `FROM`, `RUN`, `COPY`, `WORKDIR`, `EXPOSE`, `CMD`; build and run it, understand each line
- Task 3: CMD vs ENTRYPOINT — image with `CMD ["echo", "hello"]` (run plain + with custom command); image with `ENTRYPOINT ["echo"]` (run plain + with args); write when to use CMD vs ENTRYPOINT
- Task 4: Simple Web App Image — small static `index.html`, Dockerfile from `nginx:alpine` copying it to Nginx web dir; build/tag `my-website:v1`, run with port mapping, open in browser
- Task 5: .dockerignore — create `.dockerignore` with `node_modules`, `.git`, `*.md`, `.env`; build and verify ignored files are excluded
- Task 6: Build Optimization — build, change one line, rebuild and observe cache; reorder so frequently changing lines come last; write why layer order matters

![my-ubuntu build, run and curl inside the container](images/task1-build-curl-inside.png)

*Figure 31.1 — my-ubuntu build, run and curl inside the container*

### Solution

#### Task 1: Your First Dockerfile

Create the folder `my-first-image/` (the EC2 run used `task-01-ubuntu/`) with this `Dockerfile`:

What each line does:

| Instruction | Meaning |
|---|---|
| `FROM ubuntu:22.04` | Base image — everything starts from here. Pinned tag `22.04` for reproducibility |
| `RUN apt-get ...` | Executes at **build time**, result saved as a layer. `rm -rf /var/lib/apt/lists/*` keeps the layer small |
| `CMD ["echo", ...]` | **Default command** at container start; replaced entirely if you pass another command to `docker run` |

Build and run:

Expected output (example — your values will differ):

Override check — CMD is replaceable. The run command is the host's `docker`, so `curl --version` has to be executed inside the container:

Push it to Docker Hub — the tag must start with your Hub username or the push is denied:

Expected output (example — your values will differ):

The screenshot shows the login and retag steps, then `docker rmi my-ubuntu:v1` leaving only `mrteddyb/my-ubuntu:v1`; the push itself was not captured.

![python-server build, run and curl](images/task2-python-server-curl.png)

*Figure 31.2 — python-server build, run and curl*

Verify portability: `docker rmi mrteddyb/my-ubuntu:v1 && docker pull mrteddyb/my-ubuntu:v1`.

**WHY it matters for DevOps:** every production image starts exactly like this — a pinned base, dependency install in one layer, and a default command. `docker build -t name:tag .` plus `docker run` is the deploy loop you will repeat hundreds of times.

#### Task 2: Dockerfile Instructions

Companion folder `task-02-python-server/` contains `app.py` + `Dockerfile`:

`app.py` (companion file):

The brief also lists `RUN` — it executes commands at build time and saves the result as a layer. This image needed nothing extra installed because `python:3.12-slim` already ships the interpreter, so the working Dockerfile has no `RUN` line. Task 6 shows `RUN` in action (installing `curl` + `python3`).

![cmd vs entrypoint](images/task3-cmd-vs-entrypoint.png)

*Figure 31.3 — cmd vs entrypoint*

Concept table:

| Instruction | When it runs | What it does here |
|---|---|---|
| `FROM` | build start | sets `python:3.12-slim` as layer 0 |
| `RUN` | build time | installs packages / runs setup commands (not needed for this base) |
| `WORKDIR /app` | build + runtime | creates `/app`, all later relative paths resolve here |
| `COPY app.py .` | build time | copies from **build context** (the `.` dir) into `/app/app.py` |
| `EXPOSE 8000` | documentation | declares the app listens on 8000 — does **not** publish it |
| `CMD` | container start | default process; `docker run <img> <other>` replaces it |

Build and run:

Expected output (example — your values will differ):

**WHY it matters:** `WORKDIR` + `COPY` + `EXPOSE` + `CMD` is the skeleton of every app Dockerfile. The single most common beginner bug is thinking `EXPOSE` publishes the port — only `-p host:container` does.

#### Task 3: CMD vs ENTRYPOINT

Companion folder `cmd-vs-entrypoint/` has `Dockerfile.cmd` and `Dockerfile.entrypoint`:

Run the experiment:

Result table:

| Image | `docker run <img>` | `docker run <img> <args>` | Rule |
|---|---|---|---|
| `CMD ["echo","hello"]` | `hello` | `echo goodbye` → `goodbye` | run args **replace** CMD |
| `ENTRYPOINT ["echo"]` | empty line | `hi` → `hi` | run args **append** to ENTRYPOINT |

![my-website build, run and curl](images/task4-my-website-run.png)

*Figure 31.4 — my-website build, run and curl*

`docker run cmd-demo goodbye` (without the `echo`) fails with `exec: "goodbye": executable file not found` — proof that the whole CMD is replaced.

Best practice — use both together:

Now `docker run img` → `hello`, `docker run img goodbye` → `goodbye`: ENTRYPOINT pins the program, CMD supplies default arguments.

When to use which:

| Use | Pattern |
|---|---|
| Default command user may fully replace (shell, debug) | `CMD` only |
| Fixed tool where extra args are input (`python app.py`, CLIs) | `ENTRYPOINT` + `CMD` defaults |
| Never | shell-form `ENTRYPOINT echo hi` (breaks signal handling) — prefer exec JSON form |

**WHY it matters:** production images almost always use the combined pattern (`ENTRYPOINT ["python","app.py"]` + `CMD ["--help"]`) so operators can pass flags without restating the binary.

![my-website rendered in the browser at 52.66.253.252:8080](images/task4-my-website-browser.png)

*Figure 31.5 — my-website rendered in the browser at 52.66.253.252:8080*

#### Task 4: Build a Simple Web App Image

Companion folder `my-website/` has `index.html` + `Dockerfile`:

Nginx serves static files from `/usr/share/nginx/html/` — that path is the only thing to memorize here.

Expected output (example — your values will differ):

| Item | Value |
|---|---|
| Image ID | `ffc5fd89322a` |
| Container ID | `7ac5129b0dca` |
| Host port → container port | `8080 → 80` |

Publish the site image to Docker Hub too:

**WHY it matters:** `COPY artifact → runtime base` is the entire static-site / frontend deploy model. The same two-line shape becomes `COPY dist/ …` for React or `COPY --from=builder …` in multi-stage builds (Day 35).

![ignore demo ls](images/task5-ignore-demo-ls.png)

*Figure 31.6 — ignore demo ls*

#### Task 5: .dockerignore

Companion folder `ignore-demo/` has `.dockerignore` + `Dockerfile`:

Verify:

The host folder holds `.dockerignore`, `.env`, `Dockerfile`, `app.txt`, `node_modules/` and `notes.md`; the container's `/app` shows only `.dockerignore`, `Dockerfile` and `app.txt`.

Also compare context size in build output — with big dirs ignored the `transferring context` line shrinks from MBs to KBs.

| Ignored entry | Why |
|---|---|
| `node_modules` | huge, rebuilt inside image anyway |
| `.git` | history bloat + leaks branches |
| `*.md` | docs not needed at runtime |
| `.env` | **secrets must never ship in the image** |

![cache rebuild](images/task6-cache-rebuild.png)

*Figure 31.7 — cache rebuild*

**WHY it matters:** `.dockerignore` is a security + speed control. Leaked `.env` files are one of the most common real-world image vulnerabilities.

#### Task 6: Build Optimization

Expected output (example — your values will differ):

Only layers **after** the changed file re-ran. Now the optimization rule — slow-changing first, volatile last:

Why layer order matters: Docker caches **layer by layer**; the first changed instruction invalidates the cache for **every instruction after it**. Putting `apt-get install` / `pip install` before `COPY app` means editing code does not reinstall packages — builds drop from minutes to seconds.

**WHY it matters:** in CI every second of `docker build` costs money and slows feedback. Cache-aware ordering is the cheapest pipeline speedup available.

![Day 31 screenshot](images/task1-dockerhub-login-tag.png)

*Figure 31.8 — Day 31 screenshot*

### Verification

- `cat /etc/os-release` shows Amazon Linux 2023 and `docker --version` confirms the Engine is installed and running
- `docker run --rm my-ubuntu:v1` prints `Hello from my custom image!` — run it and confirm
- `docker run --rm my-ubuntu:v1 curl --version` proves `curl` is installed inside the image
- `docker login -u mrteddyb` reports `Login Succeeded`; `docker push mrteddyb/my-ubuntu:v1` ends with `v1: digest: sha256:…` and the tag appears at `hub.docker.com/u/mrteddyb`
- `docker images` lists `my-ubuntu`/`mrteddyb/my-ubuntu`, `python-server`, `my-website`, `ignore-demo`, `cache-demo`, `cmd-demo`, `entrypoint-demo` and `combined-demo`
- `curl http://localhost:8000` returns the python `http.server` directory listing after Task 2 run
- `docker run --rm cmd-demo echo goodbye` prints `goodbye` (CMD replaced); `docker run --rm entrypoint-demo hi` prints `hi` (args appended)
- `curl http://localhost:8080` returns your `index.html` and a laptop browser at `http://<EC2-public-IP>:8080` renders it
- `docker run --rm ignore-demo ls -a /app` shows only `.dockerignore`, `Dockerfile` and `app.txt` — none of `node_modules`, `.git`, `*.md`, `.env`
- Second build after a one-line `app.py` change shows `CACHED` on early layers and finishes much faster

### Key Learnings

- A Dockerfile is a recipe: each instruction becomes a cached read-only layer stacked on the base image
- `CMD` is a replaceable default; `ENTRYPOINT` pins the executable and appends run args — combine them for flexible tools
- `WORKDIR` sets the directory for later instructions and the container; `COPY <host> <image>` only sees files inside the build context
- `EXPOSE` documents ports; only `-p host:container` actually publishes them to the host
- `.dockerignore` shrinks build context and keeps secrets (`.env`) and bloat (`node_modules`, `.git`) out of images
- Layer order is a build-speed lever: stable/expensive layers first, volatile source copies last
- `nginx:alpine` serves `/usr/share/nginx/html/` — the canonical static-site deploy target
- `docker tag <local> mrteddyb/<repo>:<tag>` + `docker push` is how an image leaves the EC2 host and becomes pullable anywhere — the Hub username prefix is mandatory
- Exec-form (`["echo","hello"]`) preserves signals; shell-form wraps in `/bin/sh -c` and breaks `Ctrl+C`/PID 1 handling

### Troubleshooting / Gotchas

- `COPY failed: file not found` — the source must be inside the build context (the `.` path). Cause: wrong `cd` or file in a parent dir. Fix: `cd` into the folder containing the Dockerfile first, or adjust context path
- `apt-get` fails mid-build with 404s — stale package lists in a cached layer. Cause: `apt-get update` and `install` split across RUNs. Fix: always combine in one `RUN apt-get update && apt-get install -y … && rm -rf /var/lib/apt/lists/*`
- Browser shows old page after rebuild — stale container still running the old image. Cause: forgot to recreate. Fix: `docker rm -f mysite && docker run -d --name mysite -p 8080:80 my-website:v1`
- `docker run entrypoint-demo` prints blank line — ENTRYPOINT with no default args. Cause: no CMD supplying defaults. Fix: add `CMD ["hello"]` alongside ENTRYPOINT
- Nothing reachable despite `EXPOSE 80` — EXPOSE publishes nothing. Cause: missing `-p`. Fix: `docker run -p 8080:80 …`
- `curl: (7) Failed to connect` from your laptop on EC2 — security group blocks 8080. Cause: no inbound rule. Fix: allow inbound TCP `8080` in the instance's security group, or tunnel with `ssh -L 8080:localhost:8080 ec2-user@<EC2-public-IP>`
- `docker push` denied / `unauthorized` — wrong tag prefix, not logged in, or 2FA password auth. Cause: tag does not start with your Hub username, or you used your password instead of an access token. Fix: `docker login` with a Hub access token, then retag as `mrteddyb/image:tag`
- Build context huge / slow upload — `.dockerignore` missing. Cause: `node_modules`/`.git` sent to daemon every build. Fix: add the four ignore entries and rebuild
- Linter warns image runs as root — default USER is root. Cause: no `USER` instruction. Fix (production): `RUN adduser -D appuser && USER appuser` (see Day 35)

**Code for this day:** [`cmd-vs-entrypoint/cmd/Dockerfile`](code/cmd-vs-entrypoint/cmd/Dockerfile), [`cmd-vs-entrypoint/entrypoint/Dockerfile`](code/cmd-vs-entrypoint/entrypoint/Dockerfile), [`ignore-demo/Dockerfile`](code/ignore-demo/Dockerfile), [`instructions-demo/Dockerfile`](code/instructions-demo/Dockerfile), [`instructions-demo/app.py`](code/instructions-demo/app.py), [`my-first-image/Dockerfile`](code/my-first-image/Dockerfile), [`my-website/Dockerfile`](code/my-website/Dockerfile), [`my-website/index.html`](code/my-website/index.html), [`task-02-python-server/Dockerfile`](code/task-02-python-server/Dockerfile), [`task-02-python-server/app.py`](code/task-02-python-server/app.py)


---


<a id="day-32-docker-volumes-networking"></a>
