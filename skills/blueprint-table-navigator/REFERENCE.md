# Blueprint Table Reference

## 1. `@CODE` Table Directory

| Code | What it holds |
| --- | --- |
| `BD1`, `SET` | Birth details, UTC offset, ayanamsa, house system, coverage window |
| `LBI1` | Every planet: longitude, nakshatra, pada, rasi sign, navamsa sign |
| `CEL1` | Extended longitudes (upagrahas, extra bodies) |
| `DCWS1` | Divisional charts D-1 to D-144 as whole-sign houses with occupants |
| `ERIA1`, `EH3D1`, `PHS1` | Houses: sign-based, equal, Sripati |
| `SS1`, `CS1` | Shadbala summary and full Shadbala (rupas, %, Ishta, Kashta) |
| `CBB1` | Bhava bala (house strength) |
| `CV1`, `CV2` | Vimsopaka and Vaiseshikamsa (varga dignity strength) |
| `CA1`, `CSA1` | Avasthas (age, alertness, mood) and Sayanadi avasthas |
| `CC18` | Ashtakavarga: each planet's bindus per sign, SAV, Sodhya pinda |
| `CCK1` | Chara karakas (AK, AmK, BK, MK, PiK, PK, GK, DK) by body ID |
| `CSP1`, `RT1` | Special lagnas (Hora, Ghati, Sree, Indu, Varnada, Pranapada), Gulika, Maandi, arudhas, UL |
| `CC33` | Aspect strengths between bodies |
| `BF1` | Nava tara (Janma, Sampat, Vipat, etc.) and basic factors |
| `CP1` | Panchanga at birth (tithi, nakshatra, yoga, karana, weekday) |
| `AY1`, `CD21`…`CD16` | Yogas found in D-1 and each varga (`category index varga givers`) |
| `NASL1` | KP: star lord, sub lord, and four deeper subs of every planet |
| `CKCL1` | KP: lords of every house cusp (six levels) |
| `CONL1`, `COSL1` | KP: occupancy star and sub lords |
| `VIM` | Vimshottari Mahadasha / Antardasha / Pratyantardasha (whole life, dated) |
| `VDOY1` | Vimshottari detail for the order year |
| `NP1`, `CP2`, `SP1` | Narayana, Chara, and Sudasa (Jaimini sign dashas) |
| `YP2`, `AP1`, `KM0P1`…`KM6P1` | Yogini, Ashtottari, Kalachakra (7 methods) |
| `SP4` | Sudarshana periods |
| `PE1` | Dated planetary events in the order window: sign ingresses, conjunctions |
| `AR1`, `TSR1` | Annual (Tajaka) returns, sunrise returns, sahams, muntha |
| `M1`, `D1` | Monthly and daily transit evaluations (tara, murthi, vedha) for the order year |
| `C1`, `D2` | Chakras (Kota, Sarvatobhadra) and varga deities |
| `PC1`–`PC7` | Planet Council cards: identity (`PC1`), strength/state (`PC2`), vargas (`PC3`), yogas (`PC4`), topic relevance (`PC5`), period roles (`PC6`), monthly transits (`PC7`) |

## 2. Question → Table Routing

| Question Domain | Search Order | Vargas | Timing Systems |
| --- | --- | --- | --- |
| Identity & overall nature | `LBI1` (Lagna, Moon), `DCWS1` D-1, `CCK1` AK, `CA1` | D-1, D-9 | — |
| Career, job vs business | `DCWS1` 10th/6th/7th, `SS1`, `CCK1` AmK, `CKCL1` cusps 2,6,10,11 | D-10 | `VIM`, `NP1` |
| Money, savings, gains | `DCWS1` 2nd/11th, `CC18` SAV (2 & 11), `CSP1` Hora/Indu | D-2, D-4 | `VIM`, `YP2` |
| Marriage & partner | `DCWS1` 7th, `CCK1` DK, `CSP1`/`RT1` UL, `CKCL1` cusps 2,7,11 | D-9 | `VIM`, `CP2` |
| Children | `DCWS1` 5th, Jupiter in `LBI1`, `CCK1` PK | D-7 | `VIM` |
| Education & learning | `DCWS1` 4th/5th, Mercury & Jupiter in `SS1` | D-24 | `VIM` |
| Property, home, vehicles | `DCWS1` 4th, Mars/Venus, `CBB1` 4th | D-4, D-16 | `VIM` |
| Foreign travel / abroad | `DCWS1` 3rd/9th/12th, Rahu, `CKCL1` cusps 3,9,12 | D-4, D-9 | `VIM`, `NP1` |
| Parents | `DCWS1` 4th (mother), 9th/10th (father), Sun, Moon | D-12 | `VIM` |
| Spiritual path & purpose | `DCWS1` 9th/12th, Ketu, `CCK1` AK + Karakamsa | D-9, D-20, D-60 | `VIM`, `SP4` |
| Health tendencies (never diagnosis) | `DCWS1` 1st/6th/8th, `CA1`, `SS1` | D-6, D-30 | `VIM` |
| Current period | `VIM` row containing today, `VDOY1` | — | `VIM` |
| This year & transits | `AR1`, `TSR1`, `PE1`, `M1`, `D1` | — | Tajaka, `VIM` |
| Sade Sati / Saturn phases | Moon sign in `LBI1`, Saturn ingresses in `PE1` | — | Transits |

## 3. Julian Date (JD) Conversion

For any JD column (UT):
`calendar_date_ut = 1970-01-01 00:00:00 UT + (JD - 2440587.5) days`
Then add the birth UTC offset from `BD1|Time` (e.g., `+05:30`). Always state when a JD value was converted.
