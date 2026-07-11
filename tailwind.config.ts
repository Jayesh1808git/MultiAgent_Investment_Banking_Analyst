import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: "class",
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        bg: {
          base:    "#080b10",
          surface: "#0d1117",
          card:    "#111820",
          hover:   "#161e2a",
          border:  "#1e2d3d",
        },
        accent: {
          cyan:   "#00d4ff",
          blue:   "#0ea5e9",
          green:  "#10b981",
          amber:  "#f59e0b",
          red:    "#ef4444",
          purple: "#8b5cf6",
        },
        text: {
          primary:   "#e8edf4",
          secondary: "#8ba3be",
          muted:     "#4a6278",
          inverse:   "#080b10",
        },
      },
      fontFamily: {
        mono:    ["'JetBrains Mono'", "monospace"],
        sans:    ["'DM Sans'", "system-ui", "sans-serif"],
        display: ["'Space Grotesk'", "sans-serif"],
      },
      backgroundImage: {
        "grid-pattern":
          "linear-gradient(rgba(0,212,255,0.03) 1px, transparent 1px), linear-gradient(90deg, rgba(0,212,255,0.03) 1px, transparent 1px)",
        "card-glow":
          "radial-gradient(ellipse at top left, rgba(0,212,255,0.06) 0%, transparent 60%)",
      },
      backgroundSize: { "grid-pattern": "40px 40px" },
      boxShadow: {
        "glow-cyan": "0 0 20px rgba(0,212,255,0.15)",
        "glow-green": "0 0 20px rgba(16,185,129,0.15)",
        card: "0 1px 3px rgba(0,0,0,0.5), 0 0 0 1px rgba(30,45,61,0.8)",
      },
      animation: {
        "fade-in":      "fadeIn 0.4s ease-out",
        "slide-up":     "slideUp 0.4s ease-out",
        "pulse-slow":   "pulse 3s ease-in-out infinite",
        "scan":         "scan 2s ease-in-out infinite",
      },
      keyframes: {
        fadeIn:  { from: { opacity: "0" }, to: { opacity: "1" } },
        slideUp: { from: { opacity: "0", transform: "translateY(12px)" }, to: { opacity: "1", transform: "translateY(0)" } },
        scan:    { "0%,100%": { opacity: "0.4" }, "50%": { opacity: "1" } },
      },
    },
  },
  plugins: [],
};
export default config;