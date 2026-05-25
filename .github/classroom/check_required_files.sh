#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

# shellcheck source=.github/classroom/check_utils.sh
source "$script_dir/check_utils.sh"

cd "$repo_root"

require_file README.md
require_file AGENTS.md
require_file opencode.json
require_file .litellm-api-key.example
require_dir .github
require_dir .github/classroom
require_dir .github/workflows
require_file .github/workflows/classroom.yml
require_file .github/classroom/check_utils.sh
require_file .github/classroom/check_required_files.sh
require_file .github/classroom/check_forbidden_files.sh
require_file .github/classroom/check_agents_contract.sh
require_file .github/classroom/check_feedback_guidance.sh
require_file .github/classroom/check_opencode_config.py
require_file .github/classroom/check_markdown_sections.py
require_file .github/classroom/check_skill_file.py
require_file .github/classroom/check_activity_deadline.py
require_file .github/classroom/check_activity_01_outputs.py
require_file .github/classroom/check_activity_01_report.sh
require_file .github/classroom/check_activity_02_outputs.py
require_file .github/classroom/check_activity_02_report.sh
require_file .github/classroom/check_activity_03_outputs.py
require_file .github/classroom/check_activity_03_report.sh
require_file .github/classroom/check_activity_04_outputs.py
require_file .github/classroom/check_activity_04_report.sh
require_file .github/classroom/check_activity_05_outputs.py
require_file .github/classroom/check_activity_05_report.sh
require_file .github/classroom/check_activity_06_outputs.py
require_file .github/classroom/check_activity_06_report.sh
require_file .github/classroom/check_activity_07_outputs.py
require_file .github/classroom/check_activity_07_report.sh
require_file .github/classroom/check_activity_08_outputs.py
require_file .github/classroom/check_activity_08_report.sh
require_file .github/classroom/run_preflight.sh
require_file actividades/README.md
require_file actividades/01-opencode-y-skills-iniciales.md
require_file actividades/03-historias-trazables-y-features-1-a-1.md
require_file actividades/02-interesados-e-historias-de-dominio.md
require_file actividades/04-modelo-dominio-conceptual.md
require_file actividades/05-arquitectura-backend-documental.md
require_file actividades/06-diseno-codificacion-pruebas.md
require_file actividades/07-modelo-er-desde-modelo-dominio.md
require_file actividades/08-comando-ralph.md
require_file actividades/insumos/2026-03-12-meeting-arranque-is1.md
require_file actividades/insumos/caso-turnos-biblioteca.md
require_file actividades/insumos/entrevista-biblioteca-desgrabada.md
require_file actividades/insumos/notas-observacion-biblioteca.md
require_file actividades/insumos/requisitos-biblioteca.md
require_file entregas/README.md
require_dir entregas/lab-bdd
require_file entregas/lab-bdd/build.gradle
require_file entregas/lab-bdd/settings.gradle
require_file entregas/lab-bdd/gradlew
require_file entregas/lab-bdd/gradlew.bat
require_file entregas/lab-bdd/gradle/wrapper/gradle-wrapper.properties
require_file entregas/lab-bdd/gradle/wrapper/gradle-wrapper.jar
require_dir entregas/lab-bdd/src/main/java
require_dir entregas/lab-bdd/src/test/java
require_dir entregas/lab-bdd/src/test/resources/features
require_dir entregas/lab-bdd/docs
require_file entregas/lab-bdd/docs/mapa-arquitectura.md
require_dir .opencode/skills
require_file scripts/preflight-actividad-01.sh
require_file scripts/preflight-actividad-02.sh
require_file scripts/preflight-actividad-03.sh
require_file scripts/preflight-actividad-04.sh
require_file scripts/preflight-actividad-05.sh
require_file scripts/preflight-actividad-06.sh
require_file scripts/preflight-actividad-07.sh
require_file scripts/preflight-actividad-08.sh
