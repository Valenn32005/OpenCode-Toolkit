## Evidencia usada
- RF-01: consultar turnos disponibles por día y franja. (Entrevista P03, Historia de dominio paso 2)
- RF-02: solicitar un turno a partir de una franja disponible. (Entrevista P05, Minuta D01)
- RF-03: confirmar o rechazar una solicitud. (Entrevista P07, Observación O04)
- RF-04: cancelar un turno previamente tomado. (Entrevista P11, Minuta P02)
- RN-01: no más de un turno confirmado en la misma franja para el mismo recurso. (Entrevista P07)
- RN-02: solo franjas habilitadas pueden reservarse. (Entrevista P09, Observación O05)

## Historias de usuario
| ID | Historia | Evidencia principal | Épica |
| --- | --- | --- | --- |
| HU-01 | Como estudiante, quiero consultar turnos disponibles por día y franja para elegir una franja válida. | RF-01 | Reserva de turnos |
| HU-02 | Como estudiante, quiero solicitar un turno en una franja disponible para asegurar mi atención. | RF-02 | Reserva de turnos |
| HU-03 | Como personal de biblioteca, quiero confirmar o rechazar una solicitud de turno para validar disponibilidad real. | RF-03, RN-01 | Gestión de turnos |
| HU-04 | Como estudiante, quiero cancelar un turno previamente tomado para liberar la franja a otros usuarios. | RF-04, RN-03 | Reserva de turnos |

## Historias priorizadas
| ID | Motivo de prioridad | Feature esperado |
| --- | --- | --- |
| HU-01 | Flujo principal de reserva necesita consulta previa. | entregas/features/HU-01.feature |
| HU-02 | Permite iniciar reserva, paso crítico del flujo. | entregas/features/HU-02.feature |
| HU-03 | Necesario validar disponibilidad y evitar conflictos. | entregas/features/HU-03.feature |

## Trazabilidad
| HU | Evidencia | Reglas de negocio | Feature |
| --- | --- | --- | --- |
| HU-01 | RF-01 | - | entregas/features/HU-01.feature |
| HU-02 | RF-02 | RN-02 | entregas/features/HU-02.feature |
| HU-03 | RF-03 | RN-01 | entregas/features/HU-03.feature |

## Dudas abiertas
- ¿La confirmación del turno la hace siempre el personal o en algunos casos puede ser automática?
- ¿Qué información mínima debe conservarse para registrar inasistencias?
