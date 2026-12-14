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

## Yoga code key (for `AY1` / `CD*` rows: `category index varga giver`)

| Category | Index → name |
|---|---|
| 1 Pancha Mahapurusha | 0 Hamsa; 1 Malavya; 2 Bhadra; 3 Ruchaka; 4 Sasa |
| 2 Solar (Surya) | 0 Ubhayachari; 1 Vesi; 2 Vosi; 3 Nipuna (Budha-Aditya) |
| 3 Lunar (Chandra) | 0 Durudhura; 1 Sunapha; 2 Anapha; 3 Kemadruma; 4 Chandra-Mangala; 5 Gaja-Kesari; 6 Adhi |
| 4 Nabhasa | 0 Rajju; 1 Musala; 2 Nala; 3 Maala; 4 Sarpa; 5 Gola; 6 Yuga; 7 Shoola; 8 Kedara; 9 Pasa; 10 Daama; 11 Veena; 12 Gada; 13 Sakata; 14 Vihaga; 15 Sringataka; 16 Hala; 17 Vajra; 18 Yava; 19 Kamala; 20 Vaapi; 21 Yupa; 22 Ishu; 23 Shakti; 24 Danda; 25 Nauka; 26 Koota; 27 Chhatra; 28 Chaapa; 29 Ardha-chandra; 30 Chakra; 31 Samudra |
| 5 Other named yogas | 0 Subha; 1 Asubha; 2 Guru-Mangala; 3 Amala; 4 Parvata; 5 Kahala; 6 Kahala; 7 Chaamara; 8 Chaamara; 9 Sankha; 10 Sankha; 11 Bheri; 12 Bheri; 13 Mridanga; 14 Sreenatha; 15 Matsya; 16 Koorma; 17 Khadga; 18 Kusuma; 19 Kalanidhi; 20 Kalpadruma; 21 Lagnaadhi; 22 Kulavardhana; 23 Go; 24 Vidyut; 25 Chaapa; 26 Pushkala; 27 Makuta; 28 Jaya; 29 Harsha; 30 Sarala; 31 Vimala; 32 Tapaswi; 33 Tapaswi; 34 Sadhu; 35 Hari; 36 Hara; 37 Brahma; 38 Brahma; 39 Vishnu; 40 Siva; 41 Trilochana; 42 Gouri; 43 Chandika; 44 Lakshmi; 45 Saarada; 46 Bhaarathi; 47 Bhaarathi; 48 Bhaarathi; 49 Saraswati; 50 Amsavatara; 51 Devendra; 52 Indra; 53 Ravi; 54 Bhaaskara; 55 Vasumati; 56 Gandharva |
| 6 Raja | 0 Yogakaraka; 1 Raja (lagna lord and 9th lord); 2 Dharma-Karmadhipati; 3 Raja (kendra and trine lords); 4 Jaimini Raja (AK and PK); 5 Jaimini Raja (AK and PiK); 6 Raja (lagna, Hora and Ghati lagna); 7 Raja (lagna and Ghati lagna); 8 Raja (lagna and Hora lagna); 9 Raja (AK and 9th lord); 10 Jaimini Raja (benefic argala); 11 Raja (benefics in kendras, malefics in 3-6-11); 12 Raja (strong lagna lord, debilitated dusthana lord); 13 Raja (5th lord in a kendra); 14 Raja (5th and 9th lords, lagna aspected); 15 Raja (5th and 9th lords); 16 Raja (four or more exalted or moolatrikona planets); 17 Viparita Raja: Harsha type; 18 Viparita Raja: Sarala type; 19 Viparita Raja: Vimala type; 20 Viparita Raja (6th, 8th and 12th lords); 21 Viparita Raja (6th and 8th lords); 22 Viparita Raja (6th and 12th lords); 23 Viparita Raja (8th and 12th lords); 24 Varga Raja |
| 7 Raja-sambandha (Jaimini status) | 0 Amatyakaraka linked to the 10th lord; 1 Lagna lord linked to the 10th lord; 2 Atmakaraka with Amatyakaraka; 3 Amatyakaraka exalted or in its own sign; 4 Amatyakaraka in a kendra; 5 Atmakaraka and Amatyakaraka in kendra or trine from each other; 6 Malefics in 3rd and 6th from lagna, AL, and AK; 7 Strong AK in kendra or trine, aspected by 9th lord; 8 AK owning Moon sign, in lagna, with benefics; 9 AK in 5th, 7th, 9th or 10th with benefics; 10 AK in 9th with a special lagna in lagna; 11 Lagna lord in 10th and 10th lord in lagna (exchange); 12 Moon and Venus in 5th from AK; 13 5th lord with AK in kendra or trine; 14 Lagna lord with 5th lord in kendra or trine |
| 8 Dhana (wealth) |  |
| 9 Daridra (financial strain) | 0 Lagna lord in 12th and 12th lord in lagna, with maraka link; 1 Lagna lord in 6th and 6th lord in lagna, with maraka link; 2 Lagna lord in 8th with maraka link and Ketu in lagna or with Moon; 3 Afflicted lagna lord in dusthana with weak 2nd lord; 4 5th lord in 6th and 9th lord in 12th, with maraka link; 5 Two or more malefics in maraka lagna without 9th or 10th lord |
| 10 Parivraja (renunciation) | 0 Moon and Saturn together in Arudha lagna; 1 Moon and Saturn together, aspecting Arudha lagna; 2 10th lord in kendra or trine in a sign holding 5+ planets; 3 Lagna > 27 deg with benefics, Jupiter in kendra or trine; 4 Moon in Saturn signs in D-3, aspected by Mars and Saturn; 5 Moon in Mars sign in D-9, aspected by Saturn; 6 Moon sign lord aspected only by Saturn |

## Julian Date to calendar date

Local date = 1970-01-01 00:00 UTC + (JD − 2440587.5) days + the UTC offset from `BD1`. Say when you converted a JD.
