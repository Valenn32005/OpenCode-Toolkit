#!/usr/bin/env python3

import re
from pathlib import Path


def first_match(directory: Path, pattern: re.Pattern[str]) -> Path:
    candidates = sorted(path for path in directory.iterdir() if path.is_file() and path.name != ".gitkeep")
    for candidate in candidates:
        if pattern.fullmatch(candidate.name):
            return candidate
    raise SystemExit(f"no file matching pattern in {directory}")


def require_sections(path: Path, sections: list[str]) -> None:
    text = path.read_text()
    if len(text.strip()) < 160:
        raise SystemExit(f"file too short: {path}")
    for section in sections:
        if section not in text:
            raise SystemExit(f"missing section {section!r} in {path}")


def require_companion(directory: Path, stem: str, suffixes: tuple[str, ...]) -> Path:
    for suffix in suffixes:
        candidate = directory / f"{stem}{suffix}"
        if candidate.is_file():
            return candidate
    joined = ", ".join(suffixes)
    raise SystemExit(f"missing companion file for {stem} with one of: {joined}")


def require_markdown_reference(markdown_path: Path, companion_path: Path) -> None:
    text = markdown_path.read_text()
    if companion_path.name not in text:
        raise SystemExit(f"markdown must reference companion file {companion_path.name} in {markdown_path}")


def main() -> None:
    interesados_dir = Path("entregas/interesados")
    interesados_md = first_match(
        interesados_dir,
        re.compile(r"\d{4}-\d{2}-\d{2}-interesados-[a-z0-9-]+\.md"),
    )
    interesados_stem = interesados_md.stem
    require_companion(interesados_dir, interesados_stem, (".drawio", ".puml"))
    interesados_image = require_companion(interesados_dir, interesados_stem, (".svg", ".png"))
    require_sections(
        interesados_md,
        [
            "## Sistema analizado",
            "## Criterio de capas",
            "## Resumen del modelo",
            "## Registro de interesados",
            "## Cobertura faltante",
            "## Próximas acciones",
        ],
    )
    require_markdown_reference(interesados_md, interesados_image)

    historia_dir = Path("entregas/historias-dominio")
    historia_md = first_match(
        historia_dir,
        re.compile(r"\d{4}-\d{2}-\d{2}-historia-dominio-[a-z0-9-]+\.md"),
    )
    historia_stem = historia_md.stem
    require_companion(historia_dir, historia_stem, (".egn", ".puml"))
    historia_image = require_companion(historia_dir, historia_stem, (".svg", ".png"))
    require_sections(
        historia_md,
        [
            "## Escenario elegido",
            "## Recorte aplicado",
            "## Actores",
            "## Objetos de trabajo",
            "## Historia paso a paso",
            "## Dudas y supuestos",
        ],
    )
    require_markdown_reference(historia_md, historia_image)


if __name__ == "__main__":
    main()
