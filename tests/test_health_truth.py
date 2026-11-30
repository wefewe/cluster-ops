"""Fail-closed dashboard regressions; no live infrastructure required."""
import time
from ops import cluster_data, telemetry


def test_missing_probe_never_defaults_to_green(monkeypatch):
    def docker(path):
        return []
    monkeypatch.setattr(cluster_data, 'get_docker_api', docker)
    monkeypatch.setattr(cluster_data, 'get_traefik_api', lambda: {
        'routers': {'test@swarm': {'rule': 'Host(`test.example`)', 'status': 'enabled'}}})
    monkeypatch.setattr(telemetry, 'domain_ping_cache', {})
    monkeypatch.setattr(telemetry, 'automation_cache', {})
    result = cluster_data.get_cluster_data()
    assert result['routes'][0]['status'] == 'UNKNOWN'
    assert result['routes'][0]['probe_code'] is None
    assert result['summary']['auto_healthy'] is False


def test_workbuddy_unready_is_degraded(monkeypatch):
    monkeypatch.setattr(cluster_data, 'get_docker_api', lambda _: [])
    monkeypatch.setattr(cluster_data, 'get_traefik_api', lambda: {
        'routers': {'workapi@swarm': {'rule': 'Host(`workapi.cwsub.indevs.in`)', 'status': 'enabled'}}})
    monkeypatch.setattr(telemetry, 'domain_ping_cache', {
        'workapi.cwsub.indevs.in': {'code': 302, 'healthy': True, 'latency_ms': 1}})
    monkeypatch.setattr(telemetry, 'automation_cache', {'readiness': {'workbuddy': {'healthy': False}}})
    result = cluster_data.get_cluster_data()
    assert result['routes'][0]['status'] == 'DEGRADED'
    assert result['summary']['auto_healthy'] is False
