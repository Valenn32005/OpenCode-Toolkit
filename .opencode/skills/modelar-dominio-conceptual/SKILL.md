---
name: modelar-dominio-conceptual
description: "Construye un modelo de dominio conceptual a partir del backlog vigente, historias priorizadas, features y evidencia primaria. Útil cuando se necesita identificar clases, asociaciones y atributos del dominio con trazabilidad explícita, manteniendo un nivel conceptual sin caer en decisiones de implementación."
---

## Objetivo

Construir un modelo de dominio conceptual consistente y trazable, tomando como base el backlog activo, las historias priorizadas y evidencia primaria del dominio. El modelo debe identificar clases conceptuales, asociaciones y atributos relevantes, manteniendo foco en el dominio y evitando decisiones de implementación.

## Insumos esperados

- `entregas/backlog/historias-usuario.md` (obligatorio)
- `actividades/insumos/requisitos-biblioteca.md` (obligatorio)
- Al menos uno de los siguientes:
    - `actividades/insumos/caso-turnos-biblioteca.md`
    - `actividades/insumos/entrevista-biblioteca-desgrabada.md`
    - `actividades/insumos/notas-observacion-biblioteca.md`
- al menos un archivo `entregas/features/HU-*.feature` de una historia priorizada

## Instrucciones

1. **Seleccionar el recorte de trabajo activo**
   - Leer `entregas/backlog/historias-usuario.md`
   - Elegir entre 2 y 4 historias priorizadas (HU-*)
   - Verificar que exista al menos un `HU-*.feature` asociado
   - Este conjunto define el alcance del modelo

2. **Contrastar con evidencia y reglas del dominio**
   - Revisar `actividades/insumos/requisitos-biblioteca.md`
   - Cruzar con al menos un insumo primario narrativo
   - Detectar inconsistencias entre backlog, features y evidencia
   - NO resolver conflictos en silencio → llevarlos a **## Dudas abiertas**

3. **Identificar clases conceptuales**
   - Extraer conceptos del dominio (sustantivos relevantes)
   - Validar evidencia en HU, features o insumos
   - Evitar clases técnicas o de implementación

4. **Definir asociaciones**
   - Identificar relaciones entre clases
   - Definir multiplicidad (1, 0..*, etc.)
   - Agregar nombre a la relación si aporta significado
   - Si la relación tiene atributos → evaluar clase asociativa

5. **Identificar atributos**
   - Definir atributos simples por clase
   - Cada atributo debe tener evidencia
   - Evitar tipos técnicos o visibilidades

6. **Construir trazabilidad**
   - Cada elemento del modelo debe vincularse con:
     - al menos una historia
     - al menos una evidencia (RF, RN o insumo primario)

7. **Construir el diagrama en PlantUML**
   - Crear `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
   - Incluir clases, atributos y asociaciones
   - Evitar métodos, visibilidades y elementos técnicos

9. **Exportar el diagrama .png**

Archivo esperado:
`entregas/modelo-dominio/modelo-dominio-conceptual.png`

- Tomar el diagrama UML y convertirlo en un .png
# Generate PNG from PUML
- plantuml -tpng entregas/modelo-dominio/modelo-dominio-conceptual.puml


9. **Generar el Markdown final**
   - Crear `entregas/modelo-dominio/modelo-dominio-conceptual.md`
   - Completar todas las secciones obligatorias
   - Referenciar la imagen del modelo

10. **Validación final**
   - revisar Checklist de calidad.

## Formato de salida

La respuesta DEBE seguir EXACTAMENTE esta estructura y no agregar texto fuera de ella:

---

## 1. Archivo Markdown

Ruta:
entregas/modelo-dominio/modelo-dominio-conceptual.md

Contenido EXACTO:

## Alcance del modelo

Describe qué parte del dominio se está modelando y qué quedó fuera del alcance.

## Inputs usados

- debe mencionar el backlog, requisitos-biblioteca.md, al menos un insumo primario narrativo y al menos un HU-*.feature;
   
- Ejemplo:
    - `entregas/backlog/historias-usuario.md`
    - `entregas/features/HU-01.feature`
    - `actividades/insumos/requisitos-biblioteca.md`
    - `actividades/insumos/entrevista-biblioteca-desgrabada.md`

## Historias priorizadas tomadas como base
- debe mencionar entre 2 y 4 historias HU-*;

- Ejemplo:
    - `HU-01`: consultar turnos disponibles.
    - `HU-02`: confirmar entrega pendiente.

## Clases conceptuales

- Ejemplo:
    | Clase | Evidencia visible | Justificación breve |
    | --- | --- | --- |
    | Turno | `HU-01`, `RF-02` | aparece como objeto de trabajo del flujo principal |

## Asociaciones

- Ejemplo:
    | Relación | Clases involucradas | Multiplicidad | Justificación |
    | --- | --- | --- | --- |
    | Reserva de turno | Usuario - Turno | 1 a muchos | un usuario puede tener múltiples turnos |

## Atributos

- Ejemplo:
    | Clase | Atributo | Evidencia | Justificación |
    | --- | --- | --- | --- |
    | Turno | fechaHora | `HU-01` | necesario para identificar disponibilidad |

## Trazabilidad

- debe dejar visible al menos una referencia a historia y una referencia a evidencia por elemento relevante.

- Ejemplo:
    | Elemento del modelo | Historias | Evidencia |
    | --- | --- | --- |
    | `Turno` | `HU-01` | `RF-02`, entrevista de mostrador |
    | `Prestamo` | `HU-02` | `RF-05`, `RN-03`, notas de observación |

## Dudas abiertas

- Ejemplo:
    - ¿Un turno puede ser modificado o solo cancelado? (no queda claro en los insumos)
    - ¿El préstamo requiere confirmación manual o es automático?

---

El Markdown debe incluir o referenciar la imagen exportada del modelo:
`entregas/modelo-dominio/modelo-dominio-conceptual.png`

---

## 2. Archivo PlantUML

Ruta:
entregas/modelo-dominio/modelo-dominio-conceptual.puml

Contenido mínimo esperado:

@startuml
class Student
class Course
class Enrollment {
  enrolledAt
}

Student "0..*" -- "1..*" Course
(Student, Course) .. Enrollment
@enduml

- El Markdown NO debe incluir código PlantUML
- El código PlantUML debe existir únicamente en el archivo `.puml`

## 3. archivo .png

Ruta:
entregas/modelo-dominio/modelo-dominio-conceptual.png

Contenido esperado:

- La imagen debe ser generada a partir del archivo `.puml`
- Debe representar exactamente el modelo definido

## Contrato mínimo de entregas/backlog/historias-usuario.md

- El Markdown debe incluir como mínimo estas secciones:

## Alcance del modelo
## Inputs usados
## Historias priorizadas tomadas como base
## Clases conceptuales
## Asociaciones
## Atributos
## Trazabilidad
## Dudas abiertas

## Checklist de calidad (OBLIGATORIO)

- [ ] Se usaron entre 2 y 4 historias priorizadas
- [ ] Se utilizó al menos un HU-*.feature
- [ ] Se incluyó evidencia primaria
- [ ] El modelo tiene al menos 2 clases y 1 relación
- [ ] No hay clases técnicas ni métodos
- [ ] Existe trazabilidad entre modelo, historias y evidencia
- [ ] Se incluyó la sección Dudas abiertas
- [ ] Se referencia la imagen del modelo.
- [ ] Se crearon los archivos:
    - `entregas/modelo-dominio/modelo-dominio-conceptual.png`
    - `entregas/modelo-dominio/modelo-dominio-conceptual.puml`
    - `entregas/modelo-dominio/modelo-dominio-conceptual.md`

## Criterios de calidad

- No inventar información que no esté en el archivo.
- No utilizar otro nombre para el archivo.
- No incluir secciones vacías. 
- Respetar exactamente la escritura de títulos y secciones del insumo, incluso si van sin acento.
- Evitar clases técnicas o de implementación.
- Evitar métodos u operaciones.
- Evitar visibilidades de atributos.
- Evitar copiar vocabulario de UI, tablas o endpoints.
- Evitar inventar clases o asociaciones sin evidencia visible.
