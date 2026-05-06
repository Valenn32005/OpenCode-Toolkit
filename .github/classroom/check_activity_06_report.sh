#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

cd "$repo_root"

python3 .github/classroom/check_markdown_sections.py \
  entregas/actividad-06.md \
  '## Entorno de prueba' \
  '## Skill creado' \
  '## Scaffold base recibido' \
  '## Feature elegida' \
  '## Arquitectura de partida' \
  '## Ejecucion de pruebas' \
  '## Iteraciones realizadas' \
  '## Sesion compartida'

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


text = Path("entregas/actividad-06.md").read_text(encoding="utf-8")
issues: list[str] = []

entorno = (section(text, "Entorno de prueba") or "").lower()
if not any(token in entorno for token in ("opencode", "actividad-06", "lab-bdd", "gradlew", "/models")):
    issues.append("`entregas/actividad-06.md` should explain the OpenCode environment and the lab context.")

skill = (section(text, "Skill creado") or "").lower()
if not any(token in skill for token in ("implementar-feature-bdd", ".opencode/skills/", "skill")):
    issues.append("`entregas/actividad-06.md` should reference the created skill and its location.")

scaffold = (section(text, "Scaffold base recibido") or "").lower()
if not any(token in scaffold for token in ("lab-bdd", "gradle", "cucumber", "junit", "spring boot")):
    issues.append("`entregas/actividad-06.md` should describe the scaffold received from the docente repo.")

feature = (section(text, "Feature elegida") or "").lower()
if "hu-" not in feature or "cucumber" not in feature:
    issues.append("`entregas/actividad-06.md` should explain which feature was implemented and how it was exercised.")

arquitectura = (section(text, "Arquitectura de partida") or "").lower()
if not any(token in arquitectura for token in ("actividad 5", "arquitectura-backend", "c4-componentes", "adr-001", "mapa-arquitectura.md")):
    issues.append("`entregas/actividad-06.md` should tie the lab back to the architecture from activity 5.")

ejecucion = (section(text, "Ejecucion de pruebas") or "").lower()
if not any(token in ejecucion for token in ("./gradlew check", "cucumber", "unit test", "test unitario")):
    issues.append("`entregas/actividad-06.md` should mention `./gradlew check`, Cucumber and a unit test.")
if not any(token in ejecucion for token in ("service", "domain", "regla de negocio")):
    issues.append("`entregas/actividad-06.md` should explain what rule the unit test covers in service or domain.")

iteraciones = section(text, "Iteraciones realizadas") or ""
list_items = [
    line.strip()
    for line in iteraciones.splitlines()
    if line.strip().startswith(("-", "*")) or re.match(r"^\d+\.", line.strip())
]
if len(list_items) < 2:
    issues.append("`entregas/actividad-06.md` should summarize at least two concrete iterations.")

sesion = section(text, "Sesion compartida") or ""
if not re.search(r"https?://", sesion):
    issues.append("`entregas/actividad-06.md` should include a shared session link.")

if issues:
    for issue in issues:
        print(issue, file=sys.stderr)
    raise SystemExit(1)
PY
