# 🎬 AI Short-Form Video Generator

A production-style MVP for generating viral short-form vertical videos using AI. Built for businesses like real estate agents, gyms, restaurants, coaches, and creators.

**Tech Stack:** Next.js 14 + FastAPI + PostgreSQL + Celery + Redis + FFmpeg

---

## ✨ Features

- **AI Script Generation** – Hook, script, and scene breakdown optimized for virality
- **Scene-by-Scene Breakdown** – Visual prompts, narration, on-screen text per scene
- **Voiceover Generation** – ElevenLabs TTS or mock WAV
- **AI Image Generation** – DALL-E 3 or mock PIL placeholder images
- **Auto Subtitles** – Burned into the video
- **FFmpeg Video Assembly** – Full 9:16 vertical MP4 output
- **All providers are swappable** – Works 100% in mock mode with zero API keys
- **Clean SaaS UI** – Dashboard, project cards, editing, render progress

---

## 🚀 Quick Start (Local)

### Prerequisites
- Python 3.11+
- Node.js 20+
- PostgreSQL 15+
- Redis 7+ (optional – render falls back to threads)
- FFmpeg (optional – creates placeholder if missing)

### Option 1: Manual setup

```bash
# 1. Clone and enter
cd AI-Short-Form-Video-Generator

# 2. Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env if you have API keys (app works without them)

# 3. Start PostgreSQL and create the database
createdb aivideo  # or use psql

# 4. Start backend (auto-creates tables in development mode)
uvicorn app.main:app --reload --port 8000

# 5. Seed demo data (in another terminal)
cd backend && python seed.py

# 6. Frontend (in another terminal)
cd frontend
npm install --legacy-peer-deps
cp .env.example .env.local
npm run dev
```

### Option 2: Make shortcuts

```bash
make setup     # Install all deps + copy .env files
# Edit backend/.env with your DB connection
make seed      # Seed demo data
make dev       # Start backend + frontend
```

### Option 3: Docker (full stack)

```bash
cd infra
docker-compose up -d --build
docker exec aivideo_backend python seed.py
```

**App URLs:**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/api/docs

---

## 🔑 Demo Credentials

After running `make seed` or `python seed.py`:

| Field | Value |
|-------|-------|
| Email | `demo@aivideo.com` |
| Password | `demo1234` |

---

## 🔧 Environment Variables

### Backend (`backend/.env`)

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `postgresql://...` | PostgreSQL connection |
| `REDIS_URL` | `redis://localhost:6379/0` | Redis for Celery |
| `JWT_SECRET_KEY` | `dev-jwt-secret` | Change in production! |
| `LLM_PROVIDER` | `mock` | `openai` or `mock` |
| `OPENAI_API_KEY` | _(empty)_ | Enables real script + image gen |
| `VOICE_PROVIDER` | `mock` | `elevenlabs` or `mock` |
| `ELEVENLABS_API_KEY` | _(empty)_ | Enables real voiceover |
| `IMAGE_PROVIDER` | `mock` | `openai` or `mock` |

### Frontend (`frontend/.env.local`)

| Variable | Default |
|----------|---------|
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000` |

---

## 🤖 What's Mocked vs Real

| Feature | Mock (default) | Real (with API key) |
|---------|---------------|---------------------|
| Script generation | Realistic hardcoded templates | GPT-4o-mini |
| Voiceover | Silent WAV file | ElevenLabs |
| Scene images | PIL placeholder images (1080x1920) | DALL-E 3 |
| Subtitles | Placeholder SRT | Whisper API |
| Video assembly | Full FFmpeg pipeline | Same (FFmpeg) |

The app is **fully functional in mock mode** — you can generate projects, view scenes, render videos, and download files without any API keys.

---

## 📁 Project Structure

```
AI-Short-Form-Video-Generator/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # Route handlers
│   │   ├── core/            # Config, DB, security, deps
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── services/        # Business logic
│   │   ├── providers/       # AI provider abstractions
│   │   │   ├── llm/         # ScriptProvider
│   │   │   ├── voice/       # VoiceProvider
│   │   │   ├── image/       # ImageProvider
│   │   │   ├── subtitle/    # SubtitleProvider
│   │   │   └── video/       # VideoAssembler
│   │   └── workers/         # Celery tasks
│   ├── tests/               # pytest tests
│   ├── seed.py              # Demo data seeder
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── app/             # Next.js App Router pages
│       ├── components/      # Reusable UI components
│       ├── lib/             # API client, utils
│       ├── store/           # Zustand state
│       └── types/           # TypeScript types
├── infra/
│   ├── docker-compose.yml
│   └── postgres/
├── docs/
│   ├── architecture.md
│   ├── api-spec.md
│   ├── database-schema.md
│   ├── provider-abstractions.md
│   └── roadmap.md
├── storage/                 # Local file storage (git-ignored)
└── Makefile
```

---

## 🧪 Running Tests

```bash
# Backend tests
cd backend
pytest -v

# Frontend tests
cd frontend
npm test

# Or via Make
make test
```

---

## 🏗️ Adding a New AI Provider

1. Extend the abstract base class:
```python
# backend/app/providers/llm/claude_provider.py
class ClaudeScriptProvider(ScriptProvider):
    @property
    def provider_name(self): return "claude"
    async def generate_script(self, input): ...
```

2. Register in factory:
```python
# backend/app/providers/factory.py
def get_script_provider():
    if settings.LLM_PROVIDER == "claude" and settings.ANTHROPIC_API_KEY:
        return ClaudeScriptProvider()
    ...
```

3. Add env var to `.env.example`

---

## 🎬 Video Pipeline

```
1. ImageProvider → PNG images (1080x1920) per scene
2. VoiceProvider → WAV voiceover file
3. SubtitleProvider → SRT subtitle file
4. FFmpeg → scene clips (image + audio loops)
5. FFmpeg → concat all clips
6. FFmpeg → burn subtitles
7. Output → MP4 file in /storage/projects/{id}/renders/
```

---

## 🚀 Deployment (Production Notes)

1. Set `APP_ENV=production`
2. Use strong `JWT_SECRET_KEY` and `APP_SECRET_KEY`
3. Configure real PostgreSQL + Redis
4. Add real API keys for providers
5. Set `STORAGE_BACKEND=s3` and configure AWS credentials
6. Run `alembic upgrade head` for migrations
7. Use nginx reverse proxy (see `infra/nginx/`)
8. Run Celery workers separately

---

## 📈 V2 Improvements

See [docs/roadmap.md](docs/roadmap.md) for the full roadmap including:
- Stripe billing, real-time WebSockets, S3 storage
- Direct TikTok/Instagram publishing
- Template library per niche
- A/B hook testing
