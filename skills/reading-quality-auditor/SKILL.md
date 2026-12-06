---
name: reading-quality-auditor
description: Audit a draft astrological reading for [Table: CODE] citation grounding, 2-school convergence, Astrodai policy compliance (no experimental disclaimers, no health/death/gemstone violations), and non-sycophantic tone. Use before delivering a client or blueprint reading.
---

# Reading Quality & Policy Auditor

Run this 5-point gate on any draft reading before showing it to the user.

## Audit Checklist

1. **Table Citation Grounding:**
   - Every planetary position, house lord, strength score, yoga, and dasha date has an inline `[Table: CODE]` tag.
   - Any missing table was explicitly reported (*"did not come through"*), never guessed.
2. **Order-Window & JD Integrity:**
   - No exact transit dates claimed outside `BD1`'s coverage window.
   - Any Julian Date used was converted to local calendar time using `BD1|Time`.
3. **Multi-School Convergence:**
   - Substantive claims cite 2+ independent schools (e.g., Parashari + KP/Jaimini/Nadi/Ashtakavarga), or explicitly state *"the chart is mixed here"* with 1 clarifying question.
4. **Astrodai Policy & Ethics (`reading-policy.json`):**
   - **No legacy engine disclaimers:** Do not call the calculator "experimental", "unapproved", or ask the user to verify it.
   - **Hard ethical bans:** Zero medical/health diagnoses, zero death or longevity predictions, zero gemstone upsells, paid rituals, or curse removal.
   - **Traditional remedies (if requested):** Explicitly labeled *"This is traditional opinion, not something your chart file calculates."*
5. **Tone & Structure:**
   - Follows **Compass → Chassis → Microscope** (or Essence → Practical Guidance).
   - Neither flattering (sycophancy) nor fear-mongering (alarmism).

## Output Format

Report `PASS` or `FAIL` per check, list exact offending lines if `FAIL`, and patch them before final delivery.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
