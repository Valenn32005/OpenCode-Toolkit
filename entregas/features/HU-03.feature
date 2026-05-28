# language: es
Característica: Confirmar o rechazar turno
  Como personal de biblioteca
  Quiero confirmar o rechazar una solicitud de turno
  Para validar disponibilidad real

Escenario: Confirmar turno disponible
  Dado que existe una solicitud de turno pendiente en la franja "10:00-11:00"
  Cuando el personal confirma la solicitud
  Entonces el turno se marca como confirmado y la franja queda ocupada

  Escenario: Rechazar turno no disponible
    Dado que existe una solicitud de turno pendiente en la franja "11:00-12:00"
    Cuando el personal rechaza la solicitud
    Entonces el turno se marca como rechazado y la franja sigue libre