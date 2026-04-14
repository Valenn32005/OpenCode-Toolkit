# Actividad 4 - Modelo de dominio conceptual

## Objetivo

En esta actividad vas a:

1. seguir usando OpenCode sobre el repositorio provisto por los docentes;
2. crear un skill reutilizable orientado a modelo de dominio conceptual;
3. tomar como base el backlog y las historias priorizadas de la Actividad 3;
4. contrastar ese recorte con evidencia primaria y reglas del caso;
5. producir un modelo de dominio conceptual en PlantUML con trazabilidad visible;
6. dejar evidencia de uso real e iteraciones.

## Antes de empezar

- Si ya hiciste las actividades 1, 2 y 3, no hace falta reinstalar OpenCode.
- No modifiques `AGENTS.md`, `opencode.json`, `actividades/` ni `.github/`.
- Trabaja solamente en `.opencode/skills/` y `entregas/`.
- Si agregás insumos propios para iterar, guardalos en:

  ```text
  entregas/insumos/actividad-04/
  ```

- No agregues insumos propios dentro de `actividades/`.
- Esta actividad sigue usando el LLM provisto por los docentes para la validación final.
- Para iterar durante el desarrollo, podés usar un proveedor gratuito con `/connect` y alternar modelos con `/models`.
- Volvé a `litellm/free-pool` antes de generar la sesión compartida y la evidencia final.
- Esta actividad vive por completo dentro del repo `actividades`.
- No hagas referencias a TPI, ejercicios, puentes hacia otras consignas ni estructuras fuera de `entregas/`.

## Entrega y operatoria mínima del repo

- Trabaja en una rama llamada `actividad-04`.
- Abrí un pull request `actividad-04 -> main` con título `actividad-04`.
- No trabajes directamente sobre `main`.
- Cuando termines, mergea tu propio PR `actividad-04` a `main`.
- No cierres el pull request `Feedback`; ese PR queda abierto durante toda la cursada.
- Fecha límite: lunes 20 de abril de 2026 a las 12:00 ART.
- Para esta actividad, la entrega válida es el contenido que quede mergeado en `main` a través del PR `actividad-04`.
- Se toma como válida la fecha y hora del último push recibido por GitHub para el último commit que luego quede mergeado en `main` a través del PR `actividad-04`.
- Antes de hacer push, ejecuta `./scripts/preflight-actividad-04.sh`.
- No uses push como mecanismo de prueba del pipeline.
- Si los docentes anuncian por Slack una actualización mergeada en `main`, trae esos cambios desde `main` a tu rama `actividad-04` antes de seguir trabajando. Esto aplica tanto a correcciones como a nuevas actividades.

## Referencias

- OpenCode docs: [https://opencode.ai/docs/](https://opencode.ai/docs/)
- OpenCode TUI commands: [https://opencode.ai/docs/tui/](https://opencode.ai/docs/tui/)
- OpenCode models: [https://opencode.ai/docs/models/](https://opencode.ai/docs/models/)
- OpenCode providers: [https://opencode.ai/docs/providers/](https://opencode.ai/docs/providers/)
- OpenCode skills: [https://opencode.ai/docs/skills](https://opencode.ai/docs/skills)
- PlantUML class diagrams: [https://plantuml.com/es/class-diagram](https://plantuml.com/es/class-diagram)
- Craig Larman, *Applying UML and Patterns*, capítulos 9 y 32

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

## Parte B - Skill `modelar-dominio-conceptual`

Crea el skill exactamente en:

```text
.opencode/skills/modelar-dominio-conceptual/SKILL.md
```

El skill debe ayudar a construir un modelo de dominio conceptual a partir del backlog vigente, las historias priorizadas, los `.feature` ya producidos y la evidencia primaria del caso.

Usá como base estos insumos obligatorios:

- `entregas/backlog/historias-usuario.md`
- `actividades/insumos/requisitos-biblioteca.md`
- al menos uno entre:
  - `actividades/insumos/caso-turnos-biblioteca.md`
  - `actividades/insumos/entrevista-biblioteca-desgrabada.md`
  - `actividades/insumos/notas-observacion-biblioteca.md`
- al menos un archivo `entregas/features/HU-*.feature` de una historia priorizada

Como apoyo opcional, podés usar la historia de dominio que hayas dejado en la Actividad 2, pero nunca como única fuente.

### Alcance esperado del skill

El skill debe:

- tomar el backlog de la Actividad 3 como recorte de trabajo activo;
- contrastar ese recorte con reglas y evidencia primaria;
- identificar clases conceptuales, asociaciones y atributos relevantes;
- dejar trazabilidad visible entre historias, evidencia y modelo;
- permitir asociaciones con multiplicidad y etiqueta cuando haga falta;
- permitir generalización solo cuando realmente ayude a explicar el dominio;
- permitir clase asociativa cuando una relación necesite atributos propios;
- evitar bajar a decisiones de UI, arquitectura, persistencia o código.

### Requisitos mínimos del skill

- debe empezar con frontmatter YAML válido;
- `name` debe ser exactamente `modelar-dominio-conceptual`;
- `description` debe explicar qué hace el skill y cuándo conviene usarlo;
- debe indicar que la salida principal se guarda en `entregas/modelo-dominio/modelo-dominio-conceptual.md`;
- debe indicar que la fuente editable obligatoria se guarda en `entregas/modelo-dominio/modelo-dominio-conceptual.puml`;
- debe indicar que la exportación visual se guarda en `entregas/modelo-dominio/modelo-dominio-conceptual.svg` o `entregas/modelo-dominio/modelo-dominio-conceptual.png`;
- debe indicar explícitamente que usa como inputs mínimos:
  - `entregas/backlog/historias-usuario.md`
  - `entregas/features/`
  - `actividades/insumos/requisitos-biblioteca.md`
  - al menos un insumo primario narrativo
- debe explicar cómo resolver conflictos entre backlog, features e insumos primarios:
  - no resolverlos en silencio;
  - dejar lo dudoso en `## Dudas abiertas`;
- debe incluir algún criterio de control para evitar:
  - clases técnicas o de implementación;
  - métodos u operaciones;
  - visibilidades de atributos;
  - copiar vocabulario de UI, tablas o endpoints;
  - inventar clases o asociaciones sin evidencia visible.

### Contrato mínimo de `entregas/modelo-dominio/modelo-dominio-conceptual.md`

El Markdown debe incluir como mínimo estas secciones:

- `## Alcance del modelo`
- `## Inputs usados`
- `## Historias priorizadas tomadas como base`
- `## Clases conceptuales`
- `## Asociaciones`
- `## Atributos`
- `## Trazabilidad`
- `## Dudas abiertas`

Cada sección debe traer una explicación o ejemplo dummy dentro del skill. Por ejemplo:

```md
## Inputs usados

- `entregas/backlog/historias-usuario.md`
- `entregas/features/HU-01.feature`
- `actividades/insumos/requisitos-biblioteca.md`
- `actividades/insumos/entrevista-biblioteca-desgrabada.md`
```

```md
## Historias priorizadas tomadas como base

- `HU-01`: consultar turnos disponibles.
- `HU-02`: confirmar entrega pendiente.
```

```md
## Clases conceptuales

| Clase | Evidencia visible | Justificación breve |
| --- | --- | --- |
| Turno | `HU-01`, `RF-02` | aparece como objeto de trabajo del flujo principal |
```

```md
## Trazabilidad

| Elemento del modelo | Historias | Evidencia |
| --- | --- | --- |
| `Turno` | `HU-01` | `RF-02`, entrevista de mostrador |
| `Prestamo` | `HU-02` | `RF-05`, `RN-03`, notas de observación |
```

Requisitos mínimos adicionales del Markdown:

- `## Inputs usados` debe mencionar el backlog, `requisitos-biblioteca.md`, al menos un insumo primario narrativo y al menos un `HU-*.feature`;
- `## Historias priorizadas tomadas como base` debe mencionar entre 2 y 4 historias `HU-*`;
- `## Trazabilidad` debe dejar visible al menos una referencia a historia y una referencia a evidencia por elemento relevante;
- el Markdown debe insertar o referenciar la imagen exportada del modelo;
- si una relación requiere atributos propios, el Markdown debe poder justificar el uso de clase asociativa o dejar la duda explícita.

### Contrato mínimo de `entregas/modelo-dominio/modelo-dominio-conceptual.puml`

El `.puml` debe:

- usar `@startuml` y `@enduml`;
- contener al menos 2 clases conceptuales y al menos 1 relación;
- usar PlantUML de diagrama de clases;
- permitir:
  - `class`
  - atributos simples
  - asociaciones con multiplicidad y etiqueta
  - generalización cuando corresponda
  - clase asociativa
- evitar:
  - métodos u operaciones
  - visibilidades (`+`, `-`, `#`, `~`)
  - `!include`
  - `skinparam`
  - interfaces, packages o estereotipos técnicos
  - vocabulario de implementación como `Controller`, `Service`, `Repository`, `DTO`, `API`, `endpoint`, `tabla`, `screen`, `UI`

Ejemplo dummy mínimo de clase asociativa:

```plantuml
@startuml
class Student
class Course
class Enrollment {
  enrolledAt
}

Student "0..*" -- "1..*" Course
(Student, Course) .. Enrollment
@enduml
```

## Parte C - Evidencia

Crea el archivo:

```text
entregas/actividad-04.md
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
- breve descripción de qué historias priorizadas tomaste como base y por qué;
- breve descripción de cómo resolviste o registraste conflictos entre backlog, features e insumos;
- si agregaste insumos propios, breve descripción de qué agregaste y por qué quedaron en `entregas/insumos/actividad-04/`.

## Buenas prácticas esperadas

Además de funcionar, el skill debe mostrar buenas prácticas básicas:

- nombre de skill claro y consistente con la carpeta;
- `description` específica, con disparadores de uso;
- instrucciones concretas, no ambiguas;
- salida esperada explicitada;
- foco en análisis conceptual: no confundir dominio con diseño de software;
- trazabilidad visible entre backlog, features, evidencia y modelo;
- recorte consciente para no intentar modelar todo el dominio de una vez;
- algún ejemplo, checklist o criterio mínimo de calidad;
- foco en reuso: el skill debe servir más de una vez, no solo para este caso puntual.

## Entrega final

Al terminar, tu repositorio debe incluir como mínimo:

- `.opencode/skills/modelar-dominio-conceptual/SKILL.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `entregas/modelo-dominio/modelo-dominio-conceptual.svg` o `entregas/modelo-dominio/modelo-dominio-conceptual.png`
- `entregas/actividad-04.md`

## Revisión cualitativa

La devolución docente será cualitativa:

- `Mejorable`
- `Bueno`
- `Muy bueno`

La revisión va a considerar:

- completitud de la entrega;
- claridad y reuso del skill;
- consistencia entre inputs declarados, historias priorizadas y modelo producido;
- calidad de la trazabilidad entre historias, evidence y elementos del modelo;
- capacidad de mantener el modelo en nivel conceptual, sin fuga a implementación;
- evidencia de uso real e iteración.
