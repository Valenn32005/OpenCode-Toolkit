---
name: disenar-arquitectura-backend
description: El skill disenar-arquitectura-backend sirve para transformar insumos funcionales (backlog, features y modelo de dominio conceptual) en un primer recorte de arquitectura backend, documentado y trazable, sin entrar en implementación. Se usa cuando ya hay claridad funcional inicial y se necesita bajar eso a decisiones arquitectónicas, responsabilidades por capa y diagramas C4.
---

## Objetivo

- Definir una base arquitectónica inicial del backend que:
    - Tome historias priorizadas como recorte activo.
    - Establezca decisiones de arquitectura justificadas.
    - Organice responsabilidades por capas.
    - Genere diagramas C4 documentales.
    - Mantenga trazabilidad explícita entre historias, reglas del dominio y decisiones técnicas.

## Insumos esperados

- `entregas/backlog/historias-usuario.md` (obligatorio)
- `entregas/features/HU-01.feature` (obligatorio)
- `entregas/modelo-dominio/modelo-dominio-conceptual.md` (obligatorio)
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml` (obligatorio)
- `actividades/insumos/requisitos-biblioteca.md` (obligatorio)
- al menos uno entre:
    - `actividades/insumos/caso-turnos-biblioteca.md`
    - `actividades/insumos/entrevista-biblioteca-desgrabada.md`
    - `actividades/insumos/notas-observacion-biblioteca.md`

## Instrucciones

1. Leer los inputs obligatorios.

2. Definir el recorte funcional:
   - seleccionar entre 2 y 4 historias de usuario priorizadas.

3. Cruzar la información:
   - relacionar historias con features, modelo de dominio y evidencia.

4. Detectar inconsistencias:
   - no resolverlas en silencio;
   - registrar todo en `## Riesgos y dudas`.

5. Tomar decisiones de arquitectura:
   - definir estructura general del backend (capas, alcance y límites);
   - justificar cada decisión con trazabilidad.

6. Definir responsabilidades por capa:
   - Controller, Service, Domain y Repository;
   - asociarlas a historias y reglas.

7. Construir trazabilidad:
   - vincular historias, evidencia, decisiones y artefactos.

8. Generar artefactos obligatorios y guardarlos en estas rutas:

   - `entregas/arquitectura/arquitectura-backend.md`
   - `entregas/arquitectura/adr-001-recorte-backend.md`
   - `entregas/arquitectura/c4-contexto.md`
   - `entregas/arquitectura/c4-contenedores.md`
   - `entregas/arquitectura/c4-componentes.md`

   Reglas:
   - los C4 deben usar Mermaid inline;
   - los C4 son documentales (no reemplazan código ni contratos HTTP).

9. Validar restricciones:

   - no incluir código ni pseudocódigo;
   - no incluir SQL ni modelos ER;
   - no incluir UI ni Storybook;
   - no referenciar otros repos;
   - no dejar decisiones sin trazabilidad;
   - no crear componentes sin vínculo a historias o evidencia;
   - no generar diagramas sin propósito.

## Formato de salida

La respuesta DEBE seguir EXACTAMENTE esta estructura y no agregar texto fuera de ella:

---

## 1. Archivo Markdown arquitectura-backend.md

Ruta:
entregas/arquitectura/arquitectura-backend.md

Contenido EXACTO:

## Alcance tecnico
## Inputs usados
## Historias priorizadas tomadas como base
## Decisiones de arquitectura
## Responsabilidades por capa
## Mapa de trazabilidad
## Riesgos y dudas
## Referencias a Markdowns

Requisitos:

- `## Inputs usados` debe incluir todos los inputs mínimos.
- `## Historias priorizadas tomadas como base` debe incluir entre 2 y 4 HU-*.
- Debe referenciar explícitamente:
  - `adr-001-recorte-backend.md`
  - `c4-contexto.md`
  - `c4-contenedores.md`
  - `c4-componentes.md`

- ejemplo dummy:

## Inputs usados

- `entregas/backlog/historias-usuario.md`
- `entregas/features/HU-01.feature`
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `actividades/insumos/requisitos-biblioteca.md`
- `actividades/insumos/entrevista-biblioteca-desgrabada.md`

## Historias priorizadas tomadas como base

- `HU-01`: consultar disponibilidad.
- `HU-02`: confirmar reserva.

## Responsabilidades por capa

| Capa | Responsabilidad principal | Inputs del dominio |
| --- | --- | --- |
| Controller | recibir requests y devolver respuestas | `HU-01`, `HU-02` |
| Service | orquestar reglas de aplicacion | `RF-02`, `RN-01` |
| Domain | concentrar conceptos y reglas del problema | modelo conceptual |
| Repository | persistir y recuperar agregados relevantes | trazabilidad a reglas |

## Mapa de trazabilidad

| Historia / evidencia | Decision | Artefacto |
| --- | --- | --- |
| `HU-01`, `RF-02` | consulta publica de disponibilidad | `c4-contexto.md` |
| `HU-02`, `RN-01` | orquestacion en capa service | `c4-componentes.md` |

## Referencias a Markdowns

- ADR principal: `adr-001-recorte-backend.md`
- Diagrama de contexto: `c4-contexto.md`
- Diagrama de contenedores: `c4-contenedores.md`
- Diagrama de componentes: `c4-componentes.md`

---

## 2. Archivo Markdown adr-001-recorte-backend.md

- El foco de esta ADR es dejar explicito el recorte backend elegido y por que conviene para esta iteracion.

Ruta:
entregas/arquitectura/adr-001-recorte-backend.md

Contenido EXACTO:

## Contexto
## Decision
## Consecuencias

---

## 3. Archivo Markdown c4-contexto.md

Ruta:
entregas/arquitectura/c4-contexto.md

Contenido:

- ## Proposito
- Explicar el sistema bajo estudio, sus actores y sistemas externos relevantes.

Ejemplo mínimo:

```mermaid
flowchart LR
  Actor --> Sistema

```

## 4. Archivo Markdown c4-contenedores.md

Ruta:
entregas/arquitectura/c4-contenedores.md

Contenido:

- ## Proposito
- Mostrar la estructura de alto nivel del sistema: cliente, backend y persistencia.

Ejemplo mínimo:

```mermaid
flowchart LR
  Cliente --> Backend
  Backend --> BaseDeDatos
```

## 5. Archivo Markdown c4-componentes.md

Ruta:
entregas/arquitectura/c4-componentes.md

Contenido:

- ## Proposito
- al menos un bloque Mermaid inline (Mostrar los componentes internos del backend: Controller, Service, Domain y Repository.
)

Ejemplo mínimo:

```mermaid
flowchart LR
  Controller --> Service
  Service --> Domain
  Service --> Repository
```

## Checklist de calidad (OBLIGATORIO)

- [ ] Se utilizaron todos los inputs mínimos obligatorios
- [ ] Se usaron entre 2 y 4 historias priorizadas (HU-*)
- [ ] Se utilizó al menos un archivo HU-*.feature
- [ ] Se incluyó al menos un insumo narrativo (entrevista, caso o notas)
- [ ] Se definió claramente el recorte funcional del backend
- [ ] Se tomaron decisiones de arquitectura justificadas
- [ ] Se definieron responsabilidades por capa (Controller, Service, Domain, Repository)
- [ ] Existe trazabilidad entre historias, evidencia y decisiones de arquitectura
- [ ] Se generó el archivo `arquitectura-backend.md` con todas sus secciones
- [ ] Se generó la ADR `adr-001-recorte-backend.md`
- [ ] Se generaron los 3 diagramas C4:
  - [ ] `c4-contexto.md`
  - [ ] `c4-contenedores.md`
  - [ ] `c4-componentes.md`
- [ ] Los C4 incluyen al menos un diagrama Mermaid cada uno
- [ ] `arquitectura-backend.md` referencia explícitamente:
  - [ ] `adr-001-recorte-backend.md`
  - [ ] `c4-contexto.md`
  - [ ] `c4-contenedores.md`
  - [ ] `c4-componentes.md`
- [ ] Se incluyó la sección `## Riesgos y dudas`
- [ ] Se registraron inconsistencias sin resolverlas en silencio
- [ ] se escribieron los archivos en las rutas correspondientes:
   - `entregas/arquitectura/arquitectura-backend.md`
   - `entregas/arquitectura/adr-001-recorte-backend.md`
   - `entregas/arquitectura/c4-contexto.md`
   - `entregas/arquitectura/c4-contenedores.md`
   - `entregas/arquitectura/c4-componentes.md`
 
## Criterios de calidad

- No incluir código ni pseudocódigo.
- No incluir SQL, schemas ni modelos ER.
- No incluir pantallas, UI ni decisiones de Storybook.
- No referenciar otros repos (TPI, TPG, etc.).
- No inventar información que no esté en los insumos.
- No dejar decisiones sin trazabilidad a historias o evidencia.
- No definir componentes sin justificación funcional.
- No generar diagramas C4 sin propósito claro.
- Mantener todo a nivel conceptual y documental.
- Justificar cada decisión de arquitectura con al menos una historia o evidencia.
- Registrar explícitamente supuestos cuando falte información.
- Priorizar claridad y trazabilidad por sobre completitud técnica.

