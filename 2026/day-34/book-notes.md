## Day 34 — Docker Compose: Real-World Multi-Container Apps

**Task**

- Task 1: Build Your Own App Stack — `docker-compose.yml` for web app (Flask) + database (Postgres) + cache (Redis); simple Dockerfile for the app
- Task 2: depends_on & Healthchecks — `depends_on` so app starts after DB; healthcheck on DB; `condition: service_healthy` so app waits for readiness; test with down/up
- Task 3: Restart Policies — `restart: always` on DB, kill it, observe; try `on-failure`; write when to use each
- Task 4: Custom Dockerfiles in Compose — `build:` instead of pre-built image; code change; rebuild + restart in one command
- Task 5: Named Networks & Volumes — explicit networks, named volumes for DB data, labels on services
- Task 6: Scaling (Bonus) — `up --scale web=3`; note what happens/breaks and why port mapping blocks it

![stack up](images/01-stack-up.png)

*Figure 34.1 — stack up*

### Prerequisites: AWS EC2 + Docker Hub

#### Step 0.1 — Launch the EC2 instance

1. AWS Console → EC2 → **Launch instance**.
2. Name: `day-34-flask-stack`.
3. AMI: **Amazon Linux 2023** (free-tier eligible).
4. Instance type: `t3.micro` (or `t2.micro`).
5. Key pair: create/select one (e.g. `day34-key.pem`) and download it.
6. Security group inbound rules:
- SSH `22` from **My IP**
- Custom TCP `5000` from `0.0.0.0/0` (needed for the Flask page)
7. Launch, then copy the **public IPv4** address.

#### Step 0.2 — Connect over SSH

#### Step 0.3 — Install Docker Engine + Compose v2 plugin

Expected (your versions may differ):

#### Step 0.4 — Prepare Docker Hub

1. Create a free account at <https://hub.docker.com>.
2. Create a public repository named `flask-stack-web`.
3. On the EC2 host, log in (use an **access token** as the password if 2FA is enabled):

Expected:

### Solution

#### Task 1: Build Your Own App Stack

Goal: three services — `web` (Flask), `db` (Postgres 16), `cache` (Redis 7) — started with one command.

##### Step 1.1 — Create the project folders

##### Step 1.2 — Create `app/app.py`

This app connects to Postgres (runs `SELECT version()`) and Redis (increments a hit counter), with a retry loop for the first DB connection.

##### Step 1.3 — Create `app/requirements.txt`

##### Step 1.4 — Create `app/Dockerfile`

Layer-cache note: `requirements.txt` is copied and installed **before** `app.py`, so code edits don't reinstall dependencies.

##### Step 1.5 — Create the first `docker-compose.yml`

Start with the default network and a plain `depends_on`:

##### Step 1.6 — Validate the file

This renders the final YAML. If it fails here, fix it now — do not start containers on invalid config.

##### Step 1.7 — Start the stack

Expected:

The first start also builds `mrteddyb/flask-stack-web:1.0.0` from `app/Dockerfile`.

![curl hits](images/03-curl-hits.png)

*Figure 34.2 — curl hits*

##### Step 1.8 — Check status

Expected: all three services `Up`; `web` publishes `0.0.0.0:5000->5000/tcp`.

##### Step 1.9 — Hit the app

Expected (values will differ):

Also open `http://<ec2-public-ip>:5000` in a browser — security group must allow port 5000.

**WHY it matters for DevOps:** app + database + cache is the standard 3-tier web topology. Getting all three up with one command is the compose value proposition.

---

#### Task 2: depends_on & Healthchecks

Goal: `web` must wait until Postgres and Redis are actually **ready**, not just started.

##### Step 2.1 — Understand the race

Plain `depends_on` only orders **container start**. Postgres can still be initializing when Flask connects, which is why `wait_for_db()` exists. The proper fix is a healthcheck plus `condition: service_healthy`.

##### Step 2.2 — Keep secrets out of the file (optional but recommended)

The lab compose file below hardcodes the DB credentials so it runs as-is. In a real project, replace them with `${POSTGRES_DB}` / `${POSTGRES_USER}` / `${POSTGRES_PASSWORD}` and put the values in `flask-stack/.env`:

![healthy ps](images/02-healthy-ps.png)

*Figure 34.3 — healthy ps*

Do not commit `.env`:

##### Step 2.3 — Replace `docker-compose.yml` with the final version

##### Step 2.4 — Healthcheck anatomy

| Key | Meaning here |
|---|---|
| `test: ["CMD-SHELL", "pg_isready …"]` | command proving the DB accepts connections |
| `interval: 5s` | re-check every 5s |
| `timeout: 3s` | each probe must answer within 3s |
| `retries: 10` | 10 failures → `unhealthy` |
| `start_period: 20s` | grace window for Postgres init before failures count (Redis uses `10s`) |
| `condition: service_healthy` | block `web` start until `db`/`cache` are healthy |

##### Step 2.5 — Recreate the stack and watch the order

Expected (note `(healthy)` and that `web` starts only after both dependencies are healthy):

Watch it live if you want:

Press `Ctrl+C` to exit `watch`.

##### Step 2.6 — Inspect the health probe

Expected: JSON with `"Status": "healthy"` and several successful log entries.

##### Step 2.7 — Check the app is serving

With plain `depends_on`, `web` starts immediately and relies on `wait_for_db()` retries; with `service_healthy`, Compose holds `web` until `pg_isready` passes.

##### Step 2.8 — Prove the difference (optional)

1. Temporarily change `web.depends_on` back to the short list form (`- db`, `- cache`).
2. Run `docker compose down && docker compose up -d` and immediately `docker compose logs web` — you will see the retry loop waiting for the DB.
3. Restore the `condition: service_healthy` version and `docker compose up -d`.

**WHY it matters:** readiness gating removes the #1 compose flake (app crashes on first boot). Healthchecks are also what orchestrators (Swarm/K8s probes) use to decide restarts.

![restart kill](images/04-restart-kill.png)

*Figure 34.4 — restart kill*

---

#### Task 3: Restart Policies

Goal: see a killed database come back by itself, then compare policies.

##### Step 3.1 — Confirm the DB policy

The final compose file already has:

##### Step 3.2 — Kill the database container

Expected: the command prints the container name.

##### Step 3.3 — Wait a few seconds and check again

Expected: the DB container is back (`Up ... (healthy)`) without any manual `docker start`.

##### Step 3.4 — Contrast with `on-failure`

1. Change `web.restart` to `on-failure` in `docker-compose.yml`.
2. Apply and test:

3. Restore `restart: unless-stopped` on `web`.

##### Step 3.5 — Know when to use each policy

| Policy | Restarts on crash (non-zero)? | Restarts after clean stop (0)? | Restarts after daemon reboot? | Use when |
|---|---|---|---|---|
| `no` (default) | no | no | no | one-shot jobs, debugging |
| `on-failure` | yes | no | no | workers where exit 0 means "done" |
| `always` | yes | yes | yes | databases, must-run stateful services |
| `unless-stopped` | yes | no (if manually stopped) | yes (if it was running) | app tiers you stop deliberately but want back after reboot |

**WHY it matters:** restart policy is your cheapest self-healing. DBs get `always`; batch workers get `on-failure`; dev web tiers get `unless-stopped`.

---

#### Task 4: Custom Dockerfiles in Compose

Goal: rebuild from source after a code change, then publish the artifact to Docker Hub.

![docker hub push](images/07-dockerhub-push.png)

*Figure 34.5 — docker hub push*

##### Step 4.1 — Confirm `build:` is used

`build.context: ./app` + `build.dockerfile: Dockerfile` tell Compose to build from `flask-stack/app/Dockerfile` instead of pulling an image. The `image:` key tags that build under the Docker Hub repository.

##### Step 4.2 — Make a visible code change

##### Step 4.3 — Rebuild and restart with one command

Expected:

##### Step 4.4 — Verify the new code is live

Expected: the greeting now starts with `Hello from Day 34`.

##### Step 4.5 — Tag and push to Docker Hub

Use your own Hub username in place of `mrteddyb`:

Expected:

##### Step 4.6 — Verify the published image

Expected: `Status: Downloaded newer image for mrteddyb/flask-stack-web:1.0.0`.

You can also open `https://hub.docker.com/r/mrteddyb/flask-stack-web/tags` and confirm both tags exist.

##### Step 4.7 — Know the rebuild shortcuts

- `docker compose build web` — build only.
- `docker compose up -d --build` — build + recreate the service.
- `COPY requirements.txt` first (Task 1) keeps rebuilds fast — only the `COPY app.py` layer reruns.

**WHY it matters:** `build:` makes the workflow source-driven: edit → `up --build` → test → `push`. CI does the same with `docker build` + push, and other hosts/teammates then pull the exact artifact from Docker Hub.

---

#### Task 5: Named Networks & Volumes

Goal: isolate the backend, persist DB data, and label every service.

![labels filter](images/06-labels-filter.png)

*Figure 34.6 — labels filter*

##### Step 5.1 — Review the declarations

From the final compose file:

| Element | Attached to | Purpose |
|---|---|---|
| `frontend` | `web` only (+ host via `ports`) | browser → app ingress |
| `backend` | `web`, `db`, `cache` | private app↔DB↔cache traffic |
| `db_data` → `/var/lib/postgresql/data` | `db` | data survives `down`/`up` |
| labels `com.example.*` | all services | filterable organization |

##### Step 5.2 — Verify networks and volume exist

Expected:

##### Step 5.3 — Inspect network isolation

Expected: `backend` contains `flask-stack-web-1`, `flask-stack-db-1`, `flask-stack-cache-1`; `frontend` contains only `flask-stack-web-1`. `db` and `cache` are not reachable from the host except through `web`.

##### Step 5.4 — Verify labels

Expected: the first command lists all three services; the second lists only `flask-stack-db-1`.

##### Step 5.5 — Prove data survives `down` / `up`

Expected: `count = 1` — the named volume kept the data. `docker compose down -v` would delete it.

**WHY it matters:** explicit networks are network segmentation in miniature — the same isolation idea behind K8s NetworkPolicies and cloud security groups.

---

#### Task 6: Scaling (Bonus)

Goal: see exactly why fixed host ports block naive scaling.

##### Step 6.1 — Scale the web service to 3

Expected:

##### Step 6.2 — Confirm only one replica is running

Expected: only `flask-stack-web-1` is `Up`.

##### Step 6.3 — Understand the failure

- All replicas try to bind the same host port `5000` (`"5000:5000"`).
- A host port can be bound by exactly one process, so replicas 2–3 fail with `bind: address already in use` / `port is already allocated`.
- Internal DNS `web` already round-robins between replicas on the compose network — the problem is only the published port.

![scale fail](images/05-scale-fail.png)

*Figure 34.7 — scale fail*

##### Step 6.4 — Know the fixes

1. Put a reverse proxy/load balancer in front (Traefik/Nginx → service name `web`) and remove the host port from replicas.
2. Drop `ports` on replicas and use `expose`, then reach them through the proxy.
3. Let Docker assign ephemeral host ports (omit the host side), which is rarely useful without a proxy.

##### Step 6.5 — Return to one replica

**WHY it matters:** this failure teaches the load-balancer pattern — scaling stateless tiers requires a front door, not more port mappings.

---

### Verification

- `docker compose config` renders valid YAML (hardcoded values, or `${...}` substituted from `.env` if you use them) — run it
- `docker login` on the EC2 host prints `Login Succeeded`
- `docker compose up -d --build` tags the web image as `mrteddyb/flask-stack-web:1.0.0`; `docker push` succeeds and `docker pull` returns the same digest
- `docker compose up -d` then `docker compose ps`: `db`/`cache` show `(healthy)` before `web` starts
- `curl http://localhost:5000` (and `http://<ec2-public-ip>:5000`) returns `Hello World - DB: … | Redis hits: N`; refresh increments the counter
- `docker kill <db-container>` with `restart: always` → container reappears in `docker ps`
- `docker volume ls` shows `flask-stack_db_data`; data persists across `down`/`up`
- `docker ps --filter label=com.example.project=flask-stack` lists all three services
- `docker exec <db> psql … -c "\dt"` works after `down`/`up` (volume kept data)
- `docker compose up -d --scale web=3` → two replicas error on port bind; failure reason noted

### Key Learnings

- `depends_on` without condition waits for start only; `condition: service_healthy` waits for the healthcheck
- Healthchecks turn "process started" into "service ready" — apps should still retry first connections
- `restart: always` for must-run services; `on-failure` for exit-0-means-done; `unless-stopped` respects manual stops across reboots
- `build:` makes compose source-driven: edit code, `up --build`, done — with cache-friendly Dockerfile order
- `image:` next to `build:` makes Compose tag builds under your Docker Hub repo; `tag`/`push` publish and `pull` proves the artifact is portable
- Explicit `frontend`/`backend` networks isolate DB/cache; only the web tier publishes a port
- Named volumes decouple data lifetime; `down -v` is the only normal way to lose them
- Scaling published ports naively fails — one host port per process; front replicas with a proxy
- Labels make multi-stack hosts navigable via `--filter label=…`

### Troubleshooting / Gotchas

- `web` crashes `connection refused` despite `depends_on` — plain form used. Cause: start ≠ ready. Fix: healthcheck + `condition: service_healthy`, keep app retry loop
- `pg_isready` healthcheck never healthy — user/db mismatch. Cause: test string vars differ from `environment:`. Fix: `pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}` exactly matching env
- `docker compose config` prints `${POSTGRES_DB}` literally — `.env` missing or in the wrong directory. Cause: `.env` must sit next to `docker-compose.yml`. Fix: create `flask-stack/.env` and rerun
- Redis hits reset after restart — volume wiped. Cause: `down -v` or anonymous volume. Fix: named volume, avoid `-v`
- `.env` changes ignored — containers already created. Cause: read at `up` time only. Fix: `docker compose up -d` again / `--force-recreate`
- `--scale web=3` port conflicts — expected with fixed `ports:`. Cause: identical host mapping per replica. Fix: LB in front or remove per-replica published ports
- `docker push` denied — tag prefix ≠ Hub username. Cause: wrong repo namespace. Fix: `docker tag … <your-username>/flask-stack-web:1.0.0`
- `docker login` 401 with the correct password — 2FA enabled. Cause: password auth blocked. Fix: create a Hub access token and use it as the password
- `http://<ec2-public-ip>:5000` times out — security group missing an inbound rule. Cause: port 5000 not allowed. Fix: add Custom TCP 5000 from `0.0.0.0/0`
- `version: "3"` obsolete warning — old tutorial key. Cause: Compose v2. Fix: delete top-level `version:`
- `docker compose ps` shows `Exited` web — check `docker compose logs web` first; usually DB unreachable or missing env var
- Windows path/line-ending issues in `app.py` — CRLF or `:\` mounts. Cause: editing in Windows, running Linux containers. Fix: LF endings, work inside WSL2

**Code for this day:** [`flask-stack/app/Dockerfile`](code/flask-stack/app/Dockerfile), [`flask-stack/app/app.py`](code/flask-stack/app/app.py), [`flask-stack/app/requirements.txt`](code/flask-stack/app/requirements.txt), [`flask-stack/docker-compose.yml`](code/flask-stack/docker-compose.yml)


---


<a id="day-35-multi-stage-builds-docker-hub"></a>
