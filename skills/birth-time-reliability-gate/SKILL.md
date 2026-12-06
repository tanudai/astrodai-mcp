---
name: birth-time-reliability-gate
description: Gate divisional charts (D-9, D-10, D-60) and KP house cusps (CKCL1) by birth-time precision and Lagna/varga boundary sensitivity, falling back to Bhrigu Nandi Nadi when uncertain. Use before interpreting higher vargas or KP cusps, or when a user asks how reliable their birth time is.
---

# Birth-Time Reliability Gate

Prevent false precision from `D-60`, `D-9`, or KP cusps when the recorded birth time may be off by even a few minutes.

## 1. Check Birth-Time Precision & Boundaries

Query `BD1` and `LBI1` (Lagna row) with `blueprint-table-navigator`:
- Look at `BD1` for time source, Rodden rating, or any birth-time sensitivity note.
- Check Lagna degree in `LBI1` for proximity to:
  - **Rasi / D-1 sandhi:** within `1°` of `0°` or `30°`
  - **Navamsha (D-9) boundary:** every `3°20'` (`0°00'`, `3°20'`, `6°40'`, `10°00'`, ...)
  - **Shashtiamsa (D-60) boundary:** every `0°30'` (~2 minutes of clock time)

## 2. Apply the 3-Tier Reliability Gate

| Tier | Condition | Allowed Tables | Restricted / Fallback |
| --- | --- | --- | --- |
| **Locked** | Exact recorded time, Lagna clear of sandhi | Full `D-1`, `D-9`, `D-10`, `D-60`, `CKCL1` | Note boundary margin if within `0°30'` of `D-60` cusp |
| **Borderline** | Rounded time (e.g., `:00`/`:30`) or Lagna near `D-9` boundary | `D-1`, Moon chart, `LBI1`, `VIM` | Treat `D-9`/`D-10` as conditional; do **not** make decisive claims from `D-60` or `CKCL1` |
| **Uncertain** | Unknown time or >15 min uncertainty | `LBI1` sign relationships (Nadi), Moon sign, `PE1` transits | Suppress `D-9`, `D-60`, `CKCL1`, and Lagna-dependent houses |

## 3. Fallback Protocol (When Borderline or Uncertain)

1. State the exact boundary sensitivity from `[Table: BD1]` / `[Table: LBI1]` in plain language.
2. Pivot to **Bhrigu Nandi Nadi** (`LBI1` sign links: same sign, 2/12, 5/9, 7th; Jupiter/Venus as life significators) and **Moon-based Gochara** (`PE1`), which remain stable across minutes or hours.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
