'use client';

import Link from 'next/link';
import { Zap, Play, Star, ArrowRight, CheckCircle, Video, Mic, Image, Subtitles } from 'lucide-react';

const features = [
  { icon: '✍️', title: 'AI Script Writing', desc: 'Viral hooks and scene-by-scene breakdowns optimized for each platform.' },
  { icon: '🎙️', title: 'Voice Generation', desc: 'Professional voiceovers with multiple voice styles and tones.' },
  { icon: '🖼️', title: 'Scene Visuals', desc: 'AI-generated images for each scene with your chosen visual style.' },
  { icon: '📝', title: 'Auto Subtitles', desc: 'Burned-in subtitles styled for maximum engagement and retention.' },
  { icon: '🎬', title: 'Video Assembly', desc: 'Automatic rendering to 9:16 vertical MP4 ready to upload.' },
  { icon: '⚡', title: 'One-Click Export', desc: 'Download your finished video and post immediately.' },
];

const useCases = [
  { icon: '🏠', niche: 'Real Estate', desc: 'Property listings that get DMs' },
  { icon: '💪', niche: 'Fitness', desc: 'Challenge promos that go viral' },
  { icon: '🍽️', niche: 'Restaurants', desc: 'Food specials that fill tables' },
  { icon: '📚', niche: 'Coaches', desc: 'Authority content that converts' },
  { icon: '🛒', niche: 'E-commerce', desc: 'Product showcases that sell' },
  { icon: '💡', niche: 'Creators', desc: 'Scale content 10x faster' },
];

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-[#0f0f1a] text-white overflow-hidden">
      {/* Nav */}
      <nav className="border-b border-white/5 px-6 py-4">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 bg-brand-600 rounded-lg flex items-center justify-center">
              <Zap className="w-4 h-4 text-white" />
            </div>
            <span className="font-bold text-lg">AI VideoGen</span>
          </div>
          <div className="flex items-center gap-4">
            <Link href="/auth/login" className="text-sm text-white/60 hover:text-white transition-colors">
              Sign in
            </Link>
            <Link
              href="/auth/register"
              className="bg-brand-600 hover:bg-brand-500 text-white text-sm font-medium px-4 py-2 rounded-lg transition-colors"
            >
              Get Started Free
            </Link>
          </div>
        </div>
      </nav>

      {/* Hero */}
      <section className="relative py-24 px-6 text-center">
        <div className="absolute inset-0 bg-gradient-radial from-brand-950/40 via-transparent to-transparent" />
        <div className="relative max-w-4xl mx-auto">
          <div className="inline-flex items-center gap-2 bg-brand-950/50 border border-brand-800/50 rounded-full px-4 py-2 text-sm text-brand-300 mb-8">
            <Star className="w-3 h-3 fill-current" />
            Built for businesses that want to go viral
          </div>
          <h1 className="text-5xl md:text-7xl font-bold leading-tight mb-6">
            Create Viral Videos
            <br />
            <span className="gradient-text">In Minutes, Not Hours</span>
          </h1>
          <p className="text-xl text-white/60 max-w-2xl mx-auto mb-10">
            Enter your topic. Our AI writes the script, generates visuals, records the voiceover, adds subtitles,
            and renders a 9:16 video ready to post on TikTok, Reels, or Shorts.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link
              href="/auth/register"
              className="bg-brand-600 hover:bg-brand-500 text-white font-semibold px-8 py-4 rounded-xl text-lg transition-colors flex items-center justify-center gap-2"
            >
              Create Your First Video <ArrowRight className="w-5 h-5" />
            </Link>
            <Link
              href="/auth/login"
              className="border border-white/10 hover:border-white/20 text-white font-semibold px-8 py-4 rounded-xl text-lg transition-colors flex items-center justify-center gap-2"
            >
              <Play className="w-5 h-5" /> Sign In
            </Link>
          </div>
        </div>
      </section>

      {/* Demo preview */}
      <section className="py-16 px-6">
        <div className="max-w-5xl mx-auto">
          <div className="glass rounded-2xl p-8 border border-white/5">
            <div className="flex items-center gap-3 mb-6">
              <div className="w-3 h-3 rounded-full bg-red-500" />
              <div className="w-3 h-3 rounded-full bg-yellow-500" />
              <div className="w-3 h-3 rounded-full bg-green-500" />
              <span className="text-white/30 text-sm ml-2">AI Video Generator — Dashboard</span>
            </div>
            <div className="grid grid-cols-3 gap-4">
              {['Real Estate Listing', 'Gym Promo', 'Restaurant Special'].map((title, i) => (
                <div key={i} className="bg-[#1a1a2e] rounded-xl p-4 border border-white/5">
                  <div className="aspect-[9/16] bg-gradient-to-b from-brand-900/50 to-purple-900/30 rounded-lg mb-3 flex items-center justify-center">
                    <span className="text-3xl">{['🏠', '💪', '🍽️'][i]}</span>
                  </div>
                  <p className="text-sm font-medium truncate">{title}</p>
                  <span className="text-xs bg-green-500/20 text-green-300 px-2 py-0.5 rounded-full">
                    {i === 0 ? 'Complete' : 'Draft'}
                  </span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="py-20 px-6">
        <div className="max-w-6xl mx-auto">
          <h2 className="text-3xl font-bold text-center mb-4">Everything You Need to Go Viral</h2>
          <p className="text-white/50 text-center mb-12">A complete AI pipeline from topic to finished video.</p>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {features.map((f) => (
              <div key={f.title} className="glass rounded-xl p-6 card-glow transition-all border border-white/5 hover:border-brand-800/50">
                <div className="text-3xl mb-4">{f.icon}</div>
                <h3 className="font-semibold text-lg mb-2">{f.title}</h3>
                <p className="text-white/50 text-sm">{f.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Use cases */}
      <section className="py-20 px-6 bg-[#16213e]/30">
        <div className="max-w-6xl mx-auto">
          <h2 className="text-3xl font-bold text-center mb-4">Built for Every Niche</h2>
          <p className="text-white/50 text-center mb-12">Optimized prompts and templates for your industry.</p>
          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
            {useCases.map((u) => (
              <div key={u.niche} className="text-center p-4 rounded-xl border border-white/5 hover:border-brand-800/50 transition-all">
                <div className="text-3xl mb-2">{u.icon}</div>
                <p className="font-medium text-sm">{u.niche}</p>
                <p className="text-white/40 text-xs mt-1">{u.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Pipeline steps */}
      <section className="py-20 px-6">
        <div className="max-w-4xl mx-auto">
          <h2 className="text-3xl font-bold text-center mb-12">How It Works</h2>
          <div className="space-y-4">
            {[
              { step: '01', title: 'Fill the form', desc: 'Enter your topic, audience, tone, platform, and style preferences.' },
              { step: '02', title: 'AI generates your script', desc: 'Hook, full script, scene breakdown, visual prompts — all done in seconds.' },
              { step: '03', title: 'Review & edit', desc: 'See every scene and tweak the script before rendering.' },
              { step: '04', title: 'Click Render', desc: 'AI generates images, voiceover, subtitles, and assembles your 9:16 MP4.' },
              { step: '05', title: 'Download & post', desc: 'Your video is ready. Download and upload to TikTok, Reels, or Shorts.' },
            ].map((step) => (
              <div key={step.step} className="flex items-start gap-6 glass rounded-xl p-6 border border-white/5">
                <span className="text-3xl font-bold text-brand-400/30 min-w-[3rem]">{step.step}</span>
                <div>
                  <h3 className="font-semibold text-lg">{step.title}</h3>
                  <p className="text-white/50 text-sm mt-1">{step.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-20 px-6 text-center">
        <div className="max-w-2xl mx-auto">
          <h2 className="text-4xl font-bold mb-4">Start Creating Today</h2>
          <p className="text-white/50 mb-8">No credit card needed for the demo. Full pipeline with mock providers included.</p>
          <Link
            href="/auth/register"
            className="inline-flex items-center gap-2 bg-brand-600 hover:bg-brand-500 text-white font-bold px-10 py-4 rounded-xl text-lg transition-colors"
          >
            Get Started Free <ArrowRight className="w-5 h-5" />
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-white/5 py-8 px-6 text-center text-white/30 text-sm">
        <p>© 2024 AI VideoGen MVP · Built with Next.js + FastAPI</p>
      </footer>
    </div>
  );
}
