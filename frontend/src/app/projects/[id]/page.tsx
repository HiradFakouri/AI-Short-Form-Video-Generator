'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';
import toast from 'react-hot-toast';
import {
  ArrowLeft, Play, Edit, Zap, RefreshCw, Download,
  FileText, Film, Layers, CheckCircle, Clock
} from 'lucide-react';
import { AppShell } from '@/components/layout/AppShell';
import { ProjectStatusBadge } from '@/components/ui/StatusBadge';
import { api } from '@/lib/api';
import { getErrorMessage, formatDate } from '@/lib/utils';
import type { Project, Script, Scene, Render } from '@/types';

export default function ProjectDetailPage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const [project, setProject] = useState<Project | null>(null);
  const [script, setScript] = useState<Script | null>(null);
  const [scenes, setScenes] = useState<Scene[]>([]);
  const [render, setRender] = useState<Render | null>(null);
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const [rendering, setRendering] = useState(false);

  useEffect(() => {
    loadProject();
  }, [id]);

  // Poll render status
  useEffect(() => {
    if (!render || !['queued', 'processing'].includes(render.status)) return;
    const interval = setInterval(async () => {
      try {
        const updated = await api.getRenderStatus(id);
        setRender(updated);
        if (['complete', 'failed'].includes(updated.status)) {
          clearInterval(interval);
          if (updated.status === 'complete') toast.success('Video rendered successfully!');
          else toast.error('Render failed: ' + (updated.error_message || 'Unknown error'));
          loadProject();
        }
      } catch (e) {}
    }, 2000);
    return () => clearInterval(interval);
  }, [render?.status]);

  const loadProject = async () => {
    try {
      const [p, s, sc] = await Promise.all([
        api.getProject(id),
        api.getScript(id).catch(() => null),
        api.getScenes(id).catch(() => []),
      ]);
      setProject(p);
      setScript(s);
      setScenes(sc);

      try {
        const r = await api.getRenderStatus(id);
        setRender(r);
      } catch {}
    } catch (err) {
      toast.error(getErrorMessage(err));
      router.push('/dashboard');
    } finally {
      setLoading(false);
    }
  };

  const handleGenerate = async () => {
    if (!project) return;
    setGenerating(true);
    try {
      const result = await api.generateContent(id);
      setScript(result.script);
      setScenes(result.scenes);
      toast.success('Content generated!');
      loadProject();
    } catch (err) {
      toast.error(getErrorMessage(err));
    } finally {
      setGenerating(false);
    }
  };

  const handleRender = async () => {
    setRendering(true);
    try {
      const r = await api.startRender(id);
      setRender(r);
      toast.success('Render started!');
    } catch (err) {
      toast.error(getErrorMessage(err));
    } finally {
      setRendering(false);
    }
  };

  if (loading) {
    return (
      <AppShell>
        <div className="flex items-center justify-center h-full">
          <div className="w-8 h-8 border-2 border-brand-500 border-t-transparent rounded-full animate-spin" />
        </div>
      </AppShell>
    );
  }

  if (!project) return null;

  return (
    <AppShell>
      <div className="p-8 max-w-5xl mx-auto">
        {/* Header */}
        <div className="flex items-center gap-4 mb-8">
          <Link href="/dashboard" className="p-2 hover:bg-white/5 rounded-xl transition-colors text-white/50 hover:text-white">
            <ArrowLeft className="w-5 h-5" />
          </Link>
          <div className="flex-1">
            <div className="flex items-center gap-3">
              <h1 className="text-2xl font-bold">{project.title}</h1>
              <ProjectStatusBadge status={project.status} />
            </div>
            <p className="text-white/50 text-sm mt-1">{project.topic}</p>
          </div>
          <div className="flex items-center gap-3">
            {!script && (
              <button
                onClick={handleGenerate}
                disabled={generating}
                className="flex items-center gap-2 bg-brand-600 hover:bg-brand-500 disabled:opacity-50 text-white font-semibold px-5 py-2.5 rounded-xl transition-colors"
              >
                {generating ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Zap className="w-4 h-4" />}
                {generating ? 'Generating...' : 'Generate Content'}
              </button>
            )}
            {script && (
              <>
                <Link
                  href={`/projects/${id}/edit`}
                  className="flex items-center gap-2 border border-white/10 hover:border-white/20 text-white/70 hover:text-white font-medium px-4 py-2.5 rounded-xl transition-colors"
                >
                  <Edit className="w-4 h-4" /> Edit Script
                </Link>
                {project.status !== 'complete' && (
                  <button
                    onClick={handleRender}
                    disabled={rendering || ['queued', 'processing'].includes(render?.status || '')}
                    className="flex items-center gap-2 bg-green-600 hover:bg-green-500 disabled:opacity-50 text-white font-semibold px-5 py-2.5 rounded-xl transition-colors"
                  >
                    {rendering ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Play className="w-4 h-4" />}
                    {rendering ? 'Starting...' : 'Render Video'}
                  </button>
                )}
              </>
            )}
          </div>
        </div>

        <div className="grid grid-cols-3 gap-6">
          {/* Left: Settings + Render */}
          <div className="space-y-4">
            {/* Project settings */}
            {project.settings && (
              <div className="glass rounded-2xl p-5 border border-white/5">
                <h3 className="font-semibold mb-4 flex items-center gap-2">
                  <Layers className="w-4 h-4 text-brand-400" /> Settings
                </h3>
                <dl className="space-y-2 text-sm">
                  {[
                    ['Platform', project.settings.platform],
                    ['Duration', project.settings.duration],
                    ['Niche', project.settings.niche],
                    ['Tone', project.settings.tone],
                    ['Visual', project.settings.visual_style],
                    ['Voice', project.settings.voice_style],
                  ].map(([k, v]) => (
                    <div key={k} className="flex justify-between">
                      <dt className="text-white/40">{k}</dt>
                      <dd className="text-white/80 capitalize">{v}</dd>
                    </div>
                  ))}
                </dl>
              </div>
            )}

            {/* Render status */}
            {render && (
              <div className="glass rounded-2xl p-5 border border-white/5">
                <h3 className="font-semibold mb-4 flex items-center gap-2">
                  <Film className="w-4 h-4 text-green-400" /> Render Status
                </h3>
                <div className="space-y-3">
                  <div className="flex justify-between text-sm">
                    <span className="text-white/40">Status</span>
                    <span className={`capitalize font-medium ${
                      render.status === 'complete' ? 'text-green-400' :
                      render.status === 'failed' ? 'text-red-400' :
                      render.status === 'processing' ? 'text-yellow-400 animate-pulse' : 'text-white/60'
                    }`}>{render.status}</span>
                  </div>
                  {['queued', 'processing'].includes(render.status) && (
                    <div>
                      <div className="flex justify-between text-xs text-white/40 mb-1">
                        <span>Progress</span>
                        <span>{render.progress.toFixed(0)}%</span>
                      </div>
                      <div className="w-full bg-white/5 rounded-full h-2">
                        <div
                          className="bg-brand-500 h-2 rounded-full progress-bar"
                          style={{ width: `${render.progress}%` }}
                        />
                      </div>
                    </div>
                  )}
                  {render.status === 'complete' && render.output_url && (
                    <a
                      href={`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}${render.output_url}`}
                      target="_blank"
                      rel="noreferrer"
                      className="flex items-center gap-2 bg-green-600/20 border border-green-600/30 text-green-300 font-medium px-4 py-2 rounded-xl text-sm hover:bg-green-600/30 transition-colors"
                    >
                      <Download className="w-4 h-4" /> Download Video
                    </a>
                  )}
                  {render.error_message && (
                    <p className="text-red-400 text-xs">{render.error_message}</p>
                  )}
                </div>
              </div>
            )}
          </div>

          {/* Right: Script + Scenes */}
          <div className="col-span-2 space-y-4">
            {script ? (
              <>
                {/* Script */}
                <div className="glass rounded-2xl p-6 border border-white/5">
                  <div className="flex items-center justify-between mb-4">
                    <h3 className="font-semibold flex items-center gap-2">
                      <FileText className="w-4 h-4 text-brand-400" /> Script
                      {script.is_edited && (
                        <span className="text-xs bg-yellow-500/20 text-yellow-300 px-2 py-0.5 rounded-full">Edited</span>
                      )}
                    </h3>
                  </div>
                  <div className="space-y-3">
                    <div>
                      <p className="text-xs text-white/40 uppercase tracking-wider mb-1">Hook</p>
                      <p className="text-white font-semibold">{script.title_hook}</p>
                    </div>
                    <div>
                      <p className="text-xs text-white/40 uppercase tracking-wider mb-1">CTA</p>
                      <p className="text-white/80">{script.cta_line}</p>
                    </div>
                  </div>
                </div>

                {/* Scenes */}
                <div className="glass rounded-2xl p-6 border border-white/5">
                  <h3 className="font-semibold mb-4 flex items-center gap-2">
                    <Film className="w-4 h-4 text-brand-400" /> Scenes ({scenes.length})
                  </h3>
                  <div className="space-y-3">
                    {scenes.map((scene, i) => (
                      <div key={scene.id} className="flex gap-4 p-4 bg-white/3 rounded-xl border border-white/5">
                        <div className="w-7 h-7 bg-brand-600/20 rounded-lg flex items-center justify-center text-brand-300 text-xs font-bold flex-shrink-0">
                          {i + 1}
                        </div>
                        <div className="flex-1 min-w-0 space-y-1">
                          <p className="text-sm text-white font-medium">{scene.on_screen_text}</p>
                          <p className="text-xs text-white/50">{scene.narration_line}</p>
                          <p className="text-xs text-white/30 italic truncate">{scene.visual_prompt}</p>
                          <div className="flex gap-2">
                            <span className="text-xs bg-white/5 px-2 py-0.5 rounded text-white/40">{scene.estimated_duration}s</span>
                            <span className="text-xs bg-white/5 px-2 py-0.5 rounded text-white/40">{scene.transition_type}</span>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              </>
            ) : (
              <div className="glass rounded-2xl p-12 border border-white/5 text-center">
                <Zap className="w-12 h-12 text-brand-400/30 mx-auto mb-4" />
                <h3 className="font-semibold text-lg mb-2">No content generated yet</h3>
                <p className="text-white/40 text-sm mb-6">Click "Generate Content" to create your script and scene breakdown.</p>
                <button
                  onClick={handleGenerate}
                  disabled={generating}
                  className="bg-brand-600 hover:bg-brand-500 disabled:opacity-50 text-white font-semibold px-6 py-3 rounded-xl transition-colors"
                >
                  {generating ? 'Generating...' : 'Generate Now'}
                </button>
              </div>
            )}
          </div>
        </div>
      </div>
    </AppShell>
  );
}
