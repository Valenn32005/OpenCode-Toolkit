# Actividad 04 - Evidencia.

## Entorno de prueba

- Sistema operativo: macOS 26.3.1
- Version de OpenCode: 1.2.27
- Editor/IDE usado: VSCode 1.105.1

## Proveedores usados

- Probe la skill utilizando github copilot con Claude Haiku 4.5.
- Corregi todos los errores de mi skill con github copilot y luego de darme OK al utilizar: ./scripts/preflight-actividad-04.sh
- Probe mi skill con el LiteLLM dado por la catedra.

## Skill creado

1. **modelar-dominio-conceptual**  
  - Ubicación: `.opencode/skills/modelar-dominio-conceptual/SKILL.md`
  - Función: Construye un modelo de dominio conceptual a partir del backlog vigente, historias priorizadas, features y evidencia primaria.
  - salida:
    - `entregas/modelo-dominio/modelo-dominio-conceptual.md`
    - `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
    - `entregas/modelo-dominio/modelo-dominio-conceptual.png`

## Sesión compartida

- Link a la sesión compartida utilizada para probar la skill modelar-dominio-conceptual: [https://opncd.ai/share/RTiQXO31]

## Iteraciones realizadas

### modelar-dominio-conceptual

- Probado con el mensaje:
  - "usar skill modelar-dominio-conceptual con entregas/backlog/historias-usuario.md, actividades/insumos/requisitos-biblioteca.md, actividades/insumos/caso-turnos-biblioteca.md y entregas/features/HU-01.feature respetando los Criterios de calidad, cumpliendo con el checklist de calidad y corroborando que se hayan generado las salidas esperadas."

- No se probo con insumos propios.
- Se utilizó al menos un HU-*.feature asociado a una historia priorizada.
- Se incluyó evidencia primaria (caso narrativo del dominio).
- Se tomó el backlog como recorte de trabajo activo.
- Se identificaron clases conceptuales, asociaciones y atributos sin caer en implementación.
- Se aseguró trazabilidad explícita entre historias, evidencia y modelo.
- Se detectaron posibles inconsistencias y se reflejaron en la sección **Dudas abiertas**.
- Se generaron los siguientes artefactos:
  - `entregas/modelo-dominio/modelo-dominio-conceptual.md`
  - `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
  - `entregas/modelo-dominio/modelo-dominio-conceptual.png`
- Se validó:
  - coherencia entre backlog, features y evidencia
  - nivel conceptual del modelo
  - cumplimiento del checklist de calidad

