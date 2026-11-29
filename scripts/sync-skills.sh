#!/usr/bin/env bash
# skills/ (repo root) is the source of truth, used by the Antigravity plugin (repo root) and the
# agent-plugins manifest. The Claude Code plugin under plugins/astrodai needs its own copy, because a
# plugin may not reference files outside its folder. Run after editing a skill; --check fails if stale.
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ "${1:-}" == "--check" ]]; then
  diff -r skills plugins/astrodai/skills && echo "skills in sync"
else
  rm -rf plugins/astrodai/skills && cp -R skills plugins/astrodai/skills && echo "copied skills/ -> plugins/astrodai/skills/"
fi
