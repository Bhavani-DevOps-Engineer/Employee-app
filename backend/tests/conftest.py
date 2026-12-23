import pytest

from app import create_app
from app.models import db


@pytest.fixture
def client():
    app = create_app(
        {
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        }
    )
    with app.app_context():
        db.create_all()
        yield app.test_client()
        db.session.remove()
        db.drop_all()
        db.engine.dispose()


@pytest.fixture
def employee(client):
    response = client.post(
        "/employees",
        json={
            "name": "Asha Rao",
            "email": "asha@example.com",
            "department": "Engineering",
            "role": "DevOps Engineer",
        },
    )
    return response.get_json()
