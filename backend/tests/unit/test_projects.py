import pytest


def test_create_project(client, auth_headers):
    resp = client.post("/api/v1/projects", json={
        "title": "Test Video Project",
        "topic": "How to grow your Instagram following in 30 days",
        "settings": {
            "target_audience": "small business owners",
            "tone": "motivational",
            "niche": "social media",
            "duration": "15s",
            "platform": "tiktok",
            "visual_style": "minimalist",
            "voice_style": "professional",
            "subtitle_style": "bold",
            "cta": "Follow for daily tips!",
        }
    }, headers=auth_headers)
    assert resp.status_code == 201
    data = resp.json()
    assert data["title"] == "Test Video Project"
    assert data["status"] == "draft"
    assert data["settings"]["niche"] == "social media"
    return data["id"]


def test_list_projects(client, auth_headers):
    # Create a project first
    client.post("/api/v1/projects", json={"title": "List Test", "topic": "test topic"}, headers=auth_headers)
    resp = client.get("/api/v1/projects", headers=auth_headers)
    assert resp.status_code == 200
    data = resp.json()
    assert "projects" in data
    assert data["total"] >= 1


def test_get_project(client, auth_headers):
    create = client.post("/api/v1/projects", json={"title": "Get Test", "topic": "test topic"}, headers=auth_headers)
    pid = create.json()["id"]
    resp = client.get(f"/api/v1/projects/{pid}", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["id"] == pid


def test_update_project(client, auth_headers):
    create = client.post("/api/v1/projects", json={"title": "Update Test", "topic": "original topic"}, headers=auth_headers)
    pid = create.json()["id"]
    resp = client.put(f"/api/v1/projects/{pid}", json={"title": "Updated Title"}, headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["title"] == "Updated Title"


def test_delete_project(client, auth_headers):
    create = client.post("/api/v1/projects", json={"title": "Delete Test", "topic": "test topic"}, headers=auth_headers)
    pid = create.json()["id"]
    resp = client.delete(f"/api/v1/projects/{pid}", headers=auth_headers)
    assert resp.status_code == 204
    # Confirm it's gone
    resp = client.get(f"/api/v1/projects/{pid}", headers=auth_headers)
    assert resp.status_code == 404


def test_unauthorized_access(client):
    resp = client.get("/api/v1/projects")
    assert resp.status_code == 403
