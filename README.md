# Cluster Ops Console

Lightweight, real-time multi-node Docker Swarm & Traefik v3 topology dashboard with automated telemetry, backup monitoring, and SRE operations pipelines.

## Features
- **Real-time Node Telemetry**: Hardware metrics (CPU, RAM, Disk) across physical nodes.
- **Traefik v3 Ingress Routing**: Automated discovery of Swarm microservices and domain mapping.
- **Automation Pipelines Matrix**: Live visibility of backup freshness, systemd timers, cluster-guard health audits, and AI agent status.
- **Zero-Dependency Core**: Standard Python library implementation with Lucide vector icons and dark/light mode UI.

## Quick Start
```bash
docker run -d -p 8080:8080 \
  -e ADMIN_PASSWORD=your_password \
  -e OPS_READ_TOKEN=replace_with_random_read_token \
  -e OPS_WRITE_TOKEN=replace_with_random_write_token \
  -e DOCKER_SOCKET=/run/cluster-docker-readonly/docker.sock \
  -v /run/cluster-docker-readonly:/run/cluster-docker-readonly:ro \
  -v /etc/cluster/ops-ssh:/root/.ssh:ro \
  ghcr.io/wefewe/cluster-ops:latest
```

Production uses a host-owned Docker metadata allowlist and a dedicated SSH key
restricted to the fixed `cluster-telemetry.py` operation. It does not mount root
SSH credentials or the unrestricted Docker socket. Missing telemetry is UNKNOWN;
router existence, entrypoint reachability, and application readiness are separate.

Run `python -m pytest -q` before publishing. The frontend uses its committed
lockfile (`npm ci`).
