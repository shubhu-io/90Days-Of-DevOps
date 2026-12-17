# Day 75 - Log Management with Loki and Promtail

## Task

- Explain the Docker → Promtail → Loki → Grafana pipeline and label-only indexing trade-offs.
- Run Loki with a working `loki-config.yml` (filesystem TSDB, single-tenant).
- Run Promtail with `promtail-config.yml` scraping Docker JSON logs with the `docker` pipeline stage.
- Provision Loki in Grafana alongside Prometheus.
- Run LogQL stream, filter, regex, and metric queries; correlate metrics + logs side by side.

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu 22.04 / WSL2 + Docker Compose stack from Days 73–74, extended in place |
| docker compose | `docker compose version` → v2.x [TODO - run on your machine] |
| promtool | N/A for logs path (used for Prometheus config only) |
| ansible | N/A for this day |
| helm | N/A for this day |
| Images | `grafana/loki:latest`, `grafana/promtail:latest` (pin both to the same version, e.g. `2.9.3`, if `latest` diverges) |
| Ports | Loki `3100`, Promtail `9080` (targets UI), Grafana `3000` |
| Log source | Docker JSON logs at `/var/lib/docker/containers/*/*-json.log` (Linux host assumed; on Docker Desktop Mac/Win the path lives inside the VM — see Gotchas) |
| Files in this folder | `docker-compose.yml`, `loki/loki-config.yml`, `promtail/promtail-config.yml`, `grafana/provisioning/datasources/datasources.yml` |

## Solution

### Task 1: Understand the Logging Pipeline

WHY it matters: metrics show the spike, logs show the cause; Loki keeps that cheap by indexing labels only — the same label model as Prometheus, so correlation is natural.

```text
[Docker Containers] --json files--> [Promtail] --push--> [Loki] --LogQL--> [Grafana] --> [You]
```

Detail per hop:

| Hop | Reads | Writes | Key config |
|-----|-------|--------|-----------|
| Docker | App stdout/stderr | JSON log files under `/var/lib/docker/containers/` | Logging driver default `json-file` |
| Promtail | Log files via `__path__` glob | Pushes to Loki `/loki/api/v1/push` | `positions` bookmark, `docker: {}` stage |
| Loki | Push requests, indexes labels | Chunks on disk + TSDB index | `schema v13`, `filesystem` store |
| Grafana | Loki API | LogQL tables/graphs | Loki datasource `http://loki:3100` |

Loki indexes only labels (`job`, `container_name`, `filename`, `stream`), not full log text. Chunks of raw text are compressed on disk; queries first select streams by label, then scan/filter text (`|=`, `|~`). Trade-off: far cheaper and simpler than ELK (no giant inverted index), but no fast free-text search across everything, and high-cardinality labels (user ID, request ID) destroy performance. Keep labels low-cardinality; put request IDs inside the log line and filter with `|=`.

| System | Indexes | Cost / ops | Search power | Fits |
|--------|---------|-----------|--------------|------|
| Loki | Labels only | Cheap, single binary | Stream-first, scan text after | Container logs with Grafana already present |
| ELK (Elasticsearch) | Full text (inverted index) | Heavy, JVM cluster, index storage | Relevance-ranked full-text analytics | Long-term audit, complex text search |

### Task 2: Add Loki to the Stack

WHY it matters: single-binary Loki with filesystem storage is the smallest setup that still teaches schema, ring, and chunk storage honestly.

```bash
mkdir -p loki
# file below saved as loki/loki-config.yml in this folder
docker compose up -d loki
curl -s http://localhost:3100/ready
# Expected (example — your values will differ): ready
```

```yaml
# loki/loki-config.yml — full file in this folder
auth_enabled: false

server:
  http_listen_port: 3100

common:
  ring:
    instance_addr: 127.0.0.1
    kvstore:
      store: inmemory
  replication_factor: 1
  path_prefix: /loki

schema_config:
  configs:
    - from: 2020-10-24
      store: tsdb
      object_store: filesystem
      schema: v13
      index:
        prefix: index_
        period: 24h

storage_config:
  filesystem:
    directory: /loki/chunks
```

Config meaning: `auth_enabled: false` = single tenant, no `X-Scope-OrgID` needed. `tsdb` store + `v13` schema = current recommended index. `filesystem` object store = chunks under `/loki/chunks` (persisted via `loki_data` volume). `replication_factor: 1` + inmemory ring = one replica, fine for learning, not HA.

```yaml
# docker-compose.yml excerpt (full file in this folder)
  loki:
    image: grafana/loki:latest
    container_name: loki
    ports:
      - "3100:3100"
    volumes:
      - ./loki/loki-config.yml:/etc/loki/loki-config.yml
      - loki_data:/loki
    command: -config.file=/etc/loki/loki-config.yml
    restart: unless-stopped
```

Add `loki_data` to the bottom `volumes:` alongside `prometheus_data` and `grafana_data` so chunks survive recreation.

![terminal showing docker compose up loki promtail, curl localhost:3100/ready returning ready, stream metric and /loki/api/v1/labels output](images/loki-ready.png)

### Task 3: Add Promtail to Collect Container Logs

WHY it matters: Docker already writes per-container `*-json.log` files; Promtail tails them, attaches container labels, and pushes to Loki with at-least-once bookmarks.

```bash
mkdir -p promtail
# file below saved as promtail/promtail-config.yml in this folder
docker compose up -d promtail
curl -s http://localhost:9080/targets
# Expected (example — your values will differ): targets list with job="docker" and discovered log file paths
for i in $(seq 1 20); do curl -s http://localhost:8000 > /dev/null; done
```

```yaml
# promtail/promtail-config.yml — full file in this folder
server:
  http_listen_port: 9080
  grpc_listen_port: 0

positions:
  filename: /tmp/positions.yaml

clients:
  - url: http://loki:3100/loki/api/v1/push

scrape_configs:
  - job_name: docker
    static_configs:
      - targets:
          - localhost
        labels:
          job: docker
          __path__: /var/lib/docker/containers/*/*-json.log
    pipeline_stages:
      - docker: {}
```

Config meaning: `positions.filename` = bookmark file so restarts resume, not reship. `clients.url` uses Compose DNS `http://loki:3100` and must end exactly `/loki/api/v1/push`. `__path__` glob finds every container log file. `docker: {}` stage parses the Docker JSON envelope into timestamp + `stream` (stdout/stderr) + message and auto-adds `container_name`. Mounts needed: `/var/lib/docker/containers:ro` (log files) and `/var/run/docker.sock` (container metadata).

```yaml
# docker-compose.yml excerpt (full file in this folder)
  promtail:
    image: grafana/promtail:latest
    container_name: promtail
    volumes:
      - ./promtail/promtail-config.yml:/etc/promtail/promtail-config.yml
      - /var/lib/docker/containers:/var/lib/docker/containers:ro
      - /var/run/docker.sock:/var/run/docker.sock
    command: -config.file=/etc/promtail/promtail-config.yml
    restart: unless-stopped
```

![localhost:9080/targets showing the docker job with 7 container log file targets](images/promtail-targets.png)

### Task 4: Add Loki as a Grafana Datasource

WHY it matters: same declarative pattern as Day 74; both datasources appear after one restart, no click-ops drift.

```yaml
# grafana/provisioning/datasources/datasources.yml — full file in this folder
apiVersion: 1

datasources:
  - name: Prometheus
    type: prometheus
    access: proxy
    url: http://prometheus:9090
    isDefault: true
    editable: false

  - name: Loki
    type: loki
    access: proxy
    url: http://loki:3100
    editable: false
```

```bash
docker compose restart grafana
# UI [TODO - run on your machine]: Connections > Data Sources shows Prometheus + Loki
# Manual fallback: Add data source > Loki > URL http://loki:3100 > Save & Test
```

![Connections > Data Sources showing Prometheus (default) and Loki with OK status and successful connection test](images/grafana-loki-datasource.png)

### Task 5: Query Logs with LogQL

WHY it matters: stream selector picks label sets first (cheap), then line filters scan text; metric functions turn logs into graphs/alerts. Go to Grafana > Explore (compass icon), select Loki.

```logql
# 1. Stream selector — all Docker container logs
{job="docker"}

# 2. Filter by container name
{container_name="prometheus"}

# 3. Keyword search — line contains (case-sensitive)
{job="docker"} |= "error"

# 4. Negative filter — exclude health-check noise
{job="docker"} != "health"

# 5. Regex filter — HTTP 4xx/5xx status codes
{job="docker"} |~ "status=[45]\\d{2}"

# 6. Log metric — count log lines over time (graph)
count_over_time({job="docker"}[5m])

# 7. Rate of logs per second (graph)
rate({job="docker"}[5m])

# 8. Top containers by log volume
topk(5, sum by (container_name) (rate({job="docker"}[5m])))
```

![Explore running {job="docker"} with mixed container log lines and label filters](images/logql-explore.png)

| Operator | Meaning | Example |
|----------|---------|---------|
| `\|=` | Line contains (case-sensitive) | `{job="docker"} \|= "error"` |
| `!=` | Line does NOT contain | `{job="docker"} != "health"` |
| `\|~` | Line matches regex | `{job="docker"} \|~ "(?i)error"` (case-insensitive) |
| `count_over_time()` | Lines per window | `count_over_time({job="docker"}[5m])` |
| `rate()` | Lines per second | `rate({job="docker"}[5m])` |

Exercise answers (1h time range, `[1m]` metric window — replace `notes-app` with the actual `container_name` from `{job="docker"}` label values):

```logql
{container_name="notes-app"} |= "error"
count_over_time({container_name="notes-app"} |= "error" [1m])
```

Check Promtail health at `http://localhost:9080/targets` if Explore returns nothing.

![Explore running {job="docker"} |= "error" with 6 error lines and a count_over_time graph matching those spikes](images/logql-error-query.png)

### Task 6: Correlate Metrics and Logs in Grafana

WHY it matters: the incident workflow is "metric anomaly → same time window in logs"; split view with synced time makes that one motion.

- Dashboard: open Day 74 "DevOps Observability Overview" → Add panel → datasource Loki → query `{job="docker"}` → visualization Logs → title "Container Logs" → Save.
- Explore split: compass icon → Split → left Prometheus `rate(container_cpu_usage_seconds_total{name="notes-app"}[5m])`, right Loki `{container_name="notes-app"}`. Click-drag a CPU spike to zoom; both panes follow.
- Same-tool benefit: one time picker, one auth, one link to share; no clock-skew confusion between separate Kibana/Grafana tabs, faster MTTR because the log evidence sits next to the alerting graph.

![Explore split view: container CPU (Prometheus) and notes-app logs (Loki) sharing the 13:15–13:45 window](images/metrics-logs-split.png)

!["Container Logs" Loki panel inside the Day 74 DevOps Observability Overview dashboard](images/dashboard-logs-panel.png)

## Commands Used

```bash
mkdir -p loki promtail
docker compose up -d loki
curl -s http://localhost:3100/ready
docker compose up -d promtail
curl -s http://localhost:9080/targets
for i in $(seq 1 20); do curl -s http://localhost:8000 > /dev/null; done
docker compose restart grafana
docker compose ps
docker logs promtail 2>&1 | tail -20
```

## Verification

- `curl -s http://localhost:3100/ready` returns `ready`.
- `curl -s http://localhost:9080/targets` shows the `docker` job with log file targets.
- Grafana Explore with Loki datasource: `{job="docker"}` returns lines after generating traffic with the `for i in $(seq 1 20)` loop.
- All 8 LogQL queries above execute; `count_over_time`/`rate` render as graphs.
- Dashboard contains both Prometheus panels and a Loki "Container Logs" panel.
- Split view shows CPU spike and matching log lines in the same time range.
- `docker compose ps` shows `prometheus`, `notes-app`, `node-exporter`, `cadvisor`, `grafana`, `loki`, `promtail` running.

## Key Learnings

- Promtail tails files and pushes; Loki stores chunks + label index; Grafana queries with LogQL.
- Index labels only; filter text with `|=`, `!=`, `|~`; aggregate with `rate()`, `count_over_time()`, `topk()`.
- Label cardinality rule applies to Loki exactly like Prometheus: `container_name` yes, `request_id` no.
- `positions` bookmark prevents duplicates; deleting it causes full re-read.
- Compose DNS again: Promtail pushes to `http://loki:3100`, Grafana reads from `http://loki:3100`.
- Loki trades ELK full-text power for cost/simplicity; ELK wins when you need complex relevance search and long-term analytics.
- Correlation (same timestamps, same tool) is the incident-response payoff, not either system alone.

## Troubleshooting / Gotchas

- No logs in Explore: is Promtail running? Cause: wrong `__path__` or Loki URL. Fix: `docker logs promtail`, then check `http://localhost:9080/targets`.
- Docker Desktop Mac/Win empty logs: host `/var/lib/docker/containers` does not exist on the Mac; it lives inside the VM. Fix: run Promtail as a container (as here) so it sees the VM path; do not switch to a bare binary.
- `|=` case-sensitivity misses errors: app logs `Error` with capital E. Fix: use `|~ "(?i)error"` for mixed-case apps.
- Version skew 404 on push: `loki:latest` + `promtail:latest` drifted schemas. Fix: pin both to the same version (e.g. `2.9.3`).
- Loki 404 on push: `clients.url` typo. Fix: URL must end `/loki/api/v1/push` exactly.
- Log volume explosion: health-check lines flood Loki. Fix: exclude with `!= "health"` or add a `drop` pipeline stage.
- Deleting `positions.yaml` (container `/tmp/positions.yaml`) re-ships history. Fix: keep the positions file on a volume in production; expect duplicates after deletion.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
