# FIUBA IS1 2026 1C - Actividades

Repositorio base para la assignment individual `actividades` de GitHub Classroom.

Cada estudiante trabaja durante toda la cursada sobre su propio repositorio derivado de este repositorio base. Los docentes publican enunciados y actualizaciones desde este repositorio base; los estudiantes entregan evidencia y construyen skills reutilizables sobre su copia.

## Estructura

- `AGENTS.md`: instrucciones fijas de los docentes para trabajar en este repositorio.
- `opencode.json`: configuracion común de OpenCode para el curso.
- `.litellm-api-key.example`: plantilla local para configurar la API key personal de LiteLLM para cada estudiante.
- `actividades/`: enunciados y material publicado por los docentes.
- `entregas/`: evidencia entregada por cada estudiante.
- `.opencode/skills/`: skills creados por cada estudiante para reutilizar en otras actividades.
- `scripts/preflight-actividad-*.sh`: validaciones locales recomendadas antes de hacer push según la actividad.
- `.github/workflows/`: validaciones automaticas del repositorio.

## Regla de trabajo

Los docentes controlan el contenido de `AGENTS.md`, `opencode.json`, `actividades/` y `.github/`.

Cada estudiante trabaja principalmente en `entregas/` y `.opencode/skills/`.
Cuando una actividad pida un custom command de OpenCode, el entregable va en `.opencode/commands/` y no en `.opencode/skills/`.

## Convencion general

- No ejecutar el comando `/init`: este repositorio ya viene inicializado.
- Copia `.litellm-api-key.example` a `.litellm-api-key` y pega ahi tu API key personal de LiteLLM que se envió por correo electrónico.
- No subas `.litellm-api-key` al repositorio.
- Cada actividad publicada en `actividades/` define su evidencia esperada en `entregas/`.
- Los skills de cada estudiante deben vivir en `.opencode/skills/<nombre-del-skill>/SKILL.md`.
- Antes de hacer push, ejecuta el script de preflight que indique la actividad.

## Feedback

GitHub Classroom crea un pull request especial titulado `Feedback` para que los docentes dejen comentarios sobre el trabajo y las entregas.

Ese pull request no debe cerrarse. En repositorios recien creados suele aparecer como `#1`, pero la referencia estable es el titulo del PR: `Feedback`.

## Actualizaciones de los docentes

Cuando los docentes publiquen una actualizacion tecnica, de enunciado o una nueva actividad, el cambio entrara primero en `main`.

La operatoria esperada es:

- los docentes abren y mergean el PR docente de actualizacion hacia `main`;
- luego anuncian por Slack que hay cambios nuevos disponibles;
- cada estudiante debe traer esos cambios desde `main` a su rama de trabajo antes de continuar.

Los docentes no van a empujar cambios directamente sobre la rama de trabajo del estudiante.
