# language: es
Característica: Solicitar turno
  Como estudiante
  Quiero solicitar un turno en una franja disponible
  Para asegurar mi atención

  Escenario: Solicitar turno en franja libre
    Dado que la franja "10:00-11:00" está disponible
    Cuando solicito un turno para esa franja
    Entonces el sistema registra la solicitud y muestra confirmación