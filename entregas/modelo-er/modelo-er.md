## Alcance del modelo
Derivación del modelo ER para el sistema de turnos de biblioteca, basado en el recorte funcional activo de historias de usuario y features priorizadas.

## Inputs usados
- entregas/backlog/historias-usuario.md
- entregas/features/
- entregas/modelo-dominio/modelo-dominio-conceptual.md
- entregas/modelo-dominio/modelo-dominio-conceptual.puml
- actividades/insumos/requisitos-biblioteca.md
- actividades/insumos/caso-turnos-biblioteca.md

## Historias priorizadas tomadas como base
- HU-01: Como estudiante, solicito reservar un turno de biblioteca.
- HU-02: Como bibliotecario, gestiono la disponibilidad de turnos.
- HU-03: Como estudiante, cancelo un turno previamente reservado.

## Entidades persistentes
| entidad | tipo de entidad | evidencia visible | justificacion breve |
|---|---|---|---|
| Estudiante | fuerte | HU-01, caso-turnos-biblioteca.md | Posee id único y atributos persistentes. |
| Turno | fuerte | HU-01, HU-02, caso-turnos-biblioteca.md | Representa una reserva con identidad propia. |
| Bibliotecario | fuerte | HU-02, caso-turnos-biblioteca.md | Gestiona turnos y tiene identidad en el dominio. |

## Relaciones y cardinalidades
| origen | relacion | cardinalidad | destino | evidencia visible |
|---|---|---|---|---|
| Estudiante | reserva | 1..* | Turno | HU-01, caso-turnos-biblioteca.md |
| Bibliotecario | gestiona | 1..* | Turno | HU-02, caso-turnos-biblioteca.md |
| Turno | pertenece_a | *..1 | Estudiante | HU-01, HU-03 |

## Atributos y tipos
| entidad | atributo | tipo de dato | clave | evidencia visible |
|---|---|---|---|---|
| Estudiante | idEstudiante | string | PK | HU-01 |
| Estudiante | nombre | string |  | HU-01 |
| Turno | idTurno | string | PK | HU-01 |
| Turno | fechaHora | datetime |  | HU-01 |
| Turno | estado | string |  | HU-01 |
| Turno | idEstudiante | string | FK | HU-01 |
| Turno | idBibliotecario | string | FK | HU-02 |
| Bibliotecario | idBibliotecario | string | PK | HU-02 |
| Bibliotecario | nombre | string |  | HU-02 |

## Trazabilidad
- Estudiante → HU-01, caso-turnos-biblioteca.md
- Turno → HU-01, HU-02, caso-turnos-biblioteca.md
- Bibliotecario → HU-02, caso-turnos-biblioteca.md

## Dudas abiertas
- Tipo de dato exacto para el atributo `estado` del Turno (string vs enum).
- ¿Existe atributo de duración del turno? No se evidencia en fuentes.

```mermaid
Quedaría así:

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
    string idBibliotecario FK
}
BIBLIOTECARIO{
    string idBibliotecario PK
    string nombre
}
ESTUDIANTE ||--o{ TURNO : reserva
BIBLIOTECARIO ||--o{ TURNO : gestiona
```
