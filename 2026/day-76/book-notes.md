## Day 76 — OpenTelemetry and Alerting

**Task**

- Add the third observability pillar (traces) with the OpenTelemetry Collector using OTLP receivers.
- Send test OTLP traces and metrics with curl and verify they arrive via the collector debug output and Prometheus.
- Configure Prometheus alerting rules (`alert-rules.yml`) for CPU, memory, disk, container and target health.
- Configure Grafana alert rules with a contact point and notification policy.
- Document the full three-pillar architecture (metrics / logs / traces + alerting).

### Solution

#### Task 1: Understand OpenTelemetry

Why: OTEL is the collection layer, not the backend; knowing receivers/processors/exporters lets you read any collector config.

- **OpenTelemetry (OTEL):** vendor-neutral framework (CNCF) for generating, collecting, and exporting metrics, logs, and traces. Apps instrument with OTEL SDKs; the Collector ships data to backends (Prometheus, Jaeger/Tempo, Loki, Datadog).
- **OTEL Collector:** standalone agent/gateway with a pipeline of **receivers** (accept OTLP, Prometheus, Jaeger, hostmetrics), **processors** (batch, filter, sample, add attributes), **exporters** (prometheus, debug, otlp/jaeger/loki). Config declares `service.pipelines` wiring them together.
- **OTLP:** the standard wire protocol. gRPC on `4317`, HTTP+JSON on `4318` (`/v1/traces`, `/v1/metrics`, `/v1/logs`).
- **Distributed traces:** one request = one trace; each hop = one **span** with `traceId`, `spanId`, optional `parentSpanId`, name, kind, timestamps, attributes, status. Example: `GET /api/notes` (parent span) -> `SELECT * FROM notes` (child span). Spans sharing a `traceId` reconstruct the call tree and latency breakdown.

#### Task 2: Add the OpenTelemetry Collector

Why: one collector accepts OTLP from any SDK/curl, exposes metrics for Prometheus to scrape, and prints traces/logs to debug output until a real trace backend exists.

Config meaning: `otlp` receivers listen on both protocols. `batch` buffers before export (less per-request overhead). Metrics pipeline ends at the `prometheus` exporter (pull endpoint `:8889`); traces/logs pipelines end at `debug` (stdout). Production swap: traces -> `otlp`/Tempo/Jaeger exporter, logs -> `loki` exporter.

![`docker logs otel-collector` showing OTLP gRPC/HTTP servers starting without config errors.](images/otel-collector-logs.png)

*Figure 76.1 — `docker logs otel-collector` showing OTLP gRPC/HTTP servers starting without config errors.*

![Prometheus Targets showing `otel-collector:8889` UP.](images/otel-target-up.png)

*Figure 76.2 — Prometheus Targets showing `otel-collector:8889` UP.*

Use the `contrib` image, not core: it bundles the `prometheus` exporter and many receivers. The container path `/etc/otelcol-contrib/config.yaml` is the contrib default config location.

Compose DNS `otel-collector:8889` works because all services share the default Compose network.

#### Task 3: Send Test Traces to the Collector

Why: proves the whole OTLP path works before instrumenting a real app; curl speaks the same HTTP+JSON the SDKs use.

![collector debug output with `test-span` and attributes.](images/otel-trace-debug.png)

*Figure 76.3 — collector debug output with `test-span` and attributes.*

`traceId` must be 32 hex chars (16 bytes), `spanId` 16 hex chars (8 bytes). `kind: 1` = SERVER span. Times are nanoseconds since epoch.

Path: curl -> collector OTLP receiver -> Prometheus exporter `:8889` -> Prometheus scrape. `aggregationTemporality: 2` = cumulative, `isMonotonic: true` = counter.

#### Task 4: Set Up Prometheus Alerting Rules

Why: Prometheus evaluates `expr` every `evaluation_interval`; `for` absorbs spikes; labels route, annotations explain.

![Status > Rules listing all 5 alert rules.](images/prometheus-rules.png)

*Figure 76.4 — Status > Rules listing all 5 alert rules.*

Rule-by-rule:
- `HighCPUUsage`: 1 minus idle fraction, averaged across CPUs, above 80% for 2m (warning). Needs node-exporter.
- `HighMemoryUsage`: 1 minus available/total above 85% for 2m (warning). Needs node-exporter.
- `ContainerDown`: `absent(container_last_seen{name="notes-app"})` fires when the series disappears (container stopped/renamed). Needs cAdvisor. Label value must match the real `name` label; adjust if your Compose names differ.
- `TargetDown`: `up == 0` for 1m (critical) catches any dead scrape target; `{{ $labels.job }}`/`instance` identify it.
- `HighDiskUsage`: root filesystem used above 90% for 5m (critical); longer `for` because disk fills slowly and cleanup takes time.

![Alerts page: `TargetDown` FIRING after `notes-app` stop.](images/prometheus-alerts-firing.png)

*Figure 76.5 — Alerts page: `TargetDown` FIRING after `notes-app` stop.*

#### Task 5: Set Up Grafana Alerts

Why: Prometheus rules show in the UI but do not notify without Alertmanager; Grafana unified alerting both evaluates and notifies (email/Slack/PagerDuty).

Prometheus alerts vs Grafana alerts: Prometheus rules live with the metrics (PromQL, `for`, versioned YAML, multi-target via Alertmanager routing/inhibition/silences). Grafana alerts can query any datasource (Prometheus + Loki + SQL in one rule), add dashboard screenshots to notifications, and are easier for one-team email/Slack setup. Use Prometheus+Alertmanager when one metrics backend feeds many teams; use Grafana alerting for mixed-datasource rules and fastest path to notifications.

![Grafana Alerting `High Container Memory` rule in Normal state with the `DevOps Team` contact point.](images/grafana-alert-rule.png)

*Figure 76.6 — Grafana Alerting `High Container Memory` rule in Normal state with the `DevOps Team` contact point.*

#### Task 6: Review the Full Stack Architecture

Why: confirm every container and pipeline before calling the block done.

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

### Verification

- `docker logs otel-collector 2>&1 | tail -5` shows collector started without config errors (Figure 76.1).
- Prometheus `http://localhost:9090/targets` shows `otel-collector` UP alongside the other jobs.
- `docker logs otel-collector 2>&1 | grep -A 10 "test-span"` prints the sent span with attributes.
- Prometheus query `test_requests_total` returns `42` after the next scrape.
- Prometheus Status > Rules lists all 5 rules; Alerts page shows them `inactive`, moving to `pending` then `firing` when triggered (verified by stopping notes-app).
- Grafana Alerting > Alert rules shows "High Container Memory" in Normal/Pending/Firing with the "DevOps Team" contact point linked.

### Key Learnings

- OTEL collects and ships; backends (Prometheus/Jaeger/Loki) store and query. The Collector pipeline is receivers -> processors -> exporters.
- OTLP gRPC `:4317` and HTTP `:4318` are the standard intake; SDKs hide the verbose JSON used here with curl.
- The `prometheus` exporter is a scrape target like any other; the `debug` exporter is learning-only for traces.
- `batch` processor is not optional polish: it cuts export RPCs dramatically under load.
- Prometheus alert fields: `expr` (when), `for` (how long), `labels` (routing), `annotations` (human text); `absent()` detects vanished series.
- `up == 0` is the generic dead-target alert; per-service `absent()` alerts catch renamed/missing series faster to read.
- Grafana alerting wins for notifications-without-Alertmanager and multi-datasource rules; Prometheus+Alertmanager wins for Git-versioned, team-routed metric alerts.

### Troubleshooting / Gotchas

- README `HighCPUUsage` expr has an extra `)`: `... * 100) > 80` fails `promtool check rules`. Fixed here to `100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100) > 80`. Validate with `docker exec prometheus promtool check rules /etc/prometheus/alert-rules.yml`.
- Collector exits on start: usually a YAML indent error or wrong container path. This setup mounts to `/etc/otelcol-contrib/config.yaml` (contrib path); mounting to `/etc/otel/config.yaml` (core path) silently uses defaults.
- `otel-collector` target DOWN: the exporter binds `0.0.0.0:8889` inside the container; `localhost:8889` in the exporter block would still work locally but the README value is correct for scraping.
- Trace curl returns 4xx: check `traceId` (32 hex) / `spanId` (16 hex) lengths and `Content-Type: application/json`; gRPC SDKs use port 4317, this curl uses HTTP port 4318.
- `test_requests_total` missing: cumulative test point has an old timestamp; Prometheus may mark it stale. Re-send with current `timeUnixNano` or query `otelcol_receiver_accepted_metric_points` to confirm receipt.
- No notification arrives: expected without Alertmanager/SMTP. Prometheus UI firing without email is normal; Grafana email needs a working SMTP or Slack webhook configured on the contact point.

**Code for this day:** [`alert-rules.yml`](code/alert-rules.yml), [`docker-compose.yml`](code/docker-compose.yml), [`otel-collector/otel-collector-config.yml`](code/otel-collector/otel-collector-config.yml), [`prometheus.yml`](code/prometheus.yml)


---


<a id="day-77-observability-project-full-stack-with-docker-compose"></a>
