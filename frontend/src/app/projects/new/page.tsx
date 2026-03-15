'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import toast from 'react-hot-toast';
import { ArrowLeft, Zap } from 'lucide-react';
import Link from 'next/link';
import { AppShell } from '@/components/layout/AppShell';
import { api } from '@/lib/api';
import { getErrorMessage, TONES, VISUAL_STYLES, VOICE_STYLES, SUBTITLE_STYLES, NICHES, PLATFORMS, DURATIONS } from '@/lib/utils';

const schema = z.object({
  title: z.string().min(3, 'Min 3 chars').max(100),
  topic: z.string().min(10, 'Describe your topic in at least 10 chars').max(500),
  target_audience: z.string().min(3),
  tone: z.string(),
  niche: z.string(),
  duration: z.enum(['15s', '30s', '60s']),
  platform: z.enum(['tiktok', 'reels', 'shorts']),
  visual_style: z.string(),
  voice_style: z.string(),
  subtitle_style: z.string(),
  cta: z.string().min(3).max(200),
});

type FormData = z.infer<typeof schema>;

export default function NewProjectPage() {
  const [isLoading, setIsLoading] = useState(false);
  const router = useRouter();

  const { register, handleSubmit, control, formState: { errors } } = useForm<FormData>({
    resolver: zodResolver(schema),
    defaultValues: {
      tone: 'energetic',
      niche: 'general',
      duration: '15s',
      platform: 'tiktok',
      visual_style: 'cinematic',
      voice_style: 'professional',
      subtitle_style: 'bold',
      cta: 'Follow for more!',
    },
  });

  const onSubmit = async (data: FormData) => {
    setIsLoading(true);
    try {
      const { title, topic, ...settings } = data;
      const project = await api.createProject(title, topic, settings);
      toast.success('Project created! Generating your content...');

      // Auto-trigger generation
      try {
        await api.generateContent(project.id);
        toast.success('Script generated! Review your content.');
        router.push(`/projects/${project.id}`);
      } catch (genErr) {
        toast.error('Project created but generation failed. Try generating from the project page.');
        router.push(`/projects/${project.id}`);
      }
    } catch (err) {
      toast.error(getErrorMessage(err));
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <AppShell>
      <div className="p-8 max-w-3xl mx-auto">
        <div className="flex items-center gap-4 mb-8">
          <Link href="/dashboard" className="p-2 hover:bg-white/5 rounded-xl transition-colors text-white/50 hover:text-white">
            <ArrowLeft className="w-5 h-5" />
          </Link>
          <div>
            <h1 className="text-2xl font-bold">Create New Project</h1>
            <p className="text-white/50 text-sm mt-1">Fill in the details and AI will do the rest</p>
          </div>
        </div>

        <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
          {/* Basic info */}
          <div className="glass rounded-2xl p-6 border border-white/5 space-y-5">
            <h2 className="font-semibold text-lg">Video Information</h2>

            <Field label="Project Title" error={errors.title?.message}>
              <input {...register('title')} placeholder="e.g. 'Real Estate Listing - Luxury Condo'" className={inputCls} />
            </Field>

            <Field label="Video Topic / Brief" error={errors.topic?.message}>
              <textarea
                {...register('topic')}
                rows={3}
                placeholder="e.g. 'Modern luxury condo in downtown with stunning city views, 3 bed/2 bath, $850k'"
                className={inputCls + ' resize-none'}
              />
            </Field>

            <Field label="Target Audience" error={errors.target_audience?.message}>
              <input {...register('target_audience')} placeholder="e.g. 'luxury home buyers aged 30-50'" className={inputCls} />
            </Field>
          </div>

          {/* Platform & Duration */}
          <div className="glass rounded-2xl p-6 border border-white/5 space-y-5">
            <h2 className="font-semibold text-lg">Platform & Format</h2>
            <div className="grid grid-cols-2 gap-4">
              <Field label="Platform" error={errors.platform?.message}>
                <Controller
                  name="platform"
                  control={control}
                  render={({ field }) => (
                    <div className="grid grid-cols-3 gap-2">
                      {PLATFORMS.map((p) => (
                        <button
                          key={p.value}
                          type="button"
                          onClick={() => field.onChange(p.value)}
                          className={`py-2 px-3 rounded-xl text-sm font-medium transition-all border ${
                            field.value === p.value
                              ? 'bg-brand-600/20 border-brand-500 text-brand-300'
                              : 'border-white/10 text-white/50 hover:border-white/20'
                          }`}
                        >
                          {p.label}
                        </button>
                      ))}
                    </div>
                  )}
                />
              </Field>

              <Field label="Duration" error={errors.duration?.message}>
                <Controller
                  name="duration"
                  control={control}
                  render={({ field }) => (
                    <div className="grid grid-cols-3 gap-2">
                      {DURATIONS.map((d) => (
                        <button
                          key={d.value}
                          type="button"
                          onClick={() => field.onChange(d.value)}
                          className={`py-2 px-3 rounded-xl text-sm font-medium transition-all border ${
                            field.value === d.value
                              ? 'bg-brand-600/20 border-brand-500 text-brand-300'
                              : 'border-white/10 text-white/50 hover:border-white/20'
                          }`}
                        >
                          {d.value}
                        </button>
                      ))}
                    </div>
                  )}
                />
              </Field>
            </div>
          </div>

          {/* Style settings */}
          <div className="glass rounded-2xl p-6 border border-white/5 space-y-5">
            <h2 className="font-semibold text-lg">Style & Tone</h2>

            <div className="grid grid-cols-2 gap-4">
              <Field label="Niche" error={errors.niche?.message}>
                <SelectGroup name="niche" options={NICHES} register={register} />
              </Field>
              <Field label="Tone" error={errors.tone?.message}>
                <SelectGroup name="tone" options={TONES} register={register} />
              </Field>
              <Field label="Visual Style" error={errors.visual_style?.message}>
                <SelectGroup name="visual_style" options={VISUAL_STYLES} register={register} />
              </Field>
              <Field label="Voice Style" error={errors.voice_style?.message}>
                <SelectGroup name="voice_style" options={VOICE_STYLES} register={register} />
              </Field>
            </div>

            <Field label="Subtitle Style" error={errors.subtitle_style?.message}>
              <SelectGroup name="subtitle_style" options={SUBTITLE_STYLES} register={register} />
            </Field>

            <Field label="Call-to-Action (CTA)" error={errors.cta?.message}>
              <input {...register('cta')} placeholder="e.g. 'DM us for a private showing!'" className={inputCls} />
            </Field>
          </div>

          <button
            type="submit"
            disabled={isLoading}
            className="w-full bg-brand-600 hover:bg-brand-500 disabled:opacity-50 disabled:cursor-not-allowed text-white font-bold py-4 rounded-xl text-lg transition-colors flex items-center justify-center gap-3"
          >
            {isLoading ? (
              <>
                <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin" />
                Generating your video...
              </>
            ) : (
              <>
                <Zap className="w-5 h-5" />
                Generate Video
              </>
            )}
          </button>
        </form>
      </div>
    </AppShell>
  );
}

function Field({ label, error, children }: { label: string; error?: string; children: React.ReactNode }) {
  return (
    <div>
      <label className="block text-sm font-medium text-white/70 mb-2">{label}</label>
      {children}
      {error && <p className="text-red-400 text-xs mt-1">{error}</p>}
    </div>
  );
}

function SelectGroup({ name, options, register }: { name: string; options: string[]; register: any }) {
  return (
    <select
      {...register(name)}
      className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white focus:outline-none focus:border-brand-500 focus:ring-1 focus:ring-brand-500 transition-all"
    >
      {options.map((o) => (
        <option key={o} value={o} className="bg-[#1a1a2e]">
          {o.charAt(0).toUpperCase() + o.slice(1)}
        </option>
      ))}
    </select>
  );
}

const inputCls = 'w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white placeholder-white/30 focus:outline-none focus:border-brand-500 focus:ring-1 focus:ring-brand-500 transition-all';
