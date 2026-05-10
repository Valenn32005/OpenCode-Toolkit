---
name: implementar-feature-bdd
description: Implementar una única feature BDD priorizada como código real mínimo sobre el scaffold Gradle + Spring Boot + Cucumber + JUnit existente, materializando la arquitectura definida en la Actividad 5 mediante clases, paquetes, responsabilidades y pruebas ejecutables dentro de entregas/lab-bdd/.
---

## Objetivo

- Transformar una feature BDD priorizada en una implementación mínima, funcional y ejecutable sobre el scaffold existente en `entregas/lab-bdd/`.
- Escribir codigo real o modificar código real dentro del scaffold utilizando Gradle, Spring Boot, Cucumber y JUnit.
- Guiar a OpenCode para implementar clases, paquetes, capas y pruebas alineadas con la arquitectura definida en la Actividad 5.
- Implementar únicamente el mínimo necesario para cubrir una sola feature end-to-end mediante escenarios BDD ejecutables.
- Reemplazar completamente cualquier demo técnica original del scaffold por una slice funcional mínima del dominio real.
- El uso de este skill escribe o modifica codigo real sobre el scaffold existente en `entregas/lab-bdd/`.


## Inputs

Consumir como mínimo:

- `entregas/backlog/historias-usuario.md`
- `entregas/features/HU-01.feature`
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `entregas/arquitectura/arquitectura-backend.md`
- `entregas/arquitectura/adr-001-recorte-backend.md`
- `entregas/arquitectura/c4-componentes.md`
- `actividades/insumos/requisitos-biblioteca.md`

Además:

- usar el scaffold Spring Boot existente en `entregas/lab-bdd/`
- implementar una única feature y una única slice mínima
- consumir al menos un insumo narrativo primario real desde:
  - `actividades/insumos/caso-turnos-biblioteca.md`
  - `actividades/insumos/entrevista-biblioteca-desgrabada.md`
  - `actividades/insumos/notas-observacion-biblioteca.md`

## Salida esperada

El skill escribe o modifica codigo real sobre el scaffold existente en `entregas/lab-bdd/`.

El skill escribe o modifica codigo real en:

- `entregas/lab-bdd/src/main/java/`
- `entregas/lab-bdd/src/test/java/`
- `entregas/lab-bdd/src/test/resources/features/`

La salida principal queda implementada dentro de:

- `entregas/lab-bdd/`

La implementacion final debe incluir obligatoriamente:

- codigo productivo real
- steps BDD reales
- tests unitarios reales
- bootstrap funcional de Cucumber
- una unica feature activa
- `entregas/lab-bdd/docs/mapa-arquitectura.md`
- `./gradlew check`
- `./scripts/preflight-actividad-06.sh`

## Instrucciones

1. Usar únicamente HU-01.feature
2. Implementar una sola slice funcional mínima end-to-end
3. No mezclar historias de usuario
4. No crear arquitectura nueva
5. Usar únicamente:
   - entregas/arquitectura/arquitectura-backend.md
   - entregas/arquitectura/adr-001-recorte-backend.md
   - entregas/arquitectura/c4-componentes.md
6. Si los nombres no coinciden con:
   controller, service, repository, use case, adapter
   → documentar equivalencia en mapa-arquitectura.md
7. SOBRESCRIBIR COMPLETAMENTE cualquier archivo existente
   (prohibido patch o append)
8. ELIMINAR completamente el scaffold demo:
   - HealthController
   - HealthService
   - HealthRepository
   - HealthResponse
   - PingController
   - HelloController
   - DemoController
   - endpoints de ejemplo o healthcheck
9. Implementar:
   - domain real
   - service/use case real
   - controller/adaptador si aplica
   - repository si aplica
10. BDD obligatorio:
   - HU-01.feature activa
   - al menos 1 Step Definition class real
   - @Given / @When / @Then
   - conectada al service real
   - bootstrap Cucumber (CucumberIT + config Spring)
11. Unit test obligatorio (CRÍTICO):
   - 1 test JUnit puro
   - sin Spring
   - sin Cucumber
   - sin controller
   - testea lógica real de domain o service
12. Separación:
   - BDD = comportamiento end-to-end
   - Unit test = lógica interna
13. Crear:
   entregas/lab-bdd/docs/mapa-arquitectura.md
Debe incluir:
   - Feature HU-01
   - Arquitectura Actividad 5
   - Mapeo a código
   - Steps y tests
   - Secuencia
   - Riesgos
14. Debe contener literalmente:
   - entregas/arquitectura/arquitectura-backend.md
   - entregas/arquitectura/adr-001-recorte-backend.md
   - entregas/arquitectura/c4-componentes.md
   - entregas/modelo-dominio/modelo-dominio-conceptual.md
   - entregas/modelo-dominio/modelo-dominio-conceptual.puml
   - entregas/features/HU-01.feature
   - entregas/lab-bdd/src/test/resources/features/HU-01.feature
   - actividades/insumos/<uno>
15. Agregar líneas exactas:
   "Referencia de modelo de dominio: entregas/modelo-dominio/modelo-dominio-conceptual.md"
   "Referencia de modelo de dominio PlantUML: entregas/modelo-dominio/modelo-dominio-conceptual.puml"
   "Entrada narrativa primaria utilizada: actividades/insumos/<archivo>"
16. Ejecutar validación final:
   ./gradlew check
   ./scripts/preflight-actividad-06.sh
17. Éxito solo si:
   - no hay demo scaffold
   - existe step definition Cucumber real
   - existe unit test real de service/domain
   - HU-01 funciona end-to-end
   - preflight OK
Si parece demo → inválido aunque compile

## Contrato minimo

La implementación debe incluir obligatoriamente:

- una única feature activa;
- steps BDD funcionando;
- bootstrap funcional de Cucumber;
- código productivo mínimo;
- al menos un test unitario relevante que no sea Cucumber y que ejercite una regla interna de domain o service;
- documentación de mapeo arquitectónico.

Debe existir:

- `entregas/lab-bdd/docs/mapa-arquitectura.md`

Debe referenciar explícitamente la arquitectura de la Actividad 5 utilizando estos paths literales:

- `entregas/arquitectura/arquitectura-backend.md`
- `entregas/arquitectura/adr-001-recorte-backend.md`
- `entregas/arquitectura/c4-componentes.md`

También debe referenciar explícitamente:

- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`

Debe utilizar al menos un insumo narrativo primario real usando path literal desde:

- `actividades/insumos/caso-turnos-biblioteca.md`
- `actividades/insumos/entrevista-biblioteca-desgrabada.md`
- `actividades/insumos/notas-observacion-biblioteca.md`

El archivo `entregas/lab-bdd/docs/mapa-arquitectura.md` debe contener como mínimo las siguientes secciones literales:

## Feature elegida
## Arquitectura de partida
## Mapeo a codigo
## Archivos creados
## Secuencia de implementacion
## Steps y tests
## Riesgos y dudas

El archivo `entregas/lab-bdd/docs/mapa-arquitectura.md` debe mencionar explícitamente:

- `Actividad 5`
- `entregas/arquitectura/arquitectura-backend.md`
- `entregas/arquitectura/adr-001-recorte-backend.md`
- `entregas/arquitectura/c4-componentes.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `entregas/features/HU-01.feature`
- `entregas/lab-bdd/src/test/resources/features/HU-01.feature`

y al menos uno de:

- `actividades/insumos/caso-turnos-biblioteca.md`
- `actividades/insumos/entrevista-biblioteca-desgrabada.md`
- `actividades/insumos/notas-observacion-biblioteca.md`

En `## Arquitectura de partida` debe explicarse explícitamente que:

- la implementación en `entregas/lab-bdd/` reutiliza y materializa la arquitectura definida en la Actividad 5;
- no se introduce una arquitectura nueva;
- los paquetes y clases en `src/main/java/` representan la traducción concreta de dicha arquitectura.

En `## Mapeo a codigo` debe dejarse visible:

- cómo se traduce la arquitectura al código real;
- qué clases cumplen cada responsabilidad;
- qué paquetes representan cada componente o capa;
- qué equivalencias existen si los nombres usados no coinciden con controller, service, repository, use case o adapter.

En `## Steps y tests` debe explicarse explícitamente:

- qué comportamiento funcional valida Cucumber end-to-end;
- qué clases participan en las pruebas BDD;
- qué regla interna valida el test unitario aislado;
- qué clases participan en los tests unitarios;
- por qué el test unitario no duplica los escenarios BDD;
- qué lógica pertenece a domain o service.

Debe quedar visible la separación entre:

- validación funcional BDD con Cucumber;
- validación unitaria aislada de reglas internas de domain o service.

IMPORTANTE:

El archivo `entregas/lab-bdd/docs/mapa-arquitectura.md` debe contener de forma textual explícita líneas equivalentes a:

- `Referencia de modelo de dominio: entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `Referencia de modelo de dominio PlantUML: entregas/modelo-dominio/modelo-dominio-conceptual.puml`

También debe contener de forma textual explícita una línea equivalente a:

- `Entrada narrativa primaria utilizada: actividades/insumos/caso-turnos-biblioteca.md`

## Criterios de control

Verificar obligatoriamente:

- existe una única feature implementada;
- no se mezclan múltiples historias;
- no se agregó arquitectura nueva;
- los steps BDD ejecutan correctamente;
- existe bootstrap funcional de Cucumber;
- existen tests unitarios separados de los escenarios BDD;
- la feature vive en:
  - `src/test/resources/features/`;
- el código productivo vive en:
  - `src/main/java/`;
- los tests viven en:
  - `src/test/java/`;
- `mapa-arquitectura.md`:
  - menciona `entregas/lab-bdd/` explícitamente;
  - menciona la arquitectura de la Actividad 5;
  - menciona al menos un insumo narrativo con path completo desde `actividades/insumos/`;
- `./gradlew check` finaliza correctamente;
- `./scripts/preflight-actividad-06.sh` finaliza correctamente;
- no quedan clases demo innecesarias.

Verificar además que NO existan:

- `HealthController`
- `HealthService`
- `HealthRepository`
- `HealthResponse`
- `PingController`
- `HelloController`
- `DemoController`

ni endpoints dedicados únicamente a status o healthcheck.

Verificar además que:

- los nombres de clases y paquetes reflejen el dominio funcional real;
- la feature implementada represente una historia de usuario real derivada del backlog;
- exista trazabilidad visible entre:
  - feature;
  - modelo de dominio;
  - arquitectura;
  - código;
  - escenarios BDD;
  - test unitario.

Verificar además que `entregas/lab-bdd/docs/mapa-arquitectura.md` contenga literalmente:

- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`

y al menos uno de:

- `actividades/insumos/caso-turnos-biblioteca.md`
- `actividades/insumos/entrevista-biblioteca-desgrabada.md`
- `actividades/insumos/notas-observacion-biblioteca.md`

Si esas referencias no aparecen textualmente en el archivo final, la implementación se considera inválida aunque compile.

## Ejemplo minimo de salida

- `entregas/lab-bdd/src/main/java/...`
- `entregas/lab-bdd/src/test/java/...`
- `entregas/lab-bdd/src/test/resources/features/HU-01.feature`
- `entregas/lab-bdd/docs/mapa-arquitectura.md`
- `./gradlew check`
- `./scripts/preflight-actividad-06.sh`

## Salida esperada

El skill escribe o modifica código real dentro del scaffold existente en `entregas/lab-bdd/`.

El uso del skill escribe o modifica código real en:

- `entregas/lab-bdd/src/main/java/`
- `entregas/lab-bdd/src/test/java/`
- `entregas/lab-bdd/src/test/resources/features/`

La salida principal debe quedar implementada dentro de:

- `entregas/lab-bdd/`

La implementación debe dejar:

- código productivo real;
- steps BDD reales;
- tests unitarios reales;
- bootstrap funcional de Cucumber;
- `./gradlew check` en verde;
- `./scripts/preflight-actividad-06.sh` en OK.

