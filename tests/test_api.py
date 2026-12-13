from conftest import headers, signed_data


def test_requires_authentication(client):
    assert client.get("/api/me").status_code == 401
    assert client.get("/api/tasks", headers={"Authorization": "tma invalid"}).status_code == 401
    response = client.get("/api/me", headers={"Authorization": "tma " + signed_data(auth_date=1)})
    assert response.status_code == 401
    assert response.headers["cache-control"] == "no-store"


def test_crud_persists_and_is_user_scoped(client):
    first, second = headers(101), headers(202)
    assert client.get("/api/me", headers=first).json()["id"] == 101
    created = client.post("/api/tasks", headers=first, json={"title": " Ship it "})
    assert created.status_code == 201
    task = created.json()
    assert task["title"] == "Ship it"
    assert client.get("/api/tasks", headers=first).json()[0]["id"] == task["id"]
    assert client.get("/api/tasks", headers=second).json() == []
    assert client.patch(f"/api/tasks/{task['id']}", headers=second,
                        json={"completed": True}).status_code == 404
    assert client.delete(f"/api/tasks/{task['id']}", headers=second).status_code == 404
    updated = client.patch(f"/api/tasks/{task['id']}", headers=first, json={"completed": True})
    assert updated.json()["completed"] is True
    assert client.delete(f"/api/tasks/{task['id']}", headers=first).status_code == 204
    assert client.get("/api/tasks", headers=first).json() == []


def test_rejects_empty_titles_and_owner_injection(client):
    auth = headers()
    for body in [{"title": ""}, {"title": "   "}, {"title": "x" * 201},
                 {"title": "test", "owner_id": 202}]:
        assert client.post("/api/tasks", headers=auth, json=body).status_code == 422


def test_pagination_and_strict_boolean(client):
    auth = headers()
    task = client.post("/api/tasks", headers=auth, json={"title": "One"}).json()
    client.post("/api/tasks", headers=auth, json={"title": "Two"})
    assert len(client.get("/api/tasks?limit=1", headers=auth).json()) == 1
    assert client.get("/api/tasks?limit=0", headers=auth).status_code == 422
    assert client.patch(f"/api/tasks/{task['id']}", headers=auth,
                        json={"completed": "false"}).status_code == 422


def test_health_and_readiness(client):
    assert client.get("/healthz").status_code == 200
    assert client.get("/readyz").status_code == 200
