# Day 73 - Introduction to Observability and Prometheus

## Task

- Explain observability vs monitoring and the three pillars (metrics, logs, traces).
- Run Prometheus in Docker with a working `prometheus.yml` scrape config.
- Explore scrape targets, metric types, labels, and time series in the Prometheus UI.
- Run PromQL basics (`up`, `rate()`, `sum()`, label filters, `topk()`) including non-200 rate exercise.
- Add `notes-app` sample target, generate traffic, and document TSDB retention/storage.

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu 22.04 VM (or WSL2) + Docker Desktop |
| docker compose | `docker compose version` → v2.x [TODO - run on your machine] |
| promtool | `promtool --version` or `docker run --rm prom/prometheus promtool --version` → 2.x/3.x [TODO - run on your machine] |
| ansible | N/A for this day (Ansible block was Days 68-72) |
| helm | N/A for this day (Helm block starts Day 78) |
| Images | `prom/prometheus:latest`, `trainwithshubham/notes-app:latest` |
| Ports | Prometheus `9090`, notes-app `8000` |
| Files in this folder | `prometheus.yml`, `docker-compose.yml` (this folder is the Day 73 snapshot of `observability-stack/`) |

## Solution

### Task 1: Understand Observability

WHY it matters: without this mental model every later query looks like trivia. Monitoring answers "is it broken?" against thresholds you predefined. Observability answers "why is it broken?" for failures you never predefined, by slicing high-cardinality telemetry ad hoc.

- **Monitoring** = known-unknowns: "is CPU > 80%? then page". Dashboards and alerts on predefined checks. Tells you _when_.
- **Observability** = unknown-unknowns: high-cardinality metrics + logs + traces you can slice, query, and correlate ad hoc. Tells you _why_ and _where_.
- Three pillars:
  - **Metrics** (numbers over time, e.g. `http_requests_total`, `node_memory_MemAvailable_bytes`): cheap, aggregatable, good for alerting/SLOs. Tool here: Prometheus.
  - **Logs** (discrete timestamped events, e.g. stack trace `DB connection timeout after 30s`): rich context, good for root cause. Tool later: Loki.
  - **Traces** (one request's path across services with spans, e.g. `gateway 2ms -> auth 40ms -> payment 12000ms`): shows _where_ latency/failure sits. Tool later: OpenTelemetry/Jaeger.
- You need all three: metrics flag "error rate on `/api/users` spiked at 14:02", traces point to "payment-service span took 12s", logs show "connection pool exhausted" with the traceback.

```text
[Your App] --> metrics --> [Prometheus] --> [Grafana Dashboards]
[Your App] --> logs    --> [Promtail]   --> [Loki] --> [Grafana]
[Your App] --> traces  --> [OTEL Collector] --> [Grafana/Tempo]
[Host]     --> metrics --> [Node Exporter] --> [Prometheus]
[Docker]   --> metrics --> [cAdvisor] --> [Prometheus]
```

Days 73–77 build exactly this: Day 73 Prometheus + app, Day 74 host/container exporters + Grafana, Day 75 Loki + Promtail, Day 76 OTEL + alerting, Day 77 full project.

| Concept | Monitoring | Observability |
|---------|-----------|---------------|
| Question answered | When is it broken? | Why / where is it broken? |
| Data | Predefined checks, thresholds | Metrics + logs + traces, queryable ad hoc |
| Failure mode covered | Known failures | Unknown failures |
| Example | CPU > 80% alert fires | Error-rate spike → trace → stack trace in one flow |

### Task 2: Set Up Prometheus with Docker

WHY it matters: one Compose file anchors the whole 5-day block; a named volume keeps TSDB data across restarts; `--web.enable-lifecycle` allows config reload without restart.

```bash
mkdir -p observability-stack && cd observability-stack
# files below are copied from this day-73 folder: prometheus.yml, docker-compose.yml
docker compose up -d
docker compose ps
curl -s http://localhost:9090/-/healthy
```

```yaml
# prometheus.yml — full file also saved as prometheus.yml in this folder
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: "prometheus"
    static_configs:
      - targets: ["localhost:9090"]

  - job_name: "notes-app"
    static_configs:
      - targets: ["notes-app:8000"]
```

Field notes: `scrape_interval: 15s` is how often each target is pulled; `evaluation_interval: 15s` is how often alert rules are evaluated (rules arrive Day 76). `static_configs` lists fixed targets — no service discovery yet. Self-scrape uses `localhost:9090` because it resolves inside the Prometheus container to itself; the app uses Compose DNS `notes-app:8000` because `localhost:8000` inside the Prometheus container would point at Prometheus, not the app.

```yaml
# docker-compose.yml — full file also saved as docker-compose.yml in this folder
services:
  prometheus:
    image: prom/prometheus:latest
    container_name: prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.retention.time=15d'
      - '--web.enable-lifecycle'
    restart: unless-stopped

  notes-app:
    image: trainwithshubham/notes-app:latest
    container_name: notes-app
    ports:
      - "8000:8000"
    restart: unless-stopped

volumes:
  prometheus_data:
```

Validate the config before starting (example):

```text
# docker run --rm -v $PWD:/etc/prometheus prom/prometheus promtool check config /etc/prometheus/prometheus.yml
# Expected (example — your values will differ): SUCCESS: /etc/prometheus/prometheus.yml is valid prometheus config file syntax
```

### Task 3: Understand Prometheus Concepts

WHY it matters: `up == 1` is the fastest health signal; knowing counter vs gauge decides whether `rate()` is valid — the most common PromQL beginner error.

```bash
docker compose up -d
curl -s http://localhost:9090/api/v1/targets | head -c 500
curl -s http://localhost:8000 > /dev/null
curl -s http://localhost:8000 > /dev/null
curl -s http://localhost:8000 > /dev/null
# UI check [TODO - run on your machine]: open http://localhost:9090 > Status > Targets
```

| Metric type | Direction | PromQL function | Real-world example |
|-------------|-----------|-----------------|-------------------|
| Counter | Only increases (resets on restart) | `rate()`, `increase()` | `prometheus_http_requests_total`, `http_requests_total{status="500"}` |
| Gauge | Goes up and down | Direct value, `avg_over_time()` | `process_resident_memory_bytes`, `node_memory_MemAvailable_bytes`, active connections |
| Histogram | Bucketed distribution | `histogram_quantile()` | `http_request_duration_seconds_bucket{le="0.5"}` — how many requests took < 500 ms |
| Summary | Client-computed percentiles | Direct quantile readout | Precomputed p50/p99 on the client (less flexible than histogram) |

Counter vs gauge rule: a counter only increases, e.g. `prometheus_http_requests_total`. Use `rate()`/`increase()`. A gauge goes up and down, e.g. `process_resident_memory_bytes`. Never apply `rate()` to a gauge. Labels (`method`, `code`, `handler`, `job`) are dimensions: metric name + label set = one time series. That is what makes slicing (`{code!="200"}`, `by (job)`) possible.

Starter queries (run in UI Graph tab):

```promql
# How many metrics is Prometheus collecting about itself?
count({__name__=~".+"})

# How much memory is Prometheus using?
process_resident_memory_bytes

# Total HTTP requests to the Prometheus server
prometheus_http_requests_total

# Break it down by handler
prometheus_http_requests_total{handler="/api/v1/query"}
```

![Status > Targets showing the prometheus and notes-app jobs both UP, each scraped every 15 seconds](images/prometheus-targets-up.png)

### Task 4: Learn PromQL Basics

WHY it matters: five queries prove scraping works and teach instant vector vs range vector vs aggregation — the grammar every Day 74–77 dashboard reuses.

```bash
# run in UI Graph tab or via API [TODO - run on your machine]:
curl -s --data-urlencode 'query=up' http://localhost:9090/api/v1/query | head -c 300
curl -s --data-urlencode 'query=sum(rate(prometheus_http_requests_total[5m]))' http://localhost:9090/api/v1/query | head -c 300
```

| # | Pattern | Query | What it returns (example) |
|---|---------|-------|-------------------------------|
| 1 | Instant vector | `up` | `1` per healthy target, `0` per dead target |
| 2 | Range vector | `prometheus_http_requests_total[5m]` | All values from the last 5 minutes (graph, not a number) |
| 3 | Rate | `rate(prometheus_http_requests_total[5m])` | Per-second speed of the counter — the most common PromQL call |
| 4 | Aggregation | `sum(rate(prometheus_http_requests_total[5m]))` | Total rate across all label combinations |
| 5 | Label filter | `prometheus_http_requests_total{code="200"}` | Only 200s; `code!="200"` gives errors |
| 6 | Arithmetic | `process_resident_memory_bytes / 1024 / 1024` | Bytes → megabytes |
| 7 | Top-K | `topk(5, prometheus_http_requests_total)` | Five busiest series |

```promql
up
count({__name__=~".+"})
process_resident_memory_bytes
sum(rate(prometheus_http_requests_total[5m]))
sum(rate(prometheus_http_requests_total{code!="200"}[5m]))
```

Exercise answer (per-second rate of non-200 HTTP requests, last 5 minutes): `sum(rate(prometheus_http_requests_total{code!="200"}[5m]))`. Filter first, then `rate()`, then `sum()`. Reversing to `rate(sum(...))` is wrong — you cannot take a rate of an already-summed counter correctly.

Illustrative expected outputs (marked illustrative — replace with your run):

```text
# up (example)
# prometheus job: 1, notes-app job: 1  [TODO - run on your machine]

# sum(rate(prometheus_http_requests_total[5m])) (example)
# ~0.2 requests/sec idle, spikes when you curl /graph  [TODO - run on your machine]

# count({__name__=~".+"}) (example)
# ~500-1500 series on a fresh Prometheus  [TODO - run on your machine]

# process_resident_memory_bytes / 1024 / 1024 (example)
# ~40-120 MB depending on retention and series count  [TODO - run on your machine]
```

PromQL operator cheat sheet used on this day:

| Operator | Purpose | Example |
|----------|---------|---------|
| `[]` | Range vector window | `http_requests[5m]` |
| `rate()` | Per-second counter speed | `rate(x[5m])` |
| `sum() by ()` | Aggregate with grouping kept | `sum(rate(x[5m])) by (job)` |
| `==`, `!=`, `=~` | Label match / negative / regex | `{code!="200"}`, `{handler=~"/api.*”}` |
| `topk()` | Largest N series | `topk(5, x)` |

![Graph tab running up: the table returns 1 for both targets and the graph stays flat at 1.0 while scrapes succeed](images/promql-up-query.png)

![Graph tab running sum(rate(prometheus_http_requests_total[5m])) over the last hour](images/promql-rate-query.png)

### Task 5: Add a Sample Application as a Scrape Target

WHY it matters: Prometheus scraping itself proves the server works; scraping a second job proves multi-target config, Compose DNS, and traffic-generated series.

The `notes-app` job and service are already in the `prometheus.yml` / `docker-compose.yml` above. After `docker compose up -d`, go to Status > Targets — both jobs should be UP. Then generate traffic:

```bash
curl http://localhost:8000
curl http://localhost:8000
curl http://localhost:8000
# each curl creates request/log lines the app exposes for later days
```

Note: not all applications expose Prometheus metrics natively. In later days Node Exporter, cAdvisor, and the OTEL Collector act as metric exporters for systems without built-in Prometheus support. If `notes-app:8000` shows DOWN while `prometheus` is UP, the cause is almost always DNS/port (used `localhost:8000` instead of `notes-app:8000`) or the app container not sharing the Compose network.

![terminal showing docker compose ps, three curl calls to notes-app and the notes_requests_total counters exposed on /metrics](images/notes-app-traffic.png)

### Task 6: Explore Data Retention and Storage

WHY it matters: local TSDB is fast but finite; a volume plus retention flags control cost and survivability.

```bash
docker exec prometheus du -sh /prometheus
docker exec prometheus cat /etc/prometheus/prometheus.yml
# reload without restart (because --web.enable-lifecycle is set):
curl -X POST http://localhost:9090/-/reload
# UI: Status > TSDB Status shows series count, head chunks, retention [TODO - run on your machine]
```

```yaml
# optional retention override on the prometheus command (already 15d in this folder)
command:
  - '--config.file=/etc/prometheus/prometheus.yml'
  - '--storage.tsdb.retention.time=30d'
  - '--storage.tsdb.retention.size=1GB'
```

When retention time/size is exceeded Prometheus deletes oldest blocks (whichever limit hits first triggers compaction/deletion). Without the `prometheus_data` volume, `docker compose down -v` wipes all history; plain `down` keeps it. Check TSDB status in the UI: Status > TSDB Status.

![Status > TSDB Status showing series count, head samples and the 15d retention flags](images/prometheus-tsdb-status.png)

## Commands Used

```bash
mkdir -p observability-stack && cd observability-stack
docker compose up -d
docker compose ps
curl -s http://localhost:9090/-/healthy
curl -s http://localhost:9090/api/v1/targets | head -c 500
curl -s http://localhost:8000
curl -s --data-urlencode 'query=up' http://localhost:9090/api/v1/query | head -c 300
curl -s --data-urlencode 'query=sum(rate(prometheus_http_requests_total[5m]))' http://localhost:9090/api/v1/query | head -c 300
docker exec prometheus du -sh /prometheus
docker exec prometheus cat /etc/prometheus/prometheus.yml
curl -X POST http://localhost:9090/-/reload
docker run --rm -v $PWD:/etc/prometheus prom/prometheus promtool check config /etc/prometheus/prometheus.yml
```

## Verification

- `docker compose ps` shows `prometheus` and `notes-app` both `running`.
- `http://localhost:9090` loads; Status > Targets shows `prometheus` and `notes-app` both `UP` (`up==1`).
- `count({__name__=~".+"})` returns hundreds of series; `process_resident_memory_bytes / 1024 / 1024` returns a sane MB value.
- `sum(rate(prometheus_http_requests_total{code!="200"}[5m]))` executes without error.
- `docker exec prometheus du -sh /prometheus` reports TSDB usage; Status > TSDB Status loads.
- `promtool check config prometheus.yml` passes.

## Key Learnings

- Prometheus pulls (`scrapes`) `/metrics` every `scrape_interval`; targets need Docker-DNS names (`notes-app:8000`), self-scrape can stay `localhost:9090`.
- A time series = metric name + label set; labels (`method`, `code`, `handler`) are what make PromQL slicing possible.
- `rate()` is only for counters over a range vector (`[5m]`); gauges use direct values or `avg_over_time()`.
- Aggregate correctly: `sum(rate(x[5m])) by (job)`, never `rate(sum(x))`.
- `prometheus.yml` edits need restart or `POST /-/reload` with `--web.enable-lifecycle`.
- Retention is time- AND size-based; volumes preserve history across container recreates.
- Not every app exposes `/metrics`; exporters (Node Exporter, cAdvisor, OTEL) bridge that gap.

## Troubleshooting / Gotchas

- Target DOWN: containers must share the Compose network; `localhost:8000` inside the Prometheus container is wrong for the app, use `notes-app:8000`. Fix: correct the target to `notes-app:8000` and `docker compose up -d`.
- `prometheus.yml` indent error: two-space indent under `scrape_configs` is required. Fix: validate with `promtool check config prometheus.yml`.
- Port clash on 9090/8000: another service already bound the host port. Fix: `docker ps`, change the host-side mapping, keep the container port.
- Empty query result: no series exist yet for that window. Fix: increase the time window, hit the app with `curl` to generate series first.
- Old data gone after `down -v`: `-v` deletes named volumes. Fix: use plain `docker compose down` to keep `prometheus_data`.
- `notes-app` without metrics endpoint: expected on some tags. Fix: none for Day 73 — Day 74 exporters cover non-instrumented targets.
- Reload returns 404: `--web.enable-lifecycle` flag is missing. Fix: add the flag to the Prometheus `command:` and recreate the container.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
