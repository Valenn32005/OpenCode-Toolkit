#!/usr/bin/env python3

from __future__ import annotations

import re
from pathlib import Path


PRIMARY_INPUT_RE = re.compile(
    r"actividades/insumos/(caso-turnos-biblioteca\.md|entrevista-biblioteca-desgrabada\.md|notas-observacion-biblioteca\.md)"
)
HISTORY_ID_RE = re.compile(r"HU-\d+")
FEATURE_RE = re.compile(r"HU-\d+\.feature")
SECTION_RE_TEMPLATE = r"(?ms)^##\s+{heading}\n(.*?)(?=^##\s+|\Z)"
MERMAID_BLOCK_RE = re.compile(r"(?ms)```mermaid\s+.*?```")


def fail(message: str) -> None:
    raise SystemExit(message)


def require_file(path: str) -> Path:
    target = Path(path)
    if not target.is_file():
        fail(f"missing file: {path}")
    return target


def require_heading(text: str, heading: str, *, path: str) -> None:
    if heading not in text:
        fail(f"missing required heading {heading!r} in {path}")


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(SECTION_RE_TEMPLATE.format(heading=re.escape(heading)))
    match = pattern.search(text)
    if match is None:
        fail(f"missing section '## {heading}'")
    return match.group(1).strip()


def require_markdown_reference(markdown_text: str, required_name: str, *, path: str) -> None:
    if required_name not in markdown_text:
        fail(f"markdown must reference companion file {required_name} in {path}")


def require_inputs_section(text: str) -> None:
    inputs_section = extract_section(text, "Inputs usados")
    lowered = inputs_section.lower()
    if "entregas/backlog/historias-usuario.md" not in inputs_section:
        fail("## Inputs usados must mention entregas/backlog/historias-usuario.md")
    if "entregas/modelo-dominio/modelo-dominio-conceptual.md" not in inputs_section:
        fail("## Inputs usados must mention entregas/modelo-dominio/modelo-dominio-conceptual.md")
    if "entregas/modelo-dominio/modelo-dominio-conceptual.puml" not in inputs_section:
        fail("## Inputs usados must mention entregas/modelo-dominio/modelo-dominio-conceptual.puml")
    if "actividades/insumos/requisitos-biblioteca.md" not in inputs_section:
        fail("## Inputs usados must mention actividades/insumos/requisitos-biblioteca.md")
    if PRIMARY_INPUT_RE.search(inputs_section) is None:
        fail("## Inputs usados must mention at least one primary narrative input")
    if FEATURE_RE.search(inputs_section) is None and "entregas/features/" not in inputs_section:
        fail("## Inputs usados must mention at least one prioritized HU-*.feature")
    if any(token in lowered for token in ("tpi", "tpg", "ejercicio-03", "ejercicio 03", "storybook")):
        fail("## Inputs usados must stay inside the actividades repo scope and avoid external bridges")


def require_story_base_section(text: str) -> None:
    story_section = extract_section(text, "Historias priorizadas tomadas como base")
    story_ids = sorted(set(HISTORY_ID_RE.findall(story_section)))
    if len(story_ids) < 2:
        fail("## Historias priorizadas tomadas como base must mention at least two HU-*")
    if len(story_ids) > 4:
        fail("## Historias priorizadas tomadas como base must mention at most four HU-*")


def require_traceability_section(text: str) -> None:
    trace_section = extract_section(text, "Mapa de trazabilidad")
    lowered = trace_section.lower()
    if HISTORY_ID_RE.search(trace_section) is None:
        fail("## Mapa de trazabilidad must mention at least one HU-*")
    if not any(token in lowered for token in ("rf-", "rn-", "rnf-", "entrevista", "observacion", "caso")):
        fail("## Mapa de trazabilidad must mention visible evidence or rule tokens")
    if not any(
        token in trace_section
        for token in (
            "adr-001-recorte-backend.md",
            "c4-contexto.md",
            "c4-contenedores.md",
            "c4-componentes.md",
        )
    ):
        fail("## Mapa de trazabilidad must reference at least one architecture artifact")


def require_adr_sections(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    for heading in ("## Contexto", "## Decision", "## Consecuencias"):
        require_heading(text, heading, path=str(path))


def require_mermaid_doc(path: Path, *, required_tokens: tuple[str, ...] = ()) -> None:
    text = path.read_text(encoding="utf-8")
    require_heading(text, "## Proposito", path=str(path))
    if MERMAID_BLOCK_RE.search(text) is None:
        fail(f"{path} must include at least one Mermaid block")
    lowered = text.lower()
    for token in required_tokens:
        if token not in lowered:
            fail(f"{path} must mention {token!r}")


def main() -> None:
    architecture_path = require_file("entregas/arquitectura/arquitectura-backend.md")
    adr_path = require_file("entregas/arquitectura/adr-001-recorte-backend.md")
    c4_context_path = require_file("entregas/arquitectura/c4-contexto.md")
    c4_containers_path = require_file("entregas/arquitectura/c4-contenedores.md")
    c4_components_path = require_file("entregas/arquitectura/c4-componentes.md")

    architecture_text = architecture_path.read_text(encoding="utf-8")
    if len(architecture_text.strip()) < 320:
        fail(f"file too short: {architecture_path}")

    for heading in [
        "## Alcance tecnico",
        "## Inputs usados",
        "## Historias priorizadas tomadas como base",
        "## Decisiones de arquitectura",
        "## Responsabilidades por capa",
        "## Mapa de trazabilidad",
        "## Riesgos y dudas",
    ]:
        require_heading(architecture_text, heading, path=str(architecture_path))

    for required_name in (
        "adr-001-recorte-backend.md",
        "c4-contexto.md",
        "c4-contenedores.md",
        "c4-componentes.md",
    ):
        require_markdown_reference(architecture_text, required_name, path=str(architecture_path))

    require_inputs_section(architecture_text)
    require_story_base_section(architecture_text)
    require_traceability_section(architecture_text)

    responsibilities_section = extract_section(architecture_text, "Responsabilidades por capa").lower()
    for token in ("controller", "service", "domain", "repository"):
        if token not in responsibilities_section:
            fail("## Responsabilidades por capa must cover Controller, Service, Domain and Repository")

    require_adr_sections(adr_path)
    require_mermaid_doc(c4_context_path)
    require_mermaid_doc(c4_containers_path, required_tokens=("backend",))
    containers_lowered = c4_containers_path.read_text(encoding="utf-8").lower()
    if not any(token in containers_lowered for token in ("base de datos", "persistencia")):
        fail("entregas/arquitectura/c4-contenedores.md must mention base de datos or persistencia")
    require_mermaid_doc(
        c4_components_path,
        required_tokens=("controller", "service", "domain", "repository"),
    )


if __name__ == "__main__":
    main()
