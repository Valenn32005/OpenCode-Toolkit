---
name: derivar-historias-y-features
description: El skill ayuda a tomar evidencia de descubrimiento y requisitos, convertirla en historias de usuario con trazabilidad visible y producir archivos .feature 1:1 para las historias priorizadas.
---

## Objetivo

Este skill toma evidencia de descubrimiento y la transforma en:

1. Historias de usuario trazables
2. Un backlog principal en Markdown
3. Features en Gherkin (1 archivo `.feature` por historia priorizada)

## Insumos esperados

- `actividades/insumos/requisitos-biblioteca.md` (obligatorio)
- Al menos uno de los siguientes:
  - `actividades/insumos/caso-turnos-biblioteca.md`
  - `actividades/insumos/entrevista-biblioteca-desgrabada.md`
  - `actividades/insumos/notas-observacion-biblioteca.md`

## Instrucciones

1. Identificar y derivar historias a partir de evidencia explícita, sin inventar necesidades que no aparezcan en el material.
2. Priorizar entre 2 y 4 historias.
3. Validar con INVEST
    - Antes de generar los .feature, verificar:
        - Independiente
        - Negociable
        - Valiosa
        - Estimable
        - Small (no demasiado grande)
        - Testable
    - Si una historia no cumple → dividir o ajustar.
4. producir un backlog principal en Markdown.
    - Guardar en: entregas/backlog/historias-usuario.md
    - Debe incluir las secciones:
        - Evidencia usada
        - Historias de usuario
        - Historias priorizadas
        - Trazabilidad
        - Dudas abiertas
5. Generar archivos .feature por cada historia priorizada.
    - Guardar en: entregas/features/HU-XX.feature
    - Reglas:
        - 1:1 con historia priorizada
        - Encabezado # language: es
        - Una única Característica
        - Entre 1 y 3 Escenario
        - Priorizar happy path
        - Incluir reglas de negocio si hay evidencia
        - No usar placeholders ni @template

6. Generación estricta de features (OBLIGATORIO)
- Generar exactamente UN archivo .feature por cada historia priorizada
- La cantidad de archivos debe coincidir exactamente con la cantidad de historias priorizadas
- Cada archivo debe referenciar explícitamente su historia (ID HU-XX)
- No agrupar historias en un mismo feature
- No omitir ninguna historia priorizada

## Formato de salida

- Guardar el archivo Markdown en: entregas/backlog/
- El archivo Markdown debe ser nombrado como: historias-usuario.md

- Guardar los archivos .feature en: entregas/features/ 
- Los features son 1 por cada historia priorizadas y se guardan en entregas/features/HU-01.feature, HU-02.feature, etcétera.

- El archivo Markdown debe incluir las siguientes secciones:

## Evidencia usada

- Ejemplo:
- `RF-02`: consultar disponibilidad antes de confirmar un turno.
- `RN-01`: no se puede reservar la misma franja dos veces.
- `Entrevista P07`: el mostrador necesita confirmar antes de registrar la reserva.

## Historias de usuario

- Ejemplo:
- | ID | Historia | Evidencia principal | Épica opcional |
- | --- | --- | --- | --- |
- | HU-01 | Como estudiante, quiero consultar turnos disponibles para elegir una franja válida. | RF-02, Entrevista P07 | Reserva de turnos |

## Historias priorizadas

- debe listar entre 2 y 4 historias;
- Ejemplo:
- | ID | Motivo de prioridad | Feature esperado |
- | --- | --- | --- |
- | HU-01 | destraba el flujo principal de reserva | `entregas/features/HU-01.feature` |

## Validación previa a features

Para cada historia priorizada:

- Confirmar que cumple INVEST
- Confirmar que tiene:
  - un único objetivo
  - un único actor principal
  - un resultado verificable

Si no cumple:
→ dividir la historia ANTES de generar los features

## Trazabilidad

- Ejemplo:
- | HU | Evidencia | Reglas de negocio | Feature |
- | --- | --- | --- | --- |
- | HU-01 | RF-02, Entrevista P07 | RN-01 | `HU-01.feature` |

## Dudas abiertas

## Contrato mínimo de entregas/backlog/historias-usuario.md

- El Markdown debe incluir como mínimo estas secciones:

## Evidencia usada
## Historias de usuario
## Historias priorizadas
## Trazabilidad
## Dudas abiertas

- Requisitos mínimos adicionales del backlog:

    - debe contener al menos 4 historias candidatas;
    - cada historia debe incluir ID HU-*, texto de historia y referencia visible a evidencia;
    - ## Historias priorizadas debe listar entre 2 y 4 historias;
    - cada historia priorizada debe apuntar a un .feature existente;
    - las épicas son recomendadas pero no obligatorias;
    - la trazabilidad puede estar en tabla o en otra estructura equivalente siempre que quede claramente visible.

## Contrato mínimo de los archivos .feature

Por cada historia priorizada debe existir un archivo .feature 1:1 en entregas/features/.

- Cada .feature debe:
    - usar encabezado # language: es;
    - tener una única Característica: alineada con la historia fuente;
    - tener entre 1 y 3 Escenario:;
    - preferir el happy path y, si hay evidencia suficiente, sumar una variante relevante;
    - reflejar reglas de negocio visibles en el backlog cuando corresponda;
    - evitar @template y placeholders literales.

- Ejemplo dummy mínimo:

    # language: es
        Característica: Consultar turnos disponibles
            Como estudiante
            Quiero ver franjas disponibles
            Para elegir un turno válido

        Escenario: Ver turnos habilitados para un día
            Dado que existen turnos disponibles para el martes
            Cuando consulto la agenda de turnos
            Entonces veo solo las franjas habilitadas

## Criterios de calidad

- No inventar información que no esté en el archivo.
- No utilizar otro nombre para el archivo.
- No incluir secciones vacías. 
- Respetar exactamente la escritura de títulos y secciones del insumo, incluso si van sin acento.
- No incluir y evitar historias sin evidencia.
- No incluir y evitar historias demasiado grandes o mezcladas.
- No incluir y evitar features que no correspondan a una historia priorizada.
- No incluir y evitar copiar texto crudo de los insumos sin reorganizarlo.
- Revisar que se creen los mismos cantidad de archivos .feature que historias priorizadas.

## Checklist de calidad (OBLIGATORIO)

- [ ] Cada historia tiene evidencia visible.
- [ ] Historias priorizadas entre 2 y 4.
- [ ] Cada historia priorizada tiene un feature 1:1.
- [ ] Escenarios reflejan happy path y reglas de negocio.
- [ ] INVEST aplicado.
- [ ] No se inventa información.
- [ ] Se reorganiza evidencia, no se copia textualmente.
- [ ] Hay 1 archivo.feature por cada Historia priorizada.
- [ ] Hay 1 archivo .md incluyendo las secciones requeridas.
- [ ] Se cumple con los criterios de calidad.

Si alguna condición falla → REHACER la salida.

## Condición de finalización

El proceso SOLO se considera terminado cuando:

- El backlog está generado
- Todos los features están generados
- La cantidad de features coincide con historias priorizadas

Hasta que esto no se cumpla:
→ continuar generando contenido
→ NO finalizar la respuesta