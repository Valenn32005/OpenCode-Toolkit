# Mapa de arquitectura a BDD

## Feature elegida

- `HU-01`: Health del scaffold.
- Fuente: `entregas/lab-bdd/src/test/resources/features/HU-01.feature`.

## Arquitectura de partida

- El scaffold materializa una arquitectura simple por capas: `controller`, `service`, `domain` y `repository`.
- La Actividad 5 pide explicitar responsabilidades por capa. Si en esa actividad se usaron otros nombres, la equivalencia debe quedar escrita antes de codificar.
- La referencia documental sigue siendo `entregas/arquitectura/arquitectura-backend.md`, `entregas/arquitectura/adr-001-recorte-backend.md` y `entregas/arquitectura/c4-componentes.md`.

## Mapeo a codigo

| Rol | Clase o paquete sugerido | Responsabilidad |
| --- | --- | --- |
| Controller | `ar.edu.fiuba.is1.labbdd.controller.HealthController` | expone el caso de uso por HTTP |
| Service | `ar.edu.fiuba.is1.labbdd.service.HealthService` | valida la respuesta del repositorio y decide el estado final |
| Domain | `ar.edu.fiuba.is1.labbdd.domain.HealthResponse` | representa la respuesta observable del endpoint |
| Repository | `ar.edu.fiuba.is1.labbdd.repository.HealthRepository` | devuelve el estado base en memoria |

## Archivos creados

- `src/main/java/ar/edu/fiuba/is1/labbdd/LabBddApplication.java`
- `src/main/java/ar/edu/fiuba/is1/labbdd/controller/HealthController.java`
- `src/main/java/ar/edu/fiuba/is1/labbdd/domain/HealthResponse.java`
- `src/main/java/ar/edu/fiuba/is1/labbdd/repository/HealthRepository.java`
- `src/main/java/ar/edu/fiuba/is1/labbdd/service/HealthService.java`
- `src/test/java/ar/edu/fiuba/is1/labbdd/bdd/CucumberIT.java`
- `src/test/java/ar/edu/fiuba/is1/labbdd/bdd/CucumberSpringConfiguration.java`
- `src/test/java/ar/edu/fiuba/is1/labbdd/bdd/HealthSteps.java`
- `src/test/java/ar/edu/fiuba/is1/labbdd/service/HealthServiceTest.java`

## Secuencia de implementacion

1. Levantar el scaffold y verificar que `./gradlew check` funciona sin tocar el setup tecnico.
2. Elegir una sola `HU-*.feature` priorizada del backlog y reemplazar la demo por esa historia.
3. Ajustar `controller`, `service`, `domain` y `repository` para materializar la arquitectura de la Actividad 5.
4. Completar los step definitions en español para el flujo observable.
5. Agregar o ajustar un test unitario aislado para una regla interna de `service` o `domain`.

## Steps y tests

- Cucumber valida el comportamiento observable del endpoint REST y la integración del scaffold.
- El test unitario valida una regla interna de negocio o de validación dentro de `service` o `domain`.
- No deben duplicar exactamente el mismo check: el escenario BDD mira el flujo completo y el unit test mira la regla aislada.

## Riesgos y dudas

- Si la arquitectura elegida en la Actividad 5 no usa estos nombres, escribir primero la equivalencia y luego el mapeo a clases.
- No mezclar dos historias en el mismo lab.
- Si una regla no se puede aislar en el controller, moverla a `service` o `domain` antes de testearla.
