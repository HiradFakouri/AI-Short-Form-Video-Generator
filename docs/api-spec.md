# API Specification

Base URL: `http://localhost:8000/api/v1`

Interactive docs: `http://localhost:8000/api/docs`

## Authentication

All endpoints except `/auth/register` and `/auth/login` require a Bearer token.

```
Authorization: Bearer <access_token>
```

---

## Auth Endpoints

### POST /auth/register
```json
Request:
{ "email": "user@example.com", "username": "johndoe", "password": "password123", "full_name": "John Doe" }

Response 201:
{ "access_token": "...", "refresh_token": "...", "token_type": "bearer" }
```

### POST /auth/login
```json
Request:
{ "email": "user@example.com", "password": "password123" }

Response 200:
{ "access_token": "...", "refresh_token": "...", "token_type": "bearer" }
```

### GET /auth/me
```json
Response 200:
{ "id": "uuid", "email": "...", "username": "...", "full_name": "...", "is_active": true }
```

---

## Project Endpoints

### GET /projects?page=1&per_page=10
```json
Response 200:
{
  "projects": [...],
  "total": 42,
  "page": 1,
  "per_page": 10
}
```

### POST /projects
```json
Request:
{
  "title": "Real Estate Promo",
  "topic": "Luxury condo in downtown ...",
  "settings": {
    "target_audience": "luxury buyers",
    "tone": "sophisticated",
    "niche": "real estate",
    "duration": "15s",
    "platform": "reels",
    "visual_style": "cinematic",
    "voice_style": "authoritative",
    "subtitle_style": "elegant",
    "cta": "DM for a tour!"
  }
}
Response 201: Project object
```

### GET /projects/{id}
### PUT /projects/{id}
### DELETE /projects/{id}

---

## Generation Endpoints

### POST /generate/{project_id}
Triggers AI script and scene generation. Runs synchronously.
```json
Response 200:
{
  "project_id": "uuid",
  "script": { "title_hook": "...", "full_script": "...", ... },
  "scenes": [{ "order_index": 0, "narration_line": "...", ... }],
  "message": "Generation complete"
}
```

### GET /generate/{project_id}/script
### PUT /generate/{project_id}/script
```json
Request (partial update):
{ "title_hook": "New hook", "cta_line": "New CTA" }
```

### GET /generate/{project_id}/scenes

---

## Render Endpoints

### POST /render/{project_id}
Queues a render job.
```json
Response 201:
{ "id": "uuid", "project_id": "...", "status": "queued", "progress": 0.0, ... }
```

### GET /render/{project_id}/status
Poll this every 2 seconds.
```json
Response 200:
{
  "id": "uuid",
  "status": "processing",
  "progress": 65.0,
  "output_url": null,
  ...
}
```

### GET /render/{project_id}/history

---

## Asset Endpoints

### GET /assets/project/{project_id}
### GET /assets/{asset_id}
### GET /assets/{asset_id}/download
Returns file download (Content-Disposition: attachment)

---

## Health

### GET /health
```json
{
  "status": "ok",
  "database": "connected",
  "providers": { "llm": "mock", "voice": "mock", "image": "mock" },
  "version": "1.0.0",
  "environment": "development"
}
```
