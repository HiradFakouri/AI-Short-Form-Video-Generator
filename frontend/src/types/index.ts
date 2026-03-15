export interface User {
  id: string;
  email: string;
  username: string;
  full_name?: string;
  is_active: boolean;
}

export interface AuthTokens {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export type ProjectStatus = 'draft' | 'generating' | 'review' | 'rendering' | 'complete' | 'failed';
export type VideoDuration = '15s' | '30s' | '60s';
export type VideoPlatform = 'tiktok' | 'reels' | 'shorts';

export interface ProjectSettings {
  id?: string;
  target_audience: string;
  tone: string;
  niche: string;
  duration: VideoDuration;
  platform: VideoPlatform;
  visual_style: string;
  voice_style: string;
  subtitle_style: string;
  cta: string;
}

export interface Project {
  id: string;
  title: string;
  topic: string;
  status: ProjectStatus;
  thumbnail_url?: string;
  created_at: string;
  updated_at: string;
  settings?: ProjectSettings;
}

export interface ProjectListResponse {
  projects: Project[];
  total: number;
  page: number;
  per_page: number;
}

export interface Scene {
  id: string;
  project_id: string;
  order_index: number;
  narration_line: string;
  on_screen_text: string;
  visual_prompt: string;
  estimated_duration: number;
  transition_type: string;
  image_asset_id?: string;
  audio_asset_id?: string;
  created_at: string;
}

export interface Script {
  id: string;
  project_id: string;
  title_hook: string;
  full_script: string;
  voiceover_text: string;
  subtitle_text: string;
  cta_line: string;
  is_edited: boolean;
  version: string;
  created_at: string;
  updated_at: string;
}

export interface GenerationResponse {
  project_id: string;
  script: Script;
  scenes: Scene[];
  message: string;
}

export type RenderStatus = 'queued' | 'processing' | 'complete' | 'failed';

export interface Render {
  id: string;
  project_id: string;
  status: RenderStatus;
  output_url?: string;
  duration_seconds?: number;
  file_size?: string;
  error_message?: string;
  progress: number;
  created_at: string;
  started_at?: string;
  completed_at?: string;
}

export interface Asset {
  id: string;
  project_id: string;
  asset_type: 'image' | 'audio' | 'video' | 'subtitle';
  filename: string;
  public_url?: string;
  file_size?: number;
  mime_type?: string;
  provider: string;
  created_at: string;
}

export interface ApiError {
  detail: string;
}

export type Tone = 'energetic' | 'professional' | 'friendly' | 'sophisticated' | 'motivational' | 'informative' | 'casual' | 'urgent';
export type VisualStyle = 'cinematic' | 'minimalist' | 'bold' | 'luxury' | 'modern' | 'retro' | 'natural' | 'high energy';
export type VoiceStyle = 'professional' | 'energetic' | 'friendly' | 'authoritative' | 'casual';
export type SubtitleStyle = 'bold' | 'minimal' | 'elegant' | 'neon' | 'classic';
