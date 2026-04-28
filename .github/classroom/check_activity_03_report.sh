#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

cd "$repo_root"

python3 .github/classroom/check_markdown_sections.py \
  entregas/actividad-03.md \
  '## Entorno de prueba' \
  '## Proveedores usados' \
  '## Skill creado' \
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


text = Path("entregas/actividad-03.md").read_text(encoding="utf-8")
issues: list[str] = []

entorno = (section(text, "Entorno de prueba") or "").lower()
if not ("opencode" in entorno and any(token in entorno for token in ["branch", "actividad-03", "preflight", "/models", "tui"])):
    issues.append("`entregas/actividad-03.md` debería explicar qué contexto de OpenCode y qué branch se usaron para validar la actividad.")

proveedores = (section(text, "Proveedores usados") or "").lower()
if not any(token in proveedores for token in ["provider", "proveedor", "modelo", "model", "litellm", "free-pool", "/connect"]):
    issues.append("`entregas/actividad-03.md` debería nombrar el proveedor y el modelo usados durante la iteración.")

skill = (section(text, "Skill creado") or "").lower()
if not any(token in skill for token in ["skill", "derivar-historias-y-features", ".opencode/skills/"]):
    issues.append("`entregas/actividad-03.md` debería referenciar el skill creado y dónde quedó guardado.")

sesion = section(text, "Sesión compartida") or ""
if not re.search(r"https?://", sesion):
    issues.append("`entregas/actividad-03.md` debería incluir un enlace compartido de la sesión.")

iteraciones = section(text, "Iteraciones realizadas") or ""
list_items = [
    line.strip()
    for line in iteraciones.splitlines()
    if line.strip().startswith(("-", "*")) or re.match(r"^\d+\.", line.strip())
]
if len(list_items) < 2:
    issues.append("`entregas/actividad-03.md` debería resumir al menos dos iteraciones concretas en `## Iteraciones realizadas`.")

if issues:
    for issue in issues:
        print(issue, file=sys.stderr)
    raise SystemExit(1)
PY
