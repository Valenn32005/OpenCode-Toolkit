# Requisitos base - Biblioteca / turnos

Este insumo sintetiza requisitos funcionales, no funcionales y reglas de negocio para el caso común `biblioteca/turnos`.

No reemplaza la entrevista ni la minuta: se usa como insumo complementario para derivar historias y features más trazables.

## Objetivo y alcance

### Problema u oportunidad

La biblioteca necesita ordenar la atención por turnos para evitar filas, superposición de reservas y uso ineficiente de las franjas disponibles.

### Sistema a construir

Un sistema que permita consultar disponibilidad, solicitar turnos, confirmarlos, cancelarlos y asistir al personal en la operación diaria.

### Alcance inicial

- turnos para atención presencial en mostrador;
- consulta de disponibilidad por día y franja;
- confirmación y cancelación de turnos;
- bloqueo de franjas no operativas;
- registro básico de asistencia.

### Fuera de alcance

- cobro online;
- integración con sistemas externos de identidad;
- modelado detallado de salas o inventario.

## Requisitos funcionales

| ID | Descripción | Justificación o valor | Evidencia o fuente |
| --- | --- | --- | --- |
| RF-01 | El sistema debe permitir consultar turnos disponibles por día y franja. | Evitar pedidos sobre horarios no válidos. | Entrevista P03, Historia de dominio paso 2 |
| RF-02 | El sistema debe permitir solicitar un turno a partir de una franja disponible. | Ordenar la atención y reducir esperas. | Entrevista P05, Minuta D01 |
| RF-03 | El sistema debe permitir confirmar o rechazar una solicitud cuando corresponda. | El personal necesita validar disponibilidad real. | Entrevista P07, Observación O04 |
| RF-04 | El sistema debe permitir cancelar un turno previamente tomado. | Liberar capacidad y evitar bloqueos innecesarios. | Entrevista P11, Minuta P02 |
| RF-05 | El sistema debe permitir al personal bloquear franjas no operativas. | Hay días con baja dotación o eventos especiales. | Entrevista P09, Minuta D02 |
| RF-06 | El sistema debe registrar si una persona asistió o no al turno. | Permite seguimiento operativo y detección de no-show. | Observación O08, Entrevista P12 |

## Requisitos no funcionales

| ID | Categoría | Descripción | Criterio de verificación | Evidencia o fuente |
| --- | --- | --- | --- | --- |
| RNF-01 | Usabilidad | El flujo principal de reserva debe ser comprensible para personas usuarias sin capacitación. | Una persona usuaria puede completar la reserva sin asistencia en una prueba guiada. | Entrevista P04 |
| RNF-02 | Trazabilidad | Cada cambio relevante sobre un turno debe quedar identificable para revisión operativa. | La operación deja estado, fecha y responsable visibles. | Minuta D03 |

## Reglas de negocio

| ID | Regla | Impacto en el sistema | Evidencia o fuente |
| --- | --- | --- | --- |
| RN-01 | No puede existir más de un turno confirmado en la misma franja para el mismo recurso. | Obliga a validar disponibilidad antes de confirmar. | Entrevista P07 |
| RN-02 | Solo se pueden reservar franjas habilitadas por el personal. | El catálogo de horarios disponibles debe respetar bloqueos. | Entrevista P09, Observación O05 |
| RN-03 | Un turno cancelado vuelve a quedar disponible si la franja sigue habilitada. | Afecta consulta de agenda y reutilización de capacidad. | Entrevista P11 |

## Dudas abiertas

- ¿La confirmación del turno la hace siempre el personal o en algunos casos puede ser automática?
- ¿Hace falta diferenciar motivos de atención dentro del alcance inicial?
- ¿Qué información mínima debe conservarse para registrar inasistencias?
