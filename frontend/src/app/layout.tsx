import type { Metadata } from 'next';
import { Toaster } from 'react-hot-toast';
import './globals.css';

export const metadata: Metadata = {
  title: 'AI Video Generator – Create Viral Short-Form Videos',
  description: 'Generate professional short-form videos for TikTok, Reels, and Shorts with AI. Script, voiceover, visuals, and rendering – all automated.',
  keywords: 'AI video generator, short form video, TikTok, Instagram Reels, YouTube Shorts',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="dark">
      <body className="min-h-screen bg-[#0f0f1a] text-white antialiased">
        {children}
        <Toaster
          position="top-right"
          toastOptions={{
            style: {
              background: '#1a1a2e',
              color: '#f8f8fc',
              border: '1px solid rgba(255,255,255,0.08)',
            },
            success: { iconTheme: { primary: '#5c6fff', secondary: '#f8f8fc' } },
            error: { iconTheme: { primary: '#ef4444', secondary: '#f8f8fc' } },
          }}
        />
      </body>
    </html>
  );
}
