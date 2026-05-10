## Feature elegida
HU-01: Como estudiante, quiero consultar turnos disponibles por día y franja para elegir una franja válida.

## Arquitectura de partida
La implementación en `entregas/lab-bdd/` reutiliza y materializa la arquitectura definida en la Actividad 5, sin introducir una arquitectura nueva. Los paquetes y clases en `src/main/java/` representan la traducción concreta de dicha arquitectura.
Referencia: entregas/arquitectura/arquitectura-backend.md
Referencia: entregas/arquitectura/adr-001-recorte-backend.md
Referencia: entregas/arquitectura/c4-componentes.md

## Mapeo a codigo
El `TurnoService` actúa como el 'service' dentro de la arquitectura de la Actividad 5, conteniendo la lógica de negocio para la consulta de turnos. No hay un 'controller' explícito ya que la interacción es directa desde los `@When` de Cucumber, que simulan la consulta.

## Archivos creados
- `entregas/lab-bdd/src/main/java/ar/edu/fiuba/is1/labbdd/service/TurnoService.java`
- `entregas/lab-bdd/src/test/java/ar/edu/fiuba/is1/labbdd/bdd/TurnoSteps.java`
- `entregas/lab-bdd/src/test/java/ar/edu/fiuba/is1/labbdd/service/TurnoServiceTest.java`
- `entregas/lab-bdd/src/test/resources/features/HU-01.feature`

## Secuencia de implementacion
1. Eliminación de las clases y tests demo del scaffold.
2. Sustitución del archivo de feature demo por `HU-01.feature`.
3. Creación del `TurnoService` para contener la lógica de consulta de turnos.
4. Implementación de `TurnoSteps` para conectar la feature BDD con el `TurnoService`.
5. Creación del `TurnoServiceTest` para testear la lógica de negocio del `TurnoService` de forma unitaria.

## Steps y tests
Cucumber valida el comportamiento funcional end-to-end de la consulta de turnos. El `TurnoSteps` conecta los escenarios BDD con el `TurnoService` para obtener los turnos disponibles. El test unitario `TurnoServiceTest` valida que la regla interna de `TurnoService` de devolver turnos solo para el día martes funciona correctamente. Este test unitario no duplica los escenarios BDD, ya que se enfoca en una regla de negocio específica del servicio, mientras que Cucumber valida el flujo completo de la característica.

## Riesgos y dudas
- Si la lógica de selección de días en `TurnoService` se vuelve más compleja, podría requerir un `TurnoRepository` dedicado o un `Domain` más rico.
- La simulación de turnos disponibles es mínima, un sistema real necesitaría una persistencia o un origen de datos más robusto.

Referencia de modelo de dominio: entregas/modelo-dominio/modelo-dominio-conceptual.md
Referencia de modelo de dominio PlantUML: entregas/modelo-dominio/modelo-dominio-conceptual.puml
Entrada narrativa primaria utilizada: actividades/insumos/caso-turnos-biblioteca.md