# Historia de Dominio: Reserva de Sala en Biblioteca

## Escenario elegido
Reserva de sala el mismo día con validación manual y posible liberación temprana

## Recorte aplicado
Proceso de solicitud y reserva de sala en el momento

## Actores
1. Estudiante
2. Personal de biblioteca
3. Becario
4. Coordinación (indirectamente)

## Objetos de trabajo
1. Planilla
2. Sala
3. Mail
4. Recordatorio
5. Llave de sala

## Historia paso a paso
1. Estudiante — solicita — sala para el día actual
2. Personal de biblioteca — revisa — planilla de reservas
3. Personal de biblioteca — verifica — disponibilidad de sala
4. Personal de biblioteca — registra — reserva en planilla
5. Personal de biblioteca — confirma — disponibilidad al estudiante
6. Estudiante — usa — sala reservada

## Dudas y supuestos
- No está claro un criterio uniforme para marcar el estado de la sala
- Hay múltiples canales de comunicación (mail, chat, planilla)
- Las reservas parecen tener validación manual
- Posibilidad de liberar salas antes de lo programado

![Diagrama de Historia de Dominio](/Users/valenn3/inge_de_software/2026-1c-actividades-Valenn32005/entregas/historias-dominio/2026-04-05-historia-dominio-reserva-sala.png)