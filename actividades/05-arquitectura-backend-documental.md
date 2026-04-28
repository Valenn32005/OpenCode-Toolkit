# Actividad 5 - Arquitectura backend documental

## Objetivo

En esta actividad vas a:

1. seguir usando OpenCode sobre el repositorio provisto por los docentes;
2. crear un skill reutilizable orientado a arquitectura backend documental;
3. tomar como base backlog, features y modelo de dominio conceptual ya existentes;
4. producir un primer recorte de arquitectura backend trazable y consistente;
5. dejar decisiones y diagramas C4 en nivel documental, sin bajar a codigo;
6. dejar evidencia de uso real e iteraciones.

## Antes de empezar

- Si ya hiciste las actividades 1, 2, 3 y 4, no hace falta reinstalar OpenCode.
- No modifiques `AGENTS.md`, `opencode.json`, `actividades/` ni `.github/`.
- Trabaja solamente en `.opencode/skills/` y `entregas/`.
- Si agregas insumos propios para iterar, guardalos en:

  ```text
  entregas/insumos/actividad-05/
  ```

- No agregues insumos propios dentro de `actividades/`.
- Esta actividad sigue usando el LLM provisto por los docentes para la validacion final.
- Para iterar durante el desarrollo, podes usar un proveedor gratuito con `/connect` y alternar modelos con `/models`.
- Volve a `litellm/free-pool` antes de generar la sesion compartida y la evidencia final.
- Esta actividad vive por completo dentro del repo `actividades`.
- No hagas referencias a TPI, TPG, ejercicios, Storybook ni puentes hacia otras consignas o repositorios.

## Entrega y operatoria minima del repo

- Trabaja en una rama llamada `actividad-05`.
- Abri un pull request `actividad-05 -> main` con titulo `actividad-05`.
- No trabajes directamente sobre `main`.
- Cuando termines, mergea tu propio PR `actividad-05` a `main`.
- No cierres el pull request `Feedback`; ese PR queda abierto durante toda la cursada.
- Fecha limite: lunes 4 de mayo de 2026 a las 12:00 ART.
- Para esta actividad, la entrega valida es el contenido que quede mergeado en `main` a traves del PR `actividad-05`.
- Se toma como valida la fecha y hora del ultimo push recibido por GitHub para el ultimo commit que luego quede mergeado en `main` a traves del PR `actividad-05`.
- Antes de hacer push, ejecuta `./scripts/preflight-actividad-05.sh`.
- No uses push como mecanismo de prueba del pipeline.
- Si los docentes anuncian por Slack una actualizacion mergeada en `main`, trae esos cambios desde `main` a tu rama `actividad-05` antes de seguir trabajando. Esto aplica tanto a correcciones como a nuevas actividades.

## Referencias

- OpenCode docs: [https://opencode.ai/docs/](https://opencode.ai/docs/)
- OpenCode TUI commands: [https://opencode.ai/docs/tui/](https://opencode.ai/docs/tui/)
- OpenCode models: [https://opencode.ai/docs/models/](https://opencode.ai/docs/models/)
- OpenCode providers: [https://opencode.ai/docs/providers/](https://opencode.ai/docs/providers/)
- OpenCode skills: [https://opencode.ai/docs/skills](https://opencode.ai/docs/skills)
- Architecture Decision Records: [https://adr.github.io/](https://adr.github.io/)
- C4 Model: [https://c4model.com/](https://c4model.com/)
- Mermaid flowcharts: [https://mermaid.js.org/syntax/flowchart.html](https://mermaid.js.org/syntax/flowchart.html)

## Parte A - Preparacion y uso de OpenCode

1. Desde la raiz de este repositorio, ejecuta:

   ```bash
   opencode
   ```

2. Apenas abre la TUI, ejecuta `/models` y confirma que el modelo activo sea `litellm/free-pool`.
3. Si vas a iterar con un proveedor gratuito, ejecuta `/connect`, agrega las credenciales del proveedor elegido y luego usa `/models` para seleccionar el modelo con el que vas a trabajar.
4. Durante el desarrollo, alterna entre modelos usando `/models`. No modifiques `opencode.json` para hacer ese cambio.
5. Cuando el skill y los outputs ya esten razonablemente estables, ejecuta `/models` otra vez y volve a seleccionar `litellm/free-pool`.
6. Recien despues de volver a `litellm/free-pool`, hace la validacion final y genera la sesion compartida que vas a entregar como evidencia.

## Parte B - Skill `disenar-arquitectura-backend`

Crea el skill exactamente en:

```text
.opencode/skills/disenar-arquitectura-backend/SKILL.md
```

El skill debe ayudar a transformar backlog, features y modelo de dominio conceptual en un primer recorte de arquitectura backend documentado y trazable, todavia sin implementar codigo.

Usa como base estos insumos obligatorios:

- `entregas/backlog/historias-usuario.md`
- al menos un archivo `entregas/features/HU-*.feature` de una historia priorizada
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `actividades/insumos/requisitos-biblioteca.md`
- al menos uno entre:
  - `actividades/insumos/caso-turnos-biblioteca.md`
  - `actividades/insumos/entrevista-biblioteca-desgrabada.md`
  - `actividades/insumos/notas-observacion-biblioteca.md`

Como apoyo opcional, podes usar artefactos propios de actividades anteriores o insumos agregados en `entregas/insumos/actividad-05/`, pero nunca como unica fuente.

### Alcance esperado del skill

El skill debe:

- tomar backlog, features y modelo conceptual como recorte funcional activo;
- dejar explicito que historias priorizadas se toman como base del recorte tecnico;
- producir una primera decision de arquitectura y tres diagramas C4 documentales;
- proponer responsabilidades por capa en backend;
- dejar trazabilidad visible entre historias, evidencia del caso y decisiones de arquitectura;
- registrar riesgos, supuestos y dudas tecnicas cuando el material no cierre del todo;
- evitar bajar a codigo, SQL, Storybook, pantallas o referencias a otros repos.

### Requisitos minimos del skill

- debe empezar con frontmatter YAML valido;
- `name` debe ser exactamente `disenar-arquitectura-backend`;
- `description` debe explicar que hace el skill y cuando conviene usarlo;
- debe indicar que la salida principal se guarda en `entregas/arquitectura/arquitectura-backend.md`;
- debe indicar que la ADR obligatoria se guarda en `entregas/arquitectura/adr-001-recorte-backend.md`;
- debe indicar que los C4 obligatorios se guardan en:
  - `entregas/arquitectura/c4-contexto.md`
  - `entregas/arquitectura/c4-contenedores.md`
  - `entregas/arquitectura/c4-componentes.md`
- debe indicar explicitamente que usa Mermaid inline dentro de los Markdown de C4;
- debe indicar explicitamente que usa como inputs minimos:
  - `entregas/backlog/historias-usuario.md`
  - `entregas/features/`
  - `entregas/modelo-dominio/modelo-dominio-conceptual.md`
  - `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
  - `actividades/insumos/requisitos-biblioteca.md`
  - al menos un insumo primario narrativo
- debe explicar como resolver conflictos entre backlog, features, modelo conceptual e insumos primarios:
  - no resolverlos en silencio;
  - dejar lo dudoso en `## Riesgos y dudas`;
- debe incluir algun criterio de control para evitar:
  - codigo o pseudo-codigo;
  - SQL, schema o modelo ER;
  - pantallas, widgets o decisiones de Storybook;
  - referencias a TPI, TPG u otros repos;
  - componentes sin trazabilidad visible a historias o evidencia;
  - diagramas C4 sin proposito claro.

### Contrato minimo de `entregas/arquitectura/arquitectura-backend.md`

El Markdown debe incluir como minimo estas secciones:

- `## Alcance tecnico`
- `## Inputs usados`
- `## Historias priorizadas tomadas como base`
- `## Decisiones de arquitectura`
- `## Responsabilidades por capa`
- `## Mapa de trazabilidad`
- `## Riesgos y dudas`

Cada seccion debe traer una explicacion o ejemplo dummy dentro del skill. Por ejemplo:

```md
## Inputs usados

- `entregas/backlog/historias-usuario.md`
- `entregas/features/HU-01.feature`
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `actividades/insumos/requisitos-biblioteca.md`
- `actividades/insumos/entrevista-biblioteca-desgrabada.md`
```

```md
## Historias priorizadas tomadas como base

- `HU-01`: consultar disponibilidad.
- `HU-02`: confirmar reserva.
```

```md
## Responsabilidades por capa

| Capa | Responsabilidad principal | Inputs del dominio |
| --- | --- | --- |
| Controller | recibir requests y devolver respuestas | `HU-01`, `HU-02` |
| Service | orquestar reglas de aplicacion | `RF-02`, `RN-01` |
| Domain | concentrar conceptos y reglas del problema | modelo conceptual |
| Repository | persistir y recuperar agregados relevantes | trazabilidad a reglas |
```

```md
## Mapa de trazabilidad

| Historia / evidencia | Decision | Artefacto |
| --- | --- | --- |
| `HU-01`, `RF-02` | consulta publica de disponibilidad | `c4-contexto.md` |
| `HU-02`, `RN-01` | orquestacion en capa service | `c4-componentes.md` |
```

Requisitos minimos adicionales del Markdown:

- `## Inputs usados` debe mencionar backlog, al menos un `HU-*.feature`, `modelo-dominio-conceptual.md`, `modelo-dominio-conceptual.puml`, `requisitos-biblioteca.md` y al menos un insumo primario narrativo;
- `## Historias priorizadas tomadas como base` debe mencionar entre 2 y 4 historias `HU-*`;
- `## Mapa de trazabilidad` debe dejar visible al menos una referencia a historia, una referencia a evidencia o regla y una referencia a algun artefacto de arquitectura;
- el Markdown debe referenciar explicitamente:
  - `adr-001-recorte-backend.md`
  - `c4-contexto.md`
  - `c4-contenedores.md`
  - `c4-componentes.md`

### Contrato minimo de `entregas/arquitectura/adr-001-recorte-backend.md`

El Markdown debe incluir como minimo estas secciones:

- `## Contexto`
- `## Decision`
- `## Consecuencias`

El foco de esta ADR es dejar explicito el recorte backend elegido y por que conviene para esta iteracion.

### Contrato minimo de los archivos C4

Cada uno de estos archivos:

- `entregas/arquitectura/c4-contexto.md`
- `entregas/arquitectura/c4-contenedores.md`
- `entregas/arquitectura/c4-componentes.md`

debe incluir como minimo:

- `## Proposito`
- al menos un bloque Mermaid inline

Requisitos adicionales:

- `c4-contexto.md` debe mostrar el sistema bajo estudio y sus actores o sistemas relevantes;
- `c4-contenedores.md` debe mostrar como minimo cliente, backend y persistencia conceptual;
- `c4-componentes.md` debe mostrar como minimo componentes logicos equivalentes a `Controller`, `Service`, `Domain` y `Repository`;
- los C4 deben permanecer documentales: no reemplazan codigo ni contratos HTTP exhaustivos.

Ejemplo dummy minimo de Mermaid:

````md
## Proposito

Explicar el primer corte de arquitectura del backend.

```mermaid
flowchart LR
  Cliente --> Backend
  Backend --> BaseDeDatos
```
````

## Parte C - Evidencia

Crea el archivo:

```text
entregas/actividad-05.md
```

Debe incluir, como minimo, estas secciones:

- `## Entorno de prueba`
- `## Proveedores usados`
- `## Skill creado`
- `## Sesion compartida`
- `## Iteraciones realizadas`

Contenido esperado:

- version de OpenCode usada;
- proveedor gratuito y modelo usados para iterar durante el desarrollo;
- breve aclaracion de cuando y con que seleccion de `/models` usaste el LLM provisto por los docentes para validar la version final;
- link a una sesion compartida;
- breve descripcion de como probaste el skill;
- breve descripcion de que historias priorizadas tomaste como base y por que;
- breve descripcion de que decisiones o tensiones quedaron registradas en la ADR y en los C4;
- si agregaste insumos propios, breve descripcion de que agregaste y por que quedaron en `entregas/insumos/actividad-05/`.

## Buenas practicas esperadas

Ademas de funcionar, el skill debe mostrar buenas practicas basicas:

- nombre de skill claro y consistente con la carpeta;
- `description` especifica, con disparadores de uso;
- instrucciones concretas, no ambiguas;
- salida esperada explicitada;
- foco en arquitectura documental: no confundir decision tecnica con implementacion;
- trazabilidad visible entre historias, evidencia del caso y artefactos de arquitectura;
- recorte consciente para no intentar documentar toda la solucion de una vez;
- algun ejemplo, checklist o criterio minimo de calidad;
- foco en reuso: el skill debe servir mas de una vez, no solo para este caso puntual.

## Entrega final

Al terminar, tu repositorio debe incluir como minimo:

- `.opencode/skills/disenar-arquitectura-backend/SKILL.md`
- `entregas/arquitectura/arquitectura-backend.md`
- `entregas/arquitectura/adr-001-recorte-backend.md`
- `entregas/arquitectura/c4-contexto.md`
- `entregas/arquitectura/c4-contenedores.md`
- `entregas/arquitectura/c4-componentes.md`
- `entregas/actividad-05.md`

## Revision cualitativa

La devolucion docente sera cualitativa:

- `Mejorable`
- `Bueno`
- `Muy bueno`

La revision va a considerar:

- completitud de la entrega;
- claridad y reuso del skill;
- consistencia entre ADR, C4 y documento principal de arquitectura;
- trazabilidad visible entre backlog, features, modelo conceptual y decisiones;
- recorte consciente: arquitectura documental sin implementacion prematura.
