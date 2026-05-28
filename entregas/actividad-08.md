# Actividad 08 - Evidencia.

## Entorno de prueba

- Sistema operativo: macOS 26.3.1
- Version de OpenCode: 1.15.5
- Editor/IDE usado: VSCode 1.105.1
- Branch utilizada: `actividad-08`
- Proveedor y modelo usados para iterar: litellm/free-pool
- Modelo usado para validación final: `litellm/free-pool`, seleccionado vía `/models` antes del push final

## Comando creado

- Archivo: `.opencode/commands/ralph.md`
- El comando lee tres archivos persistentes (`ralph-goal.md`, `ralph-plan.md`, `ralph-status.md`) y ejecuta una sola vuelta del loop: elige un checkpoint chico, aplica una mejora mínima sobre el artefacto objetivo, valida con `git diff` y se detiene indicando `GOAL_DONE`, `BLOCKED` o `NEXT_CHECKPOINT`.
- Se probó ejecutando `/ralph revisar el feature HU-03 y mejorar una brecha chica en los escenarios Gherkin` y luego `/ralph continuar desde el status actual`, verificando que cada invocación agregara exactamente una sección `## Vuelta N` al status.

## Diferencia entre command y skill

Un **skill** es cargado automáticamente por OpenCode al iniciar la sesión y actúa como contexto de fondo para todas las interacciones. Un **command** se invoca manualmente con `/nombre` y ejecuta una acción concreta en ese momento puntual.

`/ralph` es un command porque depende de archivos de estado que cambian entre vueltas, requiere que el usuario decida cuándo ejecutarlo y produce un cambio controlado sobre un artefacto específico. Cargarlo como skill no tendría sentido: no es contexto permanente, es una acción con inicio y fin definidos.

## Archivos persistentes

- `entregas/ralph/ralph-goal.md`: define qué se quiere mejorar, las fuentes de verdad, los límites de modificación y la condición de terminado.
- `entregas/ralph/ralph-plan.md`: divide el trabajo en checkpoints pequeños y secuenciales que el command recorre de a uno por vuelta.
- `entregas/ralph/ralph-status.md`: registra qué pasó en cada vuelta — checkpoint trabajado, archivos modificados, validación realizada, resultado y próximo paso. Permite continuar en una vuelta posterior sin depender del historial del chat.
- Artefacto objetivo usado en la primera iteración: `entregas/modelo-er/modelo-er.md`.
- Artefacto objetivo usado en la segunda iteración: `entregas/features/HU-03.feature`.
## Loop manual ejecutado

### Sobre `entregas/modelo-er/modelo-er.md`

- Vuelta 1: el comando detectó que el atributo `estado` del Turno tenía tipo `string` sin valores definidos. Mejoró la brecha cambiándolo a `enum('PENDIENTE','CONFIRMADO','CANCELADO')` con trazabilidad a HU-01. Resultado: `NEXT_CHECKPOINT`.

- Vuelta 2: el comando verificó que no quedaban dudas abiertas críticas. La duda sobre `duracion` se mantuvo abierta correctamente por falta de evidencia en las fuentes. Resultado: `GOAL_DONE`.

### Sobre `entregas/features/HU-03.feature` 

- Vuelta 1: el comando detectó que el feature solo tenía el escenario de confirmación, pero la historia describe también el caso de rechazo. Agregó el escenario "Rechazar turno no disponible" con pasos Dado/Cuando/Entonces en lenguaje de negocio. Resultado: `NEXT_CHECKPOINT`.

- Vuelta 2: el comando verificó que el feature conserva `# language: es`, tiene una única `Característica:`, todos los escenarios usan lenguaje observable y no hay placeholders. No encontró brechas adicionales y no modificó el artefacto. Resultado: `GOAL_DONE`.

- Si durante una vuelta no hay evidencia suficiente para avanzar, el comando cierra con `BLOCKED` y registra el motivo en `ralph-status.md` sin modificar el artefacto.

## Sesión compartida

- Link a la sesión compartida utilizada para probar el comando con modelo-er: [https://opncd.ai/share/j0PazjBW]
- Link a la sesión compartida utilizada para probar el comando con HU-03: [https://opncd.ai/share/LbVD0o5I]

## Iteraciones realizadas

- 2 vueltas sobre `entregas/modelo-er/modelo-er.md`: brecha detectada y resuelta en el tipo de dato del atributo `estado`.
- 2 vueltas sobre `entregas/features/HU-03.feature`: brecha detectada (escenario de rechazo faltante) y resuelta agregando el escenario correspondiente.
- No se agregaron insumos propios en `entregas/insumos/actividad-08/`.

## Validación realizada

- Se ejecutó `git diff` después de cada vuelta y se verificó que solo se modificaron los archivos dentro del alcance del goal.
- Se ejecutó `./scripts/preflight-actividad-08.sh` con resultado exitoso: todos los checks en OK y `Preflight de actividad-08: OK`.