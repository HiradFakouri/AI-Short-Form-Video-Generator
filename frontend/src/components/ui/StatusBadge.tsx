import { cn, PROJECT_STATUS_COLORS, PROJECT_STATUS_LABELS } from '@/lib/utils';
import type { ProjectStatus, RenderStatus } from '@/types';

export function ProjectStatusBadge({ status }: { status: ProjectStatus }) {
  return (
    <span className={cn('text-xs px-2 py-1 rounded-full font-medium', PROJECT_STATUS_COLORS[status])}>
      {PROJECT_STATUS_LABELS[status]}
    </span>
  );
}

export function RenderStatusBadge({ status, progress }: { status: RenderStatus; progress?: number }) {
  const colors: Record<RenderStatus, string> = {
    queued: 'bg-gray-500/20 text-gray-300',
    processing: 'bg-yellow-500/20 text-yellow-300',
    complete: 'bg-green-500/20 text-green-300',
    failed: 'bg-red-500/20 text-red-300',
  };
  return (
    <span className={cn('text-xs px-2 py-1 rounded-full font-medium', colors[status])}>
      {status === 'processing' && progress !== undefined ? `Rendering ${progress.toFixed(0)}%` : status}
    </span>
  );
}
