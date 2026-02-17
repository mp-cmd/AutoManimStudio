# >mpcmd|

**LLM-powered pipeline for generating professional finance Reels with Manim.**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Manim](https://img.shields.io/badge/Manim-Community-blueviolet?logo=python)
![License](https://img.shields.io/badge/License-MIT-green)
![Format](https://img.shields.io/badge/Format-1080×1920-orange)
![Duration](https://img.shields.io/badge/Duration-30s-red)

---

## What Is This?

`mpcmd` is a structured prompt + template system for generating **30-second vertical Instagram/TikTok Reels** about interesting finance facts. Feed the master prompt to any LLM (Claude, GPT-4, etc.), give it a topic, and get back a production-ready Manim script.

Every reel follows a **5-part narrative arc** — not random facts, but a story with a hook, twist, proof, layered insights, and branded outro.

```
HOOK → TWIST → PROOF → INSIGHT → OUTRO
"Did you know..."  →  "Because..."  →  "The data shows..."  →  "Which means..."
```

## Output Preview

```
┌─────────────────────────────┐
│          THE HOOK            │  0-6s    Surprising statement
├─────────────────────────────┤
│          THE TWIST           │  6-12s   The mechanism (why)
├─────────────────────────────┤
│          THE PROOF           │  12-18s  Data visualization
├─────────────────────────────┤
│         THE INSIGHT          │  18-26s  3 layered implications
├─────────────────────────────┤
│          >mpcmd|             │  26-30s  Brand + CTA
└─────────────────────────────┘
```

## Design System

The visual identity emulates Bloomberg Terminal / institutional finance aesthetics:

| Element | Value |
|---|---|
| Background | `#0a0f1a` Deep Navy |
| Accent | `#c9a962` Gold |
| Cards | `#1a2744` Corporate Blue |
| Typography | SF Mono (monospace only) |
| Frame | 1080×1920 @ 30fps |
| Safe zones | Instagram/TikTok UI-aware |

## Repo Structure

```
mpcmd/
├── README.md               ← You are here
├── MASTER_PROMPT.md         ← The full LLM prompt (feed this to Claude/GPT)
├── VIDEO_IDEAS.md           ← Backlog of reel concepts
├── templates/
│   └── base_reel.py         ← Starter Manim template (fill in your content)
├── examples/
│   └── (generated reel scripts go here)
└── assets/
    └── (fonts, logos, etc.)
```

## Quick Start

### 1. Install Manim

```bash
# macOS
brew install py3cairo ffmpeg
pip install manim
```

### 2. Generate a Script

Copy `MASTER_PROMPT.md` into your LLM of choice, then ask:

> "Create a reel about how a penny doubling daily beats $1 million in 30 days."

The LLM will fill out the narrative template and produce a complete Manim script.

### 3. Render

```bash
# Preview (fast, low quality)
manim -pql examples/penny_reel.py FinanceReel

# Production (high quality)
manim -pqh examples/penny_reel.py FinanceReel

# 4K
manim -qk examples/penny_reel.py FinanceReel
```

### 4. Post

Output lands in `media/videos/`. Upload directly to Instagram Reels or TikTok.

## Content Guidelines

This is an **entertainment/education** channel, not financial advice.

- Present interesting facts and historical data
- Never recommend investments or actions
- Every frame includes: *"Solely for Entertainment Purposes. Not Financial Advice."*

## Data Sources

The prompt references free APIs for real financial data:

| API | Data |
|---|---|
| [FRED](https://fred.stlouisfed.org/) | Inflation, GDP, interest rates |
| [Alpha Vantage](https://www.alphavantage.co/) | Stocks, forex, crypto |
| [CoinGecko](https://www.coingecko.com/en/api) | Crypto prices, market caps |
| [World Bank](https://data.worldbank.org/) | Global economic indicators |
| [Yahoo Finance](https://pypi.org/project/yfinance/) | Stocks, dividends, history |

## License

MIT License — see [LICENSE](LICENSE) for details.

---

*Built by [Maxime Perriard](https://github.com/YOUR_USERNAME) · [@mpcmd](https://instagram.com/mpcmd)*
