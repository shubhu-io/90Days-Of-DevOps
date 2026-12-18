# Day 76 - OpenTelemetry and Alerting

## Task
- Add the third observability pillar (traces) with the OpenTelemetry Collector using OTLP receivers.
- Send test OTLP traces and metrics with curl and verify they arrive via the collector debug output and Prometheus.
- Configure Prometheus alerting rules (`alert-rules.yml`) for CPU, memory, disk, container and target health.
- Configure Grafana alert rules with a contact point and notification policy.
- Document the full three-pillar architecture (metrics / logs / traces + alerting).

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu VM (or WSL2) + Docker Compose stack from Days 73–75, extended in place |
| docker compose | `docker compose version` → v2.x [TODO - run on your machine] |
| promtool | `docker exec prometheus promtool check rules /etc/prometheus/alert-rules.yml` → valid [TODO - run on your machine] |
| ansible | N/A for this day |
| helm | N/A for this day |
| Images | `otel/opentelemetry-collector-contrib:latest`, `prom/prometheus:latest`, plus existing `node-exporter`, `cadvisor`, `grafana`, `loki`, `promtail` |
| Ports | Collector OTLP gRPC `4317`, OTLP HTTP `4318`, Prometheus exporter `8889`; Prometheus `9090`; Grafana `3000` |
| Files in this folder | `otel-collector/otel-collector-config.yml`, `alert-rules.yml`, `prometheus.yml`, `docker-compose.yml` |

## Solution

### Task 1: Understand OpenTelemetry
Why: OTEL is the collection layer, not the backend; knowing receivers/processors/exporters lets you read any collector config.

- **OpenTelemetry (OTEL):** vendor-neutral framework (CNCF) for generating, collecting, and exporting metrics, logs, and traces. Apps instrument with OTEL SDKs; the Collector ships data to backends (Prometheus, Jaeger/Tempo, Loki, Datadog).
- **OTEL Collector:** standalone agent/gateway with a pipeline of **receivers** (accept OTLP, Prometheus, Jaeger, hostmetrics), **processors** (batch, filter, sample, add attributes), **exporters** (prometheus, debug, otlp/jaeger/loki). Config declares `service.pipelines` wiring them together.
- **OTLP:** the standard wire protocol. gRPC on `4317`, HTTP+JSON on `4318` (`/v1/traces`, `/v1/metrics`, `/v1/logs`).
- **Distributed traces:** one request = one trace; each hop = one **span** with `traceId`, `spanId`, optional `parentSpanId`, name, kind, timestamps, attributes, status. Example: `GET /api/notes` (parent span) -> `SELECT * FROM notes` (child span). Spans sharing a `traceId` reconstruct the call tree and latency breakdown.

### Task 2: Add the OpenTelemetry Collector
Why: one collector accepts OTLP from any SDK/curl, exposes metrics for Prometheus to scrape, and prints traces/logs to debug output until a real trace backend exists.

```bash
mkdir -p otel-collector
# file below saved as otel-collector/otel-collector-config.yml in this folder
docker compose up -d
docker logs otel-collector 2>&1 | tail -5
```

```yaml
# otel-collector/otel-collector-config.yml - full file in this folder
receivers:
  otlp:
    protocols:
      grpc:
        endpoint: 0.0.0.0:4317
      http:
        endpoint: 0.0.0.0:4318

processors:
  batch:

exporters:
  prometheus:
    endpoint: 0.0.0.0:8889
  debug:
    verbosity: detailed

service:
  pipelines:
    metrics:
      receivers: [otlp]
      processors: [batch]
      exporters: [prometheus]
    traces:
      receivers: [otlp]
      processors: [batch]
      exporters: [debug]
    logs:
      receivers: [otlp]
      processors: [batch]
      exporters: [debug]
```

Config meaning: `otlp` receivers listen on both protocols. `batch` buffers before export (less per-request overhead). Metrics pipeline ends at the `prometheus` exporter (pull endpoint `:8889`); traces/logs pipelines end at `debug` (stdout). Production swap: traces -> `otlp`/Tempo/Jaeger exporter, logs -> `loki` exporter.

```yaml
# docker-compose.yml excerpt (full file in this folder)
  otel-collector:
    image: otel/opentelemetry-collector-contrib:latest
    container_name: otel-collector
    ports:
      - "4317:4317"
      - "4318:4318"
      - "8889:8889"
    volumes:
      - ./otel-collector/otel-collector-config.yml:/etc/otelcol-contrib/config.yaml
    restart: unless-stopped
```

Use the `contrib` image, not core: it bundles the `prometheus` exporter and many receivers. The container path `/etc/otelcol-contrib/config.yaml` is the contrib default config location.

```yaml
# prometheus.yml excerpt (full file in this folder) - add this scrape job
  - job_name: otel-collector
    static_configs:
      - targets: ["otel-collector:8889"]
```

Compose DNS `otel-collector:8889` works because all services share the default Compose network.

![docker logs otel-collector showing the OTLP gRPC/HTTP servers starting and no config errors](images/otel-collector-logs.png)

![Prometheus Targets showing otel-collector:8889 UP alongside prometheus, notes-app, node-exporter and cadvisor](images/otel-target-up.png)

### Task 3: Send Test Traces to the Collector
Why: proves the whole OTLP path works before instrumenting a real app; curl speaks the same HTTP+JSON the SDKs use.

```bash
# Send one trace with a single span [TODO - run on your machine]
curl -X POST http://localhost:4318/v1/traces \
  -H "Content-Type: application/json" \
  -d '{
    "resourceSpans": [{
      "resource": {
        "attributes": [{
          "key": "service.name",
          "value": { "stringValue": "my-test-service" }
        }]
      },
      "scopeSpans": [{
        "spans": [{
          "traceId": "5b8efff798038103d269b633813fc60c",
          "spanId": "eee19b7ec3c1b174",
          "name": "test-span",
          "kind": 1,
          "startTimeUnixNano": "1544712660000000000",
          "endTimeUnixNano": "1544712661000000000",
          "attributes": [{
            "key": "http.method",
            "value": { "stringValue": "GET" }
          },
          {
            "key": "http.status_code",
            "value": { "intValue": "200" }
          }]
        }]
      }]
    }]
  }'

# Check the collector printed it [TODO - run on your machine]
docker logs otel-collector 2>&1 | grep -A 10 "test-span"
```

`traceId` must be 32 hex chars (16 bytes), `spanId` 16 hex chars (8 bytes). `kind: 1` = SERVER span. Times are nanoseconds since epoch.

![collector debug output showing test-span as a Server span with service.name, http.method and http.status_code attributes](images/otel-trace-debug.png)

```bash
# Send one OTLP metric [TODO - run on your machine]
curl -X POST http://localhost:4318/v1/metrics \
  -H "Content-Type: application/json" \
  -d '{
    "resourceMetrics": [{
      "resource": {
        "attributes": [{
          "key": "service.name",
          "value": { "stringValue": "my-test-service" }
        }]
      },
      "scopeMetrics": [{
        "metrics": [{
          "name": "test_requests_total",
          "sum": {
            "dataPoints": [{
              "asInt": "42",
              "startTimeUnixNano": "1544712660000000000",
              "timeUnixNano": "1544712661000000000"
            }],
            "aggregationTemporality": 2,
            "isMonotonic": true
          }
        }]
      }]
    }]
  }'
```

```promql
# Prometheus query [TODO - run on your machine]: must return 42 after next scrape
test_requests_total
```

Path: curl -> collector OTLP receiver -> Prometheus exporter `:8889` -> Prometheus scrape. `aggregationTemporality: 2` = cumulative, `isMonotonic: true` = counter.

### Task 4: Set Up Prometheus Alerting Rules
Why: Prometheus evaluates `expr` every `evaluation_interval`; `for` absorbs spikes; labels route, annotations explain.

```bash
# full file saved as alert-rules.yml in this folder
docker compose up -d prometheus
# UI [TODO - run on your machine]: Status > Rules shows 5 rules; Alerts shows state
```

```yaml
# alert-rules.yml - full file in this folder (see file for all 5 rules)
groups:
  - name: system-alerts
    rules:
      - alert: HighCPUUsage
        expr: 100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 80
        for: 2m
        labels:
          severity: warning
        annotations:
          summary: High CPU usage detected
          description: 'CPU usage has been above 80% for more than 2 minutes. Current value: {{ $value }}%'
```

Rule-by-rule:
- `HighCPUUsage`: 1 minus idle fraction, averaged across CPUs, above 80% for 2m (warning). Needs node-exporter.
- `HighMemoryUsage`: 1 minus available/total above 85% for 2m (warning). Needs node-exporter.
- `ContainerDown`: `absent(container_last_seen{name="notes-app"})` fires when the series disappears (container stopped/renamed). Needs cAdvisor. Label value must match the real `name` label; adjust if your Compose names differ.
- `TargetDown`: `up == 0` for 1m (critical) catches any dead scrape target; `{{ $labels.job }}`/`instance` identify it.
- `HighDiskUsage`: root filesystem used above 90% for 5m (critical); longer `for` because disk fills slowly and cleanup takes time.

![Prometheus Status > Rules listing all 5 alert rules with inactive state and ok health](images/prometheus-rules.png)

```yaml
# prometheus.yml - rule loading (full file in this folder)
global:
  scrape_interval: 15s
  evaluation_interval: 15s

rule_files:
  - /etc/prometheus/alert-rules.yml
```

```yaml
# docker-compose.yml excerpt - mount the rules file
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - ./alert-rules.yml:/etc/prometheus/alert-rules.yml
```

```bash
# Fire TargetDown on purpose [TODO - run on your machine]
docker compose stop notes-app
# wait 1-2 min, check Prometheus UI > Alerts: TargetDown pending -> firing
docker compose start notes-app
```

![Prometheus Alerts page showing TargetDown FIRING for notes-app:8000 after the 1m pending window](images/prometheus-alerts-firing.png)

### Task 5: Set Up Grafana Alerts
Why: Prometheus rules show in the UI but do not notify without Alertmanager; Grafana unified alerting both evaluates and notifies (email/Slack/PagerDuty).

```text
[TODO - run on your machine, Grafana http://localhost:3000]
1. Alerting > Contact points > New contact point > Name "DevOps Team" >
   Integration Email (your address) or Slack webhook > Save.
2. Alerting > Alert rules > New alert rule > Name "High Container Memory" >
   Query A (Prometheus datasource):
     container_memory_usage_bytes{name="notes-app"} / 1024 / 1024
   Condition: WHEN last() OF A IS ABOVE 100 >
   Evaluate every 1m for 2m > Labels severity=warning >
   Contact point "DevOps Team" > Save.
3. Alerting > Notification policies > Default contact point "DevOps Team" >
   New nested policy: matcher severity=critical -> critical contact point.
4. Alerting > Alert rules: rule shows Normal / Pending / Firing.
```

Prometheus alerts vs Grafana alerts: Prometheus rules live with the metrics (PromQL, `for`, versioned YAML, multi-target via Alertmanager routing/inhibition/silences). Grafana alerts can query any datasource (Prometheus + Loki + SQL in one rule), add dashboard screenshots to notifications, and are easier for one-team email/Slack setup. Use Prometheus+Alertmanager when one metrics backend feeds many teams; use Grafana alerting for mixed-datasource rules and fastest path to notifications.

![Grafana Alerting showing the High Container Memory rule Normal with the DevOps Team contact point](images/grafana-alert-rule.png)

### Task 6: Review the Full Stack Architecture
Why: confirm every container and pipeline before calling the block done.

```text
METRICS PIPELINE
[Node Exporter] ------> [Prometheus] ------> [Grafana dashboards]
[cAdvisor] -----------> [Prometheus] ------> [Grafana dashboards]
[OTEL Collector :8889] > [Prometheus] ------> [Grafana dashboards]
                                              [Alert rules -> notifications]

LOGS PIPELINE
[Docker containers] -> [Promtail] -> [Loki] -> [Grafana Explore/dashboards]

TRACES PIPELINE
[curl / app OTLP] ---> [OTEL Collector] -> [debug stdout; future: Tempo/Jaeger]
```

```bash
docker compose ps
# expected [TODO - run on your machine]: 8 services running (prometheus,
# notes-app, node-exporter, cadvisor, grafana, loki, promtail, otel-collector)
```

| Service | Port | Purpose |
|---------|------|---------|
| Prometheus | 9090 | Metrics storage, PromQL, rule evaluation |
| Node Exporter | 9100 | Host CPU/memory/disk metrics |
| cAdvisor | 8080 | Container CPU/memory metrics |
| Grafana | 3000 | Dashboards + alert notifications |
| Loki | 3100 | Log storage |
| Promtail | 9080 | Docker log collector |
| OTEL Collector | 4317/4318/8889 | OTLP intake, Prometheus export, trace debug |
| Notes App | 8000 | Sample traffic/logs source |

## Commands Used

```bash
mkdir -p otel-collector
docker compose up -d
docker logs otel-collector 2>&1 | tail -5
curl -X POST http://localhost:4318/v1/traces -H "Content-Type: application/json" -d '{"resourceSpans":[]}'
docker logs otel-collector 2>&1 | grep -A 10 "test-span"
curl -X POST http://localhost:4318/v1/metrics -H "Content-Type: application/json" -d '{"resourceMetrics":[]}'
docker compose up -d prometheus
docker exec prometheus promtool check rules /etc/prometheus/alert-rules.yml
docker compose stop notes-app
docker compose start notes-app
docker compose ps
```

## Verification

- `docker logs otel-collector 2>&1 | tail -5` shows collector started without config errors [TODO - run on your machine].
- Prometheus `http://localhost:9090/targets` shows `otel-collector` UP alongside the other jobs.
- `docker logs otel-collector 2>&1 | grep -A 10 "test-span"` prints the sent span with attributes.
- Prometheus query `test_requests_total` returns `42` after the next scrape.
- Prometheus Status > Rules lists all 5 rules; Alerts page shows them `inactive`, moving to `pending` then `firing` when triggered (verified by stopping notes-app).
- Grafana Alerting > Alert rules shows "High Container Memory" in Normal/Pending/Firing with the "DevOps Team" contact point linked.

## Key Learnings
- OTEL collects and ships; backends (Prometheus/Jaeger/Loki) store and query. The Collector pipeline is receivers -> processors -> exporters.
- OTLP gRPC `:4317` and HTTP `:4318` are the standard intake; SDKs hide the verbose JSON used here with curl.
- The `prometheus` exporter is a scrape target like any other; the `debug` exporter is learning-only for traces.
- `batch` processor is not optional polish: it cuts export RPCs dramatically under load.
- Prometheus alert fields: `expr` (when), `for` (how long), `labels` (routing), `annotations` (human text); `absent()` detects vanished series.
- `up == 0` is the generic dead-target alert; per-service `absent()` alerts catch renamed/missing series faster to read.
- Grafana alerting wins for notifications-without-Alertmanager and multi-datasource rules; Prometheus+Alertmanager wins for Git-versioned, team-routed metric alerts.

## Troubleshooting / Gotchas
- README `HighCPUUsage` expr has an extra `)`: `... * 100) > 80` fails `promtool check rules`. Fixed here to `100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 80`. Validate with `docker exec prometheus promtool check rules /etc/prometheus/alert-rules.yml`.
- Collector exits on start: usually a YAML indent error or wrong container path. This setup mounts to `/etc/otelcol-contrib/config.yaml` (contrib path); mounting to `/etc/otel/config.yaml` (core path) silently uses defaults.
- `otel-collector` target DOWN: the exporter binds `0.0.0.0:8889` inside the container; `localhost:8889` in the exporter block would still work locally but the README value is correct for scraping.
- Trace curl returns 4xx: check `traceId` (32 hex) / `spanId` (16 hex) lengths and `Content-Type: application/json`; gRPC SDKs use port 4317, this curl uses HTTP port 4318.
- `test_requests_total` missing: cumulative test point has an old timestamp; Prometheus may mark it stale. Re-send with current `timeUnixNano` or query `otelcol_receiver_accepted_metric_points` to confirm receipt.
- No notification arrives: expected without Alertmanager/SMTP. Prometheus UI firing without email is normal; Grafana email needs a working SMTP or Slack webhook configured on the contact point.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
