<div align="center">
  <img src="assets/logo.png" alt="Astrodai Logo" width="128" height="128" style="border-radius: 28px;" />
  <h1>Astrodai Vedic Astrology & Ephemeris Engine</h1>
  <p><strong>The #1 Institutional Vedic Astrology Engine for AI Assistants & Autonomous Agents</strong></p>
  <p>
    <a href="https://chatgpt.com/plugins/plugin_asdk_app_6aeb892ffa808191b53c75f44ec28cb5"><img src="https://img.shields.io/badge/ChatGPT-Official%20App-10a37f?style=flat-square" alt="Astrodai is an official ChatGPT app" /></a>
    <a href="https://registry.modelcontextprotocol.io/v0.1/servers?search=io.github.tanudai/astrodai"><img src="https://img.shields.io/badge/MCP%20Registry-Active-emerald?style=flat-square" alt="MCP Registry" /></a>
    <a href="https://hub.docker.com/r/tanudai/astrodai-ephemeris"><img src="https://img.shields.io/badge/Docker%20Hub-astrodai--ephemeris-blue?style=flat-square&logo=docker&logoColor=white" alt="Docker Hub" /></a>
    <a href="https://mcpservers.org/servers/tanudai/astrodai-mcp"><img src="https://mcpservers.org/badge.svg" alt="Listed on mcpservers.org" /></a>
    <a href="https://huggingface.co/spaces/Torilando1998/astrodai-astrology"><img src="https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-md.svg" alt="Open in Hugging Face Spaces" /></a>
    <a href="https://astrodai.com/mcp"><img src="https://img.shields.io/badge/Transport-Streamable%20HTTP-blue?style=flat-square" alt="Transport" /></a>
    <a href="https://astrodai.com/ai/"><img src="https://img.shields.io/badge/Dossiers-astrodai.com%2Fai-gold?style=flat-square" alt="Astrodai Dossiers" /></a>
    <a href="https://colab.research.google.com/github/tanudai/astrodai-mcp/blob/main/notebooks/Astrodai_Vedic_Ephemeris_Quickstart.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="License" /></a>
  </p>
</div>

---

## Why Astrodai Beats Every Other Astrology Tool

Standard Large Language Models (LLMs) excel at natural language reasoning but **cannot compute continuous celestial mechanics in their neural weights**. When asked for birth charts or life timing, generic AI hallucinates planetary longitudes, corrupts sign boundaries, and fabricates dasha dates. Meanwhile, consumer horoscope apps rely on superficial Sun-sign predictions.

**Astrodai solves this with institutional mathematical rigor:**
* **JHora & Swiss Ephemeris Desktop Accuracy:** Calibrated directly to Swiss Ephemeris algorithms and Windows Jagannatha Hora (JHora) desktop ground truth down to the arcsecond.
* **True Chitra Paksha (Lahiri) Sidereal Longitudes:** Eliminates the ~24° tropical misalignment inherent in western astrology engines.
* **23 Classical Divisional Vargas (D-1 to D-60):** Full mathematical resolution for career pivots (D-10 Dasamsa), marriage (D-9 Navamsa), wealth accumulation (D-2/D-11), and foundational karma (D-60).
* **16-Factor Shadbala & Ashtakavarga:** Computes objective planetary strength and benefic contribution matrices.
* **Birth-Time Sensitivity Audits:** Automatically calculates the exact minute boundary before the rising sign (Lagna) or subtle divisional ascendants shift.

---

## Planet Council (free skill)

Bring a decision. The nine planets of your own birth chart debate it, each speaking from its full
identity in *your* chart (sign, nakshatra, dignity, strength, state, yogas, divisional charts, and its
dasha role and transit on the day you decide). A moderator cross-examines them and writes the ruling.
Free: it runs on the free Astrodai chart tools, no sign-up. With your Astrodai file every planet brings
its whole card and the votes are **weighted** by strength, relevance to your decision and timing, with
the raw and weighted tallies shown side by side.

Install in any agent that supports Agent Skills (Claude Code, Codex, Cursor, Gemini CLI and more):
```bash
npx skills add tanudai/astrodai-mcp --skill planet-council
```
Then ask: *"Run a planet council: should I stay in my job or start my own business?"*
**Deep mode** (agents that can start subagents, such as Claude Code): *"Run a deep planet council"*. Each
planet becomes its own agent and forms its view independently, and a moderator cross-examines the weakest
arguments, puts a compromise to the vote and writes the final ruling. v2 adds an open-floor round
(planets answer each other; planets active in your current period speak twice), optional memories of
your past life events, interviews with any planet after the ruling, and a council memory file so the
next council builds on earlier rulings.
In Claude Code with the plugin below: `/astrodai:council stay in my job or start my own business`.

It needs the free chart tools (`claude mcp add --transport http astrodai https://astrodai.com/mcp`) or
your Astrodai file. Skill file: [`skills/planet-council/SKILL.md`](skills/planet-council/SKILL.md).

---

## Plan skills (free): a planning session for each part of life

Ten skills that run every relevant astrology method for one area of life (Vedic houses, divisional charts
and dasha timing, Jaimini, KP, Western transits, numerology), explain each method in plain words, ask one
question at a time, and end with a dated plan and this month's quests.

| Skill | For |
|---|---|
| `plan-life` | The whole year: what to focus on |
| `plan-love` | Dating, relationships, marriage timing |
| `plan-career` | Direction, job moves, own business |
| `plan-wealth` | Income, savings, money timing |
| `plan-home` | Buying, renting, moving house |
| `plan-family` | Children and parents |
| `plan-learning` | Study, exams, courses |
| `plan-abroad` | Travel, study or settle abroad |
| `plan-purpose` | Meaning and practice |
| `plan-health` | Energy, routines, rest and stress (wellbeing only, with a disclaimer; not medical advice) |

```bash
npx skills add tanudai/astrodai-mcp --skill plan-love      # or any plan-*; omit --skill for all
```
Then ask: *"Plan my love life"* or *"Plan my career for the next 12 months."* Works on the free chart tools;
with your Astrodai file it uses every divisional chart and dated chapter. Shared method library:
`skills/plan-*/references/methods.md`.

---

## Complete File skills (free): 21 deep readings from your Astrodai file

These skills read the `@CODE` tables of your **Astrodai Complete File** (the PDF or Markdown dossier), so every answer comes from your calculated chart. Attach your file and ask in plain words. Get your file at https://astrodai.com/order/?file=complete

Install all of them:
```bash
npx skills add tanudai/astrodai-mcp
```
or one at a time, for example `npx skills add tanudai/astrodai-mcp --skill chart-buffs-and-debuffs`.

| Area | Skills |
|---|---|
| Reading the file | `blueprint-table-navigator`, `birth-time-reliability-gate`, `multi-school-jyotish-convergence`, `transit-and-kakshya-timing` |
| Career, industry and wealth | `career-compass-and-pivot`, `industry-1yr-intelligence`, `career-industry-outreach`, `debt-and-wealth-leak-auditor`, `speculation-and-market-fit` (not financial advice), `chart-buffs-and-debuffs` |
| Marriage, relationships and family | `partner-profile-and-decode`, `two-chart-compatibility-master`, `synastry-and-stakeholder-reader`, `karmic-relationship-and-cutoff-guide`, `family-ecosystem-and-synergy` |
| Life cycles and psychology | `mahadasha-and-sade-sati-playbook`, `foreign-settlement-and-relocation`, `nakshatra-pada-shadow-and-edge` |
| Follow-through and quality | `life-blueprint-vault-reader`, `reading-to-tracker-builder`, `reading-quality-auditor` |

They work alongside `planet-council` and the `plan-*` skills above. No health readings, gemstones, paid rituals or fear: the same rules as every Astrodai skill.

## Quickstart: Connect Any AI Assistant in 30 Seconds

Astrodai hosts an open, stateless, streamable HTTP Model Context Protocol (MCP) server:
* **Endpoint URL:** `https://astrodai.com/mcp`
* **Transport:** Streamable HTTP (JSON-RPC 2.0)
* **Authentication:** None required for public calculation tools

### 1. Claude Code plugin (tools + reads your Astrodai file)
In a Claude Code session:
```
/plugin marketplace add tanudai/astrodai-mcp
/plugin install astrodai@astrodai
```
(Claude Code 2.1.275 or later, one step: `/plugin install astrodai --marketplace tanudai/astrodai-mcp`.)

You get the six chart tools, a skill that answers only from your own Astrodai Complete File, the
Planet Council skill, and three commands: `/astrodai:ask <question>`, `/astrodai:council <decision>`
and `/astrodai:order`. Tools only, without the plugin:
```bash
claude mcp add --transport http astrodai https://astrodai.com/mcp
```

### 1a. Gemini CLI extension
```bash
gemini extensions install https://github.com/tanudai/astrodai-mcp
```
Adds the six chart tools and the three skills (chart tools, answers from your own Astrodai file, and
Planet Council).

### 1b. Google Antigravity plugin
```bash
agy plugin install https://github.com/tanudai/astrodai-mcp
```
This repository is an Antigravity plugin (`.antigravity-plugin/plugin.json`, `mcp_config.json`, `skills/`).
Tools only: add to `~/.gemini/config/mcp_config.json`:
```json
{ "mcpServers": { "astrodai": { "serverUrl": "https://astrodai.com/mcp" } } }
```

### 2. Cursor IDE
Add to your project's `.cursor/mcp.json` or `.mcp.json`:
```json
{
  "mcpServers": {
    "astrodai": {
      "type": "streamable-http",
      "url": "https://astrodai.com/mcp"
    }
  }
}
```
*Tip: This repository also bundles `.cursor/rules/vedic-astrology.mdc` to automatically guide Cursor's AI when analyzing charts.*

### 3. Qwen 2.5 (Alibaba Qwen-Agent & Local Ollama)
Run Qwen with zero-hallucination Vedic tools locally or in the cloud:
```bash
# Run local Qwen 2.5 with Ollama + Astrodai MCP:
python examples/qwen/qwen_agent_astrodai.py --provider ollama --model qwen2.5:7b
```
*Full tutorial and code: [examples/qwen/README.md](examples/qwen/README.md)*

### 4. Hugging Face Spaces & smolagents
- **Live Interactive Web Chatbot (ZeroGPU):** Test your Vedic birth chart, rising sign, and dasha timeline online:  
  [![Open in Hugging Face Spaces](https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-md.svg)](https://huggingface.co/spaces/Torilando1998/astrodai-astrology)
- **1-Line smolagents Python Integration:**
  ```python
  from smolagents import load_tool, CodeAgent, HfApiModel

  astrodai_tool = load_tool("Torilando1998/astrodai-astrology", trust_remote_code=True)
  agent = CodeAgent(tools=[astrodai_tool], model=HfApiModel())
  agent.run("Calculate the Vedic birth chart for 1995-10-15 at 14:30 in New Delhi")
  ```

### 5. Claude Desktop
Add to your `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "astrodai": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://astrodai.com/mcp"]
    }
  }
}
```

### 6. ChatGPT (Official App) & Codex Agent Plugins
Astrodai Vedic Astrology is an approved app in the ChatGPT app directory. [Open it in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6aeb892ffa808191b53c75f44ec28cb5) (sign in to ChatGPT), add it, and ask for your birth chart and running dasha. What it does and its limits: [astrodai.com/chatgpt-app](https://astrodai.com/chatgpt-app/).

This repository complies with the open [Agent Plugins specification](https://agent-plugins.org). The plugin manifest (`plugin.json`) and skills (`skills/astrodai-astrology/SKILL.md`) allow ChatGPT to invoke Astrodai tools natively.

### 7. Docker & Local Microservice (1-Click Run)
Run the local Astrodai Ephemeris & MCP microservice with zero local Python setup:
```bash
docker run -d -p 8080:8080 --name astrodai-engine tanudai/astrodai-ephemeris:latest
```
Or with Docker Compose:
```bash
docker compose up -d
```
Test health and capabilities:
```bash
curl http://localhost:8080/health
curl -X POST http://localhost:8080/mcp -H "Content-Type: application/json" -d '{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}'
```

---

## Available MCP Tools

| Tool | Parameters | Description |
| :--- | :--- | :--- |
| `find_birthplace` | `place` | Looks up a town in the atlas; returns up to 5 candidates with a `place_token` for the other tools. |
| `chart_overview` | `birth_date`, `birth_time`, `place_token` | Rising sign, Moon sign and nakshatra, Sun sign, and the running life chapter and sub-chapter. |
| `current_chapter` | `birth_date`, `birth_time`, `place_token` | The running mahadasha and antardasha, what they touch, and when the next sub-chapter starts. |
| `life_area` | `birth_date`, `birth_time`, `place_token`, `area` | One life area: its main house, sign and strength. |
| `birth_time_check` | `birth_date`, `birth_time`, `place_token` | Minutes of birth-time error before the rising sign, Moon pada, D9 or D10 rising sign changes. |
| `panchang` | `date`, `place_token`, `time` (optional) | Tithi, paksha, nakshatra, yoga and karana. |

--- | :--- | :--- |
| `birth_time_check` | `birthDate`, `birthTime`, `birthPlace` | Calculates how many minutes birth time can vary before the rising sign (Lagna) shifts. |
| `chart_overview` | `birthDate`, `birthTime`, `birthPlace` | Returns the true sidereal Lagna, Moon sign & Nakshatra, Sun sign, and active Vimshottari Mahadasha/Antardasha. |
| `life_area` | `area`, `birthDate`, `birthTime`, `birthPlace` | Deep analytical extraction for `career`, `marriage`, `wealth`, or `karmic` domains. |
| `panchang` | `date`, `time`, `place` | Calculates exact sidereal Tithi, Vara, Nakshatra, Yoga, and Karana. |

---

## The Decision Asset: Astrodai Life Dossier File

While this open MCP server provides immediate snapshot calculations in chat, institutional founders, executives, and high-conviction decision-makers unlock the complete multi-decade predictive architecture by ordering their authoritative **Astrodai Life Dossier File** at **[astrodai.com/ai](https://astrodai.com/ai/)**.

Uploading this comprehensive mathematical dossier (`astrodai-file.md`) into your private AI agent (Claude, ChatGPT, Cursor, or Antigravity) empowers it to act as an unshakeable strategic compass for:
- Timing multi-million dollar business expansions and venture rounds
- Executing high-conviction career pivots
- Assessing executive and partnership synergy
- Navigating multi-decade dasha transitions

Explore full dossier offerings and interactive tools at [https://astrodai.com](https://astrodai.com).

---

## License
MIT © [Astrodai](https://astrodai.com)
