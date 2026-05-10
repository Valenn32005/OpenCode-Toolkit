# language: es
Característica: Consultar turnos disponibles
  Como estudiante
  Quiero consultar turnos disponibles por día y franja
  Para elegir una franja válida

  Escenario: Ver turnos habilitados para un día
    Dado que existen turnos disponibles para el día "martes"
    Cuando consulto la agenda de turnos
    Entonces veo solo las franjas habilitadas
