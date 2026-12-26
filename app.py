
import os
import socket

from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)
metrics = PrometheusMetrics(app)

APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
APP_ENV = os.getenv("APP_ENV", "development")


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to GitOps Cloud Platform",
        "version": APP_VERSION,
        "environment": APP_ENV
    })


@app.route("/api/info")
def info():
    return jsonify({
        "application": "gitops-cloud-platform",
        "version": APP_VERSION,
        "environment": APP_ENV,
        "hostname": socket.gethostname()
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/ready")
def ready():
    return jsonify({"status": "ready"}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

