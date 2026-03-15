'use client';

import { useState, useEffect } from 'react';
import toast from 'react-hot-toast';
import { Save, User, Key, Server } from 'lucide-react';
import { AppShell } from '@/components/layout/AppShell';
import { useAuthStore } from '@/store/auth';
import { api } from '@/lib/api';
import { getErrorMessage } from '@/lib/utils';

export default function SettingsPage() {
  const { user, fetchMe } = useAuthStore();
  const [fullName, setFullName] = useState(user?.full_name || '');
  const [saving, setSaving] = useState(false);
  const [health, setHealth] = useState<{
    status: string;
    providers: Record<string, string>;
    version: string;
    environment: string;
  } | null>(null);

  useEffect(() => {
    api.health().then(setHealth).catch(() => {});
  }, []);

  const handleSaveProfile = async () => {
    setSaving(true);
    try {
      await api.updateMe(fullName);
      await fetchMe();
      toast.success('Profile updated');
    } catch (err) {
      toast.error(getErrorMessage(err));
    } finally {
      setSaving(false);
    }
  };

  return (
    <AppShell>
      <div className="p-8 max-w-2xl mx-auto">
        <h1 className="text-2xl font-bold mb-2">Settings</h1>
        <p className="text-white/50 mb-8">Manage your account and provider configuration</p>

        <div className="space-y-6">
          {/* Profile */}
          <div className="glass rounded-2xl p-6 border border-white/5">
            <h2 className="font-semibold mb-5 flex items-center gap-2">
              <User className="w-4 h-4 text-brand-400" /> Profile
            </h2>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-white/70 mb-2">Email</label>
                <input
                  value={user?.email || ''}
                  disabled
                  className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white/50 cursor-not-allowed"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-white/70 mb-2">Username</label>
                <input
                  value={user?.username || ''}
                  disabled
                  className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white/50 cursor-not-allowed"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-white/70 mb-2">Full Name</label>
                <input
                  value={fullName}
                  onChange={(e) => setFullName(e.target.value)}
                  placeholder="Your full name"
                  className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-white placeholder-white/30 focus:outline-none focus:border-brand-500 focus:ring-1 focus:ring-brand-500 transition-all"
                />
              </div>
              <button
                onClick={handleSaveProfile}
                disabled={saving}
                className="flex items-center gap-2 bg-brand-600 hover:bg-brand-500 disabled:opacity-50 text-white font-semibold px-5 py-2.5 rounded-xl transition-colors"
              >
                <Save className="w-4 h-4" />
                {saving ? 'Saving...' : 'Save Profile'}
              </button>
            </div>
          </div>

          {/* API Providers */}
          <div className="glass rounded-2xl p-6 border border-white/5">
            <h2 className="font-semibold mb-5 flex items-center gap-2">
              <Key className="w-4 h-4 text-brand-400" /> API Providers
            </h2>
            <p className="text-white/50 text-sm mb-4">
              Configure providers in the backend <code className="bg-white/5 px-1 rounded">.env</code> file.
              API keys are never exposed to the frontend.
            </p>
            {health && (
              <div className="space-y-2">
                {Object.entries(health.providers).map(([type, name]) => (
                  <div key={type} className="flex items-center justify-between p-3 bg-white/3 rounded-xl">
                    <span className="text-sm capitalize text-white/70">{type} provider</span>
                    <span className={`text-xs px-2 py-1 rounded-full font-medium ${
                      name === 'mock' ? 'bg-yellow-500/20 text-yellow-300' : 'bg-green-500/20 text-green-300'
                    }`}>
                      {name} {name === 'mock' ? '(demo mode)' : '(live)'}
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* System info */}
          {health && (
            <div className="glass rounded-2xl p-6 border border-white/5">
              <h2 className="font-semibold mb-5 flex items-center gap-2">
                <Server className="w-4 h-4 text-brand-400" /> System
              </h2>
              <div className="space-y-2 text-sm">
                <div className="flex justify-between">
                  <span className="text-white/50">Version</span>
                  <span className="text-white/80">{health.version}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-white/50">Environment</span>
                  <span className="text-white/80">{health.environment}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-white/50">API Status</span>
                  <span className={`font-medium ${health.status === 'ok' ? 'text-green-400' : 'text-yellow-400'}`}>
                    {health.status}
                  </span>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </AppShell>
  );
}
