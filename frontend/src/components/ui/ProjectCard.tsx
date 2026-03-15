'use client';

import Link from 'next/link';
import { MoreVertical, Trash2, Edit, Play } from 'lucide-react';
import { useState } from 'react';
import type { Project } from '@/types';
import { ProjectStatusBadge } from './StatusBadge';
import { timeAgo } from '@/lib/utils';

interface ProjectCardProps {
  project: Project;
  onDelete: (id: string) => void;
}

const NICHE_EMOJIS: Record<string, string> = {
  'real estate': '🏠',
  'fitness': '💪',
  'food & dining': '🍽️',
  'technology': '💡',
  'fashion': '👗',
  'coaching': '🎯',
  'e-commerce': '🛒',
  'education': '📚',
  'general': '🎬',
};

export function ProjectCard({ project, onDelete }: ProjectCardProps) {
  const [menuOpen, setMenuOpen] = useState(false);
  const niche = project.settings?.niche || 'general';
  const emoji = NICHE_EMOJIS[niche] || '🎬';

  return (
    <div className="glass rounded-2xl border border-white/5 hover:border-brand-800/40 card-glow transition-all group overflow-hidden">
      {/* Thumbnail */}
      <Link href={`/projects/${project.id}`}>
        <div className="aspect-[9/16] max-h-48 bg-gradient-to-br from-[#1a1a2e] to-[#16213e] flex items-center justify-center relative overflow-hidden">
          {project.thumbnail_url ? (
            <img src={project.thumbnail_url} alt={project.title} className="w-full h-full object-cover" />
          ) : (
            <div className="text-center">
              <span className="text-5xl">{emoji}</span>
              <p className="text-white/20 text-xs mt-2">{niche}</p>
            </div>
          )}
          <div className="absolute top-2 right-2">
            <ProjectStatusBadge status={project.status} />
          </div>
          {/* Hover overlay */}
          <div className="absolute inset-0 bg-brand-600/10 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
            <div className="w-12 h-12 bg-brand-600 rounded-full flex items-center justify-center">
              <Play className="w-5 h-5 text-white ml-0.5" fill="white" />
            </div>
          </div>
        </div>
      </Link>

      {/* Info */}
      <div className="p-4">
        <div className="flex items-start justify-between gap-2">
          <div className="flex-1 min-w-0">
            <Link href={`/projects/${project.id}`}>
              <h3 className="font-semibold text-sm truncate hover:text-brand-300 transition-colors">{project.title}</h3>
            </Link>
            <p className="text-white/40 text-xs mt-1 truncate">{project.topic}</p>
          </div>
          <div className="relative">
            <button
              onClick={() => setMenuOpen(!menuOpen)}
              className="p-1 hover:bg-white/5 rounded-lg transition-colors text-white/40 hover:text-white"
            >
              <MoreVertical className="w-4 h-4" />
            </button>
            {menuOpen && (
              <div className="absolute right-0 top-8 bg-[#1a1a2e] border border-white/10 rounded-xl shadow-xl z-10 min-w-[140px] py-1">
                <Link
                  href={`/projects/${project.id}`}
                  className="flex items-center gap-2 px-4 py-2 text-sm text-white/70 hover:text-white hover:bg-white/5"
                  onClick={() => setMenuOpen(false)}
                >
                  <Edit className="w-3 h-3" /> View/Edit
                </Link>
                <button
                  onClick={() => { onDelete(project.id); setMenuOpen(false); }}
                  className="w-full flex items-center gap-2 px-4 py-2 text-sm text-red-400 hover:text-red-300 hover:bg-red-500/5"
                >
                  <Trash2 className="w-3 h-3" /> Delete
                </button>
              </div>
            )}
          </div>
        </div>

        <div className="flex items-center gap-2 mt-3">
          {project.settings?.platform && (
            <span className="text-xs bg-white/5 px-2 py-0.5 rounded-full text-white/50">
              {project.settings.platform}
            </span>
          )}
          {project.settings?.duration && (
            <span className="text-xs bg-white/5 px-2 py-0.5 rounded-full text-white/50">
              {project.settings.duration}
            </span>
          )}
          <span className="text-xs text-white/30 ml-auto">{timeAgo(project.created_at)}</span>
        </div>
      </div>
    </div>
  );
}
