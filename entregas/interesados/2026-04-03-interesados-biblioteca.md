# Mapeo de Interesados - Sistema de Reservas de Biblioteca

## Sistema analizado
Sistema de reservas de salas y gestión de préstamos de biblioteca universitaria

## Criterio de capas
- Our System: Núcleo central del sistema de reservas
- Containing System: Actores directamente involucrados en operaciones
- Wider Environment: Actores periféricos o indirectos

## Resumen del modelo
![Onion Model de Interesados](2026-04-03-interesados-biblioteca.png)

## Registro de interesados

| ID | Interesado | Capa | Relación con el sistema | Justificación | Estado |
|----|------------|------|------------------------|--------------|--------|
| E1 | Estudiantes | Our System | Usuarios principales de reservas | Solicitantes directos de salas y servicios | Explícito |
| E2 | Personal de mostrador | Our System | Operadores centrales del sistema | Gestionan reservas y operaciones diarias | Explícito |
| E3 | Becarios | Containing System | Apoyo en gestión de consultas | Auxilian en tareas de mostrador intermitentemente | Explícito |
| E4 | Coordinación de biblioteca | Our System | Gestión y supervisión general | Coordina y revisa operaciones del sistema | Explícito |
| E5 | Docentes | Containing System | Usuarios ocasionales de reservas | Solicitan salas para grupos y tutorías | Explícito |
| E6 | Seguridad | Wider Environment | Control de uso de espacios | Monitorean cumplimiento de horarios y uso de salas | Explícito |
| E7 | Sistemas de la facultad | Wider Environment | Soporte técnico eventual | Intervienen solo si hay problemas de integración | Explícito |
| E8 | Secretaría académica | Containing System | Solicitantes de espacios | Requieren salas para actividades académicas | Explícito |
| E9 | Coordinación de carrera | Wider Environment | Consultas ocasionales de disponibilidad | Interactúan esporádicamente con el sistema | Inferido |

## Cobertura faltante
- Reglamento o autoridades (mencionados pero no detallados)
- Posibles otros roles administrativos no especificados

## Próximas acciones
- Validar con entrevistados la clasificación de interesados
- Documentar criterios de prioridad para reservas
- Clarificar roles de secretarías y coordinaciones