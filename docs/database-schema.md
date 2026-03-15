# Database Schema

## Entity Relationship Diagram

```
users
  id UUID PK
  email VARCHAR(255) UNIQUE
  username VARCHAR(100) UNIQUE
  hashed_password VARCHAR(255)
  full_name VARCHAR(255)
  is_active BOOLEAN
  is_superuser BOOLEAN
  created_at TIMESTAMP
  updated_at TIMESTAMP

projects
  id UUID PK
  owner_id UUID FK → users.id
  title VARCHAR(255)
  topic TEXT
  status ENUM(draft|generating|review|rendering|complete|failed)
  thumbnail_url VARCHAR(512)
  created_at TIMESTAMP
  updated_at TIMESTAMP

project_settings
  id UUID PK
  project_id UUID FK → projects.id UNIQUE
  target_audience VARCHAR(255)
  tone VARCHAR(100)
  niche VARCHAR(100)
  duration ENUM(15s|30s|60s)
  platform ENUM(tiktok|reels|shorts)
  visual_style VARCHAR(100)
  voice_style VARCHAR(100)
  subtitle_style VARCHAR(100)
  cta TEXT
  created_at TIMESTAMP

scripts
  id UUID PK
  project_id UUID FK → projects.id
  title_hook TEXT
  full_script TEXT
  voiceover_text TEXT
  subtitle_text TEXT
  cta_line TEXT
  is_edited BOOLEAN
  version VARCHAR(10)
  created_at TIMESTAMP
  updated_at TIMESTAMP

scenes
  id UUID PK
  project_id UUID FK → projects.id
  order_index INTEGER
  narration_line TEXT
  on_screen_text TEXT
  visual_prompt TEXT
  estimated_duration FLOAT
  transition_type VARCHAR(50)
  image_asset_id UUID FK → assets.id (nullable)
  audio_asset_id UUID FK → assets.id (nullable)
  created_at TIMESTAMP
  updated_at TIMESTAMP

assets
  id UUID PK
  project_id UUID FK → projects.id
  asset_type ENUM(image|audio|video|subtitle)
  filename VARCHAR(255)
  storage_path VARCHAR(512)
  public_url VARCHAR(512)
  file_size INTEGER
  mime_type VARCHAR(100)
  provider VARCHAR(100)
  created_at TIMESTAMP

renders
  id UUID PK
  project_id UUID FK → projects.id
  status ENUM(queued|processing|complete|failed)
  celery_task_id VARCHAR(255)
  output_path VARCHAR(512)
  output_url VARCHAR(512)
  duration_seconds FLOAT
  file_size VARCHAR(50)
  error_message TEXT
  progress FLOAT
  started_at TIMESTAMP
  completed_at TIMESTAMP
  created_at TIMESTAMP

provider_jobs
  id UUID PK
  project_id UUID FK → projects.id
  provider_type VARCHAR(50)    -- llm, voice, image, subtitle, video
  provider_name VARCHAR(100)   -- openai, elevenlabs, mock, etc.
  status ENUM(pending|running|success|failed)
  input_data JSON
  output_data JSON
  error TEXT
  duration_ms VARCHAR(20)
  created_at TIMESTAMP
  updated_at TIMESTAMP

audit_logs
  id UUID PK
  user_id UUID FK → users.id (nullable)
  action VARCHAR(100)
  resource_type VARCHAR(100)
  resource_id VARCHAR(255)
  details JSON
  ip_address VARCHAR(50)
  created_at TIMESTAMP
```

## Relationships

- `users` → `projects` (one-to-many)
- `projects` → `project_settings` (one-to-one)
- `projects` → `scripts` (one-to-many, typically one active)
- `projects` → `scenes` (one-to-many, ordered by order_index)
- `projects` → `assets` (one-to-many)
- `projects` → `renders` (one-to-many)
- `projects` → `provider_jobs` (one-to-many, audit trail)
- `users` → `audit_logs` (one-to-many)
