---
name: armar-minuta
description: esta skill ayuda a Transformar notas desordenadas de una reunión en una minuta clara y estructurada. Usar cuando se tienen apuntes informales y se necesita una documentación profesional de la reunión. La salida se guarda en entregas/minutas/.
---

## Objetivo

Transformar notas crudas de una reunión en una minuta clara, ordenada y reutilizable, siguiendo una estructura estándar.

## Instrucciones

- Leer el archivo de notas de una reunion.
- Identificar fecha y el tema de la reunion.
- Identificar participantes presentes.
- Clasificar la información en:
  - Decisiones: acuerdos o definiciones tomadas.
  - Pendientes: tareas marcadas como "pendiente".
  - Dudas: puntos marcados como "duda".
  - Ideas: propuestas sugeridas.
- Redactar un objetivo en base a la reunion.
- Redactar el archivo de salida de forma profesional y clara para que sea reusable.
- Respetar la informacion extraida unicamente del archivo.
- Generar un archivo de salida con este nombre: AAAA-MM-DD-meet-<tema>.md
- El <tema> debe ser breve y estar sin espacios y en minúsculas, ej: minuta-is1
- Incluir las secciones Dudas e Ideas solo si hay contenido relevante en las notas.

## Reglas de naming (OBLIGATORIAS)

- Reemplazar AAAA-MM-DD por:
  - la fecha identificada en las notas de la reunión
  - si no hay fecha clara → usar la fecha actual

- Reemplazar <tema> por:
  - un identificador corto del contenido de la reunión
  - en minúsculas
  - sin espacios
  - usar guiones si hace falta (ej: arranque-is1, turnos-biblioteca)

- PROHIBIDO:
  - dejar "AAAA-MM-DD" sin reemplazar
  - dejar "<tema>"
  - usar espacios en el nombre del archivo
  - usar nombres genéricos como "reunion", "minuta" o "tema"

- El nombre final del archivo debe ser consistente con el contenido de la reunión.

Ejemplo válido:
2026-03-12-meet-arranque-is1.md

## Formato de salida

- Guardar el archivo en: entregas/minutas/
- El archivo debe ser nombrado como: AAAA-MM-DD-meet-<tema>.md
- La minuta debe incluir las siguientes secciones:
## Objetivo
## Participantes
## Decisiones
## Pendientes
## Dudas
## Ideas

## Criterios de calidad

- No inventar información que no esté en las notas.
- No utilizar otro nombre para el archivo.
- Los pendientes deben ser claros y accionables.
- No incluir secciones vacías.
- El objetivo debe reflejar el proposito real de la reunion. 
- Respetar exactamente la escritura de títulos y secciones del insumo.
