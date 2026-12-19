# Day 77 - Observability Project: Full Stack with Docker Compose

## Task
- Launch the full 8-service observability stack in one `docker compose up` (reference: `observability-for-devops` layout, reproduced in this folder).
- Validate the metrics pipeline (all Prometheus targets UP + PromQL checks).
- Validate the logs pipeline (generate traffic, query Loki with LogQL).
- Validate the traces pipeline (send OTLP two-span trace, confirm collector debug output).
- Build a unified "Production Overview" Grafana dashboard and compare your configs with the reference repo.

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu VM (or WSL2) + Docker Compose v2 [TODO - run on your machine] |
| docker compose | `docker compose version` → v2.x [TODO - run on your machine] |
| promtool | `promtool check config prometheus.yml` + `promtool check rules alert-rules.yml` → valid [TODO - run on your machine] |
| ansible | N/A for this day |
| helm | N/A for this day |
| Reference repo | `https://github.com/LondheShubham153/observability-for-devops` [TODO - clone on your machine] |
| Files in this folder | `docker-compose.yml`, `prometheus.yml`, `alert-rules.yml`, `loki/loki-config.yml`, `promtail/promtail-config.yml`, `otel-collector/otel-collector-config.yml`, `grafana/provisioning/datasources/datasources.yml`, `grafana/provisioning/dashboards/dashboards.yml` |
| Endpoints | Prometheus `9090`, Node Exporter `9100`, cAdvisor `8080`, Grafana `3000` (admin/admin), Loki `3100`, Promtail `9080` (internal targets UI), OTEL `4317/4318/8889`, Notes App `8000` |

## Solution

### Task 1: Clone and Launch the Reference Stack
Why: one Compose file wires all three pillars together on a shared network with Compose DNS, so every validation below runs against the same setup.

```bash
git clone https://github.com/LondheShubham153/observability-for-devops.git
cd observability-for-devops
docker compose up -d
docker compose ps
# expected [TODO - run on your machine]: 8 services running (see table in Step 6)
```

This folder reproduces that layout: `docker-compose.yml` (8 services), `prometheus.yml` + `alert-rules.yml` at root, `loki/`, `promtail/`, `otel-collector/`, `grafana/provisioning/` subdirectories. Differences from the bare reference listing: `alert-rules.yml` and the `notes-app` scrape job are included (built on Days 73-76), and Grafana admin env is pinned so login is reproducible.

Full stack shape (from `docker-compose.yml` in this folder):

```yaml
# services in this folder: prometheus, notes-app, node-exporter, cadvisor,
# grafana, loki, promtail, otel-collector (8 total) + volumes
# prometheus_data, grafana_data, loki_data
```

![docker compose ps showing 8 services running with explicit container names and latest image tags](images/project-compose-ps.png)

```bash
# Per-service smoke checks [TODO - run on your machine]
curl -s http://localhost:9090/-/healthy
# Expected (example — your values will differ): Prometheus is Healthy.
curl -s http://localhost:9100/metrics | head -5
# Expected (example — your values will differ): node_* help/type lines
curl -s http://localhost:3100/ready
# Expected (example — your values will differ): ready
curl -s http://localhost:8000 > /dev/null && echo "notes-app ok"
docker logs otel-collector 2>&1 | tail -5
```

### Task 2: Validate the Metrics Pipeline
Why: `up` proves scraping works; the rest prove the metrics are actually usable for CPU/memory/container questions.

```promql
# All targets healthy: every series should be 1
up

# Host CPU usage percent
100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)

# Host memory usage percent
(1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes) * 100

# Container CPU percent per container
rate(container_cpu_usage_seconds_total{name!=""}[5m]) * 100

# Top 3 memory-hungry containers
topk(3, container_memory_usage_bytes{name!=""})
```

```bash
# UI check [TODO - run on your machine]: http://localhost:9090/targets
# expected: prometheus, notes-app, node-exporter, cadvisor, otel-collector all UP
# illustrative API check: every series should be 1
curl -s 'http://localhost:9090/api/v1/query?query=up' | head -c 400
```

`prometheus.yml` here keeps the Day 73-76 jobs (`prometheus`, `notes-app`, `node-exporter`, `cadvisor`) plus `otel-collector:8889` and loads `alert-rules.yml` via `rule_files`. If your reference copy names the cAdvisor job `docker` instead of `cadvisor`, that is only a label difference; the target address is the same.

![Prometheus Targets with all 5 jobs UP](images/project-targets-all-up.png)

![Graph tab with up returning 1 for all 5 jobs and the notes-app container CPU query returning data](images/project-promql-validation.png)

### Task 3: Validate the Logs Pipeline
Why: metrics show the spike, logs show the cause; generating traffic first guarantees Loki has something to return.

```bash
for i in $(seq 1 50); do
  curl -s http://localhost:8000 > /dev/null
  curl -s http://localhost:8000/api/ > /dev/null
done
curl -s http://localhost:9080/targets | head -30
```

```logql
{job="docker"}
{container_name="notes-app"}
{job="docker"} |= "error"
{container_name="notes-app"} |= "GET"
sum by (container_name) (rate({job="docker"}[5m]))
```

In Grafana Explore select the Loki datasource and run each query [TODO - run on your machine]. `promtail/promtail-config.yml` here tails `/var/lib/docker/containers/*/*-json.log` with the `docker: {}` stage (same as Day 75); the reference repo config is equivalent, differing at most in extra label stages. If Explore shows no data, check the time range (last 30 min) and that traffic was generated after Promtail started.

![Grafana Explore (Loki) running {container_name="notes-app"} and showing notes-app log lines](images/project-explore-logs.png)

### Task 4: Validate the Traces Pipeline
Why: a two-span trace with a shared `traceId` and a `parentSpanId` proves parent-child linkage, not just single-span intake.

```bash
# Send a 2-span trace (HTTP request -> DB query) [TODO - run on your machine]
curl -X POST http://localhost:4318/v1/traces \
  -H "Content-Type: application/json" \
  -d '{
    "resourceSpans": [{
      "resource": {
        "attributes": [{
          "key": "service.name",
          "value": { "stringValue": "notes-app" }
        }]
      },
      "scopeSpans": [{
        "spans": [{
          "traceId": "aaaabbbbccccdddd1111222233334444",
          "spanId": "1111222233334444",
          "name": "GET /api/notes",
          "kind": 2,
          "startTimeUnixNano": "1700000000000000000",
          "endTimeUnixNano": "1700000000150000000",
          "attributes": [
            { "key": "http.method", "value": { "stringValue": "GET" } },
            { "key": "http.route", "value": { "stringValue": "/api/notes" } },
            { "key": "http.status_code", "value": { "intValue": "200" } }
          ],
          "status": { "code": 1 }
        },
        {
          "traceId": "aaaabbbbccccdddd1111222233334444",
          "spanId": "5555666677778888",
          "parentSpanId": "1111222233334444",
          "name": "SELECT notes FROM database",
          "kind": 3,
          "startTimeUnixNano": "1700000000020000000",
          "endTimeUnixNano": "1700000000120000000",
          "attributes": [
            { "key": "db.system", "value": { "stringValue": "sqlite" } },
            { "key": "db.statement", "value": { "stringValue": "SELECT * FROM notes" } }
          ]
        }]
      }]
    }]
  }'

docker logs otel-collector 2>&1 | grep -A 20 "GET /api/notes"
# expected: both spans, shared traceId, parent-child link, durations ~150ms / ~100ms
```

`kind: 2` = CLIENT, `kind: 3` = internal work; `status.code: 1` = OK. `otel-collector/otel-collector-config.yml` here matches Day 76 (OTLP in, Prometheus + debug out); the reference config is functionally identical for this exercise.

![collector debug output with the GET /api/notes parent span and SELECT child span sharing one trace ID](images/project-otel-trace.png)

### Task 5: Build a Unified "Production Overview" Dashboard
Why: one screen combining all three pillars is the handoff artifact; separate tabs hide correlations.

Create Dashboard "Production Overview -- Observability Stack", time range last 30 min, refresh 10s [TODO - run on your machine]:

| Row | Panel | Type | Query |
|-----|-------|------|-------|
| 1 System | CPU Usage | Gauge | `100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)` |
| 1 System | Memory Usage | Gauge | `(1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes) * 100` |
| 1 System | Disk Usage | Gauge | `(1 - node_filesystem_avail_bytes{mountpoint="/"} / node_filesystem_size_bytes{mountpoint="/"}) * 100` |
| 1 System | Targets Up | Stat | `sum(up)` and `count(up)` |
| 2 Containers | Container CPU | Time series | `rate(container_cpu_usage_seconds_total{name!=""}[5m]) * 100`, legend `{{name}}` |
| 2 Containers | Container Memory | Bar chart | `container_memory_usage_bytes{name!=""} / 1024 / 1024`, legend `{{name}}` |
| 2 Containers | Container Count | Stat | `count(container_last_seen{name!=""})` |
| 3 Logs (Loki) | App Logs | Logs | `{container_name="notes-app"}` |
| 3 Logs (Loki) | Error Rate | Time series | `sum(rate({job="docker"} \|= "error" [5m]))` |
| 3 Logs (Loki) | Log Volume | Time series | `sum by (container_name) (rate({job="docker"}[5m]))` |
| 4 Services | Scrape Duration | Time series | `prometheus_target_interval_length_seconds{quantile="0.99"}` |
| 4 Services | OTEL Metrics | Stat | `otelcol_receiver_accepted_metric_points` (if present) |

Export JSON (Share > Export) for dashboard-as-code once it looks right. Keep the JSON in Git next to the Compose file so the handoff reproduces the exact panels, thresholds, and refresh interval.
Time-range tip: if Loki panels show gaps, widen to last 1h once to confirm data exists, then narrow back to 30 min for incident use.

!["Production Overview — Observability Stack" dashboard with system, containers, logs and services rows at a 30-minute range and 10s refresh](images/project-production-overview.png)

### Task 6: Compare Your Stack with the Reference and Document
Why: the comparison turns four days of incremental files into one deliberate handoff; the production list shows what learning setups omit.

| Component | Your version (this folder) | Reference repo | Differences |
|-----------|---------------------------|----------------|-------------|
| `prometheus.yml` | Root, 5 jobs + `rule_files` | Root | Same jobs; reference may name cAdvisor job `docker`; alert file added Day 76 |
| `alert-rules.yml` | Root, 5 rules | You add it | Identical content; HighCPU paren bug from README fixed here |
| `loki/loki-config.yml` | `loki/` | `loki/` | Same tsdb/filesystem single-tenant config from Day 75 |
| `promtail/promtail-config.yml` | `promtail/` | `promtail/` | Same docker scrape + `docker: {}` stage from Day 75 |
| `otel-collector/otel-collector-config.yml` | `otel-collector/` | `otel-collector/` | Same OTLP/batch/prometheus+debug pipelines from Day 76 |
| `grafana/provisioning/datasources/datasources.yml` | Prometheus + Loki | Same | Reference may add extra provisioned dashboards |
| `docker-compose.yml` | 8 services | 8 services | Same; `restart: unless-stopped` everywhere, `monitoring` network implicit |

Concept map:

| Day | What you built |
|-----|---------------|
| 73 | Prometheus, PromQL, metrics fundamentals |
| 74 | Node Exporter, cAdvisor, Grafana dashboards |
| 75 | Loki, Promtail, LogQL, log-metric correlation |
| 76 | OTEL Collector, traces, Prometheus + Grafana alerting |
| 77 | Full-stack integration, unified dashboard, handoff docs |

Production additions: Alertmanager (routing, inhibition, silences to Slack/PagerDuty), Tempo/Jaeger for trace storage instead of debug, TLS + auth on Prometheus/Grafana/Loki, Loki retention/compactor limits and S3 storage, Prometheus retention/federation and HA pair, resource limits and healthchecks on every service, dashboard/alerts as code in Git.

Managed comparison: Datadog/New Relic/CloudWatch buy you hosted scale, APM auto-instrumentation, and built-in on-call, at per-host/span cost and less query control. This Compose stack buys you zero license cost, full PromQL/LogQL portability, and local learning, at the price of running storage, retention, auth, and HA yourself.

```bash
# Only when done exploring [TODO - run on your machine]
docker compose down -v
# -v deletes prometheus_data, grafana_data, loki_data
```

## Commands Used

```bash
git clone https://github.com/LondheShubham153/observability-for-devops.git
docker compose up -d
docker compose ps
curl -s http://localhost:9090/-/healthy
curl -s http://localhost:9100/metrics | head -5
curl -s http://localhost:3100/ready
curl -s http://localhost:8000 > /dev/null && echo "notes-app ok"
docker logs otel-collector 2>&1 | tail -5
for i in $(seq 1 50); do curl -s http://localhost:8000 > /dev/null; curl -s http://localhost:8000/api/ > /dev/null; done
curl -s http://localhost:9080/targets | head -30
curl -X POST http://localhost:4318/v1/traces -H "Content-Type: application/json" -d '{"resourceSpans":[]}'
docker logs otel-collector 2>&1 | grep -A 20 "GET /api/notes"
docker compose logs prometheus | tail -20
docker compose down -v
```

## Verification

- `docker compose ps` shows all 8 services running.
- Prometheus Targets page shows 5 jobs UP (`prometheus`, `notes-app`, `node-exporter`, `cadvisor`, `otel-collector`).
- All 5 PromQL queries in Step 2 return data.
- After traffic generation, Grafana Explore (Loki) returns lines for `{job="docker"}` and `{container_name="notes-app"}`.
- `curl -s http://localhost:9080/targets` shows the `docker` job watching log files.
- Collector logs contain both spans of the `GET /api/notes` trace with parent-child linkage.
- "Production Overview" dashboard renders all four rows with 10s refresh.
- Config comparison table completed; `docker compose down -v` only run when finished.

## Key Learnings
- The 8-service shape: exporters/agents (node-exporter, cAdvisor, Promtail, OTEL) -> stores (Prometheus, Loki) -> Grafana; notes-app is the traffic source.
- Compose DNS (`http://loki:3100`, `otel-collector:8889`) is the glue; `localhost:` URLs only work from the host.
- PromQL `up`, `rate()`, `topk()` cover health, utilization, and noisy-neighbor questions with five queries.
- LogQL mirrors that: stream selector first, then `|=`, `|~`, `rate()`/`count_over_time()`.
- Traces need shared `traceId` + `parentSpanId` to be useful; single spans without linkage are just structured logs.
- Unified dashboards cut MTTR: same time picker for a CPU spike and its log evidence.
- Reference repos accelerate but hide decisions; diffing each file teaches what is load-bearing versus cosmetic.
- This stack is observability, not just monitoring: metrics tell you something is wrong, logs why, traces where.

## Troubleshooting / Gotchas
- Service fails to start: `docker compose logs <service>` first; most common is a bad volume path (`./loki/loki-config.yml` must exist before `up`).
- Grafana "No data" on Loki panels: traffic generated before Promtail/Loki were ready, or wrong time range; re-run the traffic loop and set last 30 min.
- `otelcol_receiver_accepted_metric_points` missing: normal until OTLP metrics arrive; send the Day 76 metric curl first.
- cAdvisor job named `docker` vs `cadvisor`: only the `job` label changes; alerts/dashboards filtering on `job` must match the actual name.
- `docker compose down -v` destroys history: dashboards (unless exported), Prometheus data, Loki chunks. Use plain `down` to keep volumes.
- Notes-app API paths differ by version: `http://localhost:8000/api/` may 404 on some tags; any `curl` to `:8000` still generates usable logs.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
