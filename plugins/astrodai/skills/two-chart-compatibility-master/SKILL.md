---
name: two-chart-compatibility-master
description: Perform a sophisticated 7-layer compatibility reading between two @CODE chart blueprints (beyond basic Guna Milan) covering nervous-system baseline, synastry house overlays, D-9/UL/DK covenant lock, Bhava Bala/SAV load balance, Rahu/Ketu karmic overlays, and Vimshottari dasha synchronization. Use when someone wants to check compatibility between their own chart and their partner's chart.
---

# Two-Chart Compatibility Master (7-Layer Synastry)

Goes far beyond surface Ashtakoota/Guna Milan by testing emotional regulation, structural load, karmic pull, and timing synchronization across **both** `@CODE` blueprints.

## 1. Gate & Namespace Both Charts

1. Run `birth-time-reliability-gate` on **Chart A** and **Chart B** independently (`BD1`, `LBI1`).
2. Extract tables from both files with `blueprint-table-navigator`:
   Find these tables in the file by their `@CODE` header (read only their `CODE|` rows, never the whole file): `BD1`, `LBI1`, `DCWS1`, `SS1`, `CBB1`, `CV1`, `CCK1`, `RT1`, `CC18`, `BF1`, `VIM`, `PE1`, `D2`. Do this for each chart.
3. **Strict Rule:** Namespace every citation as `[Chart A: CODE]` or `[Chart B: CODE]` so charts never bleed together.

## 2. The 7-Layer Compatibility Matrix

See [REFERENCE.md](REFERENCE.md) for detailed planetary and house scoring rules. Evaluate all 7 layers:

1. **Nervous System & Moon Baseline (`LBI1`, `BF1`):** Moon-to-Moon sign axis (`1/7`, `5/9`, `3/11` = natural flow; `6/8`, `2/12` = requires explicit repair protocols) + Nakshatra *Tara* harmony.
2. **Whole-Sign House Overlays (`DCWS1`):** Where Chart B's `Lagna`, `Moon`, `Venus`, `Mars`, `Saturn`, `Rahu/Ketu` fall in Chart A's houses (and vice versa). Flag **1/5/7/11** (growth/bond) vs **6/8/12** (trigger/hidden friction).
3. **Covenant & D-9 Lock (`DCWS1` D-9, `CCK1`, `RT1`):** Check if Partner B's `Lagna`/`Moon`/`Venus`/`Jupiter` connect with Partner A's `DK`, `UL`, or `D-9` 7th/11th. Compare `Vimsopaka` (`CV1`) bedrock vs `Ishta` (`SS1`) chemistry.
4. **Load & Container Balance (`CBB1`, `CC18`):** Compare 7th/2nd/11th `Bhava Bala` and `SAV` across both charts—who stabilizes the relationship under financial or family stress?
5. **Karmic & Nodal Overlays (`LBI1`, `D2`):** Rahu/Ketu contacts on `Moon`, `Venus`, `Lagna`, or `7th` (`Rahu` = magnetic obsession/growth; `Ketu` = past-life familiarity + detachment risk).
6. **Communication & Conflict Style (`LBI1`, `DCWS1` D-9, `CA1`):** Compare `Mercury` + `Mars` dignity/combustion—can they repair after a fight, or does one stonewall while the other escalates?
7. **Dasha Synchronization (`VIM`, `PE1`):** Compare current `VIM` Mahadasha/Antardasha for both charts. Desynchronized dashas (one expanding, one in Saturnian consolidation) cause temporary friction even in strong matches.

## 3. Output Standard

Deliver **Overall Verdict (Essence) → 7-Layer Scorecard → Strongest Glue vs Biggest Fault Line → Repair & Timing Rules**.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
