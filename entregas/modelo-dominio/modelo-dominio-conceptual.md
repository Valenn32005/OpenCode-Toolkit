## Alcance del modelo
Se modela el dominio de reserva de turnos en la biblioteca, incluyendo estudiantes, personal y turnos. No se incluye gestión de inventario de libros.

## Inputs usados
- `entregas/backlog/historias-usuario.md`
- `entregas/features/HU-01.feature`
- `actividades/insumos/requisitos-biblioteca.md`
- `actividades/insumos/caso-turnos-biblioteca.md`

## Historias priorizadas tomadas como base
- `HU-01`: consultar turnos disponibles.
- `HU-02`: solicitar turno.
- `HU-03`: confirmar o rechazar solicitud.

## Clases conceptuales
| Clase | Evidencia visible | Justificación breve |
| --- | --- | --- |
| Estudiante | HU-01, HU-02 | Usuario que reserva turnos |
| PersonalBiblioteca | HU-03 | Persona que gestiona turnos |
| Turno | RF-01, RF-02, RF-03, RF-04 | Representa una franja reservable |

## Asociaciones
| Relación | Clases involucradas | Multiplicidad | Justificación |
| --- | --- | --- | --- |
| Reserva | Estudiante - Turno | 1 a muchos | Un estudiante puede reservar varios turnos |
| Gestiona | PersonalBiblioteca - Turno | 1 a muchos | El personal gestiona múltiples turnos |

## Atributos
| Clase | Atributo | Evidencia | Justificación |
| --- | --- | --- | --- |
| Turno | fechaHora | RF-01 | Necesario para identificar disponibilidad |
| Turno | recurso | RN-02 | Indica el recurso asociado al turno |
| Estudiante | idEstudiante | HU-01 | Identificador único del estudiante |

## Trazabilidad
| Elemento del modelo | Historias | Evidencia |
| --- | --- | --- |
| Estudiante | HU-01, HU-02 | RF-01, RF-02 |
| PersonalBiblioteca | HU-03 | RF-03 |
| Turno | HU-01, HU-02, HU-03, HU-04 | RF-01, RF-02, RF-03, RF-04 |

## Dudas abiertas
- ¿Un turno puede ser modificado después de creado?
- ¿Se requiere confirmación automática en ciertos casos?

![Modelo de dominio](/entregas/modelo-dominio/modelo-dominio-conceptual.png)