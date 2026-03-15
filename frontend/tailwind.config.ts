import type { Config } from 'tailwindcss'

const config: Config = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#f0f4ff',
          100: '#dde7ff',
          200: '#c3d2ff',
          300: '#9db3ff',
          400: '#7488ff',
          500: '#5c6fff',
          600: '#4a4fff',
          700: '#3d3de8',
          800: '#3231bc',
          900: '#2d2f94',
          950: '#1b1a5a',
        },
        surface: {
          DEFAULT: '#0f0f1a',
          50: '#f8f8fc',
          100: '#1a1a2e',
          200: '#16213e',
          300: '#0f3460',
        },
      },
      backgroundImage: {
        'gradient-radial': 'radial-gradient(var(--tw-gradient-stops))',
        'hero-gradient': 'linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%)',
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'spin-slow': 'spin 3s linear infinite',
      },
    },
  },
  plugins: [],
}

export default config
