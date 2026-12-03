## Day 33 — Docker Compose: Multi-Container Basics

**Task**

- Task 1: Install & Verify — check Docker Compose availability and version
- Task 2: First Compose File — folder `compose-basics`, `docker-compose.yml` running single Nginx with port mapping; `up`, browser check, `down`
- Task 3: Two-Container Setup — WordPress + MySQL compose stack: shared network (automatic), named volume for MySQL, WordPress connecting via service name; setup in browser; `down`/`up` persistence check
- Task 4: Compose Commands — detached start, ps, logs (all + specific service), stop without removing, down (remove), rebuild after change
- Task 5: Environment Variables — inline vars in compose file, `.env` file referenced vars, verify pickup

![compose version](images/01-compose-version.png)

*Figure 33.1 — compose version*

### Setup on Amazon Linux

On Amazon Linux 2 use `sudo amazon-linux-extras install docker` instead of `dnf`.

### Solution

#### Task 1: Install & Verify

Expected output (example — your values will differ):

Notes: Compose v2 is `docker compose` (space, plugin) not the old `docker-compose` (hyphen, Python). No `version:` top key needed — Compose v2 ignores it with a warning. On Amazon Linux install the Compose v2 plugin binary as shown above (or `docker-compose-plugin` if your repo provides it).

**WHY it matters:** every later day (`flask-stack`, `notes-app`, CI pipelines) assumes `docker compose` works. Verifying now avoids debugging YAML that was actually a missing plugin.

#### Task 2: Your First Compose File

Companion folder `compose-basics/docker-compose.yml`:

Run the lifecycle:

Expected output (example — your values will differ):

What Compose did automatically: created network `compose-basics_default`, one container `compose-basics-web-1`, attached it, published `8080:80`. `down` removed containers + network but there were no volumes to worry about.

![nginx compose up and browser check](images/02-nginx-compose-up.png)

*Figure 33.2 — nginx compose up and browser check*

**WHY it matters:** one YAML file replaced `docker network create` + `docker run -p …`. That substitution scales: 2 services or 12, the command stays `docker compose up -d`.

#### Task 3: Two-Container Setup

Companion folder `wordpress/docker-compose.yml`:

Concept table:

| Compose feature | What it does here |
|---|---|
| default network | both services join `wordpress_default`; `db` resolves via embedded DNS |
| `db_data` volume | MySQL datadir persists across `down`/`up` |
| `WORDPRESS_DB_HOST: db` | app config uses **service name**, never an IP |
| `depends_on: [db]` | start order only — WordPress may still retry while MySQL initializes |

![wordpress setup wizard](images/03-wordpress-wizard.png)

*Figure 33.3 — wordpress setup wizard*

Run it:

Expected output (example — your values will differ):

Persistence proof: after `down` (without `-v`) + `up`, the wizard does not reappear because `db_data` survived. `down -v` would wipe it — the destructive variant.

**WHY it matters:** this is the canonical stateful compose pattern — app + database, DNS by service name, data on a named volume. Days 34/36 reuse it with Flask/Postgres.

#### Task 4: Compose Commands

Command cheat table:

| Command | Containers | Network | Volumes |
|---|---|---|---|
| `stop` / `start` | stopped/restarted | kept | kept |
| `down` | removed | removed | **kept** |
| `down -v` | removed | removed | **removed** |
| `up --build` | rebuilt + restarted | kept/created | kept |

![configured wordpress site after down and up](images/04-wordpress-persist.png)

*Figure 33.4 — configured wordpress site after down and up*

**WHY it matters:** knowing `stop` vs `down` vs `down -v` prevents the classic "where did my database go" incident. `config` is the fastest YAML debugger.

#### Task 5: Environment Variables

Inline vars (values baked in the YAML):

`.env` file next to compose (companion `wordpress/.env` holds the real secrets — never commit it):

Referenced from compose:

Verify pickup:

| Mechanism | Scope | Committed? |
|---|---|---|
| `environment:` in YAML | inside container | yes (don't put secrets here) |
| `.env` + `${VAR}` | substitution into YAML | **no — add to `.gitignore`** |
| `env_file:` | bulk-load file into container | no if it holds secrets |

![compose ps and logs](images/05-compose-ps-logs.png)

*Figure 33.5 — compose ps and logs*

**WHY it matters:** secrets handling separates juniors from production engineers. `.env` + `.gitignore` + `config` verification is the workflow every pipeline and K8s manifest builds on.

### Verification

- `docker compose version` prints `v2.x.x` — run it and record the version
- `docker compose config` in `compose-basics/` renders without errors
- Nginx welcome page loads at `http://<ec2-public-ip>:8080` (security group allows 8080); after `down`, `docker compose ps` is empty
- WordPress wizard completes at `http://<ec2-public-ip>:8081`; after `down` + `up` the configured site (not wizard) loads
- `docker volume ls` shows `wordpress_db_data` — run and confirm
- `docker compose ps`, `logs -f`, `logs -f wordpress`, `stop`, `start`, `down`, `up -d --build` each run without error
- `docker compose config` shows `.env` values substituted (port `8081`, passwords)
- `docker compose exec db env | grep MYSQL` and `... wordpress env | grep WORDPRESS` show expected vars
- `.env` is listed in `.gitignore` — run `nano .gitignore`

![env substituted in compose config](images/06-env-config.png)

*Figure 33.6 — env substituted in compose config*

### Key Learnings

- Compose replaces manual `network create` + `volume create` + N×`docker run` with one YAML + one command
- All services auto-join a default network; service names are DNS names
- `depends_on` orders startup only — apps must tolerate slow dependencies (retry logic)
- Named top-level volumes survive `down`/`up`; only `down -v` deletes them
- `.env` feeds `${VAR}` substitution in YAML; `environment:` sets vars inside containers — different mechanisms
- Never commit `.env` — secrets stay local, `config` proves substitution without leaking
- `docker compose config` is the fastest YAML + env debugger
- `stop` keeps everything, `down` removes containers/network, `down -v` also wipes data

### Troubleshooting / Gotchas

- `version: "3"` obsolete warning — Compose v2 ignores the top-level `version` key. Cause: copied old tutorial. Fix: delete the `version:` line
- WordPress `Error establishing a database connection` right after `up` — MySQL still initializing. Cause: `depends_on` isn't readiness. Fix: wait 20–30s, `docker compose logs db`, refresh browser
- Data "lost" after `down`/`up` — actually used `down -v`. Cause: `-v` deletes volumes. Fix: plain `down` to keep data; restore from backup if wiped
- `bind: address already in use` on `up` — host port taken. Cause: another stack/service on 8080/8081. Fix: `docker ps`, change host port, or stop the conflict
- `.env` edits ignored — containers already created with old values. Cause: Compose reads `.env` at `up` time only. Fix: `docker compose up -d` again (or `--force-recreate`)
- `WORDPRESS_DB_HOST` typo (`mysql` vs `db`) — DNS failure. Cause: must match the service key exactly. Fix: `WORDPRESS_DB_HOST: db`
- Old `docker-compose` (hyphen) `command not found` — v1 not installed. Cause: following pre-2023 guides. Fix: use `docker compose` (space) — the v2 plugin
- MySQL container exits immediately — bad permissions/SELinux on a bind-mounted datadir. Cause: mounting a host directory (or Windows path under WSL) into `/var/lib/mysql`. Fix: use a named volume (as in this stack), not a bind mount, for DB data

**Code for this day:** [`compose-basics/docker-compose.yml`](code/compose-basics/docker-compose.yml), [`wordpress/docker-compose.yml`](code/wordpress/docker-compose.yml)


---


<a id="day-34-docker-compose-real-world-multi-container-apps"></a>
