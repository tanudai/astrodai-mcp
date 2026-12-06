---
name: transit-and-kakshya-timing
description: Pinpoint action windows and friction days inside a blueprint's order-year coverage using VIM/VDOY1, sign dashas (NP1/CP2), Ashtakavarga Kakshyas (CC18), Tajaka (AR1/TSR1), and transits (PE1/M1/D1). Use when answering "when should I act this year or month?" from a chart blueprint.
---

# Transit & Kakshya Timing Gatekeeper

Turns broad dasha periods into exact calendar windows while enforcing the blueprint's order-year boundary.

## 1. Check Coverage Window First

Query `BD1` for the file's date coverage.
- **Inside order window:** Full precision via `VDOY1`, `AR1`/`TSR1`, `PE1`, `M1`, and `D1`.
- **Outside order window:** Use `VIM` + sign dashas (`NP1`, `CP2`) only, and explicitly state that exact transit dates for that year are not in the file.

## 2. Extract Active Periods & Transits

```bash
# Active Vimshottari MD / AD / PD on a specific date
python3 .agents/skills/blueprint-table-navigator/scripts/blueprint_query.py dasha <blueprint_file> --date YYYY-MM-DD

# Pull Ashtakavarga, ingresses, monthly/daily transits, and Chakras
python3 .agents/skills/blueprint-table-navigator/scripts/blueprint_query.py query <blueprint_file> --tables CC18 PE1 M1 D1 AR1 C1 BF1
```

## 3. Four-Layer Timing Filter

1. **Dasha Agreement:** Confirm `VIM` / `VDOY1` `[Table: VIM]` against `NP1` or `CP2` `[Table: NP1]`.
2. **Double Transit (K. N. Rao):** Check `PE1` / `M1` to see if both Jupiter and Saturn occupy or aspect the target house or its lord.
3. **Ashtakavarga & Kakshya (`CC18`):**
   - House **SAV >= 28** = supportive; **< 25** = defensive hedging.
   - Transit planet in a sign with **BAV >= 4** (especially crossing its own `3°45'` bindu Kakshya) = green-light window.
4. **Personal Vulnerability (`BF1`, `C1`):** Flag *Vipat* / *Pratyak* / *Naidhana* days (`BF1`) and Kota Chakra (`C1`) breaches as "do not sign irreversible contracts" windows.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
