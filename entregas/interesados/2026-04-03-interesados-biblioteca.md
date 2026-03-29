# Interesados - biblioteca

![Onion Model](2026-04-03-interesados-biblioteca.png)

## Sistema analizado
Sistema de reservas y préstamos de biblioteca.

## Criterio de capas
- Our System: Usuarios del sistema de biblioteca.
- Containing System: Coordinadores, seguridad, y sistemas de la facultad.
- Wider Environment: Regulaciones externas y cambios institucionales.

## Resumen del modelo
Identificación de interesados en el sistema de biblioteca, cómo se relacionan e interacciones operativas, destacando prioridades y problemas comunes que afectan funcionamiento adecuado.

## Registro de interesados

| ID | Interesado                | Capa                   | Relación con el sistema                     | Justificación                                                   | Estado    |
|----|--------------------------|-----------------------|-----------------------------------------------|----------------------------------------------------------------|-----------|
| 1  | Paula                    | Our System            | Coordina las reservas y préstamos.           | Es la responsable de administración del sistema.               | Explícito |
| 2  | Estudiantes              | Our System            | Realizan reservas de salas y préstamos.      | Se mencionan como usuarios frecuentes del sistema.             | Explícito |
| 3  | Docentes                 | Our System            | Piden reservas de salas.                       | Intervienen en el uso de salas para actividades educativas.     | Explícito |
| 4  | Coordinación académica   | Containing System      | Solicitan salas para apoyo y tutorías.        | Se identifican como pertinentes a la gestión de espacios.        | Explícito |
| 5  | Secretaría académica     | Containing System      | Interactúa con la biblioteca para reservas.   | Su rol es crucial para la programación académica y gestión.     | Explícito |
| 6  | Seguridad                | Containing System      | Llama cuando hay problemas de acceso.        | Su rol es clave para el mantenimiento del orden.                | Explícito |
| 7  | Sistemas de la facultad  | Containing System      | Intervienen solo si hay problemas técnicos.  | Solo son relevantes al final del proceso.                        | Inferido  |
| 8  | Becarios                 | Our System            | Ayudan en el mostrador y consultas.          | Apoyan la gestión operativa.                                   | Inferido  |
| 9  | Coordinación de carrera   | Containing System      | Pregunta sobre disponibilidad ocasional.      | Se involucran en la gestión de reservas.                       | Inferido  |
| 10 | Regulaciones externas     | Wider Environment      | Afectan el uso de espacios y datos personales.| Influye en las políticas de uso y regulaciones.                | Inferido  |
| 11 | Otros usuarios           | Wider Environment      | Pueden ser personas que preguntan consultas. | Pueden tener necesidades específicas que se deben considerar.    | Dudoso    |
| 12 | Secretaría administrativa  | Containing System      | Relacionada con la auxiliar de biblioteca.    | No siempre está clara su implicación en el proceso.            | Dudoso    | 

## Cobertura faltante
- No se consideraron todas las partes interesadas de manera exhaustiva y algunas dudas sobre quiénes son los usuarios directos.

## Próximas acciones
- Revisar los criterios de priorización en el uso de espacios. 
- Consultar si hay más información sobre los reglamentos para apoyar mejor la gestión.
