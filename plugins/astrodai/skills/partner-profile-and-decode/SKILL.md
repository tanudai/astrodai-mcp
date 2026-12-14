---
name: partner-profile-and-decode
description: Decode a partner's character, marital covenant, and compatibility from 1 or 2 @CODE chart blueprints using D-1/D-9, Sripati cusps, Darakaraka (DK), Upapada (UL) and 2nd-from-UL, Darapada (A7), Bhavat Bhavam, Vimsopaka vs Ishta/Kashta, KP cusps (2,7,11), Nadi, and Vivaha Sahama. Use when someone is trying to figure out a partner, spouse, or prospective match.
---

# Partner Profile & Covenant Decoder

Synthesizes all advanced Jyotish methods in the blueprint to reveal who the partner actually is, how the covenant holds up under load, and when alignment windows open.

## 1. Gate & Extract

1. Run `birth-time-reliability-gate` on the blueprint(s) (`BD1`, `LBI1`) before trusting `D-9`, `UL`, or `CKCL1`.
2. Extract partner tables using `blueprint-table-navigator`:

Find these tables in the file by their `@CODE` header (read only their `CODE|` rows, never the whole file): `LBI1`, `DCWS1`, `PHS1`, `SS1`, `CBB1`, `CV1`, `CCK1`, `RT1`, `CSP1`, `CKCL1`, `CC18`, `VIM`, `CP2`, `AR1`, `D2`.

If comparing two blueprints, namespace every citation (`[Chart A: CODE]` vs `[Chart B: CODE]`).

## 2. Four-Layer Advanced Decode

See [REFERENCE.md](REFERENCE.md) for the exact table-to-method mapping. Run all four layers:

1. **Macro Covenant (Parashari + Jaimini):**
   - **7th Seat & Lord (`DCWS1`, `LBI1`, `AY1`):** Sign, aspects (`CC33`), yogas, plus **Sripati (`PHS1`)** cusp check to see if any planet shifts into/out of the 7th bhava.
   - **D-9 Navamsha (`DCWS1`):** D-9 Lagna, 7th house, and 11th house (multipliers/fruits of union).
   - **Jaimini Covenant (`CCK1`, `RT1`):** `DK` (Darakaraka) dignity, **Upapada Lagna (`UL`)** + **2nd from `UL`** (sustenance/longevity of bond), and **Darapada (`A7`)** vs 7th house (public image vs private reality).
2. **Partner Real-World Profile (*Bhavat Bhavam*):**
   - Rotate from the 7th house: **10th from 7th (4th)** = partner's career/standing; **2nd from 7th (8th)** = partner's capital/reserves; **6th from 7th (12th)** = partner's hidden debts/stressors; **9th/3rd from 7th** = in-laws.
3. **Chemistry vs Bedrock Load Test (`SS1`, `CBB1`, `CV1`, `D2`):**
   - Compare **Venus** (initial attraction, `Ishta` Phala) vs **`DK` / 7th Lord** (**Vimsopaka `CV1`** across 16 vargas + **7th Bhava Bala `CBB1`**). High `Ishta` + low `CV1` = *"skin-deep charm"*; `Paaraavatamsa+` + high `CBB1` = *"bedrock covenant"*.
   - Check `D2` (`D-60` deity) of `DK` / 7th lord for deep karmic temperament.
4. **Multi-Clock Timing & Convergence:**
   - Confirm **KP (`CKCL1` cusps 2, 7, 11)** + **Parashari (`VIM`)** + **Chara Dasha (`CP2`)** + **Tajaka (`AR1` *Vivaha Sahama*)** + **Kakshya (`CC18`)**. If schools diverge, state *"the chart is mixed here"* and ask 1 life question.

## 3. Output Standard

Deliver **Essence (2 sentences) → Partner Profile & Covenant Scorecard → Chemistry vs Bedrock Diagnosis → Timing Windows**. Cite `[Table: CODE]` on every claim.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
