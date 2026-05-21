#!/usr/bin/env bash

set -euo pipefail

allow_main=0
debug=0

usage() {
  printf 'Uso: %s [--allow-main] [--debug]\n' "$0" >&2
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --allow-main)
      allow_main=1
      ;;
    --debug)
      debug=1
      ;;
    *)
      usage
      exit 1
      ;;
  esac
  shift
done

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/.." && pwd)"

cd "$repo_root"

# shellcheck source=.github/classroom/check_utils.sh
source "$repo_root/.github/classroom/check_utils.sh"

if [[ "$debug" -eq 1 ]]; then
  set -x
fi

current_branch="$(git branch --show-current)"
if [[ -z "$current_branch" && -n "${GITHUB_REF_NAME:-}" ]]; then
  current_branch="$GITHUB_REF_NAME"
fi
run_activity_checks=1

if [[ -z "$current_branch" ]]; then
  echo "No se pudo determinar la rama actual." >&2
  exit 1
fi

if [[ "$current_branch" != "actividad-07" ]]; then
  if [[ "$allow_main" -eq 1 && "$current_branch" == "main" ]]; then
    run_activity_checks=0
  else
    echo "La rama actual debe ser 'actividad-07'." >&2
    exit 1
  fi
fi

run_check "verificar archivos docentes requeridos" bash .github/classroom/check_required_files.sh
run_check "verificar archivos prohibidos" bash .github/classroom/check_forbidden_files.sh
run_check "verificar contrato de AGENTS.md" bash .github/classroom/check_agents_contract.sh
run_check "verificar guia del PR Feedback" bash .github/classroom/check_feedback_guidance.sh
run_check "verificar configuracion de OpenCode" python3 .github/classroom/check_opencode_config.py

if [[ "$run_activity_checks" -eq 1 ]]; then
  run_check \
    "verificar skill derivar-modelo-er" \
    python3 .github/classroom/check_skill_file.py \
    .opencode/skills/derivar-modelo-er/SKILL.md \
    derivar-modelo-er \
    entregas/modelo-er/ \
    modelo-er.md \
    mermaid \
    erdiagram \
    tipo de dato \
    actores humanos \
    entidad fuerte \
    entidades persistentes \
    relaciones y cardinalidades \
    trazabilidad \
    dudas abiertas \
    entregas/backlog/historias-usuario.md \
    entregas/features/HU- \
    entregas/modelo-dominio/modelo-dominio-conceptual.md \
    entregas/modelo-dominio/modelo-dominio-conceptual.puml \
    actividades/insumos/requisitos-biblioteca.md
  run_check \
    "verificar outputs de actividad-07" \
    python3 .github/classroom/check_activity_07_outputs.py
  run_check \
    "verificar reporte de actividad-07" \
    bash .github/classroom/check_activity_07_report.sh
fi

printf 'Preflight de actividad-07: OK\n'
