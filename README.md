# GitOps Cloud Platform — Application

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Flask](https://img.shields.io/badge/Flask-Application-green)
![Docker](https://img.shields.io/badge/Docker-Containerised-blue)
![Coverage](https://img.shields.io/badge/Coverage-95.45%25-brightgreen)
![CI](https://github.com/IAM-NNAMDI/gitops-flask-app/actions/workflows/ci.yaml/badge.svg)

## Project Overview

A production-style GitOps platform demonstrating end-to-end
continuous integration, continuous delivery, container security,
Kubernetes orchestration and application observability.

The platform separates application source code from deployment
configuration to support GitOps-driven application delivery.

## Related Repositories

- Application: https://github.com/IAM-NNAMDI/gitops-flask-app
- GitOps: https://github.com/IAM-NNAMDI/gitops-k8s-config
- Docker Hub: https://hub.docker.com/r/nnamdiudeh/gitops-flask-app

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Flask | Application framework |
| Gunicorn | Application server |
| Pytest | Automated testing |
| Pytest-cov | Code coverage |
| Docker | Containerisation |
| GitHub Actions | Continuous integration |
| Trivy | Vulnerability scanning |
| Docker Hub | Container registry |
| Kubernetes | Container orchestration |
| Helm | Deployment configuration |
| Argo CD | GitOps continuous delivery |
| Prometheus | Metrics collection |
| Grafana | Monitoring dashboards |
| Alertmanager | Alert management |

## Architecture

    Developer
        |
        v
    GitHub Application Repository
        |
        v
    GitHub Actions CI
        |
        +-- Automated Tests
        +-- Coverage Enforcement
        +-- Docker Build
        +-- Trivy Security Scan
        +-- Container Smoke Tests
        |
        v
    Docker Hub Image Publishing
        |
        v
    Automated GitOps Configuration Update
        |
        v
    GitOps Configuration Repository
        |
        v
    Argo CD
        |
        v
    Kubernetes Cluster
        |
        +-- Development
        +-- Staging
        +-- Production
        |
        v
    Prometheus
        |
        +-- Grafana
        +-- Alertmanager

## Repository Structure

    gitops-flask-app/
    |-- .github/
    |   |-- workflows/
    |       |-- ci.yaml
    |-- tests/
    |   |-- test_app.py
    |-- app.py
    |-- Dockerfile
    |-- requirements.txt
    |-- requirements-dev.txt
    |-- .dockerignore
    |-- .gitignore
    |-- README.md

## Application Endpoints

| Endpoint | Description |
|---|---|
| / | Application welcome message |
| /api/info | Version, environment and hostname |
| /health | Application health status |
| /ready | Application readiness status |
| /metrics | Prometheus-compatible metrics |

## Local Development

    git clone https://github.com/IAM-NNAMDI/gitops-flask-app.git
    cd gitops-flask-app
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements-dev.txt
    python app.py

Application URL: http://127.0.0.1:5000

## Automated Testing

    python -m pytest -v --cov=app --cov-report=term-missing --cov-fail-under=90

Recorded results:

- Six automated tests passed.
- Code coverage: 95.45%.
- Minimum pipeline coverage threshold: 90%.

Test coverage includes application responses, metadata,
health checks, readiness checks, metrics and invalid endpoints.

## Containerisation

The application uses:

- Multi-stage Docker builds.
- Python slim base images.
- Non-root container execution.
- Gunicorn application server.
- Container health checks.
- Environment-based configuration.

Build and run on a Docker-enabled machine:

    docker build -t gitops-flask-app:local .
    docker run --rm -p 127.0.0.1:5000:5000 gitops-flask-app:local

## Continuous Integration

The GitHub Actions pipeline implements:

1. Source code checkout.
2. Python dependency installation.
3. Automated application testing.
4. Code coverage enforcement.
5. Docker image build.
6. Trivy vulnerability scanning.
7. Container smoke testing.
8. Docker Hub image publishing.
9. Automated GitOps development image update.

Image publishing and GitOps updates are restricted to
eligible main-branch workflow runs.

The vulnerability scan blocks HIGH and CRITICAL vulnerabilities
covered by the configured scan policy. Unfixed vulnerabilities
are excluded by that policy.

## GitOps Continuous Delivery

Application images use commit-specific SHA tags.

Successful main-branch builds automatically update the
development image tag in the GitOps configuration repository.

Argo CD reconciles Kubernetes resources against the
desired configuration stored in Git.

Implemented GitOps capabilities include:

- Automated synchronisation.
- Resource pruning.
- Self-healing.
- Environment-specific Helm values.
- Independent environment image tags.
- Pull-request-based release promotion.

## Environment Strategy

| Environment | Namespace | Desired replicas |
|---|---|---|
| Development | gitops-dev | 1 |
| Staging | gitops-staging | 2 |
| Production | gitops-prod | 3 |

Development application functionality was verified.

Staging and production configurations were deployed to
the cluster, but pod scheduling was restricted by
available worker CPU capacity.

## Security Controls

- Non-root container execution.
- Automated vulnerability scanning.
- Read-only container root filesystem in Kubernetes.
- Disabled privilege escalation.
- Dropped Linux capabilities.
- RuntimeDefault seccomp profile.
- Disabled service account token automount.
- CPU and memory resource requests and limits.
- Repository-scoped deployment credentials.
- Kubernetes startup, liveness and readiness probes.

## Observability

The application exposes Prometheus-compatible metrics
using Prometheus Flask Exporter.

Monitoring capabilities include:

- Application scrape status.
- HTTP request rate.
- HTTP response status distribution.
- HTTP server error rate.
- P95 response latency.
- Application process memory.
- Seven-panel Grafana dashboard.
- Four permanent Prometheus alerting rules.

Monitoring configuration is maintained in the
GitOps configuration repository.

## Application Alerting

| Alert | Condition | Duration | Severity |
|---|---|---|---|
| FlaskApplicationDown | Scrape failure or missing target | 2m | Critical |
| FlaskHighErrorRate | HTTP 5xx rate above 5 percent | 2m | Critical |
| FlaskHighLatency | P95 latency above 500ms | 2m | Warning |
| FlaskHighMemoryUsage | Process memory above 100MiB | 5m | Warning |

All four permanent alerting rules were successfully
loaded and evaluated by Prometheus.

A temporary synthetic alert successfully transitioned
to firing and was received by Alertmanager.

The temporary alert was removed after validation.

## Verified Results

| Metric | Recorded result |
|---|---|
| Automated tests | 6 passed |
| Code coverage | 95.45 percent |
| Prometheus scrape status | UP |
| Sample HTTP requests | 625 |
| HTTP 200 responses | 565 |
| Intentional HTTP 404 responses | 60 |
| Sample request rate | 0.93 requests/sec |
| Sample P95 latency | 4.79 ms |
| Sample process memory | 39.29 MiB |
| Permanent alerting rules | 4 successfully loaded |
| Synthetic alert delivery | Verified in Alertmanager |

Performance measurements represent a lightweight
laboratory workload rather than production benchmarking.

## Project Achievements

Successfully demonstrated:

- Automated application testing.
- Continuous integration.
- Container security scanning.
- Docker Hub image publishing.
- Automated GitOps configuration updates.
- Development application deployment.
- GitOps self-healing.
- Prometheus metrics collection.
- Grafana dashboard visualisation.
- Alertmanager alert reception.
- Kubernetes scheduling incident investigation.

Configured or partially demonstrated:

- Multi-environment deployment.
- ApplicationSet architecture.
- App of Apps architecture.
- Controlled release promotion.

## Known Limitations

- Worker CPU capacity limits full multi-environment deployment.
- Infrastructure expansion is deliberately deferred.
- Latest development image rollout remains unverified.
- ApplicationSet and App of Apps configurations are not active.
- Release promotion is configured but not fully exercised.
- Grafana dashboard import is currently manual.
- Monitoring and alerting are enabled for development only.
- External alert notification delivery is not configured.

## Future Improvements

- Terraform infrastructure provisioning.
- Expanded Kubernetes worker capacity.
- Enforced release approval and health gates.
- Digest-based image promotion.
- Horizontal Pod Autoscaling.
- Automated Grafana dashboard provisioning.
- Centralised logging.
- Distributed tracing.
- Service Level Objectives and error budgets.

## Further Documentation

Deployment configuration, operational runbooks,
monitoring documentation and infrastructure architecture
are maintained in the GitOps repository:

https://github.com/IAM-NNAMDI/gitops-k8s-config

