# Ralph Goal

## Objetivo

Revisar y mejorar una brecha pequeña en `entregas/features/HU-03.feature`.

## Fuente de verdad

- `entregas/features/HU-03.feature`
- `entregas/backlog/historias-usuario.md`
- `actividades/insumos/requisitos-biblioteca.md`

## Terminado significa

- El archivo `.feature` sigue representando una sola historia.
- Cada escenario tiene comportamiento observable y lenguaje de negocio.
- No hay placeholders ni texto genérico.
- Si se modifica un escenario, la intención queda más clara que antes.

## Límites

Sólo modificar:

- `entregas/features/HU-03.feature`
- `entregas/ralph/ralph-status.md`

## Validación

- Revisar `git diff`.
- Verificar que el feature conserva `# language: es`.
- Verificar que tiene una única `Característica:`.
- Ejecutar `./scripts/preflight-actividad-08.sh`.

## Condición de detención

- Usar `GOAL_DONE` si el feature ya está claro y consistente.
- Usar `BLOCKED` si falta evidencia para corregir sin inventar.
- Usar `NEXT_CHECKPOINT` si queda otra mejora chica para una próxima vuelta.