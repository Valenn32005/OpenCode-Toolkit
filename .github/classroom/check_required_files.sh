#!/usr/bin/env bash

set -euo pipefail

test -f README.md
test -f AGENTS.md
test -f opencode.json
test -f .litellm-api-key.example
test -f actividades/README.md
test -f actividades/02-interesados-e-historias-de-dominio.md
test -f actividades/insumos/entrevista-biblioteca-desgrabada.md
test -f actividades/insumos/notas-observacion-biblioteca.md
test -f entregas/README.md
test -d .opencode/skills
test -f scripts/preflight-actividad-01.sh
test -f scripts/preflight-actividad-02.sh
