# Actividad 1 - OpenCode y skills iniciales

## Objetivo

En esta actividad vas a:

1. instalar OpenCode;
2. usar la configuracion del repositorio provista por los docentes;
3. crear dos skills reutilizables;
4. probarlos sobre insumos concretos;
5. dejar evidencia de uso real.

## Antes de empezar

- Este repositorio ya viene configurado. No ejecutes `/init`.
- No modifiques `AGENTS.md`, `opencode.json`, `actividades/` ni `.github/`.
- Trabaja solamente en `.opencode/skills/` y `entregas/`.
- Vas a recibir una API key personal de LiteLLM por email.
- Copia `.litellm-api-key.example` a `.litellm-api-key` y pega ahi la API key recibida.
- No agregues `.litellm-api-key` al repositorio.
- OpenCode leerá esa clave desde el archivo `.litellm-api-key` configurado en `opencode.json`.

## Entrega y operatoria minima del repo

- Trabaja en una rama llamada `actividad-01`.
- Abri un pull request `actividad-01 -> main` con titulo `actividad-01`.
- No trabajes directamente sobre `main`.
- Cuando termines, mergea tu propio PR `actividad-01` a `main`.
- No cierres el pull request `Feedback`; ese PR queda abierto durante toda la cursada.
- Fecha limite: jueves 26 de marzo de 2026 a las 12:00 ART.
- Para esta actividad, la entrega valida es el contenido que quede mergeado en `main` a traves del PR `actividad-01`.
- Se toma como valida la fecha y hora del ultimo push recibido por GitHub para el ultimo commit que luego quede mergeado en `main` a traves del PR `actividad-01`.
- Antes de hacer push, ejecuta `./scripts/preflight-actividad-01.sh`.
- No uses push como mecanismo de prueba del pipeline.
- Si los docentes anuncian por Slack una actualizacion mergeada en `main`, trae esos cambios desde `main` a tu rama `actividad-01` antes de seguir trabajando. Esto aplica tanto a correcciones como a nuevas actividades.

## Referencias

- OpenCode docs: [https://opencode.ai/docs/](https://opencode.ai/docs/)
- OpenCode skills: [https://opencode.ai/docs/skills](https://opencode.ai/docs/skills)
- Bartyzel, *Conversation Patterns for Software Professionals*: [https://drive.google.com/file/d/1hjw8B_-W81BtglhTAkHNe-fme2_htWF3/view?usp=drive_link](https://drive.google.com/file/d/1hjw8B_-W81BtglhTAkHNe-fme2_htWF3/view?usp=drive_link)
- InfoQ minibook: [https://www.infoq.com/minibooks/conversation-patterns/](https://www.infoq.com/minibooks/conversation-patterns/)
- Anthropic, *The Complete Guide to Building Skills for Claude*: [https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf)

## Parte A - Instalacion y verificacion

1. Instala OpenCode siguiendo la documentacion oficial.
2. Verifica la instalacion con:

   ```bash
   opencode --version
   ```

3. Desde la raiz de este repositorio, ejecuta:

   ```bash
   opencode
   ```

4. Confirma que el proyecto usa `litellm/free-pool`.

## Parte B - Skill `armar-minuta`

Crea el skill exactamente en:

```text
.opencode/skills/armar-minuta/SKILL.md
```

El skill debe servir para transformar notas desordenadas de una reunion en una minuta clara y reusable.

Requisitos minimos del skill:

- debe empezar con frontmatter YAML valido;
- `name` debe ser exactamente `armar-minuta`;
- `description` debe explicar que hace el skill y cuando conviene usarlo;
- debe indicar que la salida se guarda en `entregas/minutas/`;
- debe exigir nombres de archivo con esta forma:

  ```text
  AAAA-MM-DD-meet-<tema>.md
  ```

- debe pedir como minimo estas secciones en la minuta:
  - `## Objetivo`
  - `## Decisiones`
  - `## Pendientes`

Usa este insumo para probarlo:

- `actividades/insumos/2026-03-12-meeting-arranque-is1.md`

Cada skill debe probarse como minimo con el insumo provisto por los docentes.
Opcionalmente, podes agregar insumos propios para iterar y mejorar el skill.

Entrega esperada:

- un archivo en `entregas/minutas/` con la convencion pedida.

## Parte C - Skill `preparar-entrevista`

Crea el skill exactamente en:

```text
.opencode/skills/preparar-entrevista/SKILL.md
```

El skill debe ayudar a preparar una entrevista con una persona usuaria o referente de negocio.

Debe estar inspirado en las ideas de Bartyzel sobre:

- descubrir necesidades reales detras de una solucion pedida;
- distinguir problemas a evitar y beneficios a obtener;
- combinar preguntas abiertas, acotadas y cerradas;
- cubrir estado actual y resultado buscado;
- evitar preguntas sugestivas.

Requisitos minimos del skill:

- debe empezar con frontmatter YAML valido;
- `name` debe ser exactamente `preparar-entrevista`;
- `description` debe explicar que hace el skill y cuando conviene usarlo;
- debe indicar que la salida se guarda en `entregas/entrevistas/`;
- debe exigir nombres de archivo con esta forma:

  ```text
  AAAA-MM-DD-preparacion-entrevista-<tema>.md
  ```

- debe pedir como minimo estas secciones:
  - `## Objetivo`
  - `## Hipotesis de necesidad`
  - `## Preguntas abiertas`
  - `## Preguntas acotadas`
  - `## Preguntas cerradas`
  - `## Plan de entrevista`

Usa este insumo para probarlo:

- `actividades/insumos/caso-turnos-biblioteca.md`

Cada skill debe probarse como minimo con el insumo provisto por los docentes.
Opcionalmente, podes agregar insumos propios para iterar y mejorar el skill.

Entrega esperada:

- un archivo en `entregas/entrevistas/` con la convencion pedida.

## Parte D - Evidencia

Crea el archivo:

```text
entregas/actividad-01.md
```

Debe incluir, como minimo, estas secciones:

- `## Entorno`
- `## Skills creados`
- `## Sesion compartida`
- `## Iteraciones realizadas`

Contenido esperado:

- sistema operativo o entorno usado;
- version de OpenCode instalada;
- link a una sesion compartida;
- breve descripcion de como probaste los dos skills;
- si agregaste insumos propios, breve descripcion de que agregaste;
- breve descripcion de que mejoraste despues de usarlos.

## Buenas practicas esperadas

Ademas de funcionar, los dos skills deben mostrar buenas practicas basicas:

- nombre de skill claro y consistente con la carpeta;
- `description` especifica, con disparadores de uso;
- instrucciones concretas, no ambiguas;
- salida esperada explicitada;
- algun ejemplo, chequeo o criterio minimo de calidad;
- foco en reuso: el skill debe servir mas de una vez, no solo para este insumo puntual.

## Entrega final

Al terminar, tu repositorio debe incluir como minimo:

- `.opencode/skills/armar-minuta/SKILL.md`
- `.opencode/skills/preparar-entrevista/SKILL.md`
- `entregas/minutas/AAAA-MM-DD-meet-<tema>.md`
- `entregas/entrevistas/AAAA-MM-DD-preparacion-entrevista-<tema>.md`
- `entregas/actividad-01.md`

## Revision cualitativa

La devolucion docente sera cualitativa:

- `Mejorable`
- `Bueno`
- `Muy bueno`

La revision va a considerar:

- completitud de la entrega;
- claridad y reuso de los skills;
- calidad de las salidas generadas;
- alineacion con las buenas practicas del enunciado.
