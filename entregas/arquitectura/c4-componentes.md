## Proposito
Muestra la estructura interna del backend, detallando los principales componentes y sus relaciones.

```mermaid
flowchart LR
  Controller --> Service
  Service --> Domain
  Service --> Repository
```