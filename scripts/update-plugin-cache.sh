#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PLUGIN="${1:-my-feature-workflow}"
MARKETPLACE="${2:-my-codex-plugins}"
PLUGIN_PATH="$ROOT/plugins/$PLUGIN"
UPDATE_SCRIPT="$HOME/.codex/skills/.system/plugin-creator/scripts/update_plugin_cachebuster.py"

python "$UPDATE_SCRIPT" "$PLUGIN_PATH"
codex plugin add "$PLUGIN@$MARKETPLACE"

echo "Abra uma nova thread para carregar a skill atualizada."
