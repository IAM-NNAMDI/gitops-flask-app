
import pytest

from app import app, APP_VERSION, APP_ENV


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["message"] == "Welcome to GitOps Cloud Platform"
    assert response.json["version"] == APP_VERSION
    assert response.json["environment"] == APP_ENV


def test_application_info(client):
    response = client.get("/api/info")

    assert response.status_code == 200
    assert response.json["application"] == "gitops-cloud-platform"
    assert response.json["version"] == APP_VERSION
    assert response.json["environment"] == APP_ENV
    assert response.json["hostname"]


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_readiness(client):
    response = client.get("/ready")

    assert response.status_code == 200
    assert response.json["status"] == "ready"


def test_metrics(client):
    response = client.get("/metrics")

    assert response.status_code == 200
    assert b"python_info" in response.data
    assert b"flask_http_request" in response.data


def test_invalid_endpoint(client):
    response = client.get("/invalid")

    assert response.status_code == 404

