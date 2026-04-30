# Actividad 05 - Evidencia.

## Entorno de prueba

- Sistema operativo: macOS 26.3.1
- Version de OpenCode: 1.2.27
- Editor/IDE usado: VSCode 1.105.1
- Branch utilizada: `actividad-05`

## Proveedores usados

- Probe la skill utilizando github copilot con Claude Haiku 4.5.
- Para validar la versión final del skill utilicé el LLM provisto por la cátedra mediante LiteLLM, seleccionando los modelos disponibles en `/models`.
- La validación final se realizó luego de pasar correctamente el script:
  - `./scripts/preflight-actividad-05.sh`

## Skill creado

1. **disenar-arquitectura-backend**  
  - Ubicación: `.opencode/skills/disenar-arquitectura-backend/SKILL.md`
  - Función: El skill disenar-arquitectura-backend sirve para transformar insumos funcionales (backlog, features y modelo de dominio conceptual) en un primer recorte de arquitectura backend, documentado y trazable, sin entrar en implementación. Se usa cuando ya hay claridad funcional inicial y se necesita bajar eso a decisiones arquitectónicas, responsabilidades por capa y diagramas C4.
  - salida:
    - `entregas/arquitectura/arquitectura-backend.md`
    - `entregas/arquitectura/adr-001-recorte-backend.md`
    - `entregas/arquitectura/c4-contexto.md`
    - `entregas/arquitectura/c4-contenedores.md`
    - `entregas/arquitectura/c4-componentes.md`

## Sesion compartida

- Link a la sesión compartida utilizada para probar la skill disenar-arquitectura-backend: [https://opncd.ai/share/rY2AD74r]

## Iteraciones realizadas

### disenar-arquitectura-backend

- Probado con el mensaje:
"""
Ejecutar completamente el skill disenar-arquitectura-backend utilizando los siguientes inputs:

- entregas/backlog/historias-usuario.md
- entregas/features/HU-01.feature
- entregas/modelo-dominio/modelo-dominio-conceptual.md
- entregas/modelo-dominio/modelo-dominio-conceptual.puml
- actividades/insumos/requisitos-biblioteca.md
- actividades/insumos/caso-turnos-biblioteca.md

Escribir estos archivos en sus rutas correspondientes:

- `entregas/arquitectura/arquitectura-backend.md`
- `entregas/arquitectura/adr-001-recorte-backend.md`
- `entregas/arquitectura/c4-contexto.md`
- `entregas/arquitectura/c4-contenedores.md`
- `entregas/arquitectura/c4-componentes.md`

Cumplir checklist y criterios de calidad.
"""

- Forma de prueba:
  - Se verificó que el skill generara todos los artefactos obligatorios (arquitectura, ADR y C4).
  - Se controló que se respetara el formato de salida exacto.
  - Se revisó la trazabilidad entre historias, reglas y decisiones.

- Historias priorizadas utilizadas:
  - `HU-01`: consultar disponibilidad de turnos.
  - `HU-02`: solicitar turno.
  - Se eligieron porque representan el flujo mínimo funcional del sistema (consulta + acción principal).

- Decisiones y tensiones registradas:
  - Uso de arquitectura en capas para separar responsabilidades.
  - Definición de un backend desacoplado de la UI.
  - Dudas sobre autenticación y concurrencia registradas en:
    - `adr-001-recorte-backend.md`
    - diagramas C4 (especialmente en componentes y contenedores).

- Insumos propios:
  - No se agregaron insumos adicionales en `entregas/insumos/actividad-05/`.

