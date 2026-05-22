import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: ["class"],
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        ink: {
          50: "#f6f7fb",
          100: "#eceef8",
          200: "#d8deef",
          300: "#b9c4e2",
          400: "#91a4cf",
          500: "#6f85ba",
          600: "#596aa0",
          700: "#47537f",
          800: "#313956",
          900: "#171b28"
        },
        accent: {
          50: "#eefbf7",
          100: "#d6f5eb",
          200: "#afe9d4",
          300: "#79d8b5",
          400: "#45c094",
          500: "#219d75",
          600: "#177d5d",
          700: "#14654d",
          800: "#14513f",
          900: "#12372d"
        },
        glow: "#f0b56a"
      },
      boxShadow: {
        soft: "0 16px 48px rgba(16, 24, 40, 0.12)",
      },
      backgroundImage: {
        "hero-mesh":
          "radial-gradient(circle at 20% 20%, rgba(240,181,106,0.22), transparent 30%), radial-gradient(circle at 80% 0%, rgba(33,157,117,0.18), transparent 25%), linear-gradient(135deg, rgba(22,27,40,1) 0%, rgba(32,41,67,1) 100%)",
      },
      fontFamily: {
        display: ["var(--font-space-grotesk)"],
        body: ["var(--font-manrope)"],
      },
    },
  },
  plugins: [],
};

export default config;

