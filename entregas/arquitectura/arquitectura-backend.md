## Alcance tecnico

## Inputs usados
- entregas/backlog/historias-usuario.md
- entregas/features/HU-01.feature
- entregas/features/HU-02.feature
- entregas/modelo-dominio/modelo-dominio-conceptual.md
- entregas/modelo-dominio/modelo-dominio-conceptual.puml
- actividades/insumos/requisitos-biblioteca.md
- actividades/insumos/caso-turnos-biblioteca.md

## Historias priorizadas tomadas como base
- HU-01: consultar turnos disponibles.
- HU-02: solicitar turno.
- HU-03: confirmar o rechazar solicitud.

## Decisiones de arquitectura
- Adoptar arquitectura en capas (Controller, Service, Domain, Repository).
- Exponer API RESTful para operaciones de turnos.
- Persistir datos en base relacional; acceso vía Repository.
- Validaciones de reglas de negocio en Service y Domain.

## Responsabilidades por capa
| Capa | Responsabilidad principal |
| --- | --- |
| Controller | Manejar HTTP y devolver respuestas. |
| Service | Orquestar flujo de reserva y aplicar RN. |
| Domain | Modelo de dominio y reglas de negocio. |
| Repository | Acceso a datos persistidos. |

## Mapa de trazabilidad
| Historia | Evidencia | Decisión | Artefacto |
| --- | --- | --- | --- |
| HU-01 | RF-01 | Consulta disponibilidad en Service. | c4-contexto.md |
| HU-02 | RF-02 | Creación de turno en Service/Domain. | c4-componentes.md |
| HU-03 | RF-03, RN-01 | Validación de conflicto en Domain. | c4-contenedores.md |

## Riesgos y dudas
- Confirmación automática de turnos no especificada.
- Persistencia de historial de inasistencias pendiente.

## Referencias a Markdowns
- ADR principal: adr-001-recorte-backend.md
- Diagrama de contexto: c4-contexto.md
- Diagrama de contenedores: c4-contenedores.md
- Diagrama de componentes: c4-componentes.md