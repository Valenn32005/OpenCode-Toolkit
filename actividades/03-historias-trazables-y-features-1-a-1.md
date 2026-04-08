# Actividad 3 - Historias trazables y features 1:1

## Objetivo

En esta actividad vas a:

1. seguir usando OpenCode sobre el repositorio provisto por los docentes;
2. crear un skill reutilizable orientado a backlog y features;
3. transformar evidencia de descubrimiento en historias de usuario trazables;
4. priorizar historias con un criterio explícito y revisar su calidad con INVEST;
5. bajar historias priorizadas a archivos `.feature` 1:1 en Gherkin;
6. dejar evidencia de uso real e iteraciones.

## Antes de empezar

- Si ya hiciste las actividades 1 y 2, no hace falta reinstalar OpenCode.
- No modifiques `AGENTS.md`, `opencode.json`, `actividades/` ni `.github/`.
- Trabaja solamente en `.opencode/skills/` y `entregas/`.
- Si agregás insumos propios para iterar, guardalos en:

  ```text
  entregas/insumos/actividad-03/
  ```

- No agregues insumos propios dentro de `actividades/`.
- Esta actividad sigue usando el LLM provisto por los docentes para la validación final.
- Para iterar durante el desarrollo, podés usar un proveedor gratuito con `/connect` y alternar modelos con `/models`.
- Volvé a `litellm/free-pool` antes de generar la sesión compartida y la evidencia final.

## Entrega y operatoria mínima del repo

- Trabaja en una rama llamada `actividad-03`.
- Abrí un pull request `actividad-03 -> main` con título `actividad-03`.
- No trabajes directamente sobre `main`.
- Cuando termines, mergea tu propio PR `actividad-03` a `main`.
- No cierres el pull request `Feedback`; ese PR queda abierto durante toda la cursada.
- Fecha límite: lunes 13 de abril de 2026 a las 12:00 ART.
- Para esta actividad, la entrega válida es el contenido que quede mergeado en `main` a través del PR `actividad-03`.
- Se toma como válida la fecha y hora del último push recibido por GitHub para el último commit que luego quede mergeado en `main` a través del PR `actividad-03`.
- Antes de hacer push, ejecuta `./scripts/preflight-actividad-03.sh`.
- No uses push como mecanismo de prueba del pipeline.
- Si los docentes anuncian por Slack una actualización mergeada en `main`, trae esos cambios desde `main` a tu rama `actividad-03` antes de seguir trabajando. Esto aplica tanto a correcciones como a nuevas actividades.

## Referencias

- OpenCode docs: [https://opencode.ai/docs/](https://opencode.ai/docs/)
- OpenCode TUI commands: [https://opencode.ai/docs/tui/](https://opencode.ai/docs/tui/)
- OpenCode models: [https://opencode.ai/docs/models/](https://opencode.ai/docs/models/)
- OpenCode providers: [https://opencode.ai/docs/providers/](https://opencode.ai/docs/providers/)
- OpenCode skills: [https://opencode.ai/docs/skills](https://opencode.ai/docs/skills)
- Bill Wake, INVEST in Good Stories: [https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/](https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/)
- Cucumber reference: [https://cucumber.io/docs/gherkin/reference/](https://cucumber.io/docs/gherkin/reference/)

## Parte A - Preparación y uso de OpenCode

1. Desde la raíz de este repositorio, ejecuta:

   ```bash
   opencode
   ```

2. Apenas abre la TUI, ejecuta `/models` y confirma que el modelo activo sea `litellm/free-pool`.
3. Si vas a iterar con un proveedor gratuito, ejecuta `/connect`, agrega las credenciales del proveedor elegido y luego usa `/models` para seleccionar el modelo con el que vas a trabajar.
4. Durante el desarrollo, alterná entre modelos usando `/models`. No modifiques `opencode.json` para hacer ese cambio.
5. Cuando el skill y los outputs ya estén razonablemente estables, ejecuta `/models` otra vez y volvé a seleccionar `litellm/free-pool`.
6. Recién después de volver a `litellm/free-pool`, hacé la validación final y generá la sesión compartida que vas a entregar como evidencia.

## Parte B - Skill `derivar-historias-y-features`

Crea el skill exactamente en:

```text
.opencode/skills/derivar-historias-y-features/SKILL.md
```

El skill debe ayudar a tomar evidencia de descubrimiento y requisitos, convertirla en historias de usuario con trazabilidad visible y producir archivos `.feature` 1:1 para las historias priorizadas.

Usá como base estos insumos del caso común:

- `actividades/insumos/requisitos-biblioteca.md`
- `actividades/insumos/caso-turnos-biblioteca.md`
- `actividades/insumos/entrevista-biblioteca-desgrabada.md`
- `actividades/insumos/notas-observacion-biblioteca.md`

Como mínimo, la prueba final del skill debe usar `requisitos-biblioteca.md` y al menos uno de los otros insumos.

### Alcance esperado del skill

El skill debe:

- derivar historias a partir de evidencia explícita, sin inventar necesidades que no aparezcan en el material;
- priorizar entre 2 y 4 historias;
- aplicar INVEST como heurística de control sobre las historias priorizadas;
- producir un backlog principal en Markdown;
- producir un archivo `.feature` por cada historia priorizada;
- dejar trazabilidad visible entre historia, evidencia y feature;
- evitar bajar a decisiones de UI, arquitectura o modelo de dominio detallado, porque eso queda para actividades posteriores.

### Requisitos mínimos del skill

- debe empezar con frontmatter YAML válido;
- `name` debe ser exactamente `derivar-historias-y-features`;
- `description` debe explicar qué hace el skill y cuándo conviene usarlo;
- debe indicar que el backlog principal se guarda en `entregas/backlog/historias-usuario.md`;
- debe indicar que los features se guardan en `entregas/features/HU-01.feature`, `HU-02.feature`, etcétera;
- debe indicar que la salida final incluye:
  - un Markdown principal;
  - varios `.feature`;
  - ningún Markdown adicional obligatorio por historia;
- debe explicar cómo elegir las historias priorizadas y cómo chequear INVEST antes de escribir cada `.feature`;
- debe incluir algún criterio de control para evitar:
  - historias sin evidencia;
  - historias demasiado grandes o mezcladas;
  - features que no correspondan a una historia priorizada;
  - copiar texto crudo de los insumos sin reorganizarlo.

### Contrato mínimo de `entregas/backlog/historias-usuario.md`

El Markdown debe incluir como mínimo estas secciones:

- `## Evidencia usada`
- `## Historias de usuario`
- `## Historias priorizadas`
- `## Trazabilidad`
- `## Dudas abiertas`

Cada sección debe traer una explicación o ejemplo dummy dentro del skill. Por ejemplo:

```md
## Evidencia usada

- `RF-02`: consultar disponibilidad antes de confirmar un turno.
- `RN-01`: no se puede reservar la misma franja dos veces.
- `Entrevista P07`: el mostrador necesita confirmar antes de registrar la reserva.
```

```md
## Historias de usuario

| ID | Historia | Evidencia principal | Épica opcional |
| --- | --- | --- | --- |
| HU-01 | Como estudiante, quiero consultar turnos disponibles para elegir una franja válida. | RF-02, Entrevista P07 | Reserva de turnos |
```

```md
## Historias priorizadas

| ID | Motivo de prioridad | Feature esperado |
| --- | --- | --- |
| HU-01 | destraba el flujo principal de reserva | `entregas/features/HU-01.feature` |
```

```md
## Trazabilidad

| HU | Evidencia | Reglas de negocio | Feature |
| --- | --- | --- | --- |
| HU-01 | RF-02, Entrevista P07 | RN-01 | `HU-01.feature` |
```

Requisitos mínimos adicionales del backlog:

- debe contener al menos 4 historias candidatas;
- cada historia debe incluir ID `HU-*`, texto de historia y referencia visible a evidencia;
- `## Historias priorizadas` debe listar entre 2 y 4 historias;
- cada historia priorizada debe apuntar a un `.feature` existente;
- las épicas son recomendadas pero no obligatorias;
- la trazabilidad puede estar en tabla o en otra estructura equivalente siempre que quede claramente visible.

### Contrato mínimo de los archivos `.feature`

Por cada historia priorizada debe existir un archivo `.feature` 1:1 en `entregas/features/`.

Cada `.feature` debe:

- usar encabezado `# language: es`;
- tener una única `Característica:` alineada con la historia fuente;
- tener entre 1 y 3 `Escenario:`;
- preferir el happy path y, si hay evidencia suficiente, sumar una variante relevante;
- reflejar reglas de negocio visibles en el backlog cuando corresponda;
- evitar `@template` y placeholders literales.

Ejemplo dummy mínimo:

```gherkin
# language: es
Característica: Consultar turnos disponibles
  Como estudiante
  Quiero ver franjas disponibles
  Para elegir un turno válido

  Escenario: Ver turnos habilitados para un día
    Dado que existen turnos disponibles para el martes
    Cuando consulto la agenda de turnos
    Entonces veo solo las franjas habilitadas
```

## Parte C - Evidencia

Crea el archivo:

```text
entregas/actividad-03.md
```

Debe incluir, como mínimo, estas secciones:

- `## Entorno de prueba`
- `## Proveedores usados`
- `## Skill creado`
- `## Sesión compartida`
- `## Iteraciones realizadas`

Contenido esperado:

- versión de OpenCode usada;
- proveedor gratuito y modelo usados para iterar durante el desarrollo;
- breve aclaración de cuándo y con qué selección de `/models` usaste el LLM provisto por los docentes para validar la versión final;
- link a una sesión compartida;
- breve descripción de cómo probaste el skill;
- breve descripción de qué historias priorizaste y por qué;
- si agregaste insumos propios, breve descripción de qué agregaste y por qué quedaron en `entregas/insumos/actividad-03/`.

## Buenas prácticas esperadas

Además de funcionar, el skill debe mostrar buenas prácticas básicas:

- nombre de skill claro y consistente con la carpeta;
- `description` específica, con disparadores de uso;
- instrucciones concretas, no ambiguas;
- salida esperada explicitada;
- trazabilidad visible entre historia, evidencia y feature;
- recorte consciente para no mezclar demasiadas historias en un mismo `.feature`;
- uso explícito de INVEST como heurística de revisión;
- algún ejemplo, checklist o criterio mínimo de calidad;
- foco en reuso: el skill debe servir más de una vez, no solo para este caso puntual.

## Entrega final

Al terminar, tu repositorio debe incluir como mínimo:

- `.opencode/skills/derivar-historias-y-features/SKILL.md`
- `entregas/backlog/historias-usuario.md`
- al menos dos archivos `entregas/features/HU-*.feature`
- `entregas/actividad-03.md`

## Revisión cualitativa

La devolución docente será cualitativa:

- `Mejorable`
- `Bueno`
- `Muy bueno`

La revisión va a considerar:

- completitud de la entrega;
- claridad y reuso del skill;
- calidad de la trazabilidad entre evidencia, historias y features;
- consistencia 1:1 entre historias priorizadas y archivos `.feature`;
- alineación entre la consigna del skill y los outputs realmente generados;
- evidencia de uso real e iteración.
