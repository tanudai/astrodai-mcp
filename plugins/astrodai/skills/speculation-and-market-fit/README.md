# Speculation & Market-Fit Skill (Installable)

> **Not financial advice.** This is an astrological reading for reflection, not investment, trading or gambling advice. Check the rules where you live, and speak to a qualified financial adviser before risking money.

Evaluate whether your Vedic birth chart is built for trading, options, crypto, or prediction markets, see **which markets and 2026 public trading skills fit your chart**, and generate a **30-day Tara + Kakshya trading calendar** with hard anti-ruin guardrails.

## Install

### Option A: Copy / Symlink Into Your Agent Skills Folder
Works with **Claude Code**, **Cursor**, **Codex**, **Gemini CLI**, and **Antigravity**:

```bash
# Global install (all projects)

cp -r speculation-and-market-fit ~/.agents/skills/
# Or for Claude Code:
cp -r speculation-and-market-fit ~/.claude/skills/
```

### Option B: Install Companion 2026 Public Trading Skills
Depending on what your chart qualifies for, install the matching execution skills:

```bash
npx skills add alpacahq/alpaca-skills        # Paper-first Equities, Options & Crypto
npx skills add machina-sports/sports-skills  # Zero-API-key Sports, Kalshi & Polymarket
npx skills add ml4t/skills                   # Position Sizing, Kill-Switch & Backtest Hygiene
npx skills add Polymarket/agent-skills       # Polymarket CLOB & Kelly Sizing
```

## Quick Start on Your Own Chart

1. **Attach your Astrodai Complete File** (the PDF or Markdown dossier). The skill reads its `@CODE` tables directly.
2. **Ask for your 30-day risk calendar.** It is built from the file's own daily tables (Moon nakshatra each day, Tara from your natal Moon, Ashtakavarga kakshyas) for your order year.
