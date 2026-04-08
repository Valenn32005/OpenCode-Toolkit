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

if [[ "$current_branch" != "actividad-02" ]]; then
  if [[ "$allow_main" -eq 1 && "$current_branch" == "main" ]]; then
    run_activity_checks=0
  else
    echo "La rama actual debe ser 'actividad-02'." >&2
    exit 1
  fi
fi

run_check "verificar archivos docentes requeridos" bash .github/classroom/check_required_files.sh
run_check "verificar archivos prohibidos" bash .github/classroom/check_forbidden_files.sh
run_check "verificar contrato de AGENTS.md" bash .github/classroom/check_agents_contract.sh
run_check "verificar guía del PR Feedback" bash .github/classroom/check_feedback_guidance.sh
run_check "verificar configuración de OpenCode" python3 .github/classroom/check_opencode_config.py

if [[ "$run_activity_checks" -eq 1 ]]; then
  run_check \
    "verificar skill mapear-interesados-onion" \
    python3 .github/classroom/check_skill_file.py \
    .opencode/skills/mapear-interesados-onion/SKILL.md \
    mapear-interesados-onion \
    entregas/interesados/ \
    our \
    system \
    containing \
    system \
    wider \
    environment \
    registro \
    de \
    interesados
  run_check \
    "verificar skill modelar-historia-dominio" \
    python3 .github/classroom/check_skill_file.py \
    .opencode/skills/modelar-historia-dominio/SKILL.md \
    modelar-historia-dominio \
    entregas/historias-dominio/ \
    recorte \
    aplicado \
    historia \
    paso \
    a \
    paso \
    dudas \
    y \
    supuestos
  run_check "verificar entregables de actividad-02" python3 .github/classroom/check_activity_02_outputs.py
  run_check "verificar reporte de actividad-02" bash .github/classroom/check_activity_02_report.sh
fi

printf 'Preflight de actividad-02: OK\n'
