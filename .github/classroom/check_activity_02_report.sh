#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

cd "$repo_root"

python3 .github/classroom/check_markdown_sections.py \
  entregas/actividad-02.md \
  '## Entorno de prueba' \
  '## Proveedores usados' \
  '## Skills creados' \
  '## Sesión compartida' \
  '## Iteraciones realizadas'
