import os


def database_url():
    """Build the database URL from environment variables.

    DATABASE_URL wins if set (used by tests and local runs).
    Otherwise the URL is built from DB_* variables (used in Kubernetes).
    """
    url = os.getenv("DATABASE_URL")
    if url:
        return url

    user = os.getenv("DB_USER", "employee_app")
    password = os.getenv("DB_PASSWORD", "")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    name = os.getenv("DB_NAME", "employees")
    return f"postgresql+psycopg://{user}:{password}@{host}:{port}/{name}"


class Config:
    SQLALCHEMY_DATABASE_URI = database_url()
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True}
    APP_VERSION = os.getenv("APP_VERSION", "dev")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
