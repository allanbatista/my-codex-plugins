#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PLUGIN="${1:-my-feature-workflow}"
MARKETPLACE="${2:-my-codex-plugins}"
PLUGIN_PATH="$ROOT/plugins/$PLUGIN"

python - "$PLUGIN_PATH" <<'PY'
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

manifest_path = Path(sys.argv[1]) / ".codex-plugin" / "plugin.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
version = manifest.get("version")
if not isinstance(version, str) or not version.strip():
    raise SystemExit(f"Versão ausente ou inválida: {manifest_path}")

stamp = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
manifest["version"] = f"{version.split('+', 1)[0]}+codex.{stamp}"
manifest_path.write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(f"Cachebuster atualizado: {manifest['version']}")
PY
codex plugin add "$PLUGIN@$MARKETPLACE"

echo "Abra uma nova thread para carregar a skill atualizada."
