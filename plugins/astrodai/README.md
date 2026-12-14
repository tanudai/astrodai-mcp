# Astrodai for Claude Code

Accurate Vedic birth chart answers inside Claude Code. Planet positions and dasha dates are calculated by the Astrodai server (Swiss Ephemeris, Lahiri ayanamsha), never estimated by the model.

## What you get

- **Six free chart tools** from the Astrodai MCP server: `find_birthplace`, `chart_overview`, `current_chapter`, `life_area`, `birth_time_check` and `panchang`. No sign-in or API key.
- **Skill `astrodai-astrology`**: tells Claude how to call the tools with the right inputs and how to answer in plain language.
- **Skill `astrodai-file-reader`**: answers questions only from your own Astrodai Complete File or Focused File (a `.pdf` or `.md` you bought at astrodai.com), quoting its dates, and says plainly when something is not in the file.
- **Skill `planet-council`**: the planets of your own chart debate a decision (job A or B, move abroad, start a business) in three rounds, then the running life-chapter lord gives a verdict with timing. Works with the free tools or your Astrodai file.
- **Commands**: `/astrodai:ask <question>` asks your file a question; `/astrodai:council <decision>` runs a Planet Council; `/astrodai:order` links to the order page.

## Install

Install **astrodai** from the Claude plugin directory. Other ways to install are on https://astrodai.com/ai/.

## Data and network use

- The tools send the birth date, birth time and birthplace you type to `https://astrodai.com/mcp` to calculate the chart. Nothing else is sent. The server does not require an account.
- The file-reader skill reads your Astrodai file locally with Claude Code's own file tools. The file is not uploaded to Astrodai.
- The plugin does not read keys, tokens or files outside the ones you give it.
- The plugin contains no scripts, hooks or binaries: only Markdown skills, three commands and the MCP server address.

Privacy policy: https://astrodai.com/legal/privacy/ · Support: https://astrodai.com/ai/

## Not financial advice

Output is astrology-based general information, not professional financial, investment, tax or legal advice. It does not tell you what to buy, sell, borrow or save. For decisions about your own money, speak to a qualified professional.

## Promotion

Some answers end with a short line pointing to the paid Astrodai Complete File (one-time purchase at https://astrodai.com/order/), and the `/astrodai:order` command links to it. The free chart tools and every skill work without buying it. There are no affiliate links.

Charts describe tendencies and timing, not certain outcomes. The plugin never gives health diagnoses, death predictions or gemstone advice.
