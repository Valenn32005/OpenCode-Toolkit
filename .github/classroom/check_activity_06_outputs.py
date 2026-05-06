#!/usr/bin/env python3

from __future__ import annotations

import re
import subprocess
from pathlib import Path


LAB_ROOT = Path("entregas/lab-bdd")
MAPA_PATH = LAB_ROOT / "docs/mapa-arquitectura.md"
PRIMARY_INPUT_RE = re.compile(
    r"actividades/insumos/(caso-turnos-biblioteca\.md|entrevista-biblioteca-desgrabada\.md|notas-observacion-biblioteca\.md)"
)
FEATURE_RE = re.compile(r"HU-\d+\.feature")


def fail(message: str) -> None:
    raise SystemExit(message)


def require_file(path: Path) -> None:
    if not path.is_file():
        fail(f"missing file: {path}")


def require_dir(path: Path) -> None:
    if not path.is_dir():
        fail(f"missing directory: {path}")


def require_markdown_headings(path: Path, headings: tuple[str, ...]) -> str:
    text = path.read_text(encoding="utf-8")
    if len(text.strip()) < 240:
        fail(f"file too short: {path}")
    for heading in headings:
        if heading not in text:
            fail(f"missing required heading {heading!r} in {path}")
    return text


def require_skill() -> None:
    skill_path = Path(".opencode/skills/implementar-feature-bdd/SKILL.md")
    text = require_markdown_headings(
        skill_path,
        (
            "## Inputs",
            "## Salida esperada",
            "## Instrucciones",
            "## Contrato minimo",
            "## Criterios de control",
            "## Ejemplo minimo de salida",
        ),
    )

    lowered = text.lower()
    if "name: implementar-feature-bdd" not in text:
        fail("the skill frontmatter name must be implementar-feature-bdd")
    if "entregas/lab-bdd/" not in text:
        fail("the skill must point to entregas/lab-bdd/")
    if "docs/mapa-arquitectura.md" not in text:
        fail("the skill must mention docs/mapa-arquitectura.md")
    for token in (
        "gradle",
        "spring boot",
        "cucumber",
        "junit",
        "./gradlew check",
        "scaffold",
        "test unitario",
        "src/main/java",
        "src/test/java",
        "src/test/resources/features",
    ):
        if token not in lowered:
            fail(f"the skill must mention {token}")
    if "actividad 5" not in lowered and "actividad-05" not in lowered:
        fail("the skill must mention the architecture from activity 5")
    for required_input in (
        "entregas/backlog/historias-usuario.md",
        "entregas/features/HU-",
        "entregas/modelo-dominio/modelo-dominio-conceptual.md",
        "entregas/modelo-dominio/modelo-dominio-conceptual.puml",
        "entregas/arquitectura/arquitectura-backend.md",
        "entregas/arquitectura/adr-001-recorte-backend.md",
        "entregas/arquitectura/c4-componentes.md",
        "actividades/insumos/requisitos-biblioteca.md",
        "actividades/insumos/",
    ):
        if required_input not in text:
            fail(f"the skill must mention required input {required_input}")
    if not any(token in lowered for token in ("modificar codigo", "escribir codigo", "generar codigo", "implementar codigo")):
        fail("the skill must state that it writes or modifies real code in the scaffold")
    if "no debe escribir codigo" in lowered:
        fail("the skill should not forbid code; it should generate an implementation")


def require_lab_structure() -> None:
    for rel in (
        "build.gradle",
        "settings.gradle",
        "gradlew",
        "gradlew.bat",
        "gradle/wrapper/gradle-wrapper.properties",
        "gradle/wrapper/gradle-wrapper.jar",
    ):
        require_file(LAB_ROOT / rel)

    for rel in ("src/main/java", "src/test/java", "src/test/resources/features", "docs"):
        require_dir(LAB_ROOT / rel)

    main_java = list((LAB_ROOT / "src/main/java").rglob("*.java"))
    test_java = list((LAB_ROOT / "src/test/java").rglob("*.java"))
    features = sorted((LAB_ROOT / "src/test/resources/features").glob("*.feature"))

    if not main_java:
        fail("entregas/lab-bdd/src/main/java must contain at least one Java file")
    if not test_java:
        fail("entregas/lab-bdd/src/test/java must contain at least one Java file")
    if len(features) != 1:
        fail("entregas/lab-bdd/src/test/resources/features must contain exactly one feature file")

    feature = features[0]
    if not FEATURE_RE.fullmatch(feature.name):
        fail("the lab feature must be named HU-xx.feature")

    feature_text = feature.read_text(encoding="utf-8")
    if "# language: es" not in feature_text:
        fail(f"{feature} must declare '# language: es'")
    if "Característica:" not in feature_text:
        fail(f"{feature} must include 'Característica:'")
    if "Escenario:" not in feature_text:
        fail(f"{feature} must include at least one 'Escenario:'")
    if "@template" in feature_text or "Plantilla" in feature_text:
        fail(f"{feature} still looks like a template placeholder")

    if not any(path.name.endswith("Steps.java") or path.name.endswith("StepDefinitions.java") for path in test_java):
        fail("the lab must include at least one Cucumber step definition class")
    if not any(path.name.endswith("CucumberIT.java") or path.name.startswith("Cucumber") for path in test_java):
        fail("the lab must include a Cucumber runner or bootstrap class")
    if not any(path.name.endswith("Test.java") for path in test_java):
        fail("the lab must include at least one unit test class")
    if not any("service" in path.parts or "domain" in path.parts for path in test_java if path.name.endswith("Test.java")):
        fail("the lab should include a unit test in service or domain, not only controller wiring")


def require_mapa_architectura() -> None:
    text = require_markdown_headings(
        MAPA_PATH,
        (
            "## Feature elegida",
            "## Arquitectura de partida",
            "## Mapeo a codigo",
            "## Archivos creados",
            "## Secuencia de implementacion",
            "## Steps y tests",
            "## Riesgos y dudas",
        ),
    )

    lowered = text.lower()
    if "actividad 5" not in lowered and "actividad-05" not in lowered:
        fail("mapa-arquitectura.md must mention the architecture from activity 5")
    for required_name in (
        "entregas/arquitectura/arquitectura-backend.md",
        "entregas/arquitectura/adr-001-recorte-backend.md",
        "entregas/arquitectura/c4-componentes.md",
        "entregas/modelo-dominio/modelo-dominio-conceptual.md",
    ):
        if required_name not in text:
            fail(f"mapa-arquitectura.md must mention {required_name}")
    if FEATURE_RE.search(text) is None:
        fail("mapa-arquitectura.md must mention at least one HU-*.feature")
    if not any(token in lowered for token in ("controller", "service", "domain", "repository")):
        fail("mapa-arquitectura.md must mention controller, service, domain or repository roles")
    if not any(token in lowered for token in ("equivalencia", "mapeo", "traduce")):
        fail("mapa-arquitectura.md must explain the mapping to code")
    if PRIMARY_INPUT_RE.search(text) is None:
        fail("mapa-arquitectura.md must mention at least one primary narrative input")
    if "entregas/lab-bdd/" not in text:
        fail("mapa-arquitectura.md must mention entregas/lab-bdd/")
    if not any(path in text for path in ("src/main/java", "src/test/java")):
        fail("mapa-arquitectura.md must mention files to create under src/main/java or src/test/java")
    match = re.search(r"(?ms)^##\s+Steps y tests\n(.*?)(?=^##\s+|\Z)", text)
    if match is None:
        fail("missing section '## Steps y tests'")
    steps_section = match.group(1).lower()
    if "cucumber" not in steps_section:
        fail("## Steps y tests must explain what Cucumber covers")
    if not any(token in steps_section for token in ("unit", "test unitario", "service", "domain", "regla de negocio")):
        fail("## Steps y tests must explain what the unit test covers")


def run_gradle_check() -> None:
    try:
        subprocess.run(["./gradlew", "check"], cwd=LAB_ROOT, check=True)
    except FileNotFoundError as exc:  # pragma: no cover - defensive, clearer message
        raise SystemExit("missing ./gradlew in entregas/lab-bdd") from exc


def main() -> None:
    require_skill()
    require_lab_structure()
    require_mapa_architectura()
    run_gradle_check()


if __name__ == "__main__":
    main()
