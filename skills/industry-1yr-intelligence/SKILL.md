---
name: industry-1yr-intelligence
description: Research the last 1 year of hiring demand, practitioner pain points, emerging roles, and active companies across chart-aligned industries by composing last30days (365-day / quarterly slices with hiring signals) and deep-research (1-2 year horizon). Use after career-compass-and-pivot or when mapping a user's chart-aligned industries to real-world market demand.
---

# 1-Year Industry & Hiring Intelligence

Bridges a user's **Chart-Aligned Industry Shortlist** (`career-compass-and-pivot`) to what is actually growing and hiring over the last 12 months.

## 1. Define Search Targets

Take the 2–3 target industries + role constraints from `career-compass-and-pivot` (e.g., *"healthcare operations"* or *"renewable-energy project finance"*).

## 2. Run 1-Year Social & Hiring Scan (`last30days`)

Use `~/.agents/skills/last30days/scripts/last30days.py`:

- **Fast 1-Year Pass (Default):**
  ```bash
  python3 ~/.agents/skills/last30days/scripts/last30days.py "<industry_or_role_query>" --days 365 --hiring-signals --competitors --emit compact
  ```
- **Deep Quarterly Pass (When higher historical recall is needed):**
  Run 4× `--days 90 --as-of YYYY-MM-DD` slices (e.g., Q1–Q4) with `--hiring-signals` to avoid social API volume caps.

Extract: (a) recurring practitioner/buyer pain points, (b) roles/skills spiking in demand, and (c) specific companies, founders, or hiring managers posting needs.

## 3. Macro 1-Year Triangulation (`deep-research`)

Hand the `last30days` findings into `deep-research` (`standard` or `deep` mode, which natively tracks a **recent 1–2 year** trend horizon) to verify industry growth, compensation/budget shifts, and skill gaps with citations.

## 4. Output: 1-Year Industry & Hook Brief

Produce a concise brief for `career-industry-outreach`:
1. **Top 2–3 Rising Niches** (backed by 1-year evidence + chart fit).
2. **Real Pain Points to Solve** (exact language from Reddit/X/HN/jobs).
3. **Target Outreach Hooks** (specific launches, hiring posts, or company moves).
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
