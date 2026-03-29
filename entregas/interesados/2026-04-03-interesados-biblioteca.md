# Interesados - biblioteca

![Onion Model](2026-04-03-interesados-biblioteca.png)

## Sistema analizado
Biblioteca y sus operaciones de reservas, préstamos, y consultas.

## Criterio de capas
- Our System: Paula, mostrador, docentes, estudiantes
- Containing System: coordinación de biblioteca, seguridad, secretaría académica
- Wider Environment: sistemas de la facultad, becarios

## Resumen del modelo
La biblioteca enfrenta problemas de reservas y comunicación entre sus operadores, afectando el servicio.

## Registro de interesados

| ID | Interesado                 | Capa               | Relación con el sistema                               | Justificación                                        | Estado   |
|----|----------------------------|--------------------|------------------------------------------------------|----------------------------------------------------|----------|
| 1  | Paula                      | Our System         | Coordina las operaciones de la biblioteca             | Usuario principal en gestión de reservas             | Explícito|
| 2  | Mostrador                  | Our System         | Atiende las consultas y reservas                       | Crucial para el servicio de atención                 | Explícito|
| 3  | Estudiantes                | Our System         | Solicitan reservas y libros                            | Actores principales con necesidades de servicio     | Explícito|
| 4  | Docentes                   | Our System         | Reservan espacios para actividades                      | Utilizan las instalaciones de forma regular         | Explícito|
| 5  | Coordinación de biblioteca  | Containing System  | Supervisa operaciones de la biblioteca               | Asegura el cumplimiento de normas y procedimientos   | Explícito|
| 6  | Seguridad                  | Containing System  | Gestiona el uso seguro de las instalaciones            | Asegura el orden y la seguridad                       | Explícito|
| 7  | Secretaría académica       | Containing System  | Requiere espacios para tutorías                        | Facilita el apoyo académico mediante reservas        | Explícito|
| 8  | Sistemas de la facultad    | Wider Environment   | Interviene en integración de sistemas                  | No participa activamente, pero puede afectar procesos| Inferido |
| 9  | Becarios                   | Wider Environment   | Ayudan en el mostrador y en la gestión de reservas     | Proporcionan soporte adicional en operaciones        | Inferido |
| 10 | Reglamentos internos        | Wider Environment   | Definen las normas de uso de espacios                  | Regulan el acceso y uso de las instalaciones          | Inferido |
| 11 | Autoridades                | Wider Environment   | Pueden influir en la gestión de recursos                | Impactan las decisiones administrativas               | Dudoso   |
| 12 | Otros usuarios (agrupaciones)| Wider Environment | Reservan para actividades específicas                   | Varían según reglamentación                          | Dudoso   |

## Cobertura faltante
- Se necesita más claridad en las interacciones entre todos los interesados y sus prioridades.

## Próximas acciones
- Validar las justificaciones con los interesados mencionados y ajustar según sea necesario.
