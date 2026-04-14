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
RELATION_TOKENS = ("--", "..", "<|", "|>", "o--", "*--")
TECHNICAL_VOCAB = {"controller", "service", "repository", "dto", "api", "endpoint", "tabla", "screen", "ui"}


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


def require_markdown_reference(markdown_text: str, companion_path: Path, *, path: str) -> None:
    if companion_path.name not in markdown_text:
        fail(f"markdown must reference companion file {companion_path.name} in {path}")


def require_inputs_section(text: str) -> None:
    inputs_section = extract_section(text, "Inputs usados")
    lowered = inputs_section.lower()
    if "entregas/backlog/historias-usuario.md" not in inputs_section:
        fail("## Inputs usados must mention entregas/backlog/historias-usuario.md")
    if "actividades/insumos/requisitos-biblioteca.md" not in inputs_section:
        fail("## Inputs usados must mention actividades/insumos/requisitos-biblioteca.md")
    if PRIMARY_INPUT_RE.search(inputs_section) is None:
        fail("## Inputs usados must mention at least one primary narrative input")
    if FEATURE_RE.search(inputs_section) is None and "entregas/features/" not in inputs_section:
        fail("## Inputs usados must mention at least one prioritized HU-*.feature")
    if any(token in lowered for token in ("tpi", "ejercicio 02", "freeze", "prototipo")):
        fail("## Inputs usados must not introduce TPI or UX references")


def require_story_base_section(text: str) -> None:
    story_section = extract_section(text, "Historias priorizadas tomadas como base")
    story_ids = sorted(set(HISTORY_ID_RE.findall(story_section)))
    if len(story_ids) < 2:
        fail("## Historias priorizadas tomadas como base must mention at least two HU-*")
    if len(story_ids) > 4:
        fail("## Historias priorizadas tomadas como base must mention at most four HU-*")


def require_traceability_section(text: str) -> None:
    trace_section = extract_section(text, "Trazabilidad")
    if HISTORY_ID_RE.search(trace_section) is None:
        fail("## Trazabilidad must mention at least one HU-*")
    lowered = trace_section.lower()
    if not any(token in lowered for token in ("rf-", "rn-", "rnf-", "entrevista", "observacion", "caso")):
        fail("## Trazabilidad must mention visible evidence tokens")


def require_puml_subset(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    lowered = text.lower()
    if "@startuml" not in lowered:
        fail(f"{path} must include @startuml")
    if "@enduml" not in lowered:
        fail(f"{path} must include @enduml")
    if "!include" in lowered:
        fail(f"{path} must not include !include")
    if "skinparam" in lowered:
        fail(f"{path} must not include skinparam")
    if sum(1 for line in text.splitlines() if re.match(r"^\s*class\s+.+", line)) < 2:
        fail(f"{path} must define at least two classes")
    relation_count = sum(
        1
        for line in text.splitlines()
        if any(token in line for token in RELATION_TOKENS) and not line.lstrip().startswith("'")
    )
    if relation_count < 1:
        fail(f"{path} must include at least one relationship")

    in_class_block = False
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("'"):
            continue
        if re.match(r"^class\s+.+\{$", line):
            in_class_block = True
            continue
        if in_class_block and line == "}":
            in_class_block = False
            continue
        if in_class_block:
            if re.match(r"^[+\-#~]", line):
                fail(f"{path} must not use visibility markers in class members")
            if "(" in line and ")" in line:
                fail(f"{path} must not define methods in class members")
        if re.match(r"^[^:]+:\s*[+\-#~]", line):
            fail(f"{path} must not use visibility markers in class members")
        if re.match(r"^[^:]+:\s*.+\(.+\)", line):
            fail(f"{path} must not define methods in class members")
        if contains_technical_vocab(text):
            fail(f"{path} must stay at conceptual level and avoid technical vocabulary")


def contains_technical_vocab(text: str) -> bool:
    for token in iter_identifier_tokens(text):
        if token in TECHNICAL_VOCAB:
            return True
    return False


def iter_identifier_tokens(text: str) -> list[str]:
    tokens: list[str] = []
    for chunk in re.findall(r"[A-Za-z0-9_]+", text):
        split = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", chunk)
        split = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1 \2", split)
        tokens.extend(piece.lower() for piece in re.split(r"[_\s]+", split) if piece)
    return tokens


def main() -> None:
    markdown_path = require_file("entregas/modelo-dominio/modelo-dominio-conceptual.md")
    puml_path = require_file("entregas/modelo-dominio/modelo-dominio-conceptual.puml")

    image_path = None
    for candidate in (
        Path("entregas/modelo-dominio/modelo-dominio-conceptual.svg"),
        Path("entregas/modelo-dominio/modelo-dominio-conceptual.png"),
    ):
        if candidate.is_file():
            image_path = candidate
            break
    if image_path is None:
        fail("missing exported model image in entregas/modelo-dominio/")

    markdown_text = markdown_path.read_text(encoding="utf-8")
    if len(markdown_text.strip()) < 280:
        fail(f"file too short: {markdown_path}")

    for heading in [
        "## Alcance del modelo",
        "## Inputs usados",
        "## Historias priorizadas tomadas como base",
        "## Clases conceptuales",
        "## Asociaciones",
        "## Atributos",
        "## Trazabilidad",
        "## Dudas abiertas",
    ]:
        require_heading(markdown_text, heading, path=str(markdown_path))

    require_markdown_reference(markdown_text, image_path, path=str(markdown_path))
    require_inputs_section(markdown_text)
    require_story_base_section(markdown_text)
    require_traceability_section(markdown_text)
    require_puml_subset(puml_path)


if __name__ == "__main__":
    main()
