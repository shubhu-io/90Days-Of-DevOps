# Day 74 - Node Exporter, cAdvisor, and Grafana Dashboards

## Task

- Add Node Exporter for host CPU/memory/disk/network metrics and scrape it from Prometheus.
- Add cAdvisor for per-container CPU/memory/network metrics and scrape it.
- Run Grafana, wire Prometheus as datasource (UI + YAML provisioning).
- Build a custom dashboard (CPU, memory, container, disk panels) and import community dashboards 1860 and 193.
- Document exporter differences and provisioning benefits.

## Environment

| Component | Value |
|-----------|-------|
| OS | Ubuntu 22.04 / WSL2 + Docker Desktop (Docker Desktop on macOS: host metrics reflect the Linux VM, not the Mac) |
| docker compose | `docker compose version` → v2.x [TODO - run on your machine] |
| promtool | `promtool check config prometheus.yml` → valid [TODO - run on your machine] |
| ansible | N/A for this day |
| helm | N/A for this day |
| Images | `prom/node-exporter:latest`, `gcr.io/cadvisor/cadvisor:latest`, `grafana/grafana-enterprise:latest` (pin tags like `:v1.8.2` / `:v0.49.1` if `latest` breaks) |
| Ports | Prometheus `9090`, Node Exporter `9100`, cAdvisor `8080`, Grafana `3000`, notes-app `8000` |
| Grafana login | `admin` / `admin123` (lab only; change in real use) |
| Files in this folder | `docker-compose.yml`, `prometheus.yml`, `grafana/provisioning/datasources/datasources.yml` |

## Solution

### Task 1: Add Node Exporter for Host Metrics

WHY it matters: apps expose their own metrics, but only the kernel knows host CPU, memory, filesystem, and NIC counters; Node Exporter publishes `/proc` + `/sys` as Prometheus text.

```bash
docker compose up -d node-exporter
curl -s http://localhost:9100/metrics | head -20
# Expected (example — your values will differ): node_cpu_seconds_total{mode="idle",cpu="0"} 12345.67, node_memory_MemTotal_bytes 8.3e+09
curl -s http://localhost:9090/api/v1/targets | grep -o node-exporter
```

```yaml
# excerpt from docker-compose.yml (full file in this folder)
  node-exporter:
    image: prom/node-exporter:latest
    container_name: node-exporter
    ports:
      - "9100:9100"
    volumes:
      - /proc:/host/proc:ro
      - /sys:/host/sys:ro
      - /:/rootfs:ro
    command:
      - '--path.procfs=/host/proc'
      - '--path.sysfs=/host/sys'
      - '--path.rootfs=/rootfs'
      - '--collector.filesystem.mount-points-exclude=^/(sys|proc|dev|host|etc)($|/)'
    restart: unless-stopped
```

Volume meaning: `/proc` → kernel/process stats (CPU, memory), `/sys` → hardware/driver details, `/` → filesystem usage. All read-only — the exporter never writes. The `--path.*` flags tell the binary where those host paths are mounted inside the container.

```yaml
# excerpt from prometheus.yml (full file in this folder)
  - job_name: "node-exporter"
    static_configs:
      - targets: ["node-exporter:9100"]
```

Host queries to try in Prometheus (`http://localhost:9090/graph`):

```promql
# CPU: seconds spent idle per core
node_cpu_seconds_total{mode="idle"}

# Memory: total vs available
node_memory_MemTotal_bytes
node_memory_MemAvailable_bytes

# Memory usage percentage
(1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes) * 100

# Disk usage percentage (all filesystems)
(1 - node_filesystem_avail_bytes / node_filesystem_size_bytes) * 100

# Network receive rate per interface
rate(node_network_receive_bytes_total[5m])
```

CPU gauge formula explained: `rate(node_cpu_seconds_total{mode="idle"}[5m])` is idle-seconds per second (≈ fraction idle); `avg(...)` averages cores; `100 - avg * 100` flips idle fraction to busy percent. Memory formula: `MemAvailable` already accounts for reclaimable cache, so `1 - Available/Total` is the honest usage ratio.

![terminal showing curl localhost:9100/metrics head output with node_cpu_seconds_total, MemAvailable and filesystem metrics](images/node-exporter-metrics.png)

### Task 2: Add cAdvisor for Container Metrics

WHY it matters: Node Exporter sees the host, not per-container cgroup usage; cAdvisor reads the Docker socket + cgroups and exposes `container_*` series so you can find the noisy neighbor.

```bash
docker compose up -d cadvisor
curl -s http://localhost:8080/metrics | head -20
# Expected (example — your values will differ): container_cpu_usage_seconds_total{name="prometheus"} 12.4, container_memory_usage_bytes{name="grafana"} 1.8e+08
# UI [TODO - run on your machine]: http://localhost:8080 -> Docker Containers
```

```yaml
# excerpt from docker-compose.yml (full file in this folder)
  cadvisor:
    image: gcr.io/cadvisor/cadvisor:latest
    container_name: cadvisor
    ports:
      - "8080:8080"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock:ro
      - /sys:/sys:ro
      - /var/lib/docker/:/var/lib/docker:ro
    restart: unless-stopped
```

```yaml
# excerpt from prometheus.yml (full file in this folder)
  - job_name: "cadvisor"
    static_configs:
      - targets: ["cadvisor:8080"]
```

Container queries:

```promql
# CPU usage per container (core-seconds per second)
rate(container_cpu_usage_seconds_total{name!=""}[5m])

# Memory usage per container (bytes)
container_memory_usage_bytes{name!=""}

# Network received bytes per container
rate(container_network_receive_bytes_total{name!=""}[5m])

# Which container uses the most memory?
topk(3, container_memory_usage_bytes{name!=""})
```

`{name!=""}` drops aggregated/system rollups (empty-name series) so only named containers remain.

| Exporter | Metric prefix | Sees | Data source | Answers |
|----------|--------------|------|-------------|---------|
| Node Exporter | `node_*` | Host: CPU modes, memory, filesystem, NIC, systemd | `/proc`, `/sys`, `/` | "Is the host saturated?" |
| cAdvisor | `container_*` | Each container: CPU seconds, RSS, throttling, blkio, net | Docker socket + cgroups | "Which container is eating memory/CPU?" |

Use Node Exporter for capacity ("disk 90% full"), cAdvisor for attribution ("grafana uses 3× prometheus memory").

![cAdvisor Docker Containers view at localhost:8080 listing the five running containers with live CPU, memory and network](images/cadvisor-ui.png)

![Prometheus Status > Targets with prometheus, notes-app, node-exporter and cadvisor all UP](images/prometheus-targets-4up.png)

### Task 3: Set Up Grafana

WHY it matters: PromQL tables do not scale to on-call; Grafana gives shared graphs, thresholds, and one pane for metrics (today) and logs (Day 75).

```bash
docker compose up -d grafana
curl -s http://localhost:3000/login | head -c 100
# UI [TODO - run on your machine]: http://localhost:3000 (admin/admin123)
# Connections > Data Sources > Add > Prometheus > URL http://prometheus:9090 > Save & Test
# Expected: "Successfully queried the Prometheus API"
```

Use `http://prometheus:9090` (Compose DNS), not `localhost`, because Grafana runs inside its own container — `localhost` there means the Grafana container itself.

```yaml
# grafana/provisioning/datasources/datasources.yml (full file in this folder)
apiVersion: 1

datasources:
  - name: Prometheus
    type: prometheus
    access: proxy
    url: http://prometheus:9090
    isDefault: true
    editable: false
```

```yaml
# Grafana service excerpt (provisioning mount included, full file in this folder)
  grafana:
    image: grafana/grafana-enterprise:latest
    container_name: grafana
    ports:
      - "3000:3000"
    volumes:
      - grafana_data:/var/lib/grafana
      - ./grafana/provisioning:/etc/grafana/provisioning
    environment:
      - GF_SECURITY_ADMIN_USER=admin
      - GF_SECURITY_ADMIN_PASSWORD=admin123
    restart: unless-stopped
```

```bash
mkdir -p grafana/provisioning/datasources grafana/provisioning/dashboards
docker compose up -d grafana
# Connections > Data Sources now lists Prometheus with no clicks
```

| Datasource setup | Repeatable? | Versioned? | Survives `down -v`? |
|-----------------|-------------|-----------|---------------------|
| UI clicks | No — per-machine manual work | No | No (stored in `grafana_data` volume only) |
| YAML provisioning | Yes — one restart reproduces it | Yes — committed to Git, works in CI | Yes — re-created from files |

![Grafana Prometheus datasource test returning Successfully queried the Prometheus API](images/grafana-datasource-ok.png)

### Task 4: Build Your First Dashboard

WHY it matters: five hand-built panels teach PromQL-to-visual mapping; community IDs 1860/193 give production depth instantly. Save yours as "DevOps Observability Overview".

```promql
# Panel 1 — CPU Usage (Gauge, thresholds green <60 yellow <80 red >=80)
100 - (avg(rate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)

# Panel 2 — Memory Usage (Gauge)
(1 - node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes) * 100

# Panel 3 — Container CPU (Time series, legend {{name}})
rate(container_cpu_usage_seconds_total{name!=""}[5m]) * 100

# Panel 4 — Container Memory MB (Bar chart, legend {{name}})
container_memory_usage_bytes{name!=""} / 1024 / 1024

# Panel 5 — Disk Usage (Stat)
(1 - node_filesystem_avail_bytes{mountpoint="/"} / node_filesystem_size_bytes{mountpoint="/"}) * 100
```

Panel-type reasoning: Gauges for current % with thresholds (at-a-glance health), time series for trends (spike correlation), bar chart for per-container comparison, stat for a single % number. Set legend to `{{name}}` on container panels so each line/bar is labeled.

![DevOps Observability Overview dashboard with CPU, memory, container, network and disk panels](images/custom-dashboard.png)

### Task 5: Auto-Provision Datasources with YAML

Covered in Task 3 config above — the production point: provisioning makes `docker compose up -d grafana` on any machine yield the same datasource without clicks. UI edits are for experiments; files are for production. The `dashboards/` provisioning directory (created alongside) works the same way for dashboard JSON on Day 77.

### Task 6: Import a Community Dashboard

WHY it matters: Node Exporter Full (1860) has dozens of CPU/memory/disk/network panels built on the same metrics you queried manually — the team standard, not a demo.

```bash
docker compose ps
# expected (example): prometheus, notes-app, node-exporter, cadvisor, grafana all "running"
# Dashboards > New > Import > 1860 (Node Exporter Full) > select Prometheus > Import
# Dashboards > New > Import > 193 (Docker / cAdvisor) > select Prometheus > Import
```

Your full `docker-compose.yml` now has: `prometheus`, `notes-app` (Day 73), `node-exporter`, `cadvisor`, `grafana`.

![imported Node Exporter Full dashboard (ID 1860) with CPU, memory, network and filesystem panels](images/dashboard-1860.png)

![imported Docker and system monitoring dashboard (ID 193) with container stats and a per-container table](images/dashboard-193.png)

## Commands Used

```bash
docker compose up -d node-exporter
curl -s http://localhost:9100/metrics | head -20
docker compose up -d cadvisor
curl -s http://localhost:8080/metrics | head -20
docker compose up -d grafana
curl -s http://localhost:3000/login | head -c 100
mkdir -p grafana/provisioning/datasources grafana/provisioning/dashboards
docker compose up -d grafana
docker compose ps
curl -s http://localhost:9090/api/v1/targets | grep -o node-exporter
docker run --rm -v $PWD:/etc/prometheus prom/prometheus promtool check config /etc/prometheus/prometheus.yml
```

## Verification

- `curl -s http://localhost:9100/metrics | head -20` returns `node_*` lines; Prometheus Targets shows `node-exporter` UP.
- `curl -s http://localhost:8080/metrics | head -5` returns `container_*`; Targets shows `cadvisor` UP.
- `http://localhost:3000` logs in; Connections > Data Sources shows Prometheus "Successfully queried the Prometheus API".
- Custom dashboard renders all 5 panels with data (no "No data").
- Imported dashboard 1860 and 193 load with CPU/memory/disk/container rows.
- `docker compose ps` shows `prometheus`, `notes-app`, `node-exporter`, `cadvisor`, `grafana` all running.
- Deleting and recreating Grafana keeps the datasource (provisioned from YAML + `grafana_data` volume).

## Key Learnings

- `node_*` = host, `container_*` = containers; filter `{name!=""}` to drop aggregated cAdvisor rollups.
- Node Exporter needs host `/proc`, `/sys`, `/` read-only mounts plus `--path.*` flags pointing at them.
- cAdvisor needs `docker.sock` + `/sys` + `/var/lib/docker` to enumerate containers.
- Grafana-to-Prometheus URL is `http://prometheus:9090` via Compose networking.
- Provisioning (`grafana/provisioning/datasources/datasources.yml`, `apiVersion: 1`) makes datasources declarative.
- Community dashboards (1860 Node Exporter Full, 193 Docker/cAdvisor) are standard starting points, not final answers.
- Memory % = `(1 - MemAvailable/MemTotal)*100`; CPU % = `100 - avg(rate(idle[5m]))*100`.
- On Docker Desktop/macOS, host metrics reflect the Linux VM, not the Mac itself.

## Troubleshooting / Gotchas

- "No data" in Grafana: test the same PromQL in the Prometheus UI first. Cause: wrong datasource URL (`localhost` instead of `prometheus`) or bad label filter. Fix: set URL to `http://prometheus:9090`, re-run query in Prometheus to confirm series exist.
- cAdvisor image pull fails: `gcr.io/cadvisor/cadvisor:latest` flaps. Fix: `docker pull` retry or pin a tag like `:v0.49.1`.
- Node Exporter empty filesystem metrics: the `mount-points-exclude` regex needs `$$` escaped as `$` in Compose vs plain YAML. Fix: use the single-`$` form from the file in this folder.
- Provisioning ignored: mount path must be exactly `/etc/grafana/provisioning` and Grafana restarted after edits. Fix: check the volume line, run `docker compose up -d grafana`.
- Port 8080 clash (common with other apps): host side already bound. Fix: remap to `8081:8080` and update the scrape target port to match.
- High cardinality: never add user IDs/request IDs as Prometheus labels. Fix: keep `name`, `job`, `mountpoint`, `mode` level labels only.
- Gauges mis-queried with `rate()`: applying `rate()` to `node_memory_*` gives nonsense. Fix: use direct values or `avg_over_time()` for gauges.

> Cluster names, pod hashes, image tags, run IDs, and timestamps in these images are illustrative. Values from your own run will differ.
