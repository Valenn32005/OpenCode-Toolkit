#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

# shellcheck source=.github/classroom/check_utils.sh
source "$script_dir/check_utils.sh"

cd "$repo_root"

require_literal 'No ejecutar `/init` de OpenCode ni otro inicializador que cree, reemplace o regenere `AGENTS.md`.' AGENTS.md
require_literal 'No reemplazar ni regenerar este archivo (`AGENTS.md`).' AGENTS.md
require_literal 'No modificar `opencode.json`.' AGENTS.md
require_literal 'No modificar archivos en `actividades/` ni `.github/`.' AGENTS.md
require_literal 'Crear skills nuevos dentro de `.opencode/skills/`.' AGENTS.md
require_literal 'Cuando una actividad pida un custom command de OpenCode, crearlo en `.opencode/commands/` y no convertirlo en skill.' AGENTS.md
require_literal 'Guardar entregas y evidencia en `entregas/`.' AGENTS.md
