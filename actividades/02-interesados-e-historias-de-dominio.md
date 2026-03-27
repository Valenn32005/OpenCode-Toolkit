# Actividad 2 - Interesados e historias de dominio

## Objetivo

En esta actividad vas a:

1. seguir usando OpenCode sobre el repositorio provisto por los docentes;
2. crear dos skills reutilizables orientados a análisis;
3. trabajar sobre insumos más informales y desordenados;
4. identificar interesados usando Onion Model;
5. modelar una historia de dominio con evidencia pictográfica;
6. dejar evidencia de uso real e iteraciones.

## Antes de empezar

- Si ya hiciste la Actividad 1, no hace falta reinstalar OpenCode.
- No modifiques `AGENTS.md`, `opencode.json`, `actividades/` ni `.github/`.
- Trabaja solamente en `.opencode/skills/` y `entregas/`.
- Desde esta actividad, todos los insumos propios de estudiantes deben vivir en una estructura de estudiante dentro de `entregas/`.
- Usa estas ubicaciones:

  ```text
  entregas/insumos/actividad-01/
  entregas/insumos/actividad-02/
  ```

- No agregues insumos propios dentro de `actividades/`.
- Si en la Actividad 1 agregaste insumos propios fuera de `entregas/`, en esta actividad debes migrarlos a `entregas/insumos/actividad-01/`.
- La Actividad 1 aceptó como excepción transitoria que hubiera insumos propios cerca de `actividades/insumos/`. Desde la Actividad 2 esa excepción deja de estar aceptada.
- Este repositorio sigue configurado con el LLM provisto por los docentes para el curso.
- No cambies `opencode.json`.
- El LLM provisto por los docentes para el curso tiene cupo limitado. Usalo para validar la versión final de tus skills y dejar evidencia de una ejecución real.
- Para iterar y practicar durante el desarrollo, usa en OpenCode algún proveedor gratuito con límites razonables.
- Si agregás credenciales de otros proveedores con `/connect`, OpenCode las guarda fuera de este repositorio.
- Proveedores recomendados, en este orden:
  - GitHub Copilot: [https://opencode.ai/docs/providers#github-copilot](https://opencode.ai/docs/providers#github-copilot)
  - OpenRouter: [https://opencode.ai/docs/providers#openrouter](https://opencode.ai/docs/providers#openrouter)
  - Ollama: [https://opencode.ai/docs/providers#ollama](https://opencode.ai/docs/providers#ollama)
  - Groq: [https://opencode.ai/docs/providers#groq](https://opencode.ai/docs/providers#groq)
- Podés iterar con proveedores gratuitos dentro de este repositorio siempre que no cambies la configuración versionada del curso.

## Entrega y operatoria mínima del repo

- Trabaja en una rama llamada `actividad-02`.
- Abrí un pull request `actividad-02 -> main` con título `actividad-02`.
- No trabajes directamente sobre `main`.
- Cuando termines, mergea tu propio PR `actividad-02` a `main`.
- No cierres el pull request `Feedback`; ese PR queda abierto durante toda la cursada.
- Fecha límite: lunes 30 de marzo de 2026 a las 12:00 ART.
- Para esta actividad, la entrega válida es el contenido que quede mergeado en `main` a través del PR `actividad-02`.
- Se toma como válida la fecha y hora del último push recibido por GitHub para el último commit que luego quede mergeado en `main` a través del PR `actividad-02`.
- Antes de hacer push, ejecuta `./scripts/preflight-actividad-02.sh`.
- No uses push como mecanismo de prueba del pipeline.
- Si los docentes anuncian por Slack una actualización mergeada en `main`, trae esos cambios desde `main` a tu rama `actividad-02` antes de seguir trabajando. Esto aplica tanto a correcciones como a nuevas actividades.

## Referencias

- OpenCode docs: [https://opencode.ai/docs/](https://opencode.ai/docs/)
- OpenCode TUI commands: [https://opencode.ai/docs/tui/](https://opencode.ai/docs/tui/)
- OpenCode models: [https://opencode.ai/docs/models/](https://opencode.ai/docs/models/)
- OpenCode providers: [https://opencode.ai/docs/providers/](https://opencode.ai/docs/providers/)
- OpenCode skills: [https://opencode.ai/docs/skills](https://opencode.ai/docs/skills)
- Scenario Plus, Ian Alexander on stakeholders and Onion Model: [https://www.scenarioplus.org.uk/papers/stakeholder_taxonomy/stakeholder_taxonomy.htm](https://www.scenarioplus.org.uk/papers/stakeholder_taxonomy/stakeholder_taxonomy.htm)
- Egon for Domain Storytelling: [https://egon.io/](https://egon.io/)
- Egon how-to: [https://egon.io/howto](https://egon.io/howto)
- DomainStory-PlantUML: [https://github.com/johthor/DomainStory-PlantUML](https://github.com/johthor/DomainStory-PlantUML)
- Hofer et al., *Domain Storytelling* `[paper provisto por los docentes]`

## Parte A - Preparación y uso de OpenCode

1. Desde la raíz de este repositorio, ejecuta:

   ```bash
   opencode
   ```

2. Apenas abre la TUI, ejecuta `/models` y confirma que el modelo activo sea `litellm/free-pool`.
3. Si vas a iterar con un proveedor gratuito, ejecuta `/connect`, agrega las credenciales del proveedor elegido y luego usa `/models` para seleccionar el modelo con el que vas a trabajar.
4. Durante el desarrollo, alterná entre modelos usando `/models`. No modifiques `opencode.json` para hacer ese cambio.
5. Cuando los skills ya estén razonablemente estables, ejecuta `/models` otra vez y volvé a seleccionar `litellm/free-pool`.
6. Recién después de volver a `litellm/free-pool`, hacé la validación final y generá la sesión compartida que vas a entregar como evidencia.
7. Si dudás de qué modelo quedó activo, ejecuta `/models` para verificarlo. Si hace falta, salí y volvé a abrir OpenCode desde la raíz de este repositorio.

## Parte B - Skill `mapear-interesados-onion`

Crea el skill exactamente en:

```text
.opencode/skills/mapear-interesados-onion/SKILL.md
```

El skill debe ayudar a identificar interesados a partir de insumos incompletos, desordenados o ambiguos, y organizarlos con Onion Model.

El modelo debe usar estas capas:

- `Our System`
- `Containing System`
- `Wider Environment`

Recordá:

- la cercanía al centro expresa relación operativa con el sistema, no jerarquía organizacional;
- el centro del diagrama representa el sistema analizado, no un interesado;
- no inventes interesados sin evidencia mínima en el insumo; si una ubicación es dudosa, explícalo como duda.

Requisitos mínimos del skill:

- debe empezar con frontmatter YAML válido;
- `name` debe ser exactamente `mapear-interesados-onion`;
- `description` debe explicar qué hace el skill y cuándo conviene usarlo;
- debe indicar que la salida se guarda en `entregas/interesados/`;
- debe exigir un archivo Markdown con esta forma:

  ```text
  AAAA-MM-DD-interesados-<tema>.md
  ```

- debe exigir además:
  - una fuente editable del diagrama con esta forma:

    ```text
    AAAA-MM-DD-interesados-<tema>.drawio
    ```

    o

    ```text
    AAAA-MM-DD-interesados-<tema>.puml
    ```

  - una exportación visual del diagrama con esta forma:

    ```text
    AAAA-MM-DD-interesados-<tema>.svg
    ```

    o

    ```text
    AAAA-MM-DD-interesados-<tema>.png
    ```

- debe pedir como mínimo estas secciones en el Markdown:
  - `## Sistema analizado`
  - `## Criterio de capas`
  - `## Resumen del modelo`
  - `## Registro de interesados`
  - `## Cobertura faltante`
  - `## Próximas acciones`

- debe exigir que `## Registro de interesados` incluya una tabla o estructura equivalente con:
  - identificador;
  - nombre del interesado;
  - capa;
  - relación con el sistema;
  - justificación breve de por qué va en esa capa;
  - estado: `explícito`, `inferido` o `dudoso`.

- debe pedir que el Markdown inserte o referencie la imagen exportada del modelo;
- debe limitar la salida a un máximo de 12 interesados;
- debe limitar la justificación de cada interesado a una frase breve;
- debe incluir algún criterio de control para evitar duplicados, solapamientos o capas mal justificadas.

Usa estos insumos para probarlo:

- `actividades/insumos/caso-turnos-biblioteca.md`
- `actividades/insumos/entrevista-biblioteca-desgrabada.md`

Opcionalmente, podés usar como apoyo algún output de la Actividad 1, pero no como única fuente.
Si agregas insumos propios para iterar este skill, guardalos en `entregas/insumos/actividad-02/`.

Entrega esperada:

- un Markdown en `entregas/interesados/` con la convención pedida;
- un diagrama editable;
- una imagen exportada del modelo.

## Parte C - Skill `modelar-historia-dominio`

Crea el skill exactamente en:

```text
.opencode/skills/modelar-historia-dominio/SKILL.md
```

El skill debe ayudar a reconstruir un escenario de trabajo a partir de notas desordenadas y producir una historia de dominio clara, acotada y reutilizable.

La salida debe ser pictográfica.
Podés usar Egon o DomainStory-PlantUML.

Para que la fuente editable quede clara:

- si usás Egon, la fuente editable esperada es un archivo `.egn` exportado desde Egon;
- si usás PlantUML con DomainStory-PlantUML, la fuente editable esperada es un archivo `.puml`;
- en ambos casos, además de la fuente editable, debés entregar una exportación visual `.svg` o `.png`.

Requisitos mínimos del skill:

- debe empezar con frontmatter YAML válido;
- `name` debe ser exactamente `modelar-historia-dominio`;
- `description` debe explicar qué hace el skill y cuándo conviene usarlo;
- debe indicar que la salida se guarda en `entregas/historias-dominio/`;
- debe exigir un archivo Markdown con esta forma:

  ```text
  AAAA-MM-DD-historia-dominio-<tema>.md
  ```

- debe exigir además:
  - una fuente editable del diagrama con esta forma:

    ```text
    AAAA-MM-DD-historia-dominio-<tema>.egn
    ```

    o

    ```text
    AAAA-MM-DD-historia-dominio-<tema>.puml
    ```

  - una exportación visual del diagrama con esta forma:

    ```text
    AAAA-MM-DD-historia-dominio-<tema>.svg
    ```

    o

    ```text
    AAAA-MM-DD-historia-dominio-<tema>.png
    ```

- debe pedir como mínimo estas secciones en el Markdown:
  - `## Escenario elegido`
  - `## Recorte aplicado`
  - `## Actores`
  - `## Objetos de trabajo`
  - `## Historia paso a paso`
  - `## Dudas y supuestos`

- debe indicar que la primera versión del modelo debe enfocarse en un solo escenario y preferentemente en el happy path;
- debe limitar la salida a:
  - un solo escenario;
  - entre 4 y 12 pasos;
  - hasta 5 actores;
  - hasta 6 objetos de trabajo;

- debe pedir que cada paso de la historia tenga actor, acción y objeto de trabajo cuando corresponda;
- debe pedir que el Markdown inserte o referencie la imagen exportada de la historia;
- debe incluir algún criterio de control para evitar mezclar varios procesos distintos en una sola historia.

Usa estos insumos para probarlo:

- `actividades/insumos/caso-turnos-biblioteca.md`
- `actividades/insumos/notas-observacion-biblioteca.md`

Opcionalmente, podés usar como apoyo:

- `actividades/insumos/entrevista-biblioteca-desgrabada.md`
- algún output de la Actividad 1, pero no como única fuente.

Si agregas insumos propios para iterar este skill, guardalos en `entregas/insumos/actividad-02/`.

Entrega esperada:

- un Markdown en `entregas/historias-dominio/` con la convención pedida;
- un diagrama editable;
- una imagen exportada de la historia.

## Parte D - Evidencia

Crea el archivo:

```text
entregas/actividad-02.md
```

Debe incluir, como mínimo, estas secciones:

- `## Entorno de prueba`
- `## Proveedores usados`
- `## Skills creados`
- `## Sesión compartida`
- `## Iteraciones realizadas`

Contenido esperado:

- versión de OpenCode usada;
- proveedor gratuito y modelo que usaste para iterar durante el desarrollo;
- breve aclaración de cuándo y con qué selección de `/models` usaste el LLM provisto por los docentes para validar la versión final;
- link a una sesión compartida;
- breve descripción de cómo probaste los dos skills;
- breve descripción de si tuviste que migrar insumos propios de la Actividad 1 a `entregas/insumos/actividad-01/`;
- si agregaste insumos propios, breve descripción de qué agregaste y por qué quedaron en `entregas/insumos/actividad-02/`;
- breve descripción de qué recortes aplicaste para controlar tamaño de input y output;
- breve descripción de qué mejoraste después de usarlos.

## Buenas prácticas esperadas

Además de funcionar, los dos skills deben mostrar buenas prácticas básicas:

- nombre de skill claro y consistente con la carpeta;
- `description` específica, con disparadores de uso;
- instrucciones concretas, no ambiguas;
- salida esperada explicitada;
- foco en análisis: no copiar los insumos, sino reorganizar, reagrupar y concluir;
- separación entre información explícita, inferida y dudosa cuando corresponda;
- recorte consciente del problema para no consumir tokens en exceso;
- algún ejemplo, chequeo o criterio mínimo de calidad;
- foco en reuso: el skill debe servir más de una vez, no solo para este insumo puntual.

## Entrega final

Al terminar, tu repositorio debe incluir como mínimo:

- `.opencode/skills/mapear-interesados-onion/SKILL.md`
- `.opencode/skills/modelar-historia-dominio/SKILL.md`
- `entregas/interesados/AAAA-MM-DD-interesados-<tema>.md`
- `entregas/interesados/AAAA-MM-DD-interesados-<tema>.<drawio|puml>`
- `entregas/interesados/AAAA-MM-DD-interesados-<tema>.<svg|png>`
- `entregas/historias-dominio/AAAA-MM-DD-historia-dominio-<tema>.md`
- `entregas/historias-dominio/AAAA-MM-DD-historia-dominio-<tema>.<egn|puml>`
- `entregas/historias-dominio/AAAA-MM-DD-historia-dominio-<tema>.<svg|png>`
- `entregas/actividad-02.md`

## Revisión cualitativa

La devolución docente será cualitativa:

- `Mejorable`
- `Bueno`
- `Muy bueno`

La revisión va a considerar:

- completitud de la entrega;
- claridad y reuso de los skills;
- calidad del análisis realizado sobre insumos desordenados;
- calidad y consistencia de los diagramas entregados;
- alineación entre los artefactos textuales y visuales;
- evidencia de uso real e iteración.
