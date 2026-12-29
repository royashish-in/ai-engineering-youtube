#!/usr/bin/env bash
# CCAP Domain 7 (8%) — Bounded Headless Claude Code CI PR Review
set -euo pipefail

claude -p "Audit git diff for auth & SQLi regressions" \
  --allowedTools "Read,Grep" \
  --max-turns 6 \
  --output-format json
