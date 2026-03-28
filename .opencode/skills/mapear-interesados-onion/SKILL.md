---
name: mapear-interesados-onion
description: "Esta skill identifica interesados (stakeholders) a partir de insumos incompletos, desordenados o ambiguos y los organiza utilizando el onion model. Conviene usarlo cuando se necesita estructurar actores y su relación operativa con un sistema."
---

# Objetivo

Analizar insumos informales para identificar interesados y organizarlos en Onion Model,
manteniendo trazabilidad con la evidencia y evitando suposiciones injustificadas.

# Capas del Onion Model

- Our System
- Containing System
- Wider Environment

# Reglas Onion Model

- La cercanía al centro expresa relación operativa con el sistema, no jerarquía organizacional.
- El centro del diagrama representa el sistema analizado, no un interesado.
- No inventar interesados sin evidencia mínima.
- Si la ubicación es dudosa, explicitar la duda.

# Instrucciones

- Leer el insumo ingresado.
- Identificar fecha y tema del insumo.
- Identificar los interesados (stakeholders) explicitos mencionados.
- Inferir interesados solo si hay evidencia indirecta suficiente.
- Clasificar cada interesado en una de las capas del Onion Model.
- Definir su relación con el sistema.
- Justificar su ubicación en una sola frase breve.
- Marcar su estado como:
   - explícito
   - inferido
   - dudoso

# Registro de interesados
- Debe tener una tabla o estructura incluyendo:
   - identificador.
   - nombre del interesado.
   - capa.
   - relación con el sistema.
   - justificación breve de por qué va en esa capa.
   - estado: explícito, inferido o dudoso.

Donde:

- ID: identificador único
- Interesado: nombre claro del actor
- Capa: Our System / Containing System / Wider Environment
- Relación: cómo interactúa con el sistema
- Justificación: una frase breve
- Estado: explícito / inferido / dudoso

# Resumen del modelo

(Incluir o referenciar la imagen del Onion Model exportada)

Ejemplo:

![Onion Model](./AAAA-MM-DD-interesados-<tema>.svg)

# Restricciones

- la salida debe tener como máximo 12 interesados. (≤12)
- No duplicar interesados (unificar roles equivalentes).
- No mezclar múltiples sistemas.
- Justificación de una sola frase por interesado.
- No incluir actores sin evidencia mínima.

# Formato de salida 
- Todos los resultados deben guardarse en: entregas/interesados/
- Los archivos deben ser nombrados como:
- AAAA-MM-DD-interesados-<tema>.md  
- AAAA-MM-DD-interesados-<tema>.drawio o AAAA-MM-DD-interesados-<tema>.puml  
- AAAA-MM-DD-interesados-<tema>.svg o AAAA-MM-DD-interesados-<tema>.png  
- El .md debe incluir las siguientes secciones:
   ## Sistema analizado
   ## Criterio de capas
   ## Resumen del modelo
   ## Registro de interesados
   ## Cobertura faltante
   ## Próximas acciones

# Criterios de calidad

Antes de finalizar:

- Verificar que no haya duplicados.
- Verificar coherencia entre capa y relación operativa.
- Verificar que no haya solapamientos o capas mal justificadas.
- Verificar que cada interesado tenga justificación con una frase breve.
- Verificar que el total no supere a 12 interesados.
- Marcar explícitamente dudas.
- Asegurar consistencia entre tabla y diagrama.
- No inventar información que no esté en el insumo.
- No utilizar otro nombre para el archivo.
- No incluir secciones vacías.
- El objetivo debe reflejar el propósito real. 
- Respetar exactamente la escritura de títulos y secciones del insumo, incluso si van sin acento.
- Verificar y respetar las restricciones.

# Entrega esperada
- Un Markdown en entregas/interesados/ con la convención pedida
- Un diagrama editable (.puml)
- Una imagen exportada del modelo (.svg o .png)

