# Actividad 8 - Mini Ralph Loop manual con `/ralph`

## Objetivo

En esta actividad vas a:

1. seguir usando OpenCode sobre el repositorio provisto por los docentes;
2. crear un custom command manual llamado `/ralph`;
3. usar archivos persistentes para guardar objetivo, plan y estado;
4. ejecutar dos vueltas cortas de trabajo sobre un mismo objetivo;
5. mejorar una brecha pequeña en un artefacto existente;
6. practicar la diferencia entre un command invocado manualmente y un skill cargado por OpenCode;
7. dejar evidencia de uso real.

## Qué vas a hacer, en concreto

En actividades anteriores creaste skills dentro de `.opencode/skills/`.

En esta actividad no vas a crear otro skill.

Vas a crear un comando manual de OpenCode llamado `/ralph`.

Ese comando va a simular una vuelta simple del Ralph Loop:

1. lee un objetivo;
2. lee un plan;
3. lee el estado anterior;
4. mira el estado actual del repositorio;
5. elige un solo checkpoint pequeño;
6. hace una mejora chica;
7. valida el resultado;
8. actualiza el estado;
9. se detiene.

Si querés seguir, volvés a ejecutar `/ralph`.

Eso es el loop manual.

No vamos a pedir un loop automático, un daemon, un script en background ni una automatización desatendida.

## Qué recibís y qué tenés que crear

| Tipo               | Archivo                             | Quién lo crea            | Para qué sirve                                |
| ------------------ | ----------------------------------- | ------------------------ | --------------------------------------------- |
| Enunciado          | `actividades/08-comando-ralph.md`   | docentes                 | Guía de la actividad                          |
| Preflight          | `scripts/preflight-actividad-08.sh` | docentes                 | Valida estructura mínima                      |
| Comando            | `.opencode/commands/ralph.md`       | estudiante               | Define el comando `/ralph`                    |
| Objetivo           | `entregas/ralph/ralph-goal.md`      | estudiante               | Dice qué se quiere lograr                     |
| Plan               | `entregas/ralph/ralph-plan.md`      | estudiante               | Divide el trabajo en checkpoints              |
| Estado             | `entregas/ralph/ralph-status.md`    | estudiante               | Registra qué pasó en cada vuelta              |
| Evidencia          | `entregas/actividad-08.md`          | estudiante               | Explica cómo se probó                         |
| Artefacto objetivo | `entregas/modelo-er/modelo-er.md`   | estudiante, ya existente | Archivo recomendado para mejorar con `/ralph` |

## Qué no tenés que hacer

* No crees `.opencode/skills/ralph/SKILL.md`.
* No modifiques `opencode.json`.
* No armes un script que ejecute OpenCode solo.
* No intentes rehacer todo el modelo ER.
* No uses `/ralph` para trabajar sobre varios objetivos a la vez.
* No trabajes directamente sobre `main`.
* No uses push como mecanismo de prueba del pipeline.

## Antes de empezar

* No modifiques `AGENTS.md`, `opencode.json`, `actividades/` ni `.github/`.
* Trabajá en `.opencode/commands/` y `entregas/`.
* Si necesitás insumos propios para iterar, guardalos en:

```text
entregas/insumos/actividad-08/
```

* Esta actividad no pide crear un skill. El entregable correcto es un custom command.
* No cambies `opencode.json` para registrar el command: el archivo Markdown alcanza.
* Para la primera prueba obligatoria, usá `entregas/modelo-er/modelo-er.md` como objetivo de `/ralph`.
* La actividad vive por completo dentro del repo `actividades`.
* No hagas referencias a otros repositorios ni a consignas externas.

## Entrega y operatoria mínima del repo

* Trabajá en una rama llamada `actividad-08`.
* Abrí un pull request `actividad-08 -> main` con título `actividad-08`.
* No trabajes directamente sobre `main`.
* Cuando termines, mergeá tu propio PR `actividad-08` a `main`.
* No cierres el pull request `Feedback`; ese PR queda abierto durante toda la cursada.
* Fecha límite: lunes 1 de junio de 2026 a las 12:00 ART.
* Para esta actividad, la entrega válida es el contenido que quede mergeado en `main` a través del PR `actividad-08`.
* Se toma como válida la fecha y hora del último push recibido por GitHub para el último commit que luego quede mergeado en `main` a través del PR `actividad-08`.
* Antes de hacer push, ejecutá:

```bash
./scripts/preflight-actividad-08.sh
```

* Si los docentes anuncian por Slack una actualización mergeada en `main`, traé esos cambios desde `main` a tu rama `actividad-08` antes de seguir trabajando.

## Referencias

* OpenCode docs: [https://opencode.ai/docs/](https://opencode.ai/docs/)
* OpenCode commands: [https://opencode.ai/docs/commands/](https://opencode.ai/docs/commands/)
* OpenCode skills: [https://opencode.ai/docs/skills](https://opencode.ai/docs/skills)
* OpenCode TUI commands: [https://opencode.ai/docs/tui/](https://opencode.ai/docs/tui/)
* OpenCode models: [https://opencode.ai/docs/models/](https://opencode.ai/docs/models/)

## Parte A - Preparación y uso de OpenCode

1. Desde la raíz de este repositorio, ejecutá:

```bash
opencode
```

2. Apenas abre la TUI, ejecutá `/models` y confirmá que el modelo activo sea `litellm/free-pool`.
3. Si vas a iterar con un proveedor gratuito, ejecutá `/connect`, agregá las credenciales del proveedor elegido y luego usá `/models` para seleccionar el modelo con el que vas a trabajar.
4. Durante el desarrollo, alterná entre modelos usando `/models`. No modifiques `opencode.json` para hacer ese cambio.
5. Cuando el command, los archivos persistentes y la evidencia ya estén razonablemente estables, ejecutá `/models` otra vez y volvé a seleccionar `litellm/free-pool`.
6. Recién después de volver a `litellm/free-pool`, hacé la validación final y generá la sesión compartida que vas a entregar como evidencia.

## Parte B - Crear los archivos persistentes

Antes de crear el comando, prepará los archivos que el comando va a leer y actualizar.

Los ejemplos de esta sección son puntos de partida. En la entrega final no alcanza con copiar las plantillas: los archivos deben reflejar el objetivo elegido, las vueltas ejecutadas y al menos una mejora real sobre el artefacto objetivo.

Creá:

```text
entregas/ralph/ralph-goal.md
entregas/ralph/ralph-plan.md
entregas/ralph/ralph-status.md
```

Estos archivos son la memoria durable del loop. El comando no debería depender sólo de lo que quedó escrito en el chat.

### `entregas/ralph/ralph-goal.md`

Este archivo define el objetivo vivo.

Para esta actividad, usá como primer objetivo obligatorio mejorar una brecha pequeña en:

```text
entregas/modelo-er/modelo-er.md
```

La brecha puede ser una sola de estas:

* una entidad importante sin trazabilidad clara;
* una relación sin cardinalidad clara;
* un atributo sin tipo de dato;
* una duda que debería estar registrada en `## Dudas abiertas`.

No intentes rehacer todo el modelo ER.

Contenido mínimo sugerido:

```md
# Ralph Goal

## Objetivo

Mejorar una brecha pequeña en `entregas/modelo-er/modelo-er.md`.

## Fuente de verdad

- `entregas/modelo-er/modelo-er.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/backlog/historias-usuario.md`
- `actividades/insumos/requisitos-biblioteca.md`

## Terminado significa

- La mejora queda reflejada en el modelo ER.
- La decisión tiene trazabilidad o queda registrada como duda.
- No se modifican archivos fuera del alcance.

## Límites

Sólo modificar:

- `entregas/modelo-er/modelo-er.md`
- `entregas/ralph/ralph-status.md`

## Validación

- Revisar `git diff`.
- Ejecutar `./scripts/preflight-actividad-08.sh`.

## Condición de detención

- Usar `GOAL_DONE` si el objetivo ya está cumplido.
- Usar `BLOCKED` si falta información y no conviene inventarla.
- Usar `NEXT_CHECKPOINT` si queda otro paso pequeño para una próxima vuelta.
```

Podés adaptar el contenido, pero el archivo final debe dejar claro objetivo, fuente de verdad, criterios de terminado, límites, validación y condición de detención.

### `entregas/ralph/ralph-plan.md`

Este archivo define la secuencia de trabajo.

Contenido mínimo sugerido:

```md
# Ralph Plan

- [ ] Leer el objetivo y el estado actual.
- [ ] Detectar una sola brecha chica.
- [ ] Aplicar una mejora mínima.
- [ ] Validar el cambio.
- [ ] Actualizar `ralph-status.md`.
- [ ] Decidir si queda `GOAL_DONE`, `BLOCKED` o `NEXT_CHECKPOINT`.
```

El plan debe ser chico. El objetivo no es planificar una migración grande, sino guiar una vuelta controlada.

### `entregas/ralph/ralph-status.md`

Este archivo registra qué pasó en cada vuelta.

Contenido inicial sugerido:

```md
# Ralph Status

## Vuelta 1

- Estado: en curso
- Checkpoint trabajado:
- Archivos modificados:
- Validación:
- Resultado:
- Próximo paso:
```

Después de ejecutar `/ralph`, este archivo debe tener contenido real. No alcanza con dejar la plantilla vacía.

La primera vuelta de `/ralph` debe modificar `ralph-status.md` y, salvo que marque `BLOCKED`, también debe aplicar una mejora mínima sobre el artefacto objetivo.

## Parte C - Crear el custom command `/ralph`

Creá el custom command exactamente en:

```text
.opencode/commands/ralph.md
```

El archivo Markdown define un command de OpenCode. A diferencia de un skill, no se carga como instrucción reusable del agente: se invoca manualmente con `/ralph`.

El command debe hacer una sola vuelta del loop por invocación.

### Requisitos mínimos del command

* Debe empezar con frontmatter YAML válido.
* `description` debe explicar qué hace el command y cuándo conviene usarlo.
* Debe usar `$ARGUMENTS`.
* Debe leer `@entregas/ralph/ralph-goal.md`.
* Debe leer `@entregas/ralph/ralph-plan.md`.
* Debe leer `@entregas/ralph/ralph-status.md`.
* Debe usar shell output con `git status --short`.
* Debe dejar claro que trabaja un solo checkpoint por invocación.
* Debe dejar claro que actualiza `entregas/ralph/ralph-status.md`.
* Debe dejar claro que `GOAL_DONE`, `BLOCKED` y `NEXT_CHECKPOINT` son salidas esperadas.
* No debe crear `.opencode/skills/ralph/SKILL.md`.
* No debe registrar nada en `opencode.json`.

### Esqueleto orientativo

Tu archivo `.opencode/commands/ralph.md` puede empezar así:

```md
---
description: Ejecuta una vuelta manual del Ralph Loop usando objetivo, plan y estado persistente
---

Leé antes de actuar:

- @entregas/ralph/ralph-goal.md
- @entregas/ralph/ralph-plan.md
- @entregas/ralph/ralph-status.md

Estado actual del repo:

!`git status --short`

Instrucción adicional del usuario:

$ARGUMENTS

Hacé una sola vuelta del loop:

1. Identificá el próximo checkpoint.
2. Modificá sólo archivos permitidos por el goal.
3. Validá el resultado.
4. Actualizá `entregas/ralph/ralph-status.md`.
5. Terminá indicando una de estas salidas:
   - `GOAL_DONE`
   - `BLOCKED`
   - `NEXT_CHECKPOINT`
```

Este esqueleto es orientativo. Podés mejorarlo, pero no reemplazarlo por un prompt genérico.

## Parte D - Ejecutar el loop manual

Una vuelta del loop es una ejecución de `/ralph`.

Para esta actividad, ejecutá al menos dos vueltas.

### Vuelta 1

Desde OpenCode, ejecutá:

```text
/ralph revisar el modelo ER y mejorar una brecha pequeña
```

Después de la vuelta 1:

1. revisá el diff;
2. verificá que `entregas/ralph/ralph-status.md` haya sido actualizado;
3. verificá que, salvo bloqueo explícito, también haya cambiado el artefacto objetivo;
4. verificá que no se hayan modificado archivos fuera de los límites del goal.

### Vuelta 2

Ejecutá otra vez:

```text
/ralph continuar desde el status actual
```

En esta segunda vuelta, el command debe leer el estado anterior y decidir una de estas opciones:

* hacer otro checkpoint pequeño;
* marcar `GOAL_DONE` si el objetivo ya está cumplido;
* marcar `BLOCKED` si falta información;
* dejar `NEXT_CHECKPOINT` si corresponde seguir con otra vuelta.

La segunda vuelta no debería ignorar lo que quedó escrito en `ralph-status.md`.

## Parte E - Reutilizar `/ralph` con otro artefacto

El command `/ralph` debe ser reusable.

Para usarlo sobre otro artefacto no crees otro command y no crees otro skill.

Cambiá el contenido de estos archivos:

```text
entregas/ralph/ralph-goal.md
entregas/ralph/ralph-plan.md
entregas/ralph/ralph-status.md
```

El command sigue siendo el mismo:

```text
.opencode/commands/ralph.md
```

La idea es separar el motor de la carga de trabajo:

* `/ralph` es el motor del loop manual;
* `ralph-goal.md` define qué se quiere lograr;
* `ralph-plan.md` define cómo avanzar en checkpoints pequeños;
* `ralph-status.md` registra qué pasó y qué queda pendiente.

### Ejemplo: revisar un archivo `.feature`

Supongamos que querés revisar:

```text
entregas/features/HU-01.feature
```

En ese caso, el objetivo podría ser:

```md
# Ralph Goal

## Objetivo

Revisar y mejorar una brecha pequeña en `entregas/features/HU-01.feature`.

## Fuente de verdad

- `entregas/features/HU-01.feature`
- `entregas/backlog/historias-usuario.md`
- `actividades/insumos/requisitos-biblioteca.md`

## Terminado significa

- El archivo `.feature` sigue representando una sola historia.
- La `Característica` está alineada con la historia fuente.
- Cada escenario tiene comportamiento observable.
- Los pasos usan lenguaje de negocio, no detalles de UI ni implementación.
- No hay placeholders ni texto genérico.
- Si se modifica un escenario, la intención queda más clara que antes.

## Límites

Sólo modificar:

- `entregas/features/HU-01.feature`
- `entregas/ralph/ralph-status.md`

No modificar backlog, modelo de dominio, arquitectura ni código.

## Validación

- Revisar `git diff`.
- Verificar que el `.feature` mantenga `# language: es`.
- Verificar que tenga una única `Característica:`.
- Verificar que tenga entre 1 y 3 escenarios.
- Verificar que los escenarios usen `Dado`, `Cuando`, `Entonces`.
- Verificar que no haya placeholders.
- Ejecutar `./scripts/preflight-actividad-08.sh`.

## Condición de detención

- Usar `GOAL_DONE` si el feature ya está claro y consistente.
- Usar `BLOCKED` si falta evidencia para corregir sin inventar.
- Usar `NEXT_CHECKPOINT` si queda otra mejora chica para una próxima vuelta.
```

El plan podría ser:

```md
# Ralph Plan

- [ ] Leer el `.feature` y la historia asociada en el backlog.
- [ ] Detectar una sola brecha chica.
- [ ] Clasificar la brecha: claridad, trazabilidad, Gherkin, alcance o lenguaje.
- [ ] Aplicar una mejora mínima.
- [ ] Validar que no se mezclen varias historias.
- [ ] Actualizar `ralph-status.md`.
- [ ] Decidir si queda `GOAL_DONE`, `BLOCKED` o `NEXT_CHECKPOINT`.
```

El status podría registrar la vuelta así:

```md
# Ralph Status

## Vuelta 1

- Estado: en curso
- Artefacto revisado: `entregas/features/HU-01.feature`
- Checkpoint trabajado: mejorar claridad del escenario happy path
- Archivos modificados:
  - `entregas/features/HU-01.feature`
  - `entregas/ralph/ralph-status.md`
- Validación:
  - se revisó `git diff`
  - se verificó que el feature conserva una sola característica
  - se verificó que no se agregaron placeholders
- Resultado: NEXT_CHECKPOINT
- Próximo paso: revisar si el segundo escenario duplica el primero
```

El uso en OpenCode sería:

```text
/ralph revisar el feature HU-01 y mejorar una brecha chica en los escenarios Gherkin
```

Y después:

```text
/ralph continuar desde el status actual
```

Esto muestra que `/ralph` no está atado al modelo ER. Lo reusable es el loop manual: objetivo, plan, estado, una mejora chica, validación y próxima vuelta.

## Parte F - Evidencia

Creá el archivo:

```text
entregas/actividad-08.md
```

Debe incluir, como mínimo, estas secciones:

* `## Entorno de prueba`
* `## Comando creado`
* `## Diferencia entre command y skill`
* `## Archivos persistentes`
* `## Loop manual ejecutado`
* `## Validación realizada`
* `## Sesión compartida`
* `## Iteraciones realizadas`

Contenido esperado:

* versión de OpenCode usada;
* proveedor y modelo usados para iterar durante el desarrollo;
* breve aclaración de cuándo y con qué selección de `/models` usaste el LLM provisto por los docentes para validar la versión final;
* link a una sesión compartida;
* breve descripción de cómo probaste el command;
* breve descripción de por qué esto es un command y no un skill;
* breve descripción de qué archivos persistentes creaste y qué guarda cada uno;
* breve descripción de qué brecha chica elegiste mejorar en `entregas/modelo-er/modelo-er.md`;
* breve descripción de qué pasó en la vuelta 1;
* breve descripción de qué pasó en la vuelta 2;
* breve descripción de qué mejora real quedó aplicada sobre el artefacto objetivo, o por qué quedó `BLOCKED`;
* resultado de la validación;
* si agregaste insumos propios, breve descripción de qué agregaste y por qué quedaron en `entregas/insumos/actividad-08/`.

## Buenas prácticas esperadas

Además de funcionar, el command y los archivos persistentes deben mostrar buenas prácticas básicas:

* nombre claro y consistente con la carpeta;
* `description` específica, con disparadores de uso;
* instrucciones concretas, no ambiguas;
* salida esperada explicitada;
* un solo recorte por invocación;
* trazabilidad visible entre goal, plan, status, command y evidencia;
* diferencia explícita entre command y skill;
* foco en reuso: el command debe servir más de una vez, no sólo para este caso puntual;
* uso real del status para continuar una segunda vuelta;
* al menos una modificación real sobre el artefacto objetivo, salvo bloqueo justificado.

## Entrega final

Al terminar, tu repositorio debe incluir como mínimo:

* `.opencode/commands/ralph.md`
* `entregas/ralph/ralph-goal.md`
* `entregas/ralph/ralph-plan.md`
* `entregas/ralph/ralph-status.md`
* `entregas/actividad-08.md`

No debe incluir:

* `.opencode/skills/ralph/SKILL.md`

## Revisión cualitativa

La devolución docente será cualitativa:

* `Mejorable`
* `Bueno`
* `Muy bueno`

La revisión va a considerar:

* completitud de la entrega;
* claridad y reuso del command;
* calidad de los archivos persistentes;
* trazabilidad visible entre command, objetivo, plan, status y evidencia;
* consistencia entre lo que el command promete y lo que realmente hace;
* utilidad real de las dos vueltas del loop manual;
* capacidad de explicar por qué `/ralph` es un command y no un skill.

