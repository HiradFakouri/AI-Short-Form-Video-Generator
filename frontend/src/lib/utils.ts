import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';
import { format, formatDistanceToNow } from 'date-fns';
import type { ProjectStatus, RenderStatus } from '@/types';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function formatDate(dateStr: string): string {
  return format(new Date(dateStr), 'MMM d, yyyy');
}

export function timeAgo(dateStr: string): string {
  return formatDistanceToNow(new Date(dateStr), { addSuffix: true });
}

export const PROJECT_STATUS_LABELS: Record<ProjectStatus, string> = {
  draft: 'Draft',
  generating: 'Generating...',
  review: 'Ready to Review',
  rendering: 'Rendering...',
  complete: 'Complete',
  failed: 'Failed',
};

export const PROJECT_STATUS_COLORS: Record<ProjectStatus, string> = {
  draft: 'bg-gray-500/20 text-gray-300',
  generating: 'bg-yellow-500/20 text-yellow-300 animate-pulse',
  review: 'bg-blue-500/20 text-blue-300',
  rendering: 'bg-purple-500/20 text-purple-300 animate-pulse',
  complete: 'bg-green-500/20 text-green-300',
  failed: 'bg-red-500/20 text-red-300',
};

export const RENDER_STATUS_COLORS: Record<RenderStatus, string> = {
  queued: 'bg-gray-500/20 text-gray-300',
  processing: 'bg-yellow-500/20 text-yellow-300 animate-pulse',
  complete: 'bg-green-500/20 text-green-300',
  failed: 'bg-red-500/20 text-red-300',
};

export function getErrorMessage(error: unknown): string {
  if (error && typeof error === 'object' && 'response' in error) {
    const axiosErr = error as { response?: { data?: { detail?: string } } };
    return axiosErr.response?.data?.detail || 'An unexpected error occurred';
  }
  if (error instanceof Error) return error.message;
  return 'An unexpected error occurred';
}

export const TONES = ['energetic', 'professional', 'friendly', 'sophisticated', 'motivational', 'informative', 'casual', 'urgent'];
export const VISUAL_STYLES = ['cinematic', 'minimalist', 'bold', 'luxury', 'modern', 'retro', 'natural', 'high energy'];
export const VOICE_STYLES = ['professional', 'energetic', 'friendly', 'authoritative', 'casual'];
export const SUBTITLE_STYLES = ['bold', 'minimal', 'elegant', 'neon', 'classic'];
export const NICHES = ['real estate', 'fitness', 'food & dining', 'technology', 'fashion', 'coaching', 'e-commerce', 'education', 'general'];
export const PLATFORMS = [
  { value: 'tiktok', label: 'TikTok' },
  { value: 'reels', label: 'Instagram Reels' },
  { value: 'shorts', label: 'YouTube Shorts' },
];
export const DURATIONS = [
  { value: '15s', label: '15 seconds' },
  { value: '30s', label: '30 seconds' },
  { value: '60s', label: '60 seconds' },
];
