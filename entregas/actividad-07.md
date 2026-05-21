# Actividad 07 - Evidencia.

## Entorno de prueba

- Sistema operativo: macOS 26.3.1
- Version de OpenCode: 1.15.5
- Editor/IDE usado: VSCode 1.105.1
- Branch utilizada: `actividad-07`

## Proveedores usados

- Probe la skill utilizando github copilot con Claude Haiku 4.5.
- Para validar la versión final del skill utilicé el LLM provisto por la cátedra mediante LiteLLM, seleccionando los modelos disponibles en `/models`.
- La validación final se realizó luego de pasar correctamente el script:
  - `./scripts/preflight-actividad-07.sh`

## Skill creado
1. **derivar-modelo-er**
   - Ubicación: `.opencode/skills/derivar-modelo-er/SKILL.md`
   - Función: Deriva un modelo ER en Mermaid a partir del modelo de dominio conceptual, contrastando backlog, features y evidencia primaria. Produce entidades persistentes, relaciones con cardinalidades y atributos con tipo de dato visible por columna, manteniendo trazabilidad explícita. Los actores humanos del dominio (como Estudiante o Bibliotecario) se evalúan como posibles entidades fuertes y no se descartan por defecto.
   - Salida: `entregas/modelo-er/modelo-er.md`

## Sesion compartida

- Link a la sesión compartida utilizada para probar la skill: [https://opncd.ai/share/SlKvESTE]

## Iteraciones realizadas

### derivar-modelo-er

Se ejecutó el skill con el prompt detallado arriba. El modelo generado incluye tipos de dato explícitos por columna (string, datetime) en la tabla `## Atributos y tipos` y en el bloque Mermaid, sin usar tipos técnicos como uuid o SQL.

Los actores humanos del dominio (Estudiante y Bibliotecario) no fueron descartados por su rol. Ambos fueron evaluados como entidades fuertes dado que poseen identidad propia y atributos persistentes evidenciados en las historias de usuario y en caso-turnos-biblioteca.md.

- Probado con el mensaje:
"""
Usá el skill `derivar-modelo-er` para derivar un modelo Entidad–Relación (DER)
a partir del modelo de dominio conceptual del sistema de turnos de biblioteca.

Tomá como recorte funcional activo las historias de usuario y features
priorizadas en:
- `entregas/backlog/historias-usuario.md`
- `entregas/features/`

Contrastá ese recorte con:
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `actividades/insumos/requisitos-biblioteca.md`
- al menos un insumo primario narrativo.

Identificá:
- entidades persistentes del dominio (sin descartar interesados con identidad),
- relaciones y cardinalidades explícitas,
- atributos relevantes con tipo de dato visible (conceptual).

Registrá inconsistencias o faltantes de evidencia en `## Dudas abiertas`
y mantené trazabilidad visible entre historias, evidencia y modelo.

Escribi el archivo en la ruta: `entregas/modelo-er/modelo-er.md`
"""




