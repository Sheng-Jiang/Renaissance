#!/usr/bin/env bash
# Export all v2 Marp slide decks to PDF and PPTX into exports/ (ignored by git).
# Usage: bash scripts/export_slides.sh [pdf|pptx|all]

set -euo pipefail

MODE="${1:-all}"
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT_DIR="$REPO_ROOT/exports"
mkdir -p "$OUT_DIR"

DECKS=(
  "agent-development-workshop/v2/foundation/Day-1-Slides_zh_Marp.md"
  "agent-development-workshop/v2/foundation/Day-2-Slides_zh_Marp.md"
  "agent-development-workshop/v2/foundation/Day-3-Slides_zh_Marp.md"
  "agent-development-workshop/v2/foundation/Day-1-Slides_Marp.md"
  "agent-development-workshop/v2/foundation/Day-2-Slides_Marp.md"
  "agent-development-workshop/v2/foundation/Day-3-Slides_Marp.md"
  "agent-development-workshop/v2/architect/Slides_Overview_Marp.md"
  "agent-development-workshop/v2/architect/Day-1-Slides_Marp.md"
  "agent-development-workshop/v2/architect/Day-2-Slides_Marp.md"
  "agent-development-workshop/v2/architect/Day-3-Slides_Marp.md"
)

for rel in "${DECKS[@]}"; do
  src="$REPO_ROOT/$rel"
  tag="$(echo "$rel" | sed 's|agent-development-workshop/v2/||; s|/|_|g; s|\.md$||')"
  if [[ "$MODE" == "pdf" || "$MODE" == "all" ]]; then
    npx --yes @marp-team/marp-cli "$src" --pdf --allow-local-files -o "$OUT_DIR/${tag}.pdf"
  fi
  if [[ "$MODE" == "pptx" || "$MODE" == "all" ]]; then
    npx --yes @marp-team/marp-cli "$src" --pptx --allow-local-files -o "$OUT_DIR/${tag}.pptx"
  fi
done

echo "Exported Marp decks to $OUT_DIR"

