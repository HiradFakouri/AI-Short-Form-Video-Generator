'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';
import toast from 'react-hot-toast';
import { ArrowLeft, Download, CheckCircle, XCircle, Clock, RefreshCw } from 'lucide-react';
import { AppShell } from '@/components/layout/AppShell';
import { api } from '@/lib/api';
import { getErrorMessage, formatDate } from '@/lib/utils';
import type { Render, Asset } from '@/types';

export default function RenderStatusPage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const [render, setRender] = useState<Render | null>(null);
  const [history, setHistory] = useState<Render[]>([]);
  const [assets, setAssets] = useState<Asset[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadData();
  }, [id]);

  useEffect(() => {
    if (!render || ['complete', 'failed'].includes(render.status)) return;
    const poll = setInterval(async () => {
      try {
        const r = await api.getRenderStatus(id);
        setRender(r);
        if (['complete', 'failed'].includes(r.status)) {
          clearInterval(poll);
          if (r.status === 'complete') toast.success('Render complete!');
          loadData();
        }
      } catch {}
    }, 2000);
    return () => clearInterval(poll);
  }, [render?.status]);

  const loadData = async () => {
    try {
      const [r, h, a] = await Promise.all([
        api.getRenderStatus(id).catch(() => null),
        api.getRenderHistory(id).catch(() => []),
        api.getProjectAssets(id).catch(() => []),
      ]);
      setRender(r);
      setHistory(h);
      setAssets(a);
    } catch (err) {
      toast.error(getErrorMessage(err));
    } finally {
      setLoading(false);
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

  const videoAssets = assets.filter((a) => a.asset_type === 'video');
  const imageAssets = assets.filter((a) => a.asset_type === 'image');
  const audioAssets = assets.filter((a) => a.asset_type === 'audio');

  return (
    <AppShell>
      <div className="p-8 max-w-4xl mx-auto">
        <div className="flex items-center gap-4 mb-8">
          <Link href={`/projects/${id}`} className="p-2 hover:bg-white/5 rounded-xl transition-colors text-white/50 hover:text-white">
            <ArrowLeft className="w-5 h-5" />
          </Link>
          <div>
            <h1 className="text-2xl font-bold">Render Status</h1>
            <p className="text-white/50 text-sm mt-1">Video pipeline progress and assets</p>
          </div>
        </div>

        {/* Current render */}
        {render ? (
          <div className="glass rounded-2xl p-8 border border-white/5 mb-6">
            <div className="flex items-center gap-4 mb-6">
              {render.status === 'complete' && <CheckCircle className="w-10 h-10 text-green-400" />}
              {render.status === 'failed' && <XCircle className="w-10 h-10 text-red-400" />}
              {['queued', 'processing'].includes(render.status) && (
                <RefreshCw className="w-10 h-10 text-yellow-400 animate-spin" />
              )}
              <div>
                <h2 className="text-xl font-bold capitalize">{render.status}</h2>
                <p className="text-white/50 text-sm">
                  {render.status === 'processing' ? `${render.progress.toFixed(0)}% complete` :
                   render.status === 'complete' ? `Duration: ${render.duration_seconds?.toFixed(1)}s • ${render.file_size}` :
                   render.status === 'failed' ? render.error_message : 'Waiting in queue...'}
                </p>
              </div>
            </div>

            {['queued', 'processing'].includes(render.status) && (
              <div className="mb-6">
                <div className="flex justify-between text-xs text-white/40 mb-2">
                  <span>Progress</span>
                  <span>{render.progress.toFixed(0)}%</span>
                </div>
                <div className="w-full bg-white/5 rounded-full h-3">
                  <div
                    className="bg-gradient-to-r from-brand-500 to-purple-500 h-3 rounded-full progress-bar"
                    style={{ width: `${render.progress}%` }}
                  />
                </div>

                {/* Pipeline steps */}
                <div className="grid grid-cols-5 gap-2 mt-4">
                  {[
                    { label: 'Script', threshold: 10 },
                    { label: 'Images', threshold: 40 },
                    { label: 'Voice', threshold: 55 },
                    { label: 'Subtitles', threshold: 65 },
                    { label: 'Render', threshold: 95 },
                  ].map((step) => (
                    <div key={step.label} className="text-center">
                      <div className={`w-6 h-6 rounded-full mx-auto mb-1 flex items-center justify-center ${
                        render.progress >= step.threshold ? 'bg-green-500' : 'bg-white/10'
                      }`}>
                        {render.progress >= step.threshold && <CheckCircle className="w-3 h-3 text-white" />}
                      </div>
                      <p className="text-xs text-white/40">{step.label}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {render.status === 'complete' && render.output_url && (
              <a
                href={`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}${render.output_url}`}
                target="_blank"
                rel="noreferrer"
                className="inline-flex items-center gap-2 bg-green-600 hover:bg-green-500 text-white font-semibold px-6 py-3 rounded-xl transition-colors"
              >
                <Download className="w-5 h-5" /> Download Video
              </a>
            )}
          </div>
        ) : (
          <div className="glass rounded-2xl p-8 border border-white/5 mb-6 text-center">
            <Clock className="w-12 h-12 text-white/20 mx-auto mb-4" />
            <p className="text-white/50">No renders yet. Go back and click "Render Video".</p>
            <Link href={`/projects/${id}`} className="text-brand-400 hover:text-brand-300 text-sm mt-2 inline-block">
              ← Back to project
            </Link>
          </div>
        )}

        {/* Assets */}
        {assets.length > 0 && (
          <div className="glass rounded-2xl p-6 border border-white/5 mb-6">
            <h3 className="font-semibold mb-4">Generated Assets ({assets.length})</h3>
            <div className="grid grid-cols-3 gap-3">
              <AssetGroup label={`${videoAssets.length} Videos`} assets={videoAssets} />
              <AssetGroup label={`${imageAssets.length} Images`} assets={imageAssets} />
              <AssetGroup label={`${audioAssets.length} Audio files`} assets={audioAssets} />
            </div>
          </div>
        )}

        {/* Render history */}
        {history.length > 1 && (
          <div className="glass rounded-2xl p-6 border border-white/5">
            <h3 className="font-semibold mb-4">Render History</h3>
            <div className="space-y-2">
              {history.map((r) => (
                <div key={r.id} className="flex items-center justify-between p-3 bg-white/3 rounded-xl">
                  <div className="flex items-center gap-3">
                    <span className={`w-2 h-2 rounded-full ${
                      r.status === 'complete' ? 'bg-green-400' :
                      r.status === 'failed' ? 'bg-red-400' : 'bg-yellow-400'
                    }`} />
                    <span className="text-sm capitalize">{r.status}</span>
                  </div>
                  <span className="text-xs text-white/40">{formatDate(r.created_at)}</span>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </AppShell>
  );
}

function AssetGroup({ label, assets }: { label: string; assets: Asset[] }) {
  return (
    <div className="bg-white/3 rounded-xl p-4 border border-white/5">
      <p className="text-sm font-medium mb-2">{label}</p>
      <div className="space-y-1">
        {assets.slice(0, 3).map((a) => (
          <p key={a.id} className="text-xs text-white/40 truncate">{a.filename}</p>
        ))}
        {assets.length === 0 && <p className="text-xs text-white/30">None yet</p>}
      </div>
    </div>
  );
}
