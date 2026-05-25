#!/usr/bin/env python3

from __future__ import annotations

import re
from pathlib import Path


COMMAND_PATH = Path(".opencode/commands/ralph.md")
SKILL_PATH = Path(".opencode/skills/ralph/SKILL.md")
GOAL_PATH = Path("entregas/ralph/ralph-goal.md")
PLAN_PATH = Path("entregas/ralph/ralph-plan.md")
STATUS_PATH = Path("entregas/ralph/ralph-status.md")
REPORT_PATH = Path("entregas/actividad-08.md")
MODEL_ER_PATH = Path("entregas/modelo-er/modelo-er.md")


def fail(message: str) -> None:
    raise SystemExit(message)


def require_file(path: Path) -> None:
    if not path.is_file():
        fail(f"missing file: {path}")


def require_heading(text: str, heading: str, *, path: str) -> None:
    if heading not in text:
        fail(f"missing required heading {heading!r} in {path}")


def require_any_heading(text: str, headings: tuple[str, ...], *, path: str) -> None:
    if not any(heading in text for heading in headings):
        joined = " or ".join(repr(heading) for heading in headings)
        fail(f"missing required heading {joined} in {path}")


def require_section(text: str, title: str) -> str:
    match = re.search(rf"(?ms)^##\s+{re.escape(title)}\n(.*?)(?=^##\s+|\Z)", text)
    if match is None:
        fail(f"missing section '## {title}'")
    return match.group(1).strip()


def _list_item_count(text: str) -> int:
    return len(
        [
            line
            for line in text.splitlines()
            if line.strip().startswith(("-", "*")) or re.match(r"^\d+\.", line.strip())
        ]
    )


def require_goal_file() -> None:
    text = GOAL_PATH.read_text(encoding="utf-8")
    if len(text.strip()) < 220:
        fail(f"file too short: {GOAL_PATH}")
    require_heading(text, "## Objetivo", path=str(GOAL_PATH))
    require_heading(text, "## Fuente de verdad", path=str(GOAL_PATH))
    require_any_heading(text, ("## Terminado significa", "## Criterios de aceptacion"), path=str(GOAL_PATH))
    require_any_heading(text, ("## Limites", "## Límites"), path=str(GOAL_PATH))
    require_any_heading(text, ("## Validacion", "## Validación"), path=str(GOAL_PATH))
    require_any_heading(text, ("## Condicion de detencion", "## Condición de detención"), path=str(GOAL_PATH))
    lowered = text.lower()
    if not any(token in lowered for token in ("goal_done", "blocked", "next_checkpoint")):
        fail(f"{GOAL_PATH} should mention the loop termination signals")


def require_plan_file() -> None:
    text = PLAN_PATH.read_text(encoding="utf-8")
    if len(text.strip()) < 160:
        fail(f"file too short: {PLAN_PATH}")
    if not any(token in text for token in ("# Ralph Plan", "## Secuencia de trabajo")):
        fail(f"{PLAN_PATH} should declare a Ralph plan or a working-sequence section")
    if _list_item_count(text) < 5:
        fail(f"{PLAN_PATH} should include at least five concrete work steps")
    lowered = text.lower()
    required_tokens = [
        "leer",
        "estado actual",
        "brecha",
        "checkpoint",
        "validar",
        "actualizar",
        "status",
        "goal_done",
        "blocked",
        "next_checkpoint",
    ]
    for token in required_tokens:
        if token not in lowered:
            fail(f"{PLAN_PATH} must mention {token!r}")


def require_status_file() -> None:
    text = STATUS_PATH.read_text(encoding="utf-8")
    if len(text.strip()) < 200:
        fail(f"file too short: {STATUS_PATH}")
    if not any(token in text for token in ("# Ralph Status", "## Iteracion actual")):
        fail(f"{STATUS_PATH} should declare the status file or an iteration section")
    lowered = text.lower()
    required_groups = [
        ("vuelta 1",),
        ("vuelta 2",),
        ("checkpoint",),
        ("archivos modificados",),
        ("validacion", "validación"),
        ("resultado",),
        ("proximo paso", "próximo paso"),
    ]
    for group in required_groups:
        if not any(token in lowered for token in group):
            fail(f"{STATUS_PATH} must mention {group[0]!r}")
    if not any(token in text.lower() for token in ("goal_done", "blocked", "next_checkpoint")):
        fail(f"{STATUS_PATH} should mention the loop termination signals")


def require_command_file() -> None:
    require_file(COMMAND_PATH)
    if SKILL_PATH.exists():
        fail("ralph must be a command, not a skill")

    text = COMMAND_PATH.read_text(encoding="utf-8")
    if len(text.strip()) < 260:
        fail(f"file too short: {COMMAND_PATH}")
    if not text.lstrip().startswith("---"):
        fail(f"{COMMAND_PATH} must start with YAML frontmatter")
    if "description:" not in text:
        fail("the command frontmatter must define a description")

    lowered = text.lower()
    required_tokens = [
        "$arguments",
        "@entregas/ralph/ralph-goal.md",
        "@entregas/ralph/ralph-plan.md",
        "@entregas/ralph/ralph-status.md",
        "!`git status --short`",
        "goal_done",
        "blocked",
        "next_checkpoint",
        "checkpoint",
        "skill",
    ]
    for token in required_tokens:
        if token not in lowered:
            fail(f"{COMMAND_PATH} must mention {token!r}")
    if "opencode/skills/ralph" in lowered:
        fail(f"{COMMAND_PATH} should not point to a skill path")


def require_activity_report() -> None:
    require_file(MODEL_ER_PATH)
    require_file(REPORT_PATH)
    text = REPORT_PATH.read_text(encoding="utf-8")
    if len(text.strip()) < 320:
        fail(f"file too short: {REPORT_PATH}")
    for heading in (
        "## Entorno de prueba",
        "## Comando creado",
        "## Diferencia entre command y skill",
        "## Archivos persistentes",
        "## Loop manual ejecutado",
        "## Validación realizada",
        "## Sesion compartida",
        "## Iteraciones realizadas",
    ):
        require_heading(text, heading, path=str(REPORT_PATH))

    entorno = require_section(text, "Entorno de prueba").lower()
    if not any(token in entorno for token in ("opencode", "actividad-08", "preflight", "/models", "free-pool")):
        fail(f"{REPORT_PATH} should explain the OpenCode environment and the activity context")

    comando = require_section(text, "Comando creado").lower()
    if not any(token in comando for token in (".opencode/commands/ralph.md", "ralph", "custom command")):
        fail(f"{REPORT_PATH} should reference the created command")

    diferencia = require_section(text, "Diferencia entre command y skill").lower()
    if not any(token in diferencia for token in ("skill", ".opencode/skills/ralph/SKILL.md", "command")):
        fail(f"{REPORT_PATH} should explain the difference between command and skill")

    persistentes = require_section(text, "Archivos persistentes").lower()
    for token in (
        "entregas/ralph/ralph-goal.md",
        "entregas/ralph/ralph-plan.md",
        "entregas/ralph/ralph-status.md",
        "modelo-er.md",
    ):
        if token not in persistentes:
            fail(f"{REPORT_PATH} should mention {token}")

    loop_manual = require_section(text, "Loop manual ejecutado").lower()
    for token in ("vuelta 1", "vuelta 2", "goal_done", "blocked", "next_checkpoint"):
        if token not in loop_manual:
            fail(f"{REPORT_PATH} should describe the manual loop using {token!r}")

    validacion = require_section(text, "Validación realizada").lower()
    if not any(token in validacion for token in ("git diff", "preflight", "validacion", "validación")):
        fail(f"{REPORT_PATH} should describe how the result was validated")

    iteraciones = require_section(text, "Iteraciones realizadas")
    list_items = [
        line.strip()
        for line in iteraciones.splitlines()
        if line.strip().startswith(("-", "*")) or re.match(r"^\d+\.", line.strip())
    ]
    if len(list_items) < 2:
        fail(f"{REPORT_PATH} should summarize at least two concrete iterations")
    if "modelo-er.md" not in iteraciones.lower():
        fail(f"{REPORT_PATH} should mention the recommended first iteration target")

    sesion = require_section(text, "Sesión compartida")
    if not re.search(r"https?://", sesion):
        fail(f"{REPORT_PATH} should include a shared session link")


def main() -> None:
    require_command_file()
    require_goal_file()
    require_plan_file()
    require_status_file()
    require_activity_report()


if __name__ == "__main__":
    main()
