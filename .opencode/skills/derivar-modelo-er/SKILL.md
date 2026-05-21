---
name: derivar-modelo-er
description: Skill para derivar un modelo Entidad–Relación (DER) en Mermaid a partir de un modelo de dominio conceptual, contrastándolo con backlog, features y evidencia primaria. Conviene usarlo cuando se necesita pasar de un entendimiento conceptual del dominio a un modelo ER con entidades persistentes, relaciones, cardinalidades y atributos tipados, manteniendo trazabilidad explícita y registrando dudas sin resolverlas en silencio.
---

## Objetivo

Transformar el modelo de dominio conceptual en un modelo Entidad–Relación (DER), usando backlog y features como **recorte funcional activo**, y contrastando las decisiones con evidencia primaria y reglas del caso, manteniendo trazabilidad explícita y registrando dudas abiertas.

## Insumos esperados

Inputs mínimos obligatorios:

- `entregas/backlog/historias-usuario.md`
- `entregas/features/HU-*.feature`
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `actividades/insumos/requisitos-biblioteca.md`
- Al menos **un insumo primario narrativo**:
  - `actividades/insumos/caso-turnos-biblioteca.md`
  - `actividades/insumos/entrevista-biblioteca-desgrabada.md`
  - `actividades/insumos/notas-observacion-biblioteca.md`

Si algún insumo no está disponible, debe registrarse explícitamente en
`## Dudas abiertas`.

## Actores del dominio

El skill debe identificar los actores del dominio involucrados en las historias y en la evidencia primaria, incluyendo actores **humanos** y organizacionales. Si un actor humano u organizacional posee identidad propia y atributos persistentes en el dominio, debe considerarse como posible **entidad fuerte** del modelo ER y **no descartarse automáticamente por su rol**.

## Instrucciones

1. Leer el backlog y las features para definir el **recorte funcional activo**.
2. Contrastar ese recorte con:
   - el modelo de dominio conceptual,
   - los insumos primarios narrativos,
   - y las reglas explícitas del caso.
3. Identificar entidades del dominio con **identidad y persistencia**.
   - No descartar interesados solo por su rol si tienen atributos o identidad.

4. Para cada entidad identificada como persistente, justificar explícitamente
   su inclusión mediante:
   - tipo de entidad (fuerte / débil / asociativa),
   - evidencia visible,
   - justificación breve basada en identidad y persistencia.

   Ninguna entidad persistente puede incluirse sin evidencia y justificación.

5. Identificar relaciones entre entidades y explicitar:
   - cardinalidades,
   - relaciones con atributos propios si el dominio lo indica.

6. Definir atributos relevantes para cada entidad con un **tipo de dato visible**
   (conceptual, no técnico).  
   Si el tipo no es claro, debe marcarse como duda.

7. Registrar inconsistencias, ambigüedades o faltantes de evidencia en
   `## Dudas abiertas`, sin resolverlos en silencio.

8. Generar un DER coherente con:
   - las tablas del modelo,
   - el vocabulario del dominio,
   - y el recorte funcional activo.

9. Si hay conflictos entre backlog, features, modelo de dominio conceptual y
   evidencia primaria:
   - documentar el conflicto,
   - justificar la decisión tomada **si la hay**,
   - o registrarlo explícitamente en `## Dudas abiertas`.

10. Crear y escribir **efectivamente** el archivo de salida en la ruta exacta:

    `entregas/modelo-er/modelo-er.md`

    - No imprimir el contenido solo por consola.
    - No generar archivos con otro nombre o en otra carpeta.
    - Todo el contenido final (tablas, trazabilidad y diagrama)
      debe persistirse en ese archivo.

## Formato de salida

La salida principal es **un único archivo Markdown**:

- `entregas/modelo-er/modelo-er.md`

No es necesario exportar imágenes; el diagrama se mantiene dentro del Markdown.

## Contrato minimo de entregas/modelo-er/modelo-er.md

El archivo Markdown debe incluir **como mínimo** las siguientes secciones,
escritas **exactamente con estos títulos**:

- `## Alcance del modelo`
- `## Inputs usados`
- `## Historias priorizadas tomadas como base`
- `## Entidades persistentes`
- `## Relaciones y cardinalidades`
- `## Atributos y tipos`
- `## Trazabilidad`
- `## Dudas abiertas`

### Contrato estricto de la sección ##Historias priorizadas tomadas como base

Enlistar referencias a las HU priorizadas

### Contrato estricto de la sección ##Inputs usados

- Debe referenciarse explicitamente:

- `entregas/backlog/historias-usuario.md`
- `entregas/features/HU-*.feature`
- `entregas/modelo-dominio/modelo-dominio-conceptual.md`
- `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
- `actividades/insumos/requisitos-biblioteca.md`
- Al menos **un insumo primario narrativo**:
  - `actividades/insumos/caso-turnos-biblioteca.md`
  - `actividades/insumos/entrevista-biblioteca-desgrabada.md`
  - `actividades/insumos/notas-observacion-biblioteca.md`

### Contrato estricto de la sección ## Entidades persistentes

Debe contener **obligatoriamente** una tabla Markdown con las siguientes columnas
(en este orden):

| entidad | tipo de entidad | evidencia visible | justificacion breve |

No se aceptan:
- entidades fuera de esta tabla,
- entidades sin evidencia visible,
- entidades sin justificación breve.

### Contrato estricto de la sección ## Relaciones y cardinalidades

Debe contener **obligatoriamente** una tabla Markdown con las siguientes columnas
(en este orden):

| origen | relacion | cardinalidad | destino | evidencia visible |

No se aceptan:
- relaciones fuera de esta tabla,
- relaciones sin cardinalidad explícita,
- relaciones sin evidencia visible.

- La cardinalidad se expresa con notación `..`, por ejemplo: `1..1`, `1..*`, `0..1`, `0..*`.
- Valores aceptados: `0..*`, `1..*`, `0..1`, `1..1`.

### Contrato minimo de ## Atributos y tipos

Debe contener una tabla Markdown con las siguientes columnas:

| entidad | atributo | tipo de dato | clave | evidencia visible |

- Donde el campo **clave** debe indicar explícitamente:

   - PK = clave primaria
   - FK = clave foránea
   - PK/FK = si cumple ambas
   - vacío solo si no es clave

- Toda entidad debe tener al menos una fila con `PK` en la columna clave.
- Toda relación del modelo debe tener al menos una FK correspondiente en esta tabla.
- La tabla debe contener al menos una fila con `PK` y al menos una fila con `FK`.
- Si el tipo de dato no es claro, debe indicarse explícitamente como duda.
- Los valores de tipo de dato aceptados son: string, int, integer, date, datetime, timestamp, boolean, decimal, uuid. No usar tipos SQL ni técnicos.

Ejemplo mínimo válido:

| entidad | atributo | tipo de dato | clave | evidencia visible |
|---|---|---|---|---|
| Turno | idTurno | string | PK | RF-01 |
| Turno | idEstudiante | string | FK | HU-02 |
| Turno | fechaHora | datetime | | RF-01 |

- Los valores de tipo de dato aceptados son: string, int, integer, date, datetime, timestamp, boolean, decimal. No usar tipos SQL ni técnicos.

## Contrato minimo de ## Trazabilidad

- Por cada entidad y relación relevante debe haber:
  - al menos una referencia a historia o feature,
  - y al menos una referencia a evidencia primaria o regla del caso.
- Usar guion ASCII normal `-` en tokens como `RF-01`, `RN-01`, nunca guion especial `‑`.
- Ejemplo válido: `Entidad Turno → HU-01, RF-01, caso-turnos-biblioteca.md`

## Contrato estricto del bloque Mermaid

El bloque `erDiagram` debe contener **al menos dos entidades**.

Si durante la derivación solo se identifica una entidad:
- Se debe revisar el backlog y evidencia primaria para recuperar al menos una segunda entidad implícita.
- Si aún así no es posible, se deben incluir como mínimo:
  - una entidad principal del dominio,
  - y una entidad secundaria obligatoria del proceso (ej: Usuario, Solicitud, Recurso, Registro, etc.)
- No se permite generar un diagrama con menos de dos entidades.

El nombre de cada entidad debe ir **pegado** al `{` sin espacio:
- Correcto: `ENTIDAD{`
- Incorrecto: `ENTIDAD {`

El bloque debe incluir `PK` y `FK` visibles dentro de las entidades, y al menos una relación.

Ejemplo mínimo válido:

```mermaid
erDiagram
ESTUDIANTE{
    string idEstudiante PK
    string nombre
}
TURNO{
    string idTurno PK
    datetime fechaHora
    string estado
    string idEstudiante FK
}
ESTUDIANTE ||--o{ TURNO : reserva
```
  
- El nombre de la entidad no puede contener espacios: `TURNOBIEN` no `TURN O`.
- Usar guion bajo para separar palabras si es necesario: `PERSONAL_BIBLIOTECA`.

### Restricción de sintaxis Mermaid

El nombre de cada entidad debe ir **pegado** al `{` sin espacio:

- Correcto: `ENTIDAD{`
- Incorrecto: `ENTIDAD {`

## Checklist de calidad

Antes de considerar finalizada la ejecución del skill, verificar que:

- [ ] El alcance del modelo esté delimitado por historias y features.
- [ ] Todas las entidades listadas tengan identidad y sentido en el dominio.
- [ ] No se hayan descartado interesados que funcionen como entidades fuertes.
- [ ] Todas las relaciones tengan cardinalidades explícitas en formato `..` (ej: `1..*`, `0..1`).
- [ ] Los atributos tengan tipo de dato visible o estén marcados como duda.
- [ ] Los tipos de dato usan solo: string, int, integer, date, datetime, timestamp, boolean, decimal. No usar `uuid`.
- [ ] El vocabulario sea del dominio y no técnico (sin controller, service, repository, dto, api, endpoint, screen, ui, sql, schema).
- [ ] El modelo sea consistente entre tablas y diagrama.
- [ ] Cada entidad y relación tenga trazabilidad explícita.
- [ ] Las ambigüedades o conflictos estén documentados en `## Dudas abiertas`.
- [ ] Cada entidad en el bloque Mermaid tiene el `{` pegado al nombre, sin espacio (`ENTIDAD{` no `ENTIDAD {`).
- [ ] El bloque Mermaid tiene `PK` y `FK` visibles dentro de las entidades.
- [ ] El bloque Mermaid tiene al menos dos entidades distintas.
- [ ] El bloque Mermaid tiene al menos una relación con `||--o{` o similar.
- [ ] Los tokens de trazabilidad usan guion ASCII normal `-` (ej: `RF-01`, `RN-01`), nunca guion especial `‑`.
- [ ] La sección `## Trazabilidad` menciona al menos un token `RF-`, `RN-`, `RNF-`, `entrevista`, `observacion` o `caso`.
- [ ] La tabla `## Atributos y tipos` tiene al menos una fila con `PK` y una con `FK`.
- [ ] La tabla `## Relaciones y cardinalidades` tiene al menos una fila con cardinalidad visible.
- [ ] La tabla `## Entidades persistentes` tiene al menos dos entidades con evidencia y justificación.

## Criterios de control

- Evitar vocabulario técnico de implementación (SQL, ORM, API, capas, etc.).
- No introducir decisiones de arquitectura, persistencia física o UI.
- No resolver conflictos entre fuentes en silencio.
- No forzar tipos de dato ni cardinalidades sin evidencia suficiente.
- Mantener coherencia terminológica con el modelo de dominio conceptual.
- Priorizar claridad conceptual y trazabilidad sobre completitud total.
- Escribir tal cual los titulos, aun si tiene errores ortograficos.