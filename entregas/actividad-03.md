# Actividad 03 - Evidencia.

## Entorno de prueba

- Sistema operativo: macOS 26.3.1
- Version de OpenCode: 1.2.27
- Editor/IDE usado: VSCode 1.105.1

## Proveedores usados

- Probe la skill utilizando github copilot con Claude Haiku 4.5.
- Corregi todos los errores de mi skill con github copilot y luego de darme OK al utilizar: ./scripts/preflight-actividad-03.sh
- Probe mi skill con el litellm dado por la catedra.

## Skill creado

1. **derivar-historias-y-features**  
   - Ubicación: `.opencode/skills/derivar-historias-y-features/SKILL.md`
   - Función: tomar evidencia de descubrimiento y requisitos, convertirla en historias de usuario con trazabilidad visible y producir archivos .feature 1:1 para las historias priorizadas.
   - salida: `entregas/backlog/` y `entregas/features/` 

## Sesión compartida

- Link a la sesión compartida utilizada para probar la skill derivar-historias-y-features: [https://opncd.ai/share/SwFDYYfO]

## Iteraciones realizadas

### derivar-historias-y-features
- Probado con `notas-observacion-biblioteca.md` con el mensaje:
  - "usar skill derivar-historias-y-features con actividades/insumos/requisitos-biblioteca.md y actividades/insumos/caso-turnos-biblioteca.md respetando los Criterios de calidad y cumpliendo con el checklist de calidad."
- No se probo con insumos propios.
- Se marco una consistencia 1:1 entre historias priorizadas y archivos .feature.
- Se perfecciono la calidad de la trazabilidad entre evidencia, historias y features.
- Se genero trazabilidad visible entre historia, evidencia y feature.
- Se hizo uso explícito de INVEST.
- Se genero checklist y criterios de calidad.
- Se ajusto con criterios de calidad.
- Salida generada: 
  - `entregas/backlog/historias-usuario.md`  
  - `entregas/features/HU-XX.feature`  

