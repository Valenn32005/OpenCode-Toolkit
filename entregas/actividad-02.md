# Actividad 02 - Evidencia.

## Entorno de prueba

- Sistema operativo: macOS 26.3.1
- Version de OpenCode: 1.2.27
- Editor/IDE usado: VSCode 1.105.1

## Proveedores usados

- Probe las skills utilizando github copilot con Claude Haiku 4.5.
- Corregi todos los errores de mis skills con github copilot y luego de darme OK al utilizar: ./scripts/preflight-actividad-02.sh
- Probe mis skills con Opencode dado por la catedra.

## Skills creados

1. **mapear-interesados-onion**  
   - Ubicación: `.opencode/skills/mapear-interesados-onion/SKILL.md`
   - Función: Permite identificar interesados a partir de insumos incompletos, desordenados o ambiguos, y organizarlos utilizando el Onion Model.
   - salida: `entregas/interesados/`

2. **modelar-historia-dominio**  
   - Ubicación: `.opencode/skills/modelar-historia-dominio/SKILL.md`
   - Función: Permite reconstruir un escenario de trabajo a partir de notas desordenadas y generar una historia de dominio clara, acotada, reutilizable y representada de forma pictográfica.
   - salida: `entregas/historias-dominio/`

## Sesión compartida

- Link a la sesión compartida utilizada para probar la skill mapear-interesados-onion: https://opncd.ai/share/nnjsUYJ7

- Link a la sesión compartida utilizada para probar la skill modelar-historia-dominio: https://opncd.ai/share/m40TEv6M

## Iteraciones realizadas

### mapear-interesados-onion
- Probado con `entrevista-biblioteca-desgrabada.md` con el mensaje:
  - "usar skill mapear-interesados-onion con actividades/insumos/entrevista-biblioteca-desgrabada.md respetando los Criterios de calidad e incluir las secciones del markdown"
- No se probo con insumos propios.
- Se agregó estructura clara para el registro de interesados (tabla con identificador, nombre, capa, relación, justificación y estado).
- Se incorporó clasificación en capas para el modelo del Onion Model: Our System, Containing System, Wider Environment.
- Se agregó control para evitar duplicados y solapamientos.
- Se limitó la cantidad de interesados y la longitud de las justificaciones.
- Se reforzó la distinción entre interesados explícitos, inferidos y dudosos.
- Se ajusto con criterios de calidad.
- Salida generada: `entregas/interesados/`

### modelar-historia-dominio
- Probado con `caso-turnos-biblioteca.md` con el mensaje:
  - "usar skill modelar-historia-dominio con actividades/insumos/notas-observacion-biblioteca.md respetando los Criterios de calidad e incluir las secciones del markdown"
- No se probo con insumos propios.
- Se definió el enfoque en un único escenario (flujo principal / happy path).
- Se incorporó formato obligatorio de pasos: Actor — acción — objeto.
- Se limitaron actores, objetos y cantidad de pasos.
- Se agregó control explícito para evitar mezclar múltiples procesos.
- Se incorporaron reglas para asegurar consistencia entre historia y diagrama.
- Se definió el uso de DomainStory-PlantUML como formato de salida.
- Se ajusto con criterios de calidad.
- Salida generada: `entregas/historias-dominio/`

