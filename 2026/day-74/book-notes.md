## Day 74 — Node Exporter, cAdvisor, and Grafana Dashboards

**Task**

- Add Node Exporter for host CPU/memory/disk/network metrics and scrape it from Prometheus.
- Add cAdvisor for per-container CPU/memory/network metrics and scrape it.
- Run Grafana, wire Prometheus as datasource (UI + YAML provisioning).
- Build a custom dashboard (CPU, memory, container, disk panels) and import community dashboards 1860 and 193.
- Document exporter differences and provisioning benefits.

![Targets page with prometheus, notes-app, node-exporter, cadvisor all UP.](images/prometheus-targets-4up.png)

*Figure 74.1 — Targets page with prometheus, notes-app, node-exporter, cadvisor all UP.*

### Solution

#### Task 1: Add Node Exporter for Host Metrics

WHY it matters: apps expose their own metrics, but only the kernel knows host CPU, memory, filesystem, and NIC counters; Node Exporter publishes `/proc` + `/sys` as Prometheus text.

Volume meaning: `/proc` → kernel/process stats (CPU, memory), `/sys` → hardware/driver details, `/` → filesystem usage. All read-only — the exporter never writes. The `--path.*` flags tell the binary where those host paths are mounted inside the container.

Host queries to try in Prometheus (`http://localhost:9090/graph`):

CPU gauge formula explained: `rate(node_cpu_seconds_total{mode="idle"}[5m])` is idle-seconds per second (≈ fraction idle); `avg(...)` averages cores; `100 - avg * 100` flips idle fraction to busy percent. Memory formula: `MemAvailable` already accounts for reclaimable cache, so `1 - Available/Total` is the honest usage ratio.

![`curl localhost:9100/metrics` head output.](images/node-exporter-metrics.png)

*Figure 74.2 — `curl localhost:9100/metrics` head output.*

#### Task 2: Add cAdvisor for Container Metrics

WHY it matters: Node Exporter sees the host, not per-container cgroup usage; cAdvisor reads the Docker socket + cgroups and exposes `container_*` series so you can find the noisy neighbor.

Container queries:

`{name!=""}` drops aggregated/system rollups (empty-name series) so only named containers remain.

![cAdvisor UI (`localhost:8080`) Docker Containers view.](images/cadvisor-ui.png)

*Figure 74.3 — cAdvisor UI (`localhost:8080`) Docker Containers view.*

| Exporter | Metric prefix | Sees | Data source | Answers |
|----------|--------------|------|-------------|---------|
| Node Exporter | `node_*` | Host: CPU modes, memory, filesystem, NIC, systemd | `/proc`, `/sys`, `/` | "Is the host saturated?" |
| cAdvisor | `container_*` | Each container: CPU seconds, RSS, throttling, blkio, net | Docker socket + cgroups | "Which container is eating memory/CPU?" |

Use Node Exporter for capacity ("disk 90% full"), cAdvisor for attribution ("grafana uses 3× prometheus memory").

#### Task 3: Set Up Grafana

WHY it matters: PromQL tables do not scale to on-call; Grafana gives shared graphs, thresholds, and one pane for metrics (today) and logs (Day 75).

![Prometheus datasource "Successfully queried the Prometheus API".](images/grafana-datasource-ok.png)

*Figure 74.4 — Prometheus datasource "Successfully queried the Prometheus API".*

Use `http://prometheus:9090` (Compose DNS), not `localhost`, because Grafana runs inside its own container — `localhost` there means the Grafana container itself.

| Datasource setup | Repeatable? | Versioned? | Survives `down -v`? |
|-----------------|-------------|-----------|---------------------|
| UI clicks | No — per-machine manual work | No | No (stored in `grafana_data` volume only) |
| YAML provisioning | Yes — one restart reproduces it | Yes — committed to Git, works in CI | Yes — re-created from files |

#### Task 4: Build Your First Dashboard

WHY it matters: five hand-built panels teach PromQL-to-visual mapping; community IDs 1860/193 give production depth instantly. Save yours as "DevOps Observability Overview".

!["DevOps Observability Overview" with 5 panels and data.](images/custom-dashboard.png)

*Figure 74.5 — "DevOps Observability Overview" with 5 panels and data.*

Panel-type reasoning: Gauges for current % with thresholds (at-a-glance health), time series for trends (spike correlation), bar chart for per-container comparison, stat for a single % number. Set legend to `{{name}}` on container panels so each line/bar is labeled.

#### Task 5: Auto-Provision Datasources with YAML

Covered in Task 3 config above — the production point: provisioning makes `docker compose up -d grafana` on any machine yield the same datasource without clicks. UI edits are for experiments; files are for production. The `dashboards/` provisioning directory (created alongside) works the same way for dashboard JSON on Day 77.

#### Task 6: Import a Community Dashboard

WHY it matters: Node Exporter Full (1860) has dozens of CPU/memory/disk/network panels built on the same metrics you queried manually — the team standard, not a demo.

![imported Node Exporter Full (ID 1860).](images/dashboard-1860.png)

*Figure 74.6 — imported Node Exporter Full (ID 1860).*

Your full `docker-compose.yml` now has: `prometheus`, `notes-app` (Day 73), `node-exporter`, `cadvisor`, `grafana`.

### Verification

- `curl -s http://localhost:9100/metrics | head -20` returns `node_*` lines; Prometheus Targets shows `node-exporter` UP.
- `curl -s http://localhost:8080/metrics | head -5` returns `container_*`; Targets shows `cadvisor` UP.
- `http://localhost:3000` logs in; Connections > Data Sources shows Prometheus "Successfully queried the Prometheus API".
- Custom dashboard renders all 5 panels with data (no "No data").
- Imported dashboard 1860 and 193 load with CPU/memory/disk/container rows.
- `docker compose ps` shows `prometheus`, `notes-app`, `node-exporter`, `cadvisor`, `grafana` all running.
- Deleting and recreating Grafana keeps the datasource (provisioned from YAML + `grafana_data` volume).

![imported Docker/cAdvisor (ID 193).](images/dashboard-193.png)

*Figure 74.7 — imported Docker/cAdvisor (ID 193).*

### Key Learnings

- `node_*` = host, `container_*` = containers; filter `{name!=""}` to drop aggregated cAdvisor rollups.
- Node Exporter needs host `/proc`, `/sys`, `/` read-only mounts plus `--path.*` flags pointing at them.
- cAdvisor needs `docker.sock` + `/sys` + `/var/lib/docker` to enumerate containers.
- Grafana-to-Prometheus URL is `http://prometheus:9090` via Compose networking.
- Provisioning (`grafana/provisioning/datasources/datasources.yml`, `apiVersion: 1`) makes datasources declarative.
- Community dashboards (1860 Node Exporter Full, 193 Docker/cAdvisor) are standard starting points, not final answers.
- Memory % = `(1 - MemAvailable/MemTotal)*100`; CPU % = `100 - avg(rate(idle[5m]))*100`.
- On Docker Desktop/macOS, host metrics reflect the Linux VM, not the Mac itself.

### Troubleshooting / Gotchas

- "No data" in Grafana: test the same PromQL in the Prometheus UI first. Cause: wrong datasource URL (`localhost` instead of `prometheus`) or bad label filter. Fix: set URL to `http://prometheus:9090`, re-run query in Prometheus to confirm series exist.
- cAdvisor image pull fails: `gcr.io/cadvisor/cadvisor:latest` flaps. Fix: `docker pull` retry or pin a tag like `:v0.49.1`.
- Node Exporter empty filesystem metrics: the `mount-points-exclude` regex needs `$$` escaped as `$` in Compose vs plain YAML. Fix: use the single-`$` form from the file in this folder.
- Provisioning ignored: mount path must be exactly `/etc/grafana/provisioning` and Grafana restarted after edits. Fix: check the volume line, run `docker compose up -d grafana`.
- Port 8080 clash (common with other apps): host side already bound. Fix: remap to `8081:8080` and update the scrape target port to match.
- High cardinality: never add user IDs/request IDs as Prometheus labels. Fix: keep `name`, `job`, `mountpoint`, `mode` level labels only.
- Gauges mis-queried with `rate()`: applying `rate()` to `node_memory_*` gives nonsense. Fix: use direct values or `avg_over_time()` for gauges.

**Code for this day:** [`docker-compose.yml`](code/docker-compose.yml), [`grafana/provisioning/datasources/datasources.yml`](code/grafana/provisioning/datasources/datasources.yml), [`prometheus.yml`](code/prometheus.yml)


---


<a id="day-75-log-management-with-loki-and-promtail"></a>
