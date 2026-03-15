# Roadmap

## V1 (Current MVP) ✅

- [x] JWT auth (register, login, refresh)
- [x] Project CRUD with settings
- [x] LLM script generation (OpenAI + Mock)
- [x] Scene breakdown (3-8 scenes)
- [x] Voiceover generation (ElevenLabs + Mock)
- [x] Image generation per scene (DALL-E + Mock PIL)
- [x] Subtitle generation (Whisper abstraction + Mock SRT)
- [x] Video assembly with FFmpeg
- [x] Local file storage with abstraction layer
- [x] Script editing UI
- [x] Render status polling
- [x] Video download
- [x] Celery background tasks
- [x] Demo mode with mock providers
- [x] Seed script for demo data
- [x] Docker + docker-compose

## V2 – Production Features

### AI Quality
- [ ] Fine-tuned prompts per niche (real estate, fitness, food, etc.)
- [ ] Claude claude-opus-4-6 integration for longer-form scripts
- [ ] Voice cloning support (ElevenLabs Clone)
- [ ] Real Whisper API for accurate subtitles
- [ ] Runway/Kling AI for motion video (not just images)
- [ ] Music bed generation (Suno AI, ElevenLabs Sound)
- [ ] B-roll video clips from Pexels/Pixabay API

### Platform & Scale
- [ ] S3 / CloudFlare R2 storage
- [ ] CDN for video delivery
- [ ] WebSocket real-time progress (replace polling)
- [ ] Horizontal Celery workers
- [ ] Rate limiting per user tier

### Business Features
- [ ] Stripe subscription billing
- [ ] Usage credits system
- [ ] Team workspaces
- [ ] Brand kit (colors, fonts, logos)
- [ ] Template library per niche
- [ ] Bulk video generation
- [ ] Scheduled publishing to TikTok/Instagram APIs
- [ ] Analytics (view counts, CTR from captions)

### Product Polish
- [ ] Video preview in browser (before download)
- [ ] Scene-level image upload (user provides images)
- [ ] Caption style customizer (font, size, color, position)
- [ ] Voice preview before full generation
- [ ] Revision history for scripts
- [ ] Export to CapCut / Premiere template

### Developer Experience
- [ ] Full Alembic migration history
- [ ] OpenAPI client generation
- [ ] E2E tests with Playwright
- [ ] CI/CD with GitHub Actions
- [ ] Sentry error tracking
- [ ] Prometheus + Grafana metrics

## V3 – AI Agent Mode

- [ ] Multi-step AI agent that autonomously generates, tests thumbnails, picks best angle
- [ ] A/B testing for hooks
- [ ] Auto-posting with caption and hashtag optimization
- [ ] Performance feedback loop (optimize prompts based on video performance)
