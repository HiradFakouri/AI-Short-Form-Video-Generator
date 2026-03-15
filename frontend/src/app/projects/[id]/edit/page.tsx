'use client';

import { useEffect, useState } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';
import toast from 'react-hot-toast';
import { ArrowLeft, Save, RefreshCw } from 'lucide-react';
import { AppShell } from '@/components/layout/AppShell';
import { api } from '@/lib/api';
import { getErrorMessage } from '@/lib/utils';
import type { Script, Scene } from '@/types';

export default function EditScriptPage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const [script, setScript] = useState<Script | null>(null);
  const [scenes, setScenes] = useState<Scene[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [form, setForm] = useState({
    title_hook: '',
    voiceover_text: '',
    subtitle_text: '',
    cta_line: '',
    full_script: '',
  });

  useEffect(() => {
    loadData();
  }, [id]);

  const loadData = async () => {
    try {
      const [s, sc] = await Promise.all([api.getScript(id), api.getScenes(id)]);
      setScript(s);
      setScenes(sc);
      setForm({
        title_hook: s.title_hook || '',
        voiceover_text: s.voiceover_text || '',
        subtitle_text: s.subtitle_text || '',
        cta_line: s.cta_line || '',
        full_script: s.full_script || '',
      });
    } catch (err) {
      toast.error('Could not load script');
      router.push(`/projects/${id}`);
    } finally {
      setLoading(false);
    }
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      const updated = await api.updateScript(id, form);
      setScript(updated);
      toast.success('Script saved!');
    } catch (err) {
      toast.error(getErrorMessage(err));
    } finally {
      setSaving(false);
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

  return (
    <AppShell>
      <div className="p-8 max-w-4xl mx-auto">
        <div className="flex items-center justify-between mb-8">
          <div className="flex items-center gap-4">
            <Link href={`/projects/${id}`} className="p-2 hover:bg-white/5 rounded-xl transition-colors text-white/50 hover:text-white">
              <ArrowLeft className="w-5 h-5" />
            </Link>
            <div>
              <h1 className="text-2xl font-bold">Edit Script</h1>
              <p className="text-white/50 text-sm mt-1">Refine your content before rendering</p>
            </div>
          </div>
          <button
            onClick={handleSave}
            disabled={saving}
            className="flex items-center gap-2 bg-brand-600 hover:bg-brand-500 disabled:opacity-50 text-white font-semibold px-5 py-2.5 rounded-xl transition-colors"
          >
            {saving ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Save className="w-4 h-4" />}
            {saving ? 'Saving...' : 'Save Changes'}
          </button>
        </div>

        <div className="space-y-5">
          <TextArea
            label="Hook (Opening Line)"
            value={form.title_hook}
            onChange={(v) => setForm({ ...form, title_hook: v })}
            rows={2}
            placeholder="The attention-grabbing first line..."
          />

          <TextArea
            label="Full Script"
            value={form.full_script}
            onChange={(v) => setForm({ ...form, full_script: v })}
            rows={10}
            placeholder="Full scene-by-scene script..."
          />

          <TextArea
            label="Voiceover Text (clean narration)"
            value={form.voiceover_text}
            onChange={(v) => setForm({ ...form, voiceover_text: v })}
            rows={5}
            placeholder="What the AI voice will narrate..."
          />

          <TextArea
            label="Subtitle Text"
            value={form.subtitle_text}
            onChange={(v) => setForm({ ...form, subtitle_text: v })}
            rows={2}
            placeholder="On-screen subtitle text..."
          />

          <TextArea
            label="Call-to-Action"
            value={form.cta_line}
            onChange={(v) => setForm({ ...form, cta_line: v })}
            rows={1}
            placeholder="Your CTA line..."
          />

          {/* Scenes preview (read-only) */}
          {scenes.length > 0 && (
            <div className="glass rounded-2xl p-6 border border-white/5">
              <h3 className="font-semibold mb-4">Scene Breakdown ({scenes.length} scenes)</h3>
              <div className="space-y-3">
                {scenes.map((scene, i) => (
                  <div key={scene.id} className="flex gap-4 p-4 bg-white/3 rounded-xl border border-white/5">
                    <div className="w-7 h-7 bg-brand-600/20 rounded-lg flex items-center justify-center text-brand-300 text-xs font-bold flex-shrink-0">
                      {i + 1}
                    </div>
                    <div className="space-y-1">
                      <p className="text-sm font-medium">{scene.on_screen_text}</p>
                      <p className="text-xs text-white/50">{scene.narration_line}</p>
                      <p className="text-xs text-white/30 italic">{scene.visual_prompt}</p>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </AppShell>
  );
}

function TextArea({
  label, value, onChange, rows, placeholder
}: {
  label: string; value: string; onChange: (v: string) => void; rows: number; placeholder: string;
}) {
  return (
    <div className="glass rounded-2xl p-6 border border-white/5">
      <label className="block text-sm font-medium text-white/70 mb-3">{label}</label>
      <textarea
        value={value}
        onChange={(e) => onChange(e.target.value)}
        rows={rows}
        placeholder={placeholder}
        className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white placeholder-white/30 focus:outline-none focus:border-brand-500 focus:ring-1 focus:ring-brand-500 transition-all resize-none"
      />
    </div>
  );
}
