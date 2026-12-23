def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_ready(client):
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ready"


def test_list_empty(client):
    response = client.get("/employees")
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_employee(client, employee):
    assert employee["id"] == 1
    assert employee["name"] == "Asha Rao"
    assert client.get("/employees").get_json()[0]["email"] == "asha@example.com"


def test_create_missing_fields(client):
    response = client.post("/employees", json={"name": "No Email"})
    assert response.status_code == 400
    assert "Missing fields" in response.get_json()["error"]


def test_create_invalid_email(client):
    response = client.post(
        "/employees",
        json={"name": "A", "email": "bad", "department": "HR", "role": "Lead"},
    )
    assert response.status_code == 400


def test_create_duplicate_email(client, employee):
    response = client.post(
        "/employees",
        json={
            "name": "Someone Else",
            "email": "asha@example.com",
            "department": "HR",
            "role": "Lead",
        },
    )
    assert response.status_code == 409


def test_get_employee(client, employee):
    response = client.get(f"/employees/{employee['id']}")
    assert response.status_code == 200
    assert response.get_json()["role"] == "DevOps Engineer"


def test_get_missing_employee(client):
    assert client.get("/employees/999").status_code == 404


def test_update_employee(client, employee):
    response = client.put(
        f"/employees/{employee['id']}", json={"role": "Senior DevOps Engineer"}
    )
    assert response.status_code == 200
    assert response.get_json()["role"] == "Senior DevOps Engineer"
    assert response.get_json()["name"] == "Asha Rao"


def test_update_missing_employee(client):
    assert client.put("/employees/999", json={"role": "X"}).status_code == 404


def test_delete_employee(client, employee):
    response = client.delete(f"/employees/{employee['id']}")
    assert response.status_code == 204
    assert client.get(f"/employees/{employee['id']}").status_code == 404
