# Actividad 06 - Evidencia.

## Entorno de prueba

- Sistema operativo: macOS 26.3.1
- Version de OpenCode: 1.2.27
- Editor/IDE usado: VSCode 1.105.1
- Branch utilizada: `actividad-06`

## Skill creado

1. **implementar-feature-bdd**
   - Ubicación: `.opencode/skills/implementar-feature-bdd/SKILL.md`
   - Función: transformar una feature priorizada y la arquitectura definida en actividades anteriores en una implementación mínima ejecutable sobre el scaffold BDD provisto.
   - Salida: modificación de código real en `src/main/java`, `src/test/java`, `src/test/resources/features` y actualización de `docs/mapa-arquitectura.md`.

## Proveedores usados

- Probe la skill utilizando github copilot con Claude Haiku 4.5.
- Para validar la versión final del skill utilicé el LLM provisto por la cátedra mediante LiteLLM, seleccionando los modelos disponibles en `/models`.
- La validación final se realizó luego de pasar correctamente el script:
  - `./scripts/preflight-actividad-06.sh`

## Scaffold base recibido

El scaffold recibido ya incluía configuración funcional de Gradle, Spring Boot, Cucumber y JUnit. Esto permitió concentrar el trabajo en la implementación de la feature y no en el setup técnico del proyecto.

## Feature elegida

La feature seleccionada fue `HU-01.feature: Consultar turnos disponibles`.

Se eligió esta feature porque representa una slice funcional pequeña, concreta y prioritaria del dominio de turnos de biblioteca. Además, permite implementar un flujo completo de punta a punta sobre el scaffold provisto sin incorporar complejidad innecesaria.

La consulta de turnos disponibles también resultó adecuada para una primera implementación BDD porque:
- permite modelar entidades y responsabilidades simples;
- facilita separar dominio, servicio y persistencia en memoria;
- puede validarse claramente mediante escenarios Cucumber;
- habilita un test unitario sobre reglas internas sin duplicar el comportamiento cubierto por BDD;
- deja una base extensible para futuras funcionalidades de reserva y gestión de turnos del Ejercicio 3.

## Arquitectura de partida

La implementación reutiliza la arquitectura definida en la Actividad 5 respetando componentes, responsabilidades y separación entre dominio, aplicación y testing.

## Ejecucion de pruebas

Se ejecutó satisfactoriamente el comando `./gradlew check`, validando tanto los escenarios de Cucumber como los tests unitarios de JUnit.

El test unitario implementado en la capa de **Service/Dominio** 

## Iteraciones realizadas

### implementar-feature-bdd

El skill fue probado iterativamente ejecutándolo sobre el scaffold `entregas/lab-bdd/` utilizando distintas variantes de prompts.

Durante las iteraciones se verificó que:
- se reemplazara correctamente la demo base.
- la implementación utilizara una única feature.
- se escribiera código real en `src/main/java/`.
- se generaran steps BDD en `src/test/java/`.
- se mantuviera la feature en `src/test/resources/features/`.
- se respetara la arquitectura definida previamente.
- `./gradlew check` finalizara correctamente.

## Sesion compartida

- Link a la sesión compartida utilizada para probar la skill: [https://opncd.ai/share/dCwS0uG8]



