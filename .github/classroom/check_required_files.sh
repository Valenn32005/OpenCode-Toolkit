#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

# shellcheck source=.github/classroom/check_utils.sh
source "$script_dir/check_utils.sh"

cd "$repo_root"

require_file README.md
require_file AGENTS.md
require_file opencode.json
require_file .litellm-api-key.example
require_file actividades/README.md
require_file actividades/02-interesados-e-historias-de-dominio.md
require_file actividades/insumos/entrevista-biblioteca-desgrabada.md
require_file actividades/insumos/notas-observacion-biblioteca.md
require_file entregas/README.md
require_dir .opencode/skills
require_file scripts/preflight-actividad-01.sh
require_file scripts/preflight-actividad-02.sh
