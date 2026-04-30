## Contexto
Se seleccionaron las historias HU-01, HU-02 y HU-03 como recorte funcional para la iteración inicial del backend de la biblioteca.

## Decision
Adoptar arquitectura en capas (Controller, Service, Domain, Repository) y exponer API RESTful para la gestión de turnos.

## Consecuencias
Facilita la separación de responsabilidades, permite evolucionar cada capa de forma independiente y soporta futuras extensiones como notificaciones o integración con sistemas externos.