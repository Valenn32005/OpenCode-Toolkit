# Actividad 01 - Evidencia.

## Entorno

- Sistema operativo: macOS 26.3.1
- Version de OpenCode: 1.2.27
- Editor/IDE usado: VSCode 1.105.1

## Skills creados

1. **armar-minuta**  

   - Ubicación: `.opencode/skills/armar-minuta/SKILL.md`  
   - Función: El skill transforma notas desordenadas de una reunion en una minuta clara y reusable.
   - salida: `entregas/minutas/`.

2. **preparar-entrevista**  
   - Ubicación: `.opencode/skills/preparar-entrevista/SKILL.md`  
   - Función: El skill ayuda a preparar entrevistas con personas usuarias o referentes de negocio, aplicando principios de Bartyzel.  
   - salida: `entregas/entrevistas/`.

## Sesion compartida

- Link a la sesión compartida utilizada para probar los skills: https://opncd.ai/share/BtgWbl73

## Iteraciones realizadas

### armar-minuta
- Probado con `2026-03-12-meeting-arranque-is1.md` con el mensaje:
  - "usar skill armar-minuta con actividades/insumos/2026-03-12-meeting-arranque-is1.md respetando los Criterios de calidad"
- No se probo con insumos propios.
- Se agrego un enlistado de los participantes, un sector con las dudas e Ideas como opcionales.
- Se ajusto con criterios de calidad en la cual se exige: nombre de archivo para consistencia y reuso, respetar el archivo ingresado, no inventar informacion y claridad en cada seccion. 
- Salida generada: `entregas/minutas/2026-03-12-meet-arranque-is1.md`

### preparar-entrevista
- Probado con `caso-turnos-biblioteca.md` con el mensaje:
  - "usar skill preparar-entrevista con actividades/insumos/caso-turnos-biblioteca.md respetando los Criterios de calidad"
- No se probo con insumos propios.
- Se definieron Hipotesis de necesidad, tipos de preguntas y plan de entrevista, evitando preguntas sugestivas.
- Se ajusto con criterios de calidad en la cual se exige: utilizar las ideas de bartyzel, Combinar preguntas abiertas, acotadas y cerradas, no inventar informacion y claridad en cada seccion. 
- Salida generada: `entregas/entrevistas/2026-03-21-preparacion-entrevista-turnos-biblioteca.md`

### Extra

- Probe las skills utilizando github copilot con Claude Haiku 4.5.
- Corregi todos los errores de mis skills con github copilot y luego de darme OK al utlizar: ./scripts/preflight-actividad-01.sh
- Probe mis skills con Opencode dado por la catedra.