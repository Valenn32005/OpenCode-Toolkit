#!/usr/bin/env bash

set -euo pipefail

allow_main=0
if [[ "${1:-}" == "--allow-main" ]]; then
  allow_main=1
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

if [[ "$current_branch" != "actividad-01" ]]; then
  if [[ "$allow_main" -eq 1 && "$current_branch" == "main" ]]; then
    run_activity_checks=0
  else
    echo "La rama actual debe ser 'actividad-01'." >&2
    exit 1
  fi
fi

bash .github/classroom/check_required_files.sh
bash .github/classroom/check_forbidden_files.sh
bash .github/classroom/check_agents_contract.sh
bash .github/classroom/check_feedback_guidance.sh
python3 .github/classroom/check_opencode_config.py

if [[ "$run_activity_checks" -eq 1 ]]; then
  python3 .github/classroom/check_skill_file.py .opencode/skills/armar-minuta/SKILL.md armar-minuta entregas/minutas/ meet- decisiones pendientes
  python3 .github/classroom/check_skill_file.py .opencode/skills/preparar-entrevista/SKILL.md preparar-entrevista entregas/entrevistas/ preguntas abiertas preguntas acotadas preguntas cerradas plan de entrevista
  python3 .github/classroom/check_activity_01_outputs.py
  bash .github/classroom/check_activity_01_report.sh
fi

printf 'Preflight de actividad-01: OK\n'
