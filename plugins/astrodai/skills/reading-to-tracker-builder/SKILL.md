---
name: reading-to-tracker-builder
description: Convert a blueprint reading into a concrete, reusable tracking artifact—an Obsidian/Notion Decision Log, a 30-day Moon-sign/Tara tracker, or a dasha-shift review plan—so insights feed back into the user's Life Blueprint. Use when a user finishes a reading and wants practical follow-through tools.
---

# Reading-to-Tracker Builder (Level 4 Action Loop)

Readings end up unused like a February gym membership unless they become a lightweight loop: **Read → Act → Record → Read again**.

## Choose One Artifact (Match User Friction)

| User Need | Artifact to Generate | Blueprint Tables Used |
| --- | --- | --- |
| Weighing an irreversible choice | **Decision Log** (Markdown / Notion CSV) | `PC1`–`PC7` or `VIM`, `SS1` |
| Daily energy / emotional awareness | **30-Day Moon & Tara Tracker** | `LBI1` (Moon), `BF1` (Nava Tara), `D1` |
| Medium-term execution | **Dasha-Shift Review Plan** | `VIM`, `VDOY1`, `PE1` |

## 1. Decision Log Template (Obsidian / Notion)

```markdown
| Date | Decision | Chart Weather (`[Table: CODE]`) | What I Feared | Expected Outcome | Actual Outcome (30d/90d) |
| --- | --- | --- | --- | --- | --- |
| YYYY-MM-DD | ... | `[Table: VIM]` / `[Table: PC5]` | ... | ... | (fill on review date) |
```

## 2. 30-Day Moon & Tara Tracker

Pull the next 30 days from `D1` (or Moon transits + `BF1` Nava Tara) and output a 1-row-per-day table with `Date | Moon Sign/Nakshatra | Tara (Sampat/Vipat/Kshema...) | Focus / Caution | My Log (1-5)`.

## 3. Dasha-Shift Review Plan

Find the next Antardasha or Pratyantardasha boundary in `VIM` / `VDOY1` (`blueprint_query.py dasha`), set that exact calendar date as the **Next Blueprint Review Date**, and list 2–3 concrete habits to test until then.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
