#!/usr/bin/env python3

from __future__ import annotations

import re
from pathlib import Path


MODEL_ER_PATH = Path("entregas/modelo-er/modelo-er.md")
SECTION_RE = r"(?ms)^##\s+{heading}\n(.*?)(?=^##\s+|\Z)"
HISTORY_ID_RE = re.compile(r"HU-\d+")
FEATURE_RE = re.compile(r"HU-\d+\.feature")
PRIMARY_INPUT_RE = re.compile(
    r"actividades/insumos/(caso-turnos-biblioteca\.md|entrevista-biblioteca-desgrabada\.md|notas-observacion-biblioteca\.md)"
)
TECHNICAL_VOCAB_RE = re.compile(r"\b(?:controller|service|repository|dto|api|endpoint|screen|ui|sql|schema)\b", re.IGNORECASE)
ENTITY_REF_RE = r'(?:"[^"\n]+"|[^\s{}\[\]:]+)(?:\s+\[[^\]\n]+\])?(?:::[^\s:]+(?:,[^\s:]+)*)?'
MERMAID_CARDINALITY_RE = r"(?:\|o|\|\||}o|}\||o\||o\{|\|\{|one or zero|zero or one|one or more|one or many|many\(1\)|1\+|zero or more|zero or many|many\(0\)|0\+|only one|1)"
ENTITY_DEF_RE = re.compile(rf"(?m)^\s*{ENTITY_REF_RE}\s*\{{\s*$")
MERMAID_RELATIONSHIP_RE = re.compile(
    rf"(?m)^\s*{ENTITY_REF_RE}\s+{MERMAID_CARDINALITY_RE}\s*(?:--|\.\.|to|optionally to)\s*{MERMAID_CARDINALITY_RE}\s+{ENTITY_REF_RE}(?:\s*:\s*.+)?\s*$",
    re.IGNORECASE,
)
CARDINALITY_TABLE_RE = re.compile(
    r"(?:0\.\.[*n]|1\.\.[*n]|0\.\.1|1\.\.1|1:n|n:m|1 a muchos|muchos a muchos)",
    re.IGNORECASE,
)
CROWFOOT_CARDINALITY_RE = re.compile(
    r"(?:\\?\|o|\\?\|\\?\||}o|}\\?\|)\s*(?:--|\.\.|to|optionally to)\s*(?:o\\?\||\\?\|\\?\||o\{|\\?\|\{)",
    re.IGNORECASE,
)


def fail(message: str) -> None:
    raise SystemExit(message)


def require_file(path: Path) -> None:
    if not path.is_file():
        fail(f"missing file: {path}")


def extract_section(text: str, heading: str) -> str:
    pattern = re.compile(SECTION_RE.format(heading=re.escape(heading)))
    match = pattern.search(text)
    if match is None:
        fail(f"missing section '## {heading}'")
    return match.group(1).strip()


def require_heading(text: str, heading: str, *, path: str) -> None:
    if heading not in text:
        fail(f"missing required heading {heading!r} in {path}")


def parse_markdown_table(section: str) -> tuple[list[str], list[list[str]]] | None:
    lines = [line.strip() for line in section.splitlines() if line.strip().startswith("|")]
    if len(lines) < 2:
        return None
    headers = [cell.strip() for cell in lines[0].strip("|").split("|")]
    if not headers:
        return None
    rows: list[list[str]] = []
    for raw_line in lines[2:]:
        cells = [cell.strip() for cell in raw_line.strip("|").split("|")]
        if len(cells) < len(headers):
            cells.extend([""] * (len(headers) - len(cells)))
        rows.append(cells[: len(headers)])
    if not rows:
        return None
    return headers, rows


def normalized_headers(headers: list[str]) -> set[str]:
    return {" ".join(header.lower().split()) for header in headers}


def require_inputs_section(text: str) -> None:
    section = extract_section(text, "Inputs usados")
    lowered = section.lower()
    required_tokens = [
        "entregas/backlog/historias-usuario.md",
        "entregas/modelo-dominio/modelo-dominio-conceptual.md",
        "entregas/modelo-dominio/modelo-dominio-conceptual.puml",
        "actividades/insumos/requisitos-biblioteca.md",
    ]
    for token in required_tokens:
        if token not in section:
            fail(f"## Inputs usados must mention {token}")
    if FEATURE_RE.search(section) is None and "entregas/features/" not in section:
        fail("## Inputs usados must mention at least one prioritized HU-*.feature")
    if PRIMARY_INPUT_RE.search(section) is None:
        fail("## Inputs usados must mention at least one primary narrative input")
    if any(token in lowered for token in ("tpi", "tpg", "storybook", "sql", "schema")):
        fail("## Inputs usados must stay inside the actividades repo scope and avoid implementation bridges")


def require_story_base_section(text: str) -> None:
    section = extract_section(text, "Historias priorizadas tomadas como base")
    story_ids = sorted(set(HISTORY_ID_RE.findall(section)))
    if len(story_ids) < 2:
        fail("## Historias priorizadas tomadas como base must mention at least two HU-*")
    if len(story_ids) > 4:
        fail("## Historias priorizadas tomadas como base must mention at most four HU-*")


def require_entities_section(text: str) -> None:
    section = extract_section(text, "Entidades persistentes")
    table = parse_markdown_table(section)
    if table is None:
        fail("## Entidades persistentes must be a parseable markdown table")
    headers, rows = table
    required_headers = {
        "entidad",
        "tipo de entidad",
        "evidencia visible",
        "justificacion breve",
    }
    if not required_headers <= normalized_headers(headers):
        fail("## Entidades persistentes must expose entidad, tipo de entidad, evidencia visible and justificacion breve")
    if len(rows) < 2:
        fail("## Entidades persistentes must describe at least two entities")


def require_relationships_section(text: str) -> None:
    section = extract_section(text, "Relaciones y cardinalidades")
    table = parse_markdown_table(section)
    if table is None:
        fail("## Relaciones y cardinalidades must be a parseable markdown table")
    headers, rows = table
    required_headers = {
        "origen",
        "relacion",
        "cardinalidad",
        "destino",
        "evidencia visible",
    }
    if not required_headers <= normalized_headers(headers):
        fail("## Relaciones y cardinalidades must expose origen, relacion, cardinalidad, destino and evidencia visible")
    if len(rows) < 1:
        fail("## Relaciones y cardinalidades must describe at least one relationship")
    if CARDINALITY_TABLE_RE.search(section) is None and CROWFOOT_CARDINALITY_RE.search(section) is None:
        fail("## Relaciones y cardinalidades must make cardinalities visible")


def require_attributes_section(text: str) -> None:
    section = extract_section(text, "Atributos y tipos")
    table = parse_markdown_table(section)
    if table is None:
        fail("## Atributos y tipos must be a parseable markdown table")
    headers, rows = table
    required_headers = {
        "entidad",
        "atributo",
        "tipo de dato",
        "clave",
        "evidencia visible",
    }
    if not required_headers <= normalized_headers(headers):
        fail("## Atributos y tipos must expose entidad, atributo, tipo de dato, clave and evidencia visible")
    if len(rows) < 2:
        fail("## Atributos y tipos must describe at least two attributes")
    lowered = section.lower()
    if "pk" not in lowered or "fk" not in lowered:
        fail("## Atributos y tipos must make PK and FK visible when applicable")
    if not any(token in lowered for token in ("string", "int", "integer", "date", "datetime", "timestamp", "boolean", "decimal", "uuid")):
        fail("## Atributos y tipos must include at least one explicit data type")


def require_traceability_section(text: str) -> None:
    section = extract_section(text, "Trazabilidad")
    if HISTORY_ID_RE.search(section) is None:
        fail("## Trazabilidad must mention at least one HU-*")
    lowered = section.lower()
    if not any(token in lowered for token in ("rf-", "rn-", "rnf-", "entrevista", "observacion", "caso")):
        fail("## Trazabilidad must mention visible evidence or rule tokens")


def require_mermaid_block(text: str) -> None:
    pattern = re.compile(r"(?msi)```mermaid\s*(.*?)\s*```")
    blocks = [block.strip() for block in pattern.findall(text)]
    er_blocks: list[str] = []
    for block in blocks:
        lines = [line.strip() for line in block.splitlines() if line.strip() and not line.strip().startswith("%%")]
        if lines and lines[0].lower() == "erdiagram":
            er_blocks.append(block)
    if not er_blocks:
        fail("modelo-er.md must include a Mermaid `erDiagram` block")

    block = er_blocks[0]
    if len(ENTITY_DEF_RE.findall(block)) < 2:
        fail("Mermaid ER block must define at least two entities")
    if MERMAID_RELATIONSHIP_RE.search(block) is None:
        fail("Mermaid ER block must include at least one relationship")
    if "pk" not in block.lower() or "fk" not in block.lower():
        fail("Mermaid ER block must make PK and FK visible")
    if not any(token in block.lower() for token in ("string", "int", "integer", "date", "datetime", "timestamp", "boolean", "decimal", "uuid")):
        fail("Mermaid ER block must include explicit data types")
    if TECHNICAL_VOCAB_RE.search(block):
        fail("Mermaid ER block must stay conceptual and avoid technical vocabulary")


def main() -> None:
    require_file(MODEL_ER_PATH)
    text = MODEL_ER_PATH.read_text(encoding="utf-8")
    if len(text.strip()) < 280:
        fail(f"file too short: {MODEL_ER_PATH}")

    for heading in (
        "## Alcance del modelo",
        "## Inputs usados",
        "## Historias priorizadas tomadas como base",
        "## Entidades persistentes",
        "## Relaciones y cardinalidades",
        "## Atributos y tipos",
        "## Trazabilidad",
        "## Dudas abiertas",
    ):
        require_heading(text, heading, path=str(MODEL_ER_PATH))

    require_inputs_section(text)
    require_story_base_section(text)
    require_entities_section(text)
    require_relationships_section(text)
    require_attributes_section(text)
    require_traceability_section(text)
    require_mermaid_block(text)


if __name__ == "__main__":
    main()
