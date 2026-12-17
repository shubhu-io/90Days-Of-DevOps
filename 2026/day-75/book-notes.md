## Day 75 — Log Management with Loki and Promtail

**Task**

- Explain the Docker → Promtail → Loki → Grafana pipeline and label-only indexing trade-offs.
- Run Loki with a working `loki-config.yml` (filesystem TSDB, single-tenant).
- Run Promtail with `promtail-config.yml` scraping Docker JSON logs with the `docker` pipeline stage.
- Provision Loki in Grafana alongside Prometheus.
- Run LogQL stream, filter, regex, and metric queries; correlate metrics + logs side by side.

### Solution

#### Task 1: Understand the Logging Pipeline

WHY it matters: metrics show the spike, logs show the cause; Loki keeps that cheap by indexing labels only — the same label model as Prometheus, so correlation is natural.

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

#### Task 2: Add Loki to the Stack

WHY it matters: single-binary Loki with filesystem storage is the smallest setup that still teaches schema, ring, and chunk storage honestly.

Config meaning: `auth_enabled: false` = single tenant, no `X-Scope-OrgID` needed. `tsdb` store + `v13` schema = current recommended index. `filesystem` object store = chunks under `/loki/chunks` (persisted via `loki_data` volume). `replication_factor: 1` + inmemory ring = one replica, fine for learning, not HA.

Add `loki_data` to the bottom `volumes:` alongside `prometheus_data` and `grafana_data` so chunks survive recreation.

![`curl localhost:3100/ready` returning `ready`, plus stream metric and labels output.](images/loki-ready.png)

*Figure 75.1 — `curl localhost:3100/ready` returning `ready`, plus stream metric and labels output.*

#### Task 3: Add Promtail to Collect Container Logs

WHY it matters: Docker already writes per-container `*-json.log` files; Promtail tails them, attaches container labels, and pushes to Loki with at-least-once bookmarks.

Config meaning: `positions.filename` = bookmark file so restarts resume, not reship. `clients.url` uses Compose DNS `http://loki:3100` and must end exactly `/loki/api/v1/push`. `__path__` glob finds every container log file. `docker: {}` stage parses the Docker JSON envelope into timestamp + `stream` (stdout/stderr) + message and auto-adds `container_name`. Mounts needed: `/var/lib/docker/containers:ro` (log files) and `/var/run/docker.sock` (container metadata).

![`localhost:9080/targets` showing the `docker` job with 7 container log targets.](images/promtail-targets.png)

*Figure 75.2 — `localhost:9080/targets` showing the `docker` job with 7 container log targets.*

#### Task 4: Add Loki as a Grafana Datasource

WHY it matters: same declarative pattern as Day 74; both datasources appear after one restart, no click-ops drift.

![Connections > Data Sources with Prometheus + Loki.](images/grafana-loki-datasource.png)

*Figure 75.3 — Connections > Data Sources with Prometheus + Loki.*

#### Task 5: Query Logs with LogQL

WHY it matters: stream selector picks label sets first (cheap), then line filters scan text; metric functions turn logs into graphs/alerts. Go to Grafana > Explore (compass icon), select Loki.

![Explore running `{job="docker"}` with mixed container log lines.](images/logql-explore.png)

*Figure 75.4 — Explore running `{job="docker"}` with mixed container log lines.*

| Operator | Meaning | Example |
|----------|---------|---------|
| `\|=` | Line contains (case-sensitive) | `{job="docker"} \|= "error"` |
| `!=` | Line does NOT contain | `{job="docker"} != "health"` |
| `\|~` | Line matches regex | `{job="docker"} \|~ "(?i)error"` (case-insensitive) |
| `count_over_time()` | Lines per window | `count_over_time({job="docker"}[5m])` |
| `rate()` | Lines per second | `rate({job="docker"}[5m])` |

![`{job="docker"} |= "error"` with 6 error lines and a matching `count_over_time` graph.](images/logql-error-query.png)

*Figure 75.5 — `{job="docker"} |= "error"` with 6 error lines and a matching `count_over_time` graph.*

Exercise answers (1h window — replace `notes-app` with the actual `container_name` from `{job="docker"}` label values):

Check Promtail health at `http://localhost:9080/targets` if Explore returns nothing.

#### Task 6: Correlate Metrics and Logs in Grafana

WHY it matters: the incident workflow is "metric anomaly → same time window in logs"; split view with synced time makes that one motion.

- Dashboard: open Day 74 "DevOps Observability Overview" → Add panel → datasource Loki → query `{job="docker"}` → visualization Logs → title "Container Logs" → Save.
- Explore split: compass icon → Split → left Prometheus `rate(container_cpu_usage_seconds_total{name="notes-app"}[5m])`, right Loki `{container_name="notes-app"}`. Click-drag a CPU spike to zoom; both panes follow.
- Same-tool benefit: one time picker, one auth, one link to share; no clock-skew confusion between separate Kibana/Grafana tabs, faster MTTR because the log evidence sits next to the alerting graph.

![split view: container CPU (Prometheus) + notes-app logs (Loki) in the same 13:15–13:45 window.](images/metrics-logs-split.png)

*Figure 75.6 — split view: container CPU (Prometheus) + notes-app logs (Loki) in the same 13:15–13:45 window.*

![`Container Logs` Loki panel inside the Day 74 dashboard.](images/dashboard-logs-panel.png)

*Figure 75.7 — `Container Logs` Loki panel inside the Day 74 dashboard.*

### Verification

- `curl -s http://localhost:3100/ready` returns `ready`.
- `curl -s http://localhost:9080/targets` shows the `docker` job with log file targets.
- Grafana Explore with Loki datasource: `{job="docker"}` returns lines after generating traffic with the `for i in $(seq 1 20)` loop.
- All 8 LogQL queries above execute; `count_over_time`/`rate` render as graphs.
- Dashboard contains both Prometheus panels and a Loki "Container Logs" panel.
- Split view shows CPU spike and matching log lines in the same time range.
- `docker compose ps` shows `prometheus`, `notes-app`, `node-exporter`, `cadvisor`, `grafana`, `loki`, `promtail` running.

### Key Learnings

- Promtail tails files and pushes; Loki stores chunks + label index; Grafana queries with LogQL.
- Index labels only; filter text with `|=`, `!=`, `|~`; aggregate with `rate()`, `count_over_time()`, `topk()`.
- Label cardinality rule applies to Loki exactly like Prometheus: `container_name` yes, `request_id` no.
- `positions` bookmark prevents duplicates; deleting it causes full re-read.
- Compose DNS again: Promtail pushes to `http://loki:3100`, Grafana reads from `http://loki:3100`.
- Loki trades ELK full-text power for cost/simplicity; ELK wins when you need complex relevance search and long-term analytics.
- Correlation (same timestamps, same tool) is the incident-response payoff, not either system alone.

### Troubleshooting / Gotchas

- No logs in Explore: is Promtail running? Cause: wrong `__path__` or Loki URL. Fix: `docker logs promtail`, then check `http://localhost:9080/targets`.
- Docker Desktop Mac/Win empty logs: host `/var/lib/docker/containers` does not exist on the Mac; it lives inside the VM. Fix: run Promtail as a container (as here) so it sees the VM path; do not switch to a bare binary.
- `|=` case-sensitivity misses errors: app logs `Error` with capital E. Fix: use `|~ "(?i)error"` for mixed-case apps.
- Version skew 404 on push: `loki:latest` + `promtail:latest` drifted schemas. Fix: pin both to the same version (e.g. `2.9.3`).
- Loki 404 on push: `clients.url` typo. Fix: URL must end `/loki/api/v1/push` exactly.
- Log volume explosion: health-check lines flood Loki. Fix: exclude with `!= "health"` or add a `drop` pipeline stage.
- Deleting `positions.yaml` (container `/tmp/positions.yaml`) re-ships history. Fix: keep the positions file on a volume in production; expect duplicates after deletion.

**Code for this day:** [`docker-compose.yml`](code/docker-compose.yml), [`grafana/provisioning/datasources/datasources.yml`](code/grafana/provisioning/datasources/datasources.yml), [`loki/loki-config.yml`](code/loki/loki-config.yml), [`prometheus.yml`](code/prometheus.yml), [`promtail/promtail-config.yml`](code/promtail/promtail-config.yml)


---


<a id="day-76-opentelemetry-and-alerting"></a>
