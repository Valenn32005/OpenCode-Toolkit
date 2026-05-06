# Actividad 6 - Skill de implementacion BDD sobre scaffold provisto

## Objetivo

En esta actividad vas a:

1. usar como input el backlog, las features, el modelo de dominio y la arquitectura que dejaste en las Actividades 3, 4 y 5;
2. crear un skill reusable que te ayude a implementar una unica feature sobre un scaffold BDD ya provisto;
3. adaptar el proyecto Gradle + Spring Boot + Cucumber + JUnit que ya viene en `entregas/lab-bdd/`;
4. dejar una implementacion minima ejecutable, un test unitario aislado y evidencia real de uso;
5. validar el resultado con `./gradlew check`.

## Antes de empezar

- No modifiques `AGENTS.md`, `opencode.json`, `actividades/` ni `.github/`.
- Trabaja en `.opencode/skills/` y en `entregas/lab-bdd/`.
- El scaffold tecnico ya viene configurado en `entregas/lab-bdd/`; no hace falta recrear Gradle, Cucumber ni JUnit desde cero.
- La arquitectura de la Actividad 5 debe seguir siendo consistente; si usas nombres distintos, deja la equivalencia escrita.
- No mezcles mas de una historia ni mas de una slice.
- El test unitario debe cubrir una regla interna en `service` o `domain`, no solo el wiring del controller.

## Entrega y operatoria minima del repo

- Trabaja en una rama llamada `actividad-06`.
- Abri un pull request `actividad-06 -> main` con titulo `actividad-06`.
- No trabajes directamente sobre `main`.
- Cuando termines, mergea tu propio PR `actividad-06` a `main`.
- No cierres el pull request `Feedback`; ese PR queda abierto durante toda la cursada.
- Fecha limite: lunes 11 de mayo de 2026 a las 12:00 ART.
- Para esta actividad, la entrega valida es el contenido que quede mergeado en `main` a traves del PR `actividad-06`.
- Se toma como valida la fecha y hora del ultimo push recibido por GitHub para el ultimo commit que luego quede mergeado en `main` a traves del PR `actividad-06`.
- Antes de hacer push, ejecuta `./scripts/preflight-actividad-06.sh`.
- No uses push como mecanismo de prueba del pipeline.
- Si los docentes anuncian por Slack una actualizacion mergeada en `main`, trae esos cambios desde `main` a tu rama `actividad-06` antes de seguir trabajando.

## Referencias

- OpenCode docs: [https://opencode.ai/docs/](https://opencode.ai/docs/)
- OpenCode skills: [https://opencode.ai/docs/skills](https://opencode.ai/docs/skills)
- OpenCode TUI commands: [https://opencode.ai/docs/tui/](https://opencode.ai/docs/tui/)
- OpenCode models: [https://opencode.ai/docs/models/](https://opencode.ai/docs/models/)
- Gradle Wrapper: [https://docs.gradle.org/current/userguide/gradle_wrapper.html](https://docs.gradle.org/current/userguide/gradle_wrapper.html)
- Spring Boot: [https://spring.io/projects/spring-boot](https://spring.io/projects/spring-boot)
- Cucumber: [https://cucumber.io/docs/cucumber/](https://cucumber.io/docs/cucumber/)
- Gherkin reference: [https://cucumber.io/docs/gherkin/reference/](https://cucumber.io/docs/gherkin/reference/)

## Parte A - Preparacion y uso de OpenCode

1. Desde la raiz de este repositorio, ejecuta:

   ```bash
   opencode
   ```

2. Apenas abre la TUI, ejecuta `/models` y confirma que el modelo activo sea `litellm/free-pool`.
3. Si vas a iterar con un proveedor gratuito, ejecuta `/connect`, agrega las credenciales del proveedor elegido y luego usa `/models` para seleccionar el modelo con el que vas a trabajar.
4. Durante el desarrollo, alterna entre modelos usando `/models`. No modifiques `opencode.json` para hacer ese cambio.
5. Cuando el skill y la implementacion ya esten razonablemente estables, ejecuta `/models` otra vez y volve a seleccionar `litellm/free-pool`.
6. Recién despues de volver a `litellm/free-pool`, hace la validacion final y genera la sesion compartida que vas a entregar como evidencia.

## Parte B - Skill `implementar-feature-bdd`

Creá el skill exactamente en:

```text
.opencode/skills/implementar-feature-bdd/SKILL.md
```

El skill debe ayudar a transformar una feature priorizada y la arquitectura de la Actividad 5 en una implementacion minima sobre el scaffold ya provisto con Gradle, Spring Boot, Cucumber y JUnit.
Su objetivo no es producir solo analisis o documentacion: debe llevar a OpenCode a escribir o modificar codigo real en `entregas/lab-bdd/`.

### Requisitos minimos del skill

- debe empezar con frontmatter YAML valido;
- `name` debe ser exactamente `implementar-feature-bdd`;
- `description` debe explicar que hace el skill y cuando conviene usarlo;
- debe organizarse con estas secciones literales:
  - `## Inputs`
  - `## Salida esperada`
  - `## Instrucciones`
  - `## Contrato minimo`
  - `## Criterios de control`
  - `## Ejemplo minimo de salida`
- debe indicar que la salida principal se guarda en `entregas/lab-bdd/`;
- debe indicar que la salida incluye `entregas/lab-bdd/docs/mapa-arquitectura.md`;
- debe indicar que el uso del skill escribe o modifica codigo real en `src/main/java/`, `src/test/java/` y `src/test/resources/features/`;
- debe orientar la separacion entre pruebas BDD y test unitario;
- debe pedir como minimo estas secciones en `mapa-arquitectura.md`:
  - `## Feature elegida`
  - `## Arquitectura de partida`
  - `## Mapeo a codigo`
  - `## Archivos creados`
  - `## Secuencia de implementacion`
  - `## Steps y tests`
  - `## Riesgos y dudas`
- debe consumir como inputs minimos:
  - `entregas/backlog/historias-usuario.md`
  - al menos un `entregas/features/HU-*.feature`
  - `entregas/modelo-dominio/modelo-dominio-conceptual.md`
  - `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
  - `entregas/arquitectura/arquitectura-backend.md`
  - `entregas/arquitectura/adr-001-recorte-backend.md`
  - `entregas/arquitectura/c4-componentes.md`
  - `actividades/insumos/requisitos-biblioteca.md`
  - al menos un insumo primario narrativo de `actividades/insumos/`
- debe dejar visible como se traduce la arquitectura elegida a clases, paquetes o responsabilidades del codigo;
- si la arquitectura usa nombres distintos a los roles clasicos, debe escribir la equivalencia sin esconderla;
- debe limitar la salida a una sola feature y una sola slice;
- debe incluir algun control para evitar mezclar mas de una historia o inventar una arquitectura nueva;
- debe quedar claro que la salida es una implementacion minima de codigo, no solo un plan;
- no debe incluir bloques de codigo o pseudocodigo dentro del markdown del skill; el codigo real debe quedar en `entregas/lab-bdd/`.

### Resultado esperado

Al usar el skill, OpenCode debe escribir o modificar codigo real sobre el scaffold de `entregas/lab-bdd/`.
Eso incluye, como minimo:

- reemplazar la demo base por una unica `HU-*.feature`;
- crear o adaptar clases en `src/main/java/`;
- crear o adaptar steps y tests en `src/test/java/`;
- actualizar `docs/mapa-arquitectura.md`;
- dejar `./gradlew check` en verde.

## Parte C - Salida esperada

El repositorio ya trae creado el directorio:

```text
entregas/lab-bdd/
```

La carpeta contiene un proyecto Gradle ejecutable con una demo minima. Tu trabajo es reemplazar esa demo por una unica feature priorizada de punta a punta y conservar el scaffold tecnico funcionando.

### Estructura minima

El lab debe incluir como minimo:

- `build.gradle`
- `settings.gradle`
- `gradlew`
- `gradlew.bat`
- `gradle/wrapper/gradle-wrapper.properties`
- `gradle/wrapper/gradle-wrapper.jar`
- `src/main/java/`
- `src/test/java/`
- `src/test/resources/features/HU-*.feature`
- `docs/mapa-arquitectura.md`

### Contenido minimo esperado

- una feature ejecutable con `# language: es`;
- al menos un escenario happy path;
- step definitions en espanol;
- una implementacion backend minima con responsabilidades separables;
- al menos un test unitario que no sea Cucumber y que ejercite una regla interna de `service` o `domain`;
- persistencia en memoria o equivalente sencillo;
- ninguna base de datos real, autenticacion, frontend ni SQL.

### Regla de consistencia

No impongas una arquitectura nueva dentro del lab. Materializa la arquitectura de la Actividad 5. Si los nombres concretos que usaste en esa actividad no coinciden con los nombres clasicos del scaffold, deja la equivalencia escrita en `entregas/lab-bdd/docs/mapa-arquitectura.md`.

### Verificacion obligatoria

Desde la raiz del lab ejecuta:

```bash
./gradlew check
```

La entrega no se considera cerrada si ese comando no pasa.

## Parte D - Evidencia

Crea el archivo:

```text
entregas/actividad-06.md
```

Debe incluir, como minimo, estas secciones:

- `## Entorno de prueba`
- `## Skill creado`
- `## Scaffold base recibido`
- `## Feature elegida`
- `## Arquitectura de partida`
- `## Ejecucion de pruebas`
- `## Iteraciones realizadas`
- `## Sesion compartida`

Contenido esperado:

- sistema operativo o entorno usado;
- version de OpenCode instalada;
- proveedor y modelo usados para iterar;
- link a una sesion compartida;
- breve descripcion de como probaste el skill;
- breve descripcion de que feature elegiste y por que;
- breve descripcion de como el scaffold base te permitio concentrarte en la feature y no en el setup tecnico;
- breve descripcion de que regla interna cubre tu test unitario y por que no duplica lo que valida Cucumber;
- breve descripcion de como el lab implementado prepara la implementacion de la Actividad 5 para el Ejercicio 3.

## Buenas practicas esperadas

Ademas de funcionar, el skill y el lab deben mostrar buenas practicas basicas:

- nombre de skill claro y consistente con la carpeta;
- `description` especifica, con disparadores de uso;
- instrucciones concretas, no ambiguas;
- salida esperada explicitada;
- un solo recorte funcional;
- trazabilidad visible entre feature, arquitectura, codigo y pruebas;
- consistencia entre la arquitectura declarada y la arquitectura ejecutada;
- foco en reuso: el skill debe servir mas de una vez, no solo para este caso puntual.

## Entrega final

Al terminar, tu repositorio debe incluir como minimo:

- `.opencode/skills/implementar-feature-bdd/SKILL.md`
- `entregas/lab-bdd/`
- `entregas/lab-bdd/docs/mapa-arquitectura.md`
- `entregas/actividad-06.md`

## Revision cualitativa

La devolucion docente sera cualitativa:

- `Mejorable`
- `Bueno`
- `Muy bueno`

La revision va a considerar:

- completitud de la entrega;
- claridad y reuso del skill;
- calidad de la implementacion minima adaptada sobre el scaffold;
- trazabilidad visible entre actividad 5, feature, codigo y pruebas;
- consistencia arquitectonica: no reescribir la arquitectura sin explicarlo;
- utilidad real del lab para arrancar el Ejercicio 3.
