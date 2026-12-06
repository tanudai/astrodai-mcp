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

## Quick Start (Python Helper)

Use `scripts/blueprint_query.py` for deterministic extraction and conversions:

```bash
# 1. List all @CODE tables and row counts (Section Map)
python3 .agents/skills/blueprint-table-navigator/scripts/blueprint_query.py index <blueprint_file>

# 2. Extract specific tables with optional case-insensitive filter
python3 .agents/skills/blueprint-table-navigator/scripts/blueprint_query.py query <blueprint_file> --tables BD1 LBI1 SS1 --filter "Jupiter"

# 3. Decode yoga rows (category index varga givers)
python3 .agents/skills/blueprint-table-navigator/scripts/blueprint_query.py yoga "1 3 D-1 Mars"

# 4. Convert Julian Date (UT) to local calendar date using BD1 UTC offset
python3 .agents/skills/blueprint-table-navigator/scripts/blueprint_query.py jd 2461000.5 --offset "+05:30"
```

## Standard Extraction Workflow

1. **Index (`index`):** Confirm which `@CODE` tables exist in the file and check `BD1` for birth time, UTC offset, and date coverage.
2. **Route:** Map the user's question to the required tables using [REFERENCE.md](REFERENCE.md).
3. **Extract (`query`):** Pull only the relevant `CODE|` rows.
4. **Decode & Convert:** Run `yoga` for `AY1`/`CD*` codes and `jd` for any Julian Date columns; note when JD conversion was applied.
5. **Synthesize with Citations:** Write the reading citing `[Table: CODE]` for every chart fact.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
