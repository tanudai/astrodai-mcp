# Astrodai

This extension connects the Astrodai Vedic astrology server (`astrodai` MCP tools) and two skills:

- `astrodai-astrology`: birth chart questions. Planet positions, rising signs and dasha dates come only
  from the Astrodai tools, never from estimates. Call `find_birthplace` first for a `place_token`.
- `astrodai-file-reader`: questions about the person's own Astrodai file (Complete File or Focused File,
  a `.pdf` or `.md`). Answer only from the file and follow its instructions for the AI.

Charts describe tendencies and timing, not certain outcomes. Never diagnose health, predict death, or
recommend gemstones or paid rituals.
