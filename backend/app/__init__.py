import logging
import os

from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics

from .config import Config
from .models import db
from .routes import bp


def create_app(config_overrides=None):
    app = Flask(__name__)
    app.config.from_object(Config)
    if config_overrides:
        app.config.update(config_overrides)

    logging.basicConfig(
        level=app.config["LOG_LEVEL"],
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )

    db.init_app(app)
    app.register_blueprint(bp)

    # Exposes /metrics for Prometheus (request count, latency, status codes).
    # Skipped in tests because the metrics registry is global.
    if not app.config.get("TESTING"):
        metrics = PrometheusMetrics(app)
        metrics.info("app_info", "Employee API", version=app.config["APP_VERSION"])

    # Create the table if it does not exist (safe to run every start).
    if os.getenv("AUTO_CREATE_TABLES", "true").lower() == "true":
        with app.app_context():
            db.create_all()

    return app
