# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        Browser (User)                        │
└────────────────────────────┬────────────────────────────────┘
                             │ HTTPS
┌────────────────────────────▼────────────────────────────────┐
│                   Next.js 14 Frontend                        │
│          (App Router · TypeScript · Tailwind CSS)            │
│  Pages: Landing, Auth, Dashboard, Projects, Edit, Render     │
└────────────────────────────┬────────────────────────────────┘
                             │ REST API (JWT)
┌────────────────────────────▼────────────────────────────────┐
│                   FastAPI Backend (Python)                    │
│                                                              │
│  Routes: /auth  /projects  /generate  /render  /assets       │
│  Services: GenerationService  RenderService  StorageService  │
│  Providers: LLM · Voice · Image · Subtitle · VideoAssembler  │
└──────────┬──────────────────────────────────────────────────┘
           │                            │
┌──────────▼──────┐            ┌────────▼───────┐
│   PostgreSQL     │            │   Redis + Celery│
│   (SQLAlchemy)   │            │   (Background   │
│   - users        │            │    Workers)     │
│   - projects     │            └─────────────────┘
│   - scripts      │
│   - scenes       │
│   - assets       │
│   - renders      │
└──────────────────┘
           │
┌──────────▼──────────────────────────────────────────────────┐
│                   Provider Layer (swappable)                  │
│                                                              │
│  LLM:       OpenAI GPT-4o-mini  │  Mock (default)           │
│  Voice:     ElevenLabs          │  Mock WAV generator        │
│  Image:     DALL-E 3            │  Mock PIL image            │
│  Subtitle:  Whisper             │  Mock SRT file             │
│  Video:     FFmpeg              │  Placeholder text          │
└──────────────────────────────────────────────────────────────┘
           │
┌──────────▼──────┐
│  Local Storage   │
│  /storage/       │
│  - uploads/      │
│  - projects/     │
│    - {id}/       │
│      images/     │
│      audio/      │
│      subtitles/  │
│      renders/    │
└──────────────────┘
```

## Key Design Decisions

### 1. Provider Abstraction
Every AI service is behind an abstract interface. The system auto-detects which providers are available (via API key presence) and falls back to mock implementations. This makes local development work with zero API keys.

### 2. Sync-first Generation
Script generation (`/generate/{id}`) runs synchronously in the API endpoint for simplicity. For production, move to Celery tasks with WebSocket status updates.

### 3. Celery for Renders
Video rendering is CPU/IO intensive and can take 30-120 seconds. Render tasks always run in Celery. If Celery is unavailable (e.g., local dev without Redis), the system falls back to a background thread.

### 4. Storage Abstraction
`StorageService` abstracts local vs S3 storage. Currently only local is implemented. Adding S3 requires implementing the two methods in the service class.

### 5. Monorepo Structure
```
/
├── backend/       FastAPI application
├── frontend/      Next.js 14 application
├── infra/         Docker + docker-compose + nginx
├── docs/          Architecture, API spec, schema docs
├── storage/       Local file storage (git-ignored)
└── Makefile       Developer shortcuts
```

## Request Flow: Generate Video

```
1. POST /api/v1/projects           → Create project + settings
2. POST /api/v1/generate/{id}      → GenerationService
                                     → ScriptProvider.generate_script()
                                     → Save Script + Scenes to DB
3. [User reviews/edits script]
4. PUT  /api/v1/generate/{id}/script → Update script
5. POST /api/v1/render/{id}         → Create Render record
                                     → Queue Celery task
6. Celery task: RenderService.render_project()
   a. For each scene: ImageProvider.generate_image()
   b. VoiceProvider.generate_voiceover()
   c. SubtitleProvider.generate_subtitles()
   d. VideoAssembler.assemble()
   e. Save final Asset, update Render status
7. Frontend polls GET /api/v1/render/{id}/status every 2s
8. Download MP4 from /storage/... URL
```
