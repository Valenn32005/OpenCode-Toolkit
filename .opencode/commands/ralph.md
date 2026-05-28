---
description: Ejecuta una vuelta manual del Ralph Loop usando objetivo, plan y estado persistente. Útil para aplicar una mejora pequeña y controlada sobre un artefacto existente, dejando trazabilidad entre vueltas.
---

Leé antes de actuar y usá estos archivos como memoria persistente del loop:
- @entregas/ralph/ralph-goal.md
- @entregas/ralph/ralph-plan.md
- @entregas/ralph/ralph-status.md

Estado actual del repositorio (antes de trabajar):
!`git status --short`

Instrucción adicional del usuario para esta vuelta:
$ARGUMENTS

Ejecutá **una sola vuelta** del Ralph Loop.  
No intentes resolver todo el objetivo en una sola ejecución.

### Antes de empezar

- Si `ralph-status.md` no contiene ninguna línea que empiece con `## Vuelta`, esta es la Vuelta 1.
- **No inventes información.** Si una fuente no dice algo explícitamente, registralo como duda abierta, no como decisión.
- **No resuelvas dudas abiertas inventando valores.** Solo resolvé una duda si la fuente de verdad lo confirma explícitamente.
- Si no encontrás una brecha concreta respaldada por las fuentes, terminá con `BLOCKED`.

### Reglas obligatorias

- Trabajá **un solo checkpoint pequeño** por invocación.
- Modificá **únicamente** los archivos permitidos por el goal.
- **Siempre** actualizá `entregas/ralph/ralph-status.md`.
- **No dejes campos vacíos** en el status.
- **No inventes hechos.** Si el dato no está en las fuentes de verdad listadas en el goal, no lo afirmes.
- **No acumules mejoras en un mismo paso.** Una mejora por vuelta significa un solo cambio atómico.
- El status debe permitir continuar en una vuelta posterior.
- No crees skills ni registres nada en `opencode.json`.

### Pasos a seguir (en orden)

1. Leé el objetivo, el plan y el estado actual.
2. Identificá el **próximo checkpoint pequeño** pendiente:
   - Si el status tiene `NEXT_CHECKPOINT`, buscá una brecha concreta en el artefacto respaldada por las fuentes.
   - Si no encontrás una brecha nueva respaldada, **no modifiques el artefacto**. Actualizá solo el status y cerrá con `GOAL_DONE`.
   - Si el status ya tiene `GOAL_DONE`, no hagas nada más.
3. Aplicá una **mejora mínima y concreta** sobre el artefacto objetivo.
4. Validá el resultado:
   - revisá `git diff`
   - verificá que no se hayan tocado archivos fuera de alcance
5. Actualizá `entregas/ralph/ralph-status.md`:
   - Leé el archivo actual y contá cuántas secciones `## Vuelta N` ya existen. Sea ese número N.
   - **Agregá exactamente una sola sección `## Vuelta N+1`** al final del archivo. Nunca agregues dos vueltas en una misma ejecución. Nunca sobreescribas vueltas anteriores.
   - Completá todos los campos sin excepción usando exactamente estos nombres de campo, en este orden:
     - Estado:
     - Checkpoint trabajado:
     - Archivos modificados:
     - Validación:
     - Resultado:
     - Próximo paso:
6. Cerrá la ejecución indicando **una sola** de estas salidas finales:
   - `GOAL_DONE` → el objetivo quedó cumplido
   - `BLOCKED` → falta información y no conviene inventar
   - `NEXT_CHECKPOINT` → queda otro paso pequeño para una próxima vuelta

Detenete inmediatamente después de indicar la salida.  
Para continuar, el usuario deberá volver a ejecutar `/ralph`.