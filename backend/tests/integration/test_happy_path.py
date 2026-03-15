"""
End-to-end happy path test:
Register → Login → Create Project → Generate Content → Check Status
"""
import pytest


def test_full_happy_path(client):
    # 1. Register
    reg = client.post("/api/v1/auth/register", json={
        "email": "e2e@example.com",
        "username": "e2euser",
        "password": "password123",
        "full_name": "E2E Tester",
    })
    assert reg.status_code == 201, reg.text
    tokens = reg.json()
    headers = {"Authorization": f"Bearer {tokens['access_token']}"}

    # 2. Get profile
    me = client.get("/api/v1/auth/me", headers=headers)
    assert me.status_code == 200
    assert me.json()["email"] == "e2e@example.com"

    # 3. Create project
    proj = client.post("/api/v1/projects", json={
        "title": "E2E Test Video",
        "topic": "How AI is changing content creation",
        "settings": {
            "target_audience": "tech enthusiasts",
            "tone": "informative",
            "niche": "technology",
            "duration": "15s",
            "platform": "tiktok",
            "visual_style": "modern",
            "voice_style": "professional",
            "subtitle_style": "bold",
            "cta": "Like and follow!",
        }
    }, headers=headers)
    assert proj.status_code == 201, proj.text
    project_id = proj.json()["id"]
    assert proj.json()["status"] == "draft"

    # 4. Generate content
    gen = client.post(f"/api/v1/generate/{project_id}", headers=headers)
    assert gen.status_code == 200, gen.text
    gen_data = gen.json()
    assert gen_data["script"]["title_hook"]
    assert len(gen_data["scenes"]) >= 3

    # 5. Get script
    script = client.get(f"/api/v1/generate/{project_id}/script", headers=headers)
    assert script.status_code == 200
    assert script.json()["full_script"]

    # 6. Get scenes
    scenes = client.get(f"/api/v1/generate/{project_id}/scenes", headers=headers)
    assert scenes.status_code == 200
    assert len(scenes.json()) >= 3

    # 7. Update script (simulate user editing)
    updated = client.put(f"/api/v1/generate/{project_id}/script", json={
        "cta_line": "Follow us for more AI content!"
    }, headers=headers)
    assert updated.status_code == 200
    assert updated.json()["is_edited"] is True

    # 8. Check health
    health = client.get("/api/v1/health")
    assert health.status_code == 200
    assert health.json()["status"] in ["ok", "degraded"]

    # 9. List projects
    list_resp = client.get("/api/v1/projects", headers=headers)
    assert list_resp.status_code == 200
    assert list_resp.json()["total"] >= 1

    print("\n✅ Full happy path test passed!")
