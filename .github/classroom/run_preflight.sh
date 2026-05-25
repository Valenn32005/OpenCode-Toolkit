#!/usr/bin/env bash

set -euo pipefail

current_branch="$(git branch --show-current)"
if [[ -z "$current_branch" && -n "${GITHUB_REF_NAME:-}" ]]; then
  current_branch="$GITHUB_REF_NAME"
fi

if [[ -z "$current_branch" ]]; then
  echo "No se pudo determinar la rama actual." >&2
  exit 1
fi

case "$current_branch" in
  main)
    bash .github/classroom/check_required_files.sh
    bash .github/classroom/check_forbidden_files.sh
    bash .github/classroom/check_agents_contract.sh
    bash .github/classroom/check_feedback_guidance.sh
    python3 .github/classroom/check_opencode_config.py
    ;;
  codex/*|staff/sync-*)
    bash .github/classroom/check_required_files.sh
    bash .github/classroom/check_forbidden_files.sh
    bash .github/classroom/check_agents_contract.sh
    bash .github/classroom/check_feedback_guidance.sh
    python3 .github/classroom/check_opencode_config.py
    ;;
  actividad-01)
    bash scripts/preflight-actividad-01.sh
    ;;
  actividad-02)
    bash scripts/preflight-actividad-02.sh
    ;;
  actividad-03)
    bash scripts/preflight-actividad-03.sh
    ;;
  actividad-04)
    bash scripts/preflight-actividad-04.sh
    ;;
  actividad-05)
    bash scripts/preflight-actividad-05.sh
    ;;
  actividad-06)
    bash scripts/preflight-actividad-06.sh
    ;;
  actividad-07)
    bash scripts/preflight-actividad-07.sh
    ;;
  actividad-08)
    bash scripts/preflight-actividad-08.sh
    ;;
  *)
    echo "Rama no soportada por el workflow de classroom: $current_branch" >&2
    exit 1
    ;;
esac
