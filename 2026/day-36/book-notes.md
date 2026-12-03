## Day 36 — Docker Project: Dockerize a Full Application

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1: Pick Your App — one real app (chosen: Flask notes API + Postgres); why this one
- Task 2: Write the Dockerfile — multi-stage-capable, non-root user, small base, `.dockerignore`; build + test locally
- Task 3: Add Docker Compose — app (built) + database, named volume, custom network, env via `.env`, DB healthcheck; `up` and verify
- Task 4: Ship It — tag, push to Docker Hub, share link, project `README.md` (what it does, how to run, env vars)
- Task 5: Test the Whole Flow — remove local images/containers, pull from Hub + compose only, fix until fresh works

![Build and slim image size](images/04-image-size.png)

*Figure 36.1 — Build and slim image size*

### Solution

#### Task 1: Pick Your App

Chose a small **Flask notes API + Postgres**. Why: real enough to exercise every requirement (env config, healthcheck gating, volume persistence, non-root user) while staying readable in one file. Alternatives (Express + Mongo, static site + API) would teach the same loop with more moving parts.

`notes-app/app.py` (matches companion file — Flask app creating a `notes` table, list/insert endpoints):

`notes-app/requirements.txt`:

API surface:

| Method + path | Purpose | Success code |
|---|---|---|
| `GET /` | health/message | 200 text |
| `GET /notes` | list all notes | 200 JSON array |
| `POST /notes` | `{"title":…, "body":…}` → create | 201 `{"id": N}` |

**WHY it matters for DevOps:** a stateless API + stateful DB is the archetype. Dockerizing it end-to-end (not a tutorial snippet) is the job skill being tested.

![compose up + ps](images/01-compose-up.png)

*Figure 36.2 — compose up + ps*

#### Task 2: Write the Dockerfile

`notes-app/Dockerfile` (matches companion file, commented):

`notes-app/.dockerignore` (matches companion file):

| Decision | Reason |
|---|---|
| `python:3.12-slim` over `alpine` | avoids compiling psycopg2 (needs gcc/libpq on alpine) |
| deps before source | pip layer cached across code edits |
| `USER app` | non-root at runtime; interview + scanner expectation |
| `.dockerignore` incl. `.env` | secrets never enter build context/image |

Build + test locally:

**WHY it matters:** base choice + layer order + non-root + ignore file is the complete "production Dockerfile" checklist in four lines.

#### Task 3: Add Docker Compose

`notes-app/docker-compose.yml` (matches companion file):

`notes-app/.env` (do NOT commit — add to `.gitignore`):

Checklist mapping (every README requirement → compose key):

| Requirement | Key in file |
|---|---|
| app built from Dockerfile | `app.build: .` |
| database | `db.image: postgres:16` |
| volume persistence | `pgdata:/var/lib/postgresql/data` |
| custom network | `networks: appnet` on both |
| env via `.env` | `${POSTGRES_*}` + `.env` file |
| DB healthcheck | `pg_isready` + `condition: service_healthy` |

Run + exercise:

Expected output (example — your values will differ):

Persistence check: `docker compose down && docker compose up -d`, then `GET /notes` still returns the note (volume `notes-app_pgdata`).

![POST + GET notes](images/02-notes-crud.png)

*Figure 36.3 — POST + GET notes*

**WHY it matters:** this file is deployable infrastructure — anyone with Docker runs your stack with one command. That portability is the Docker promise.

#### Task 4: Ship It

Docker Hub link: _pending_

Project README (`notes-app/README.md` in this folder) covers:

![note survives restart](images/03-persist-restart.png)

*Figure 36.4 — note survives restart*

- What the app does (notes CRUD API + Postgres)
- How to run: `cp .env.example .env && docker compose up -d --build`, then `curl` examples
- Env vars table (`POSTGRES_DB/USER/PASSWORD`, `DB_HOST`)

**WHY it matters:** an image without run docs is undeployable. Hub link + README turns "works on my machine" into "runnable by anyone".

#### Task 5: Test the Whole Flow

The fresh-machine simulation:

Point compose at the Hub image (temporarily replace `build: .` with `image:` or use an override), then:

![push to Docker Hub](images/05-hub-push.png)

*Figure 36.5 — push to Docker Hub*

Restore `build: .` afterwards so local development keeps working. If the fresh run fails, the usual culprits: missing `.env` (not committed by design — document it), wrong image tag, or `depends_on` without healthcheck racing the DB.

| Fresh-flow step | Proves |
|---|---|
| `rmi` everything | no hidden local dependency |
| pull from Hub | image is self-contained |
| `up` with compose only | compose file + `.env` docs are enough |

**WHY it matters:** this is the release acceptance test. If a stranger can't `pull` + `up` your stack, it isn't shipped.

### Verification

- `docker compose config` renders valid YAML with `.env` values substituted — run it
- `docker compose up -d --build` brings app + db up; `db` shows `(healthy)` before app starts
- `curl http://localhost:5000/` returns the running message
- `POST /notes` returns 201 with `{"id": N}`; `GET /notes` lists it — run both curls
- After `down` + `up`, the note persists (volume `notes-app_pgdata`) — verify with `GET /notes`
- `docker images` shows the app image at slim-size (~150–180 MB, not ~1 GB) — record yours
- `docker exec <app> id` prints non-root `app` user — run and confirm
- Hub push visible at your repo link; fresh `rmi` → `pull` → `compose up` serves traffic

![fresh pull and up](images/06-fresh-pull.png)

*Figure 36.6 — fresh pull and up*

### Key Learnings

- Dockerizing a real app forces the four decisions: base image, layer caching, non-root user, env-based config
- `depends_on: service_healthy` + `pg_isready` removes the first-boot connection race
- Named volumes + custom networks make the stack portable across machines
- `.env` stays out of git AND out of the image (via `.dockerignore`); `config` verifies substitution
- Slim beats alpine here — musl vs glibc decides whether binary wheels "just work"
- Fresh pull + `up` is the only honest "done" signal for a Dockerized project
- Project README (purpose, run steps, env table) is part of shipping, not extra credit
- Pin image tags (`:1.0.0`) for deploys; `latest` is for experiments

### Troubleshooting / Gotchas

- App `connection refused` on boot — DB not ready yet. Cause: missing/plain `depends_on`. Fix: healthcheck + `condition: service_healthy`, keep app-level retries
- `psycopg2` build fails on alpine — needs `gcc`/`libpq-dev`. Cause: musl + source build. Fix: use `python:3.12-slim` (glibc wheels) as here
- Push `denied: requested access` — tag prefix ≠ Hub username. Cause: wrong repo name. Fix: `docker tag … <your-username>/notes-app:1.0.0`
- `.env` baked into image / committed — secret leak. Cause: copied context or `git add .`. Fix: `.dockerignore` + `.gitignore` both list `.env`
- Data vanishes after restart — `down -v` used or anonymous volume. Cause: volume deleted. Fix: plain `down`; check `docker volume ls`
- Fresh `up` fails but local `build` worked — `.env` missing on "fresh" machine. Cause: `.env` gitignored (correctly) but undocumented. Fix: ship `.env.example` + README instructions
- Port `5000` clash (macOS AirPlay / other app) — bind fails. Cause: host port taken. Fix: map `"5001:5000"` and document it
- `init_db()` races Postgres even with healthcheck — edge timing. Cause: check passed, then connection blip. Fix: retry loop around `init_db` like Day 34's `wait_for_db`

**Code for this day:** [`notes-app/Dockerfile`](code/notes-app/Dockerfile), [`notes-app/app.py`](code/notes-app/app.py), [`notes-app/docker-compose.yml`](code/notes-app/docker-compose.yml), [`notes-app/requirements.txt`](code/notes-app/requirements.txt)


---


<a id="day-37-docker-revision-cheat-sheet"></a>
