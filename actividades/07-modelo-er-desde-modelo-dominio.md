# Actividad 7 - Modelo ER desde el modelo de dominio

## Objetivo

En esta actividad vas a:

1. seguir usando OpenCode sobre el repositorio provisto por los docentes;
2. crear un skill reutilizable orientado a derivar un modelo ER;
3. tomar como base el backlog, las features y el modelo de dominio conceptual ya existentes;
4. contrastar ese recorte con evidencia primaria y reglas del caso;
5. producir un modelo entidad-relacion en Mermaid con tipos de dato visibles por columna;
6. dejar evidencia de uso real e iteraciones.

## Antes de empezar

- Si ya hiciste las actividades 1 a 6, no hace falta reinstalar OpenCode.
- No modifiques `AGENTS.md`, `opencode.json`, `actividades/` ni `.github/`.
- Trabaja solamente en `.opencode/skills/` y `entregas/`.
- Si agregas insumos propios para iterar, guardalos en:

  ```text
  entregas/insumos/actividad-07/
  ```

- No agregues insumos propios dentro de `actividades/`.
- Esta actividad sigue usando el LLM provisto por los docentes para la validacion final.
- Para iterar durante el desarrollo, podes usar un proveedor gratuito con `/connect` y alternar modelos con `/models`.
- Volvé a `litellm/free-pool` antes de generar la sesión compartida y la evidencia final.
- El MDD puede traer relaciones con atributos propios; tomalo como insumo del dominio al construir el DER, no como una regla de salida aparte.
- Esta actividad vive por completo dentro del repo `actividades`.
- No hagas referencias a TPI, TPG, ejercicios ni puentes hacia otras consignas o repositorios.

## Entrega y operatoria minima del repo

- Trabaja en una rama llamada `actividad-07`.
- Abri un pull request `actividad-07 -> main` con titulo `actividad-07`.
- No trabajes directamente sobre `main`.
- Cuando termines, mergea tu propio PR `actividad-07` a `main`.
- No cierres el pull request `Feedback`; ese PR queda abierto durante toda la cursada.
- Fecha limite: lunes 25 de mayo de 2026 a las 12:00 ART.
- Para esta actividad, la entrega valida es el contenido que quede mergeado en `main` a traves del PR `actividad-07`.
- Se toma como valida la fecha y hora del ultimo push recibido por GitHub para el ultimo commit que luego quede mergeado en `main` a traves del PR `actividad-07`.
- Antes de hacer push, ejecuta `./scripts/preflight-actividad-07.sh`.
- No uses push como mecanismo de prueba del pipeline.
- Si los docentes anuncian por Slack una actualizacion mergeada en `main`, trae esos cambios desde `main` a tu rama `actividad-07` antes de seguir trabajando. Esto aplica tanto a correcciones como a nuevas actividades.

## Referencias

- OpenCode docs: [https://opencode.ai/docs/](https://opencode.ai/docs/)
- OpenCode TUI commands: [https://opencode.ai/docs/tui/](https://opencode.ai/docs/tui/)
- OpenCode models: [https://opencode.ai/docs/models/](https://opencode.ai/docs/models/)
- OpenCode providers: [https://opencode.ai/docs/providers/](https://opencode.ai/docs/providers/)
- OpenCode skills: [https://opencode.ai/docs/skills](https://opencode.ai/docs/skills)
- Mermaid entity relationship diagrams: [https://mermaid.js.org/syntax/entityRelationshipDiagram.html](https://mermaid.js.org/syntax/entityRelationshipDiagram.html)

## Parte A - Preparacion y uso de OpenCode

1. Desde la raiz de este repositorio, ejecuta:

   ```bash
   opencode
   ```

2. Apenas abre la TUI, ejecuta `/models` y confirma que el modelo activo sea `litellm/free-pool`.
3. Si vas a iterar con un proveedor gratuito, ejecuta `/connect`, agrega las credenciales del proveedor elegido y luego usa `/models` para seleccionar el modelo con el que vas a trabajar.
4. Durante el desarrollo, alterna entre modelos usando `/models`. No modifiques `opencode.json` para hacer ese cambio.
5. Cuando el skill y los outputs ya esten razonablemente estables, ejecuta `/models` otra vez y volve a seleccionar `litellm/free-pool`.
6. Recién después de volver a `litellm/free-pool`, hacé la validación final y generá la sesión compartida que vas a entregar como evidencia.

## Parte B - Skill `derivar-modelo-er`

Creá el skill exactamente en:

```text
.opencode/skills/derivar-modelo-er/SKILL.md
```

El skill debe ayudar a transformar el modelo de dominio conceptual en un modelo ER en Mermaid, dejando visible el tipo de dato de cada columna y sin descartar interesados por defecto.

Usá como base estos insumos obligatorios:

- `entregas/backlog/historias-usuario.md`
- `entregas/features/HU-*.feature`
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `actividades/insumos/requisitos-biblioteca.md`
- al menos uno entre:
  - `actividades/insumos/caso-turnos-biblioteca.md`
  - `actividades/insumos/entrevista-biblioteca-desgrabada.md`
  - `actividades/insumos/notas-observacion-biblioteca.md`

### Alcance esperado del skill

El skill debe:

- tomar el backlog y las features como recorte funcional activo;
- contrastar ese recorte con el modelo de dominio conceptual y con evidencia primaria;
- identificar entidades persistentes, relaciones y atributos con tipos de dato;
- dejar trazabilidad visible entre historias, evidencia y modelo ER;
- reflejar relaciones y cardinalidades del dominio en el DER con trazabilidad visible;
- evitar excluir interesados solo por el rol que cumplen si el modelo de dominio les da identidad, atributos o persistencia;
- registrar en `## Dudas abiertas` lo que no cierra con suficiente evidencia;
- evitar bajar a decisiones de UI, arquitectura, persistencia técnica o SQL.

### Requisitos minimos del skill

- debe empezar con frontmatter YAML valido;
- `name` debe ser exactamente `derivar-modelo-er`;
- `description` debe explicar que hace el skill y cuando conviene usarlo;
- debe indicar que la salida principal se guarda en `entregas/modelo-er/modelo-er.md`;
- debe indicar explicitamente que no hace falta exportar PNG o SVG;
- debe indicar explictamente que usa como inputs minimos:
  - `entregas/backlog/historias-usuario.md`
  - `entregas/features/`
  - `entregas/modelo-dominio/modelo-dominio-conceptual.md`
  - `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
  - `actividades/insumos/requisitos-biblioteca.md`
  - al menos un insumo primario narrativo
- debe explicar como resolver conflictos entre backlog, features, modelo conceptual e insumos primarios:
  - no resolverlos en silencio;
  - dejar lo dudoso en `## Dudas abiertas`;
- debe incluir algun criterio de control para evitar:
  - vocabulario técnico de implementación;
  - columnas sin tipo de dato;
  - relaciones sin cardinalidad visible;
  - considerar interesados que en el dominio funcionan como entidad fuerte.

### Contrato minimo de `entregas/modelo-er/modelo-er.md`

El Markdown debe incluir como minimo estas secciones:

- `## Alcance del modelo`
- `## Inputs usados`
- `## Historias priorizadas tomadas como base`
- `## Entidades persistentes`
- `## Relaciones y cardinalidades`
- `## Atributos y tipos`
- `## Trazabilidad`
- `## Dudas abiertas`

Las secciones `## Entidades persistentes`, `## Relaciones y cardinalidades` y `## Atributos y tipos` deben poder leerse como tablas Markdown con columnas explicitadas.
No hace falta copiar un ejemplo fijo: las filas tienen que salir del recorte real y poder rastrearse con evidencia.

El Mermaid ER debe vivir dentro del mismo Markdown y usar `erDiagram`. No es necesario mostrar un ejemplo literal en el enunciado; basta con que el bloque sea coherente con las tablas y use vocabulario del dominio.

### Contrato minimo de `## Trazabilidad`

El Markdown debe dejar visible, por cada elemento relevante, al menos una referencia a historia y una referencia a evidencia o regla. La trazabilidad puede ser compacta, pero no debería obligar a adivinar de dónde salió cada decisión.

### Criterios de control

- Si un interesado tiene identidad y atributos persistentes, no lo descartes por defecto.
- Si una columna no tiene tipo de dato, déjalo explícito o regístralo en dudas.
- Si una cardinalidad no queda clara, no la maquilles: registrala en `## Dudas abiertas`.
- Si una clase o entidad suena a `controller`, `service`, `repository`, `dto`, `api`, `endpoint`, `screen` o `ui`, revísala porque probablemente se coló un término técnico.

## Parte C - Evidencia

Crea el archivo:

```text
entregas/actividad-07.md
```

Debe incluir, como minimo, estas secciones:

- `## Entorno de prueba`
- `## Proveedores usados`
- `## Skill creado`
- `## Sesión compartida`
- `## Iteraciones realizadas`

Contenido esperado:

- version de OpenCode usada;
- proveedor gratuito y modelo usados para iterar durante el desarrollo;
- breve aclaracion de cuando y con que seleccion de `/models` usaste el LLM provisto por los docentes para validar la version final;
- link a una sesión compartida;
- breve descripción de cómo probaste el skill;
- breve descripción de qué historias priorizadas y qué evidencia usaste como base;
- breve descripción de cómo resolviste o registraste la presencia de interesados como posibles entidades fuertes;
- breve descripción de cómo dejaste visible el tipo de dato en cada columna;
- si agregaste insumos propios, breve descripción de qué agregaste y por qué quedaron en `entregas/insumos/actividad-07/`.

## Buenas prácticas esperadas

Además de funcionar, el skill debe mostrar buenas prácticas básicas:

- nombre de skill claro y consistente con la carpeta;
- `description` especifica, con disparadores de uso;
- instrucciones concretas, no ambiguas;
- salida esperada explicitada;
- foco en análisis conceptual: no confundir dominio con SQL o implementación;
- trazabilidad visible entre backlog, features, evidencia y modelo ER;
- recorte consciente para no intentar modelar todo el dominio de una vez;
- algun ejemplo, checklist o criterio minimo de calidad;
- foco en reuso: el skill debe servir mas de una vez, no solo para este caso puntual.
