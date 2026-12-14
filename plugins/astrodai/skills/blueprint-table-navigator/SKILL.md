---
name: blueprint-table-navigator
description: Navigate, extract, and verify facts from million-word Astrodai chart blueprint files (@CODE and CODE| tables), decode yoga codes, convert Julian Dates, and enforce strict table-citation grounding. Use when reading a chart blueprint, astrodai-file.md, or complete dossier file, or when looking up @CODE tables like BD1, LBI1, DCWS1, SS1, CBB1, CC18, VIM, or AY1.
---

# Blueprint Table Navigator

Extract exact astronomical and dasha facts from `@CODE` / `CODE|` chart blueprint files without context overflow or hallucination.

## Core Rules (Document Intelligence + Grounding)

1. **Never load the full blueprint into context.** Index `@CODE` headers first, then extract only the `CODE|` rows needed for the question.
2. **Source Ledger Grounding:** Every factual claim (longitude, house lord, strength, dasha date, yoga) must cite its source table inline, e.g. `[Table: LBI1]` or `[Table: VIM]`.
3. **Zero Extrapolation on Missing Data:** If a table is absent or empty, state *"That part of your file did not come through in this blueprint"* and answer only from verified rows. Never fill gaps from general chart assumptions.
4. **Order-Window Boundary:** Exact transit dates (`PE1`, `M1`, `D1`) are valid only inside the coverage window in `BD1`. Outside it, use `VIM` and sign dashas (`NP1`, `CP2`) only.

## Quick Start

No script is needed. Search the file for the `@CODE` header lines to see which tables exist, then read only the `CODE|` rows you need. Yoga code and Julian Date conversion keys are in [REFERENCE.md](REFERENCE.md).

## Standard Extraction Workflow

1. **Index:** List the `@CODE` headers and confirm which `@CODE` tables exist in the file and check `BD1` for birth time, UTC offset, and date coverage.
2. **Route:** Map the user's question to the required tables using [REFERENCE.md](REFERENCE.md).
3. **Extract:** Pull only the relevant `CODE|` rows.
4. **Decode & Convert:** Use the yoga key in REFERENCE.md for `AY1`/`CD*` codes and the Julian Date rule for any JD columns; note when JD conversion was applied.
5. **Synthesize with Citations:** Write the reading citing `[Table: CODE]` for every chart fact.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
