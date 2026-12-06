# Speculation & Market-Fit Reference Matrix (v2)

## 1. Planetary & House → Market & Public Skill Mapping

| Chart Signature | Best-Fit Markets | Recommended Public Skills (2026) | Avoid |
| :--- | :--- | :--- | :--- |
| **Jupiter (`CV1` high) + `9th`/`2nd`** | Broad equities, macro swings, quality growth | `alpaca-paper-trading`, `alpaca-backtest`, `ml4t-position-sizing` | Intraday scalping, meme/penny chasing |
| **8th / *Viparita Raja* + `Mars`/`Saturn`** | Defined-risk options, volatility/tail hedges, turnaround plays | `alpaca-backtest`, `ml4t-kill-switch`, `ml4t-lookahead-bias` | Naked leverage, averaging down on losers |
| **Rahu + `3rd`/`11th`/`Aq`/`Ge`** | Prediction markets, tech/AI equities, crypto majors | `polymarket-agent`, `last30days` (Polymarket), `ml4t-position-sizing` | Slow bond grinding (boredom → overtrading) |
| **6th Fortress (`SAV >= 32`) + `Mercury`** | Zero-sum skill markets (Kalshi, Polymarket, sports mispricing) | `sports-polymarket`, `sports-kalshi`, `ml4t-kill-switch` | Negative-EV casino games (slots/roulette) |
| **Venus + `2nd`/`Li`/`Ta`** | FX majors, silver/commodities, consumer/luxury equities | `alpaca-paper-trading`, `ml4t-position-sizing` | Illiquid micro-caps |
| **Sun + `1st`/`9th`/`10th`** | Gold, sovereign indices, large-cap leaders | `alpaca-paper-trading` | Unvetted altcoins |

---

## 2. Reddit Jyotish Rules & Anti-Ruin Guardrails

| Structural Condition | Failure Mode (`[ours]`) | Mandatory Real-Life Rule (`ml4t` + `Jyotish`) |
| :--- | :--- | :--- |
| **Strong `5th`/`8th` + Weak `11th` + Strong `12th`** | Hits a 3x streak, upsizes, gives 100% back in one tilt session | **Container Sweep:** Auto-withdraw 50% of net profits weekly; fixed unit size (`<= 0.25x` Kelly) |
| **Afflicted `Moon` (`Kashta > Ishta`) + `Rahu`** | FOMO entries, revenge-sizing after a red day | **No Discretionary Intraday:** Bracket orders only + `ml4t-kill-switch` 2-loss daily lockout |
| **Debilitated `Saturn` in `8th` + `Venus`** | Holding losing leveraged positions hoping for breakeven | **Defined-Risk Only:** Zero margin; hard stop-loss before order entry |
| **Disconnected `VIM` Dasha** | Chopped up by market noise despite good natal chart | **Paper-Only Mode:** Use `alpaca-paper-trading` until next `2/5/8/11` AD/PD |
| **Weak `Mercury` (`<100%`)** | Fat-fingering size, trading without a written thesis | **4H/Daily Timeframes Only:** Written Trade Log (`reading-to-tracker-builder`) before entry |

---

## 3. Trade & Tilt Decision Log Template (Obsidian / Notion)

```markdown
| Date | Market | Chart Weather (`Tara` / `Kakshya`) | Thesis | Risk Unit | P&L | Tilt (1-5) |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| YYYY-MM-DD | ... | `[Sadhana / 2/3]` | ... | `0.25R` | ... | `1` |
```
