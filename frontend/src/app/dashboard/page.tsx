'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { Plus, Video, CheckCircle, Clock, AlertCircle } from 'lucide-react';
import toast from 'react-hot-toast';
import { AppShell } from '@/components/layout/AppShell';
import { ProjectCard } from '@/components/ui/ProjectCard';
import { api } from '@/lib/api';
import { getErrorMessage } from '@/lib/utils';
import type { Project } from '@/types';
import { useAuthStore } from '@/store/auth';

export default function DashboardPage() {
  const [projects, setProjects] = useState<Project[]>([]);
  const [loading, setLoading] = useState(true);
  const [total, setTotal] = useState(0);
  const { user } = useAuthStore();

  useEffect(() => {
    loadProjects();
  }, []);

  const loadProjects = async () => {
    try {
      const data = await api.listProjects(1, 20);
      setProjects(data.projects);
      setTotal(data.total);
    } catch (err) {
      toast.error(getErrorMessage(err));
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id: string) => {
    if (!confirm('Delete this project? This cannot be undone.')) return;
    try {
      await api.deleteProject(id);
      setProjects((prev) => prev.filter((p) => p.id !== id));
      setTotal((t) => t - 1);
      toast.success('Project deleted');
    } catch (err) {
      toast.error(getErrorMessage(err));
    }
  };

  const stats = {
    total,
    complete: projects.filter((p) => p.status === 'complete').length,
    inProgress: projects.filter((p) => ['generating', 'rendering'].includes(p.status)).length,
    failed: projects.filter((p) => p.status === 'failed').length,
  };

  return (
    <AppShell>
      <div className="p-8">
        {/* Header */}
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-2xl font-bold">
              Welcome back, {user?.full_name?.split(' ')[0] || user?.username}! 👋
            </h1>
            <p className="text-white/50 mt-1">Here are your video projects</p>
          </div>
          <Link
            href="/projects/new"
            className="flex items-center gap-2 bg-brand-600 hover:bg-brand-500 text-white font-semibold px-5 py-2.5 rounded-xl transition-colors"
          >
            <Plus className="w-4 h-4" />
            New Project
          </Link>
        </div>

        {/* Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
          <StatCard label="Total Projects" value={stats.total} icon={<Video className="w-5 h-5" />} color="brand" />
          <StatCard label="Complete" value={stats.complete} icon={<CheckCircle className="w-5 h-5" />} color="green" />
          <StatCard label="In Progress" value={stats.inProgress} icon={<Clock className="w-5 h-5" />} color="yellow" />
          <StatCard label="Failed" value={stats.failed} icon={<AlertCircle className="w-5 h-5" />} color="red" />
        </div>

        {/* Projects grid */}
        {loading ? (
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4">
            {Array.from({ length: 5 }).map((_, i) => (
              <div key={i} className="rounded-2xl overflow-hidden border border-white/5">
                <div className="aspect-[9/16] max-h-48 skeleton" />
                <div className="p-4 space-y-2">
                  <div className="skeleton h-4 w-3/4" />
                  <div className="skeleton h-3 w-1/2" />
                </div>
              </div>
            ))}
          </div>
        ) : projects.length === 0 ? (
          <div className="text-center py-20">
            <div className="text-6xl mb-4">🎬</div>
            <h3 className="text-xl font-semibold mb-2">No projects yet</h3>
            <p className="text-white/40 mb-6">Create your first AI-generated video to get started.</p>
            <Link
              href="/projects/new"
              className="inline-flex items-center gap-2 bg-brand-600 hover:bg-brand-500 text-white font-semibold px-6 py-3 rounded-xl transition-colors"
            >
              <Plus className="w-4 h-4" /> Create First Project
            </Link>
          </div>
        ) : (
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4">
            {projects.map((project) => (
              <ProjectCard key={project.id} project={project} onDelete={handleDelete} />
            ))}
          </div>
        )}
      </div>
    </AppShell>
  );
}

function StatCard({ label, value, icon, color }: { label: string; value: number; icon: React.ReactNode; color: string }) {
  const colors: Record<string, string> = {
    brand: 'bg-brand-600/10 text-brand-400 border-brand-600/20',
    green: 'bg-green-500/10 text-green-400 border-green-500/20',
    yellow: 'bg-yellow-500/10 text-yellow-400 border-yellow-500/20',
    red: 'bg-red-500/10 text-red-400 border-red-500/20',
  };

  return (
    <div className="glass rounded-xl p-5 border border-white/5">
      <div className={`inline-flex p-2 rounded-lg mb-3 border ${colors[color]}`}>
        {icon}
      </div>
      <p className="text-2xl font-bold">{value}</p>
      <p className="text-white/40 text-sm">{label}</p>
    </div>
  );
}
