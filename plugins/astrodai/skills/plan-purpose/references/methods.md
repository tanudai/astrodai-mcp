# Astrology methods library (shared by every plan skill)

Read the section for each method a plan calls for. Each method says what it answers, the data it needs,
and where that data comes from. **Never compute a position, house, period or date yourself.** If the data
for a method is not in the source, mark the method "not available from this source" and move on.

Sources, best first:
- **Astrodai Blueprint / Complete File** (the person's `.md` or `.pdf`): every Vedic calculation below,
  dated life chapters, all divisional charts, ashtakavarga, Jaimini points, daily forecast.
- **Free Astrodai tools** (MCP `https://astrodai.com/mcp`, no sign-up): `find_birthplace`, `chart_overview`
  (rising, Moon, Sun, current chapter), `current_chapter`, `life_area` (main house + strength for career,
  relationships, wealth, home_property, children, education, foreign_settlement, spiritual_growth),
  `birth_time_check`, `panchang`. Small weekly allowance per birth: call each once, reuse the answer.
- **A chart the person pastes** from any calculator. Use only what it shows.

Plain-language rule: the first time a term appears, explain it in brackets ("dasha (a life chapter ruled by
one planet)"). People using these skills usually do not know the methods exist.

---

## 1. Vedic (Parashari) — the core of every plan

**1a. Houses and their lords.** What: which life area is strong or strained, and which planet runs it.
Needs: rising sign (whole-sign houses), planet signs. Read: the area's main house, its lord's house and
sign, planets in the house. Source: Blueprint (all), free `life_area` (main house, sign, strength).

**1b. Karakas (natural significators).** What: the planet that naturally signifies the topic (Venus love,
Jupiter children/wisdom/wealth, Saturn work and endurance, Mercury learning, Sun authority, Moon mind and
home, Mars property and courage, Rahu foreign and the new, Ketu detachment). Needs: its sign, house, strength.

**1c. Divisional charts (vargas).** What: a zoomed-in chart for one topic. D9 navamsa (marriage, the
partner, inner strength), D10 dasamsa (career), D2 hora (wealth), D4 (property, home), D7 (children),
D12 (parents), D16 (vehicles, comforts), D20 (spiritual practice), D24 (education), D60 (deep karma, use
lightly). Needs: the varga positions. Source: Blueprint only.

**1d. Vimshottari dasha.** What: the life chapter (mahadasha) and sub-chapter (antardasha) running now and
next, with dates; which areas each chapter activates (the houses its planet rules and sits in). This is the
main **when** method. Source: Blueprint (all levels, dated), free `current_chapter` (chapter + sub-chapter).

**1e. Transits (gochara) and the double transit.** What: slow planets moving over the chart now. Jupiter and
Saturn both touching an area's house or its lord (by position or aspect) = a "double transit", the classic
trigger for events. Saturn 8th / 12th / 1st / 2nd from the Moon = heavier period ("sade sati" when 12th,
1st, 2nd). Source: Blueprint daily forecast or transit tables; otherwise say transits need a calculation.

**1f. Ashtakavarga.** What: a 0 to 8 score per sign per planet (bindus); a transit through a high-bindu sign
works better. Sarvashtakavarga totals rank the 12 areas (28 is average). Source: Blueprint.

**1g. Yogas.** What: planet combinations with a named result (Raja yoga status, Dhana yoga wealth, Hamsa /
Malavya / Ruchaka / Bhadra / Sasa great-person yogas, Viparita "success after trouble", Kemadruma
loneliness). Report only yogas the source lists; give the plain result, not fear.

**1h. Strength (shadbala, dignity).** What: how able a planet is to deliver: exalted, own sign, friendly,
debilitated (and whether cancelled, neecha bhanga), combust. Source: Blueprint.

## 2. Jaimini

**2a. Chara karakas.** Atmakaraka AK (the soul's lesson), Amatyakaraka AmK (career), Darakaraka DK (spouse),
Putrakaraka PK (children), Matrikaraka MK (mother), Pitrikaraka PiK (father). Source: Blueprint.
**2b. Arudha lagna (AL) and Upapada (UL).** AL = how the world sees you (image, status); UL = the marriage
itself. Signs and their lords. Source: Blueprint.
**2c. Chara dasha (sign periods).** A second timing system; agreement with Vimshottari strengthens a window.
Source: Blueprint if it lists Chara or Narayana dasha.

## 3. KP (Krishnamurti Paddhati)

**3a. Cusp sub-lords.** Whether a house's promise "will happen" (yes/no style answers: marriage, job change,
property, going abroad). Needs: Placidus cusps with sub-lords and the significators. Source: Blueprint if it
includes KP tables; otherwise not available. Never derive sub-lords yourself.

## 4. Western (tropical)

**4a. Natal houses, rulers, aspects.** Tropical signs = sidereal longitude + ayanamsa (the Blueprint states
its ayanamsa; Western ≈ Vedic + about 24° today). Use only if the source gives tropical positions or the
ayanamsa; say which you used.
**4b. Transits and progressions.** Outer-planet transits (Saturn return around 29 and 58, Jupiter return
every 12 years, Uranus opposition around 40) and secondary progressions (progressed Moon phases, 2.5 years
per sign). Exact dates need a calculation; give only ages-based windows if no calculation is available.
**4c. Solar return.** The chart for this birthday year. Needs a calculation; otherwise not available.
**4d. Synastry / composite (love only).** Two charts compared. Needs both people's data; ask consent and
never judge the other person.

## 5. Numerology (optional, no chart needed)

**5a. Personal year.** Day + month of birth + current year, reduced to 1 to 9 (1 start, 2 partner, 3 create,
4 build, 5 change, 6 home, 7 study, 8 money and power, 9 finish). Compute it plainly and show the sum.

## 6. Chinese BaZi (optional)

**6a. Day master and 10-year luck pillars.** Only when the person provides a BaZi chart from a calculator.
Report the luck pillar running now and its element; never derive pillars yourself.

---

## How to combine methods (every plan)

1. Run each relevant method and give it a verdict: **supports**, **mixed** or **challenges** the goal, with
   one line of evidence ("Venus, the love karaka, sits in its own sign in the 7th").
2. **Convergence beats any single method.** A window is strong when the dasha (1d), a transit (1e) and a
   second system (2c Chara dasha, or 4b Western transits) point to the same months. Say how many agree.
3. Separate **promise** (natal: 1a, 1b, 1c, 1g, 1h, 2a, 2b, 3a) from **timing** (1d, 1e, 1f, 2c, 4b, 4c, 5a).
4. Difficult indications end with what can be done. Charts describe tendencies and timing, not fate.
5. Never: health diagnoses, death or accident predictions, gemstones, paid rituals, guarantees.
