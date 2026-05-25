#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

cd "$repo_root"

python3 .github/classroom/check_markdown_sections.py \
  entregas/actividad-08.md \
  '## Entorno de prueba' \
  '## Comando creado' \
  '## Diferencia entre command y skill' \
  '## Archivos persistentes' \
  '## Loop manual ejecutado' \
  '## Validación realizada' \
  '## Sesión compartida' \
  '## Iteraciones realizadas'

python3 - <<'PY'
from __future__ import annotations

from pathlib import Path
import re
import sys


def section(text: str, title: str) -> str | None:
    match = re.search(rf"(?ms)^##\s+{re.escape(title)}\n(.*?)(?=^##\s+|\Z)", text)
    if match is None:
        return None
    return match.group(1).strip()


text = Path("entregas/actividad-08.md").read_text(encoding="utf-8")
issues: list[str] = []

entorno = (section(text, "Entorno de prueba") or "").lower()
if not any(token in entorno for token in ("opencode", "actividad-08", "preflight", "/models", "free-pool")):
    issues.append("`entregas/actividad-08.md` should explain the OpenCode environment and activity context.")

comando = (section(text, "Comando creado") or "").lower()
if not any(token in comando for token in (".opencode/commands/ralph.md", "custom command", "ralph")):
    issues.append("`entregas/actividad-08.md` should reference the created command.")

diferencia = (section(text, "Diferencia entre command y skill") or "").lower()
if not any(token in diferencia for token in ("skill", ".opencode/skills/ralph/SKILL.md", "command")):
    issues.append("`entregas/actividad-08.md` should explain that this is a command, not a skill.")

persistentes = (section(text, "Archivos persistentes") or "").lower()
for token in (
    "entregas/ralph/ralph-goal.md",
    "entregas/ralph/ralph-plan.md",
    "entregas/ralph/ralph-status.md",
    "modelo-er.md",
):
    if token not in persistentes:
        issues.append(f"`entregas/actividad-08.md` should mention {token}.")

loop_manual = (section(text, "Loop manual ejecutado") or "").lower()
for token in ("vuelta 1", "vuelta 2", "goal_done", "blocked", "next_checkpoint"):
    if token not in loop_manual:
        issues.append(f"`entregas/actividad-08.md` should describe the manual loop with {token}.")

validacion = (section(text, "Validación realizada") or "").lower()
if not any(token in validacion for token in ("git diff", "preflight", "validacion", "validación")):
    issues.append("`entregas/actividad-08.md` should describe how the result was validated.")

iteraciones = section(text, "Iteraciones realizadas") or ""
list_items = [
    line.strip()
    for line in iteraciones.splitlines()
    if line.strip().startswith(("-", "*")) or re.match(r"^\d+\.", line.strip())
]
if len(list_items) < 2:
    issues.append("`entregas/actividad-08.md` should summarize at least two concrete iterations.")
if "modelo-er.md" not in iteraciones.lower():
    issues.append("`entregas/actividad-08.md` should mention the recommended first iteration target.")

sesion = section(text, "Sesion compartida") or section(text, "Sesión compartida") or ""
if not re.search(r"https?://", sesion):
    issues.append("`entregas/actividad-08.md` should include a shared session link.")

if issues:
    for issue in issues:
        print(issue, file=sys.stderr)
    raise SystemExit(1)
PY
