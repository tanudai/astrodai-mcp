---
name: career-compass-and-pivot
description: Analyze career direction for both beginners choosing where to start and professionals planning a career switch using D-1, D-10 Dasamsa, AmK, Arudha Lagna (AL), Shadbala/Bhava Bala, KP cusps (2,6,10,11), Ashtakavarga, and Narayana/Vimshottari dashas. Use when someone asks what career/industry fits their chart, job vs business, or when/how to pivot careers.
---

# Career Compass & Pivot

Maps a `@CODE` chart blueprint to concrete modern industries, work models, and pivot timing—for both **Career Start** and **Career Switch**.

## 1. Gate & Extract

1. Run `birth-time-reliability-gate` on `BD1` / `LBI1` before relying on `D-10` or KP cusps (`CKCL1`).
2. Extract career tables with `blueprint-table-navigator`:

Find these tables in the file by their `@CODE` header (read only their `CODE|` rows, never the whole file): `LBI1`, `DCWS1`, `PHS1`, `SS1`, `CBB1`, `CV1`, `CCK1`, `RT1`, `CKCL1`, `CC18`, `VIM`, `NP1`, `PE1`, `D2`.

## 2. Mode A: Career Start ("Where Do I Begin?")

1. **Employment vs Independent vs Sovereign (`DCWS1`, `CBB1`, `CCK1`):**
   - Compare **6th house** (service/employment), **7th house** (business/partnerships), and **10th house** (authority). Strong **12th / Rahu / `AmK` in 12th** = foreign markets, remote, or digital leverage.
2. **Monetization Container (`CBB1`, `CC18`):**
   - Compare **2nd house** (reserves/retainers) vs **11th house** (network/volume gains). Strong 2nd + weak 11th = productized retainers over hourly billing; strong 11th + weak 2nd = network/volume income with automatic saving.
3. **Industry & Role Archetype Mapping:**
   - Synthesize **10th lord**, **`AmK` (Amatyakaraka)**, **`D-10` Lagna & 10th**, **`AL` (Arudha Lagna)**, and **`D-60` deity (`D2`)** using [REFERENCE.md](REFERENCE.md) into **2–3 concrete modern industries** and **work-style constraints** (e.g., async/productized if Mercury `SS1` < 100%).

## 3. Mode B: Career Switch ("Should I Pivot, and How?")

1. **Bridge vs Clean Exit (`LBI1`, `SS1`, `CA1`):**
   - Check combustion, planetary war, or 6th/10th friction. If present, prescribe a **quiet bridge** (build proof/pipeline before resigning) rather than an abrupt quit.
2. **2-School Switch Convergence:**
   - Require agreement across **Parashari (`VIM` + `D-10`)** + **KP (`CKCL1` cusps `2,6,10,11`)** or **Jaimini (`NP1` Narayana)** + **Double Transit (`PE1`)**. If schools disagree, state *"the chart is mixed here"* and ask 1 life-context question.

## 4. Handoff

Output a **Chart-Aligned Industry & Role Shortlist** (2–3 industries + positioning constraints, citing `[Table: CODE]`) ready for `career-industry-outreach`.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
