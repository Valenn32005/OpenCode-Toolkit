#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

cd "$repo_root"

python3 .github/classroom/check_markdown_sections.py \
  entregas/actividad-07.md \
  '## Entorno de prueba' \
  '## Proveedores usados' \
  '## Skill creado' \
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


def section_any(text: str, titles: tuple[str, ...]) -> str | None:
    for title in titles:
        content = section(text, title)
        if content is not None:
            return content
    return None


text = Path("entregas/actividad-07.md").read_text(encoding="utf-8")
issues: list[str] = []

entorno = (section(text, "Entorno de prueba") or "").lower()
if not ("opencode" in entorno and any(token in entorno for token in ["branch", "actividad-07", "preflight", "/models", "tui"])):
    issues.append("`entregas/actividad-07.md` deberia explicar que contexto de OpenCode y que branch se usaron para validar la actividad.")

proveedores = (section(text, "Proveedores usados") or "").lower()
if not any(token in proveedores for token in ["provider", "proveedor", "modelo", "model", "litellm", "free-pool", "/connect"]):
    issues.append("`entregas/actividad-07.md` deberia nombrar el proveedor y el modelo usados durante la iteracion.")

skill = (section(text, "Skill creado") or "").lower()
if not any(token in skill for token in ["derivar-modelo-er", ".opencode/skills/", "modelo-er.md"]):
    issues.append("`entregas/actividad-07.md` deberia referenciar el skill creado y donde quedo guardado.")
if not any(token in skill for token in ["tipo de dato", "tipos de dato"]):
    issues.append("`entregas/actividad-07.md` deberia dejar claro que el modelo ER explicita tipos de dato por columna.")
if not any(token in skill for token in ["interesado", "entidad fuerte", "estudiante"]):
    issues.append("`entregas/actividad-07.md` deberia explicar que no se excluyeron interesados por defecto.")

sesion = section_any(text, ("Sesion compartida", "Sesión compartida")) or ""
if not re.search(r"https?://", sesion):
    issues.append("`entregas/actividad-07.md` deberia incluir un enlace compartido de la sesion.")

iteraciones = section(text, "Iteraciones realizadas") or ""
list_items = [
    line.strip()
    for line in iteraciones.splitlines()
    if line.strip().startswith(("-", "*")) or re.match(r"^\d+\.", line.strip())
]
if len(list_items) < 2:
    issues.append("`entregas/actividad-07.md` deberia resumir al menos dos iteraciones concretas en `## Iteraciones realizadas`.")

if issues:
    for issue in issues:
        print(issue, file=sys.stderr)
    raise SystemExit(1)
PY
