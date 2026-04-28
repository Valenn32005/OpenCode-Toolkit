#!/usr/bin/env python3

from __future__ import annotations

import re
from pathlib import Path


FEATURE_NAME_RE = re.compile(r"HU-\d+\.feature")
FEATURE_REF_RE = re.compile(r"HU-\d+\.feature")
HISTORY_ID_RE = re.compile(r"HU-\d+")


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
    pattern = re.compile(rf"(?ms)^##\s+{re.escape(heading)}\n(.*?)(?=^##\s+|\Z)")
    match = pattern.search(text)
    if match is None:
        fail(f"missing section '## {heading}'")
    return match.group(1).strip()


def find_feature_files(features_dir: Path) -> list[Path]:
    matches = [
        path
        for path in sorted(features_dir.glob("*.feature"))
        if path.is_file() and FEATURE_NAME_RE.fullmatch(path.name)
    ]
    if len(matches) < 2:
        fail("at least two files matching entregas/features/HU-*.feature are required")
    return matches


def require_story_traceability(text: str) -> None:
    evidence_tokens = ("RF-", "RN-", "RNF-", "entrevista", "minuta", "observacion", "observación", "historia de dominio")
    lowered = text.lower()
    if "HU-" not in text:
        fail("historias-usuario.md must include story IDs with prefix HU-")
    if not any(token.lower() in lowered for token in evidence_tokens):
        fail("historias-usuario.md must show visible traceability to evidence or rules")


def require_prioritized_feature_mapping(backlog_text: str, feature_paths: list[Path]) -> None:
    prioritized_section = extract_section(backlog_text, "Historias priorizadas")
    prioritized_ids = sorted(set(HISTORY_ID_RE.findall(prioritized_section)))
    if len(prioritized_ids) < 2:
        fail("## Historias priorizadas must mention at least two story IDs")
    if len(prioritized_ids) > 4:
        fail("## Historias priorizadas must mention at most four story IDs")

    feature_ids = {path.stem for path in feature_paths}
    missing = [history_id for history_id in prioritized_ids if history_id not in feature_ids]
    if missing:
        fail(
            "cada historia priorizada debe tener un archivo `.feature` correspondiente; faltan: "
            + ", ".join(f"{history_id}.feature" for history_id in missing)
        )

    extra = sorted(feature_id for feature_id in {path.stem for path in feature_paths} if feature_id not in set(prioritized_ids))
    if extra:
        fail(
            "cada archivo `.feature` debe corresponder a una historia priorizada; sobran: "
            + ", ".join(f"{feature_id}.feature" for feature_id in extra)
        )

    refs = set(FEATURE_REF_RE.findall(prioritized_section))
    for history_id in prioritized_ids:
        if f"{history_id}.feature" not in refs:
            fail(f"## Historias priorizadas debe referenciar {history_id}.feature")


def require_feature_file(path: Path) -> None:
    text = path.read_text(encoding="utf-8")
    if len(text.strip()) < 80:
        fail(f"feature file too short: {path}")
    if "# language: es" not in text:
        fail(f"{path} must declare '# language: es'")
    if "Característica:" not in text:
        fail(f"{path} must include 'Característica:'")
    if "Escenario:" not in text:
        fail(f"{path} must include at least one 'Escenario:'")
    if "@template" in text or "Plantilla base" in text or "completé el contexto del escenario" in text:
        fail(f"{path} still looks like a template placeholder")


def main() -> None:
    backlog_path = require_file("entregas/backlog/historias-usuario.md")
    backlog_text = backlog_path.read_text(encoding="utf-8")
    if len(backlog_text.strip()) < 240:
        fail("file too short: entregas/backlog/historias-usuario.md")

    for heading in [
        "## Evidencia usada",
        "## Historias de usuario",
        "## Historias priorizadas",
        "## Trazabilidad",
        "## Dudas abiertas",
    ]:
        require_heading(backlog_text, heading, path=str(backlog_path))

    require_story_traceability(backlog_text)

    features_dir = Path("entregas/features")
    feature_paths = find_feature_files(features_dir)
    require_prioritized_feature_mapping(backlog_text, feature_paths)

    for feature_path in feature_paths:
        require_feature_file(feature_path)


if __name__ == "__main__":
    main()
