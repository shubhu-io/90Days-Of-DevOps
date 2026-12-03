## Day 32 — Docker Volumes & Networking

> **Draft.** 1 value(s) in this day's source notes are still marked pending. The concept and evidence below are otherwise complete.

**Task**

- Task 1: The Problem — run a Postgres/MySQL container, create data, stop + remove it, run a new one; check if data survived and write why
- Task 2: Named Volumes — create a named volume, run DB attached to it, add data, stop/remove, run a new container with the same volume; verify with `docker volume ls` / `inspect`
- Task 3: Bind Mounts — host folder with `index.html`, Nginx container with bind mount to web dir, edit host file, refresh browser; write named volume vs bind mount difference
- Task 4: Networking Basics — list networks, inspect `bridge`, run two containers on default bridge, ping by name vs by IP
- Task 5: Custom Networks — create `my-app-net`, run two containers on it, ping by name; write why custom networking allows names
- Task 6: Put It Together — custom network + database with volume + app container on same network reaching DB by name

![data lost after removing the container](images/01-ephemeral-data-loss.png)

*Figure 32.1 — data lost after removing the container*

### Setup on Amazon Linux

### Solution

#### Task 1: The Problem

Expected output (example — your values will differ):

| Item | Value |
|---|---|
| Container IDs `pg1`/`pg2` | `a1b2…` / `c3d4…` _pending_ |
| Data after recreate | lost |

Why: the container's writable layer is deleted with the container (`docker rm`). Data written to the container filesystem (here `/var/lib/postgresql/data`) dies with it. Only mounts (volumes/bind) live outside that layer.

**WHY it matters for DevOps:** no database, upload directory, or stateful workload can run in production without externalized storage. This experiment is the reason volumes exist.

#### Task 2: Named Volumes

Expected output (example — your values will differ):

The volume is a Docker-managed directory independent of any container; mounting it at the DB's data path carries data across replacements.

![data survived after recreating the container with the same volume](images/02-volume-persist.png)

*Figure 32.2 — data survived after recreating the container with the same volume*

Volume lifecycle table:

| Command | Effect |
|---|---|
| `docker volume create pgdata` | allocates managed storage |
| `-v pgdata:/var/lib/postgresql/data` | mounts it over the DB data dir |
| `docker stop/rm` container | volume **kept** |
| `docker volume rm pgdata` | deletes data permanently |

**WHY it matters:** named volumes are the production answer for databases — portable (`docker volume` backups), decoupled from container lifetime, driver-pluggable (cloud disks).

#### Task 3: Bind Mounts

Expected output (example — your values will differ):

Named volume vs bind mount:

| Aspect | Named volume | Bind mount |
|---|---|---|
| Managed by | Docker (`docker volume …`) | you (any host path) |
| Host path | opaque (`/var/lib/docker/volumes/…`) | explicit (`~/site`) |
| Best for | databases, persistent state | live dev code/config editing |
| Portability | high (driver/backups) | low (path must exist on host) |
| Live edit from host | awkward | instant (as shown) |

![bind mount live edit from host file](images/03-bind-mount-edit.png)

*Figure 32.3 — bind mount live edit from host file*

Note: bind-mounting over `/usr/share/nginx/html` hides the image's default files — expected; ensure your folder has `index.html`.

**WHY it matters:** bind mounts power the inner dev loop (edit locally, see instantly); named volumes power production persistence. Compose uses both (`volumes:` + `.:/app` style mounts).

#### Task 4: Docker Networking Basics

Expected output (example — your values will differ):

| Ping target | Default bridge result |
|---|---|
| by container **name** | fails (no embedded DNS) |
| by container **IP** | works |

**WHY it matters:** hardcoded IPs break on every restart (IPs are ephemeral DHCP). Name-based addressing is the prerequisite for service discovery — which Task 5 provides.

![default bridge ping by name fails, by IP works](images/04-bridge-ping.png)

*Figure 32.4 — default bridge ping by name fails, by IP works*

#### Task 5: Custom Networks

Expected output (example — your values will differ):

Why custom networking allows names but default bridge doesn't: user-defined bridge networks get Docker's **embedded DNS server** (127.0.0.11 inside each container) mapping container name → IP. The legacy default `bridge` predates this feature and gets no DNS — a deliberate backwards-compatibility freeze.

**WHY it matters:** Compose creates a custom network per project automatically — that is why `WORDPRESS_DB_HOST: db` (a service name) just works in Day 33.

#### Task 6: Put It Together

Expected output (example — your values will differ):

Optional port-level check (needs a client; `nc` exists in alpine only after `apk add` on some builds):

![custom network ping by container name](images/05-custom-net-ping.png)

*Figure 32.5 — custom network ping by container name*

Cleanup:

Architecture recap: `app --(name DNS on appnet)--> db --(volume mysqldata)--> persistent storage`. This exact trio (network + volume + service-name addressing) is what every Compose file automates.

**WHY it matters:** this is the smallest production-like topology — stateless app tier talking to a stateful tier over a private network with durable storage. Everything from Day 33 onward is this pattern with YAML.

### Verification

- `docker exec pg2 psql -U postgres -c "\dt"` shows no relations — data lost without a volume; run and confirm
- `docker exec pg4 psql -U postgres -c "SELECT * FROM demo;"` returns row `1` — volume persisted; run and confirm
- `docker volume ls` lists `pgdata`; `docker volume inspect pgdata` shows `Mountpoint` — run both
- Editing host `~/site/index.html` changes `curl http://localhost:8080` output with no restart — try v1 → v2
- Default bridge: `docker exec c1 ping -c2 c2` fails, ping by inspected IP succeeds — run both
- Custom net: `docker exec a1 ping -c2 a2` succeeds and `getent hosts a2` returns an IP — run both
- Task 6: `docker exec app getent hosts db` resolves and `ping db` succeeds — run and confirm
- Cleanup done: `docker ps -a`, `docker volume ls`, `docker network ls` show no leftover test objects

![app container reaching the database by name on a custom network](images/06-app-to-db.png)

*Figure 32.6 — app container reaching the database by name on a custom network*

### Key Learnings

- Containers are ephemeral: the writable layer dies with `docker rm`; only mounts survive
- Named volumes decouple data lifetime from container lifetime — the database story
- Bind mounts map an exact host path — the live-edit development story
- Default `bridge` has no DNS: IP works, names don't
- User-defined networks embed DNS: container names resolve automatically
- Never hardcode container IPs — always address by container/service name on a custom network
- Compose automates this trio: default custom network + named volumes + service-name DNS
- `down -v` / `volume rm` is the only normal path to data loss — treat the flag with respect

### Troubleshooting / Gotchas

- `docker: Error response ... volume is in use` on `volume rm` — a container (even stopped) still references it. Cause: forgot `docker rm`. Fix: `docker rm -f <container>` first, then `docker volume rm`
- `permission denied` writing to a bind mount — host UID vs container UID mismatch on Linux. Cause: container user cannot write host-owned files. Fix: `chown` host dir or run with `--user $(id -u):$(id -g)`
- Bind mount shows empty dir / 403 from Nginx — mounted an empty or wrong host path over `/usr/share/nginx/html`. Cause: relative path or typo. Fix: use absolute path and verify `ls ~/site` has `index.html`
- `ping: bad address 'c2'` on default bridge — expected lesson, not a bug. Cause: no DNS on legacy bridge. Fix: move both containers to a custom network
- MySQL `nc -z db 3306` fails right after `up` — server still initializing (20–30s). Cause: checked too early. Fix: `docker logs db` until `ready for connections`, then retry
- `alpine` image missing `ping`/`nc` — minimal busybox variants. Cause: assumed tools present. Fix: `apk add --no-cache iputils netcat-openbsd` or use `getent hosts` for DNS checks
- IPs change on every recreate — hardcoded IP in app config breaks. Cause: treating IPs as stable. Fix: always use container/service names on a custom network
- Disk fills up with orphan volumes — volumes survive container removal by design. Cause: never pruned. Fix: `docker volume ls`, `docker volume prune` (careful — deletes all unused volumes)

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-33-docker-compose-multi-container-basics"></a>
