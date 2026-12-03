## Day 29 — Introduction to Docker

**Task**

- Task 1 — What is Docker?: what is a container + why needed, containers vs VMs, Docker architecture (daemon, client, images, containers, registry); draw/describe architecture
- Task 2 — Install Docker: install, verify, run `hello-world`, read its output
- Task 3 — Run Real Containers: Nginx (browser access), Ubuntu interactive, `docker ps` vs `docker ps -a`, stop + remove
- Task 4 — Explore: detached mode, custom `--name`, `-p` port map, `docker logs`, `docker exec` inside running container

![Docker client and server versions with daemon info](images/docker-version.png)

*Figure 29.1 — Docker client and server versions with daemon info*

### Solution

#### Task 1: What is Docker?

WHY it matters for DevOps: Docker is the unit pipelines ship — build once, run on laptop/CI/prod identically. Every Kubernetes pod, GitHub Action runner, and microservice deploy starts here.

**What is a container and why do we need them?**
A container is a lightweight, isolated process that packages an app with exactly its dependencies (code, runtime, libraries, config) while sharing the host kernel. We need them because "works on my machine" kills releases — containers guarantee identical runtime from laptop to CI to production, start in seconds, and pack densely on one host.

**Containers vs Virtual Machines**

| Aspect | Container | Virtual Machine |
|--------|-----------|-----------------|
| What runs | App + userspace libs on shared host kernel | Full guest OS kernel per VM on a hypervisor |
| Size | MBs (layers shared) | GBs (whole OS disk per VM) |
| Boot | Seconds (process start) | Minutes (OS boot) |
| Isolation | Process/cgroup/namespace (weaker, shared kernel) | Hardware-virtualized (stronger) |
| Density | Dozens–hundreds per host | Single digits per host |
| Use | Microservices, CI jobs, portable deploys | Full-OS isolation, Windows-on-Linux, untrusted tenants |

**Docker architecture**

- **Client** (`docker` CLI): parses your command, talks REST to the daemon.
- **Daemon** (`dockerd`): background service building/running/managing images, containers, networks, volumes.
- **Image**: read-only layered template (app + deps). Built from a Dockerfile, stored by content hash.
- **Container**: runnable instance of an image (image layers + thin writable layer + process).
- **Registry** (Docker Hub): hosted image store; `pull` downloads, `push` uploads.

Observed output:

#### Task 2: Install Docker

Ubuntu Engine install (official repo — run on your machine):

![hello-world container output proving client and daemon communication](images/hello-world.png)

*Figure 29.2 — hello-world container output proving client and daemon communication*

Windows/macOS: install **Docker Desktop** (includes Engine + Compose + GUI), enable WSL2 backend on Windows, start the app until the whale icon is green.

Verify and run hello-world:

Expected output (example — your values will differ):

Reading the output: client → daemon → (pull image if missing) → create container → run entrypoint → stream logs → container exits (its job is done).

#### Task 3: Run Real Containers

Nginx reachable in the browser:

Expected output (example — your values will differ):

Ubuntu as a mini Linux machine:

Back on the host — running vs all containers, then stop/remove:

| Command | Shows |
|---------|-------|
| `docker ps` | Running containers only |
| `docker ps -a` | All (running + exited + created) with exit codes |
| `docker ps -q` | IDs only (for scripting `stop $(docker ps -q)`) |

![Nginx welcome page reached through host port 8080](images/nginx-browser.png)

*Figure 29.3 — Nginx welcome page reached through host port 8080*

#### Task 4: Explore

Detached vs interactive, names, ports, logs, exec:

| Flag / command | Effect |
|----------------|--------|
| `-d` | Detached: daemon runs container in background |
| `-it` | Interactive: `-i` keeps STDIN open + `-t` allocates a TTY |
| `--name web` | Stable handle for stop/logs/exec (else random names) |
| `-p 8080:80` | Host port 8080 → container port 80 (browser reaches Nginx) |
| `docker logs [-f]` | Container stdout/stderr; `-f` streams like `tail -f` |
| `docker exec` | Runs a command in an ALREADY-running container (debug without restart) |

WHY it matters for DevOps: `-d + --name + -p + logs + exec` is the deploy-debug loop — start it detached, expose the port, tail logs, exec in to inspect, stop cleanly.

##### Deep dive: Desktop vs Engine + storage + first-debug drill

| Runtime | Includes | Best for |
|---------|----------|----------|
| Docker Desktop (Win/Mac) | Engine + Compose + GUI + K8s toggle, WSL2/VM backend | Laptops, Day 29 screenshots |
| Docker Engine (Linux) | `dockerd` + CLI via apt repo | Servers, CI runners, prod hosts |

![Ubuntu container filesystem, OS release, and curl install check](images/ubuntu-exec.png)

*Figure 29.4 — Ubuntu container filesystem, OS release, and curl install check*

First-debug drill (memorize this order on any broken container):

WHY it matters for DevOps: exit code + last 30 log lines identify 80 percent of container failures (bad env, missing mount, port clash) without opening the app.

##### Port-map matrix + interactive vs detached cheat row

| Run mode | Command | Shell returns? | Container keeps running? |
|----------|---------|----------------|--------------------------|
| Detached | `docker run -d ...` | Immediately (prints ID) | Yes |
| Interactive | `docker run -it ... bash` | No (attached) | Until `exit` |
| Throwaway | `docker run --rm ...` | Per mode | Removed on exit (no clutter) |

WHY it matters for DevOps: `--rm` for CI steps (no disk leak), `-d` for services, `-it` for debugging — picking wrong wastes runners or loses logs.

![docker ps and docker logs showing the running Nginx container and its access log](images/ps-logs.png)

*Figure 29.5 — docker ps and docker logs showing the running Nginx container and its access log*

### Verification

- `docker --version` + `docker info` succeed without `sudo` (user in `docker` group / Desktop running)
- `docker run hello-world` prints the "Hello from Docker!" explanation (all 4 steps readable)
- `curl http://localhost:8080` (or browser) returns the Nginx welcome page (`200` + `<title>Welcome to nginx!</title>`)
- Inside `my-ubuntu`: `/etc/os-release` read + `curl` installed and fetched a URL
- `docker ps` lists running; `docker ps -a` after `exit`/`stop` shows `Exited` rows
- Detached container returns ID immediately; `--name` + `-p` + `logs` + `exec` each used once
- `docker logs --tail 20 web` shows access lines after a `curl`; `docker exec web nginx -v` prints version
- `docker stop` + `docker rm` empties `docker ps -a`

### Key Learnings

- Containers share the host kernel — MBs/seconds vs VMs' GBs/minutes.
- Image = read-only blueprint; container = running instance + thin writable layer.
- `docker version` proves client AND daemon; `docker info` shows daemon state.
- `-d` runs servers in background; `-it` attaches a shell for exploration.
- `--name` + `-p host:container` turns a raw container into an addressable service.
- `docker exec` debugs live containers without restarting them.
- `ps` (running) vs `ps -a` (all + exit codes) is the first triage split.

### Troubleshooting / Gotchas

- `permission denied ... /var/run/docker.sock` — cause: user not in `docker` group or Desktop not running; fix: `sudo usermod -aG docker $USER` + re-login, or start Docker Desktop / `sudo systemctl start docker`.
- `Bind for 0.0.0.0:8080 failed: port is already allocated` — cause: host port busy; fix: `sudo ss -ltnp | grep 8080` to find owner, or map `-p 8081:80`.
- Ubuntu container exits instantly — cause: no foreground process (`-it` missing); fix: always `docker run -it ubuntu bash` for shells; bare `ubuntu` has no daemon to keep it up.
- `docker logs` empty for Nginx — cause: no requests yet (access log) + buffering; fix: `curl localhost:8080` first, then `docker logs --tail 20 web`.
- `bash: command not found` inside container — cause: slim images ship `sh` only; fix: `docker exec -it web sh`.
- Browser can't reach `localhost:8080` on Windows — cause: Desktop/WSL networking hiccup; fix: restart Docker Desktop, verify `docker ps` PORTS column shows `0.0.0.0:8080->80/tcp`.
- Left stopped containers piling up — cause: `stop` without `rm`; fix: `docker rm <name>` or future `docker run --rm` for throwaways.

**Code for this day:** none — notes, planning or terminal-only practice.


---


<a id="day-30-docker-images-container-lifecycle"></a>
