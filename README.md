# GitOps Cloud Platform

A production-style GitOps portfolio project demonstrating
automated application testing, containerisation, security
scanning and Kubernetes continuous delivery.

## Technology Stack

- Python Flask
- Pytest
- Docker
- Gunicorn
- GitHub Actions
- Trivy
- Kubernetes
- Helm
- Argo CD
- Prometheus
- Grafana

## Application Endpoints

| Endpoint | Purpose |
|----------|---------|
| / | Homepage |
| /api/info | Application metadata |
| /health | Liveness probe |
| /ready | Readiness probe |
| /metrics | Prometheus metrics |

## Testing

python -m pytest -v --cov=app --cov-fail-under=90

## Current Test Results

- Tests passed: 6/6
- Code coverage: 95.45%
- Minimum coverage requirement: 90%
