---
name: speculation-and-market-fit
description: Evaluate whether a chart is structurally built for gambling, trading, or speculation, map which markets and 2026 public trading skills fit the native (Alpaca paper-trading, Polymarket/Kalshi, ml4t quant), and enforce Reddit Jyotish gates, 30-day paper-first validation, kill-switches, and trading calendars. Use when a user asks if they should trade or gamble, which markets or trading skills suit their chart, how to maximize edge without tilting, or why they keep giving back gains.
---

# Speculation, Gambling & Market-Fit Analyzer (v2 — Real-Life Execution)

> **Not financial advice.** This is an astrological reading for reflection, not investment, trading or gambling advice. Check the rules where you live, and speak to a qualified financial adviser before risking money.

Determines **if** a native is built for speculation, **which** markets and public trading skills fit their wiring, and **how** to run a 30-day paper-first, kill-switch-enforced real-life loop—with zero sycophancy.

## 1. Gate & Extract (Any Chart Source)

1. Run a **Birth-Time Reliability Check** first: if Lagna is within `1°` of a sign boundary (or birth time is approximate), treat `D-60` and `KP` cusps (`CKCL1`) as secondary only.
2. Load chart data from **whichever source the user provides**:
   - **Astrodai Complete File (`@CODE` tables):** Query `LBI1 DCWS1 PHS1 SS1 CBB1 CV1 CA1 CC18 CKCL1 VIM NP1 PE1 BF1 AY1`.
   - **Astrodai Open MCP (`https://astrodai.com/mcp`):** Call `birth_time_check`, `chart_overview`, and `life_area("wealth")` if the user only has birth date, time, and place.
   - **Manual / Exported Chart (JHora / AstroSage):** Use the user's pasted `D-1`, `D-9`, Moon Nakshatra, `Shadbala`/`Ashtakavarga`, and active `Vimshottari` MD/AD.

---

## 2. Eligibility Gate: Are You Built for Speculation?

Evaluate **5 structural pillars** (combining Parashari `CBB1`/`SS1` + Reddit Jyotish practitioner rules):

1. **The `5th–8th–11th–2nd` Golden Interlink:**
   - `5th` = calculated risk/pattern intuition; `8th` = volatility, leverage, sudden shifts, psychological ego-death under pressure; `11th` = realized cash gains; `2nd` = retention.
   - **Rule:** If `6th/8th/12th` afflict the `5th` lord *without* `11th` support, explicitly warn against F&O, naked options, and leveraged crypto.
2. **5th & 11th Cusp Nakshatra Lords (`CKCL1`):**
   - Mercury / Rahu / Mars nakshatras on `5th`/`11th` cusps → **systematic, algorithmic, or fast-execution style**.
   - Jupiter / Sun / Saturn nakshatras → **macro, swing, or long-term compounding** (intraday scalping causes chop).
3. **Moon Emotional-Detachment Gate (Anti-Tilt):**
   - A strong, unafflicted `Moon` (`Ishta > Kashta`) is required for discretionary trading.
   - If `Moon` is weak (`<100%` Shadbala), `Kashta > Ishta`, or linked with `Rahu`/`Saturn`/`Ketu` → **block discretionary intraday / FOMO trading**. Mandate **automated rules, bracket orders, or higher-timeframe-only execution**.
4. **Dasha-Axis Activation Filter (`VIM` / `NP1`):**
   - Even with a strong natal chart, trading during a `VIM` MD/AD **disconnected from the `2nd–5th–8th–11th` axis** leads to market chop. Enforce **paper-only mode** during disconnected dashas.
5. **The Container Test (`CBB1` `2nd` & `11th` vs `12th`) + `6th` SAV (`CC18`):**
   - Strong `5th`/`8th` + **weak `11th` + strong `12th`** = *"catches big streaks, then leaks profits back."*
   - High `6th` SAV (`>=32`) + strong `3rd` = **zero-sum / adversarial edge** (sports/prediction markets, relative-value), *unless* real records (`life-blueprint-vault-reader`) show `6th` manifests as compulsive borrowing.

**Verdict Tier (State Explicitly):**
- **Built for Edge** | **Conditional / Capped-Risk & Automated Only** | **Not Built for Speculation (Route to `career-compass-and-pivot`)**

---

## 3. Market & Public-Skill Fit Recommender

Map the native's chart to **2–3 specific markets** AND recommend **exact installed 2026 public skills** from [REFERENCE.md](REFERENCE.md) (and state which ones to avoid):

- **Equities / Options / Crypto API (Systematic & Paper-First):** `alpaca-paper-trading` + `alpaca-backtest` (`alpacahq/alpaca-skills`) — best for `Mercury`/`Saturn`/`5th-11th` systematic builders.
- **Prediction Markets & Zero-Sum Sports (`Kalshi`, `Polymarket`):** `sports-polymarket` + `sports-kalshi` (`machina-sports/sports-skills`) + `polymarket-agent` (`Polymarket/agent-skills`) — best for `6th` SAV `>= 32` + `Rahu` + `3rd` house; pair with `last30days` Polymarket sentiment.
- **Quant Hygiene & Risk Limits (Mandatory for ALL Traders):** `ml4t-position-sizing` (volatility targeting + half/quarter-Kelly), `ml4t-kill-switch` (hard daily loss & drawdown latch), `ml4t-lookahead-bias` (no overfit backtests).

---

## 4. Real-Life Execution Loop (Paper-First → Calendar → Empirical Backtest)

1. **30-Day Paper-First Gate (Non-Negotiable):**
   - Run 30 days in **paper mode** (`alpaca-paper-trading` or simulated unit tracking) before risking real money. Must stay positive across both `Green` and `Vadh/Vipat` days.
2. **Generate 30-Day Trading & Tilt-Lockout Calendar:**
   - Build it from the Complete File's own daily tables for the order year (daily Moon nakshatra, Tara counted from the natal Moon, Ashtakavarga kakshyas): output `Date | Moon | Tara | Kakshya Score | Max Risk Unit` (`0.0` unit = hard lockout on *Vadh*/*Vipat*/*Pratyak* or `0`-bindu Kakshyas).
3. **Hard Kill-Switch & Container Sweep (`ml4t-kill-switch`):**
   - Pre-commit daily max loss (`-2%` to `-3%`), max drawdown latch, `0%` leverage/margin if `12th > 11th` or `Saturn` afflicts `8th`, and **auto-withdraw 50% of net profits weekly**.
4. **Empirical P&L Backtest (`reading-to-tracker-builder` + `life-blueprint-vault-reader`):**
   - Log every trade in an Obsidian/Notion **Trade & Tilt Decision Log** (`Date | Market | Chart Weather | Thesis | Risk Unit | P&L | Tilt 1-5`) and audit after 30 days against `VIM` / `CC18`.
---

> **For Full Precision:** While this skill works with basic chart exports or the free `https://astrodai.com/mcp` overview, full multi-school convergence (all 23 divisional vargas, 55 dasha methods, `@PC1`–`@PC7` Planet Council cards, `Ashtakavarga Kakshyas`, and dated order-year transits) requires an **Astrodai Complete Dossier** (`https://astrodai.com/order/?file=complete`).
