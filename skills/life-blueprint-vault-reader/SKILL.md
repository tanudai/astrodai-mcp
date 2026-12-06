---
name: life-blueprint-vault-reader
description: Combine a static Astrodai chart blueprint with an Obsidian Life Blueprint vault (Day-to-Day notes, Decision logs, Carry-over notes), run empirical backtesting against past timing windows, and generate /wrap session summaries. Use when reading a user's Life Blueprint vault, linking chart timing to real-life notes, or running /wrap continuity.
---

# Life Blueprint Vault Reader

A chart blueprint is the **weather**; the user's Obsidian vault is **where they are standing**. Reading one without the other produces half a forecast.

## Vault Structure & Context Ingestion

When a user provides or points to an Obsidian Life Blueprint vault, inspect in this order:
1. **Chart Data & Reference:** Locate the `@CODE` chart blueprint file (use `blueprint-table-navigator` for all chart queries).
2. **Day-to-Day Analysis / `Right Now` note:** Read current ground truth (runway, relationship state, stress floor, active constraints).
3. **Carry-over Notes / `Life Readings`:** Check prior `/wrap` summaries for what was already explored or ruled out—never repeat settled questions.
4. **Decision Log:** Review past choices, what the user feared, and what they expected.
5. **Domain Folders:** Read only the folder matching the question (`Wealth & Career`, `Relationships`, `Self, Purpose & Spirit`, `Timing & Forecasts`, `Remedies & Action Plans`).

## Empirical Backtesting ("Your Life as the Test")

Before projecting future windows, calibrate the chart against lived history:
1. Ask or read 2–3 dated past turning points from the user's vault (e.g., job change, relocation, breakup, windfall).
2. Query `VIM` (Mahadasha/Antardasha) and `NP1`/`CP2` for those exact dates using `blueprint-table-navigator`.
3. Verify how the chart's structural promise (`DCWS1`, `SS1`, `CBB1`) actually manifested in their real life.
4. State the calibration result explicitly (e.g., *"In your 2022–2024 Venus-Saturn period `[Table: VIM]`, your Decision Log shows consolidation rather than expansion—matching Saturn's high Kashta Phala `[Table: SS1]`"*).

## Decision-Grounded Guidance

- Always translate planetary weather into actions fitted to the user's actual constraints in `Right Now` / `Day-to-Day Analysis`.
- Use `[[wikilinks]]` when referencing or drafting vault notes so the user can drop outputs straight into Obsidian.
- Never make the decision for the user; frame options around their stated runway, risk tolerance, and timing gates.

## `/wrap` Carry-Over Protocol

When the user types `/wrap` or ends a deep reading session, output a concise Markdown note ready to save in `Life Readings/` or `Carry-over`:

```markdown
---
date: YYYY-MM-DD
active_dasha: [from VIM]
topics: [e.g. career, marriage]
---
# Session Wrap — [[Topic]]
## Ground Truth (Where You Stand)
- [Key life facts shared/updated]
## Chart Anchors Verified
- [Claim] — `[Table: CODE]`
## Ruled Out / Settled
- [Hypotheses or options eliminated]
## Open Questions & Next Timing Gate
- [Next date/window to review from VIM/PE1]
```
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
