---
name: preparar-entrevista
description: Ayuda a preparar una entrevista con una persona usuaria o referente de negocio. Usar cuando se necesite entender necesidades reales detrás de una solución pedida. La salida se guarda en entregas/entrevistas/.
---

## Objetivo

Preparar una entrevista para comprender necesidades reales, distinguiendo problemas y beneficios, y generando preguntas abiertas, acotadas y cerradas, evitando preguntas sugestivas.

## Instrucciones

- Leer el insumo proporcionado.
- Descubrir necesidades reales detras de una solucion pedida.
- Formular una hipotesis de necesidad basada en el problema planteado.
- Evitar preguntas sugestivas, preguntas que incluyen la respuesta esperada o sugiere la contestación al interrogado.
- Cubrir estado actual (cómo se trabaja hoy) y resultado esperado (qué se quiere lograr).
- Generar distintos tipo de preguntas:
    - abiertas: preguntas que permiten respuestas detalladas y libre.
    - acotadas: preguntas que delimitan las opciones de respuesta.
    - cerradas: preguntas que limitan respuestas cortas (si o no).
- Diseñar un plan de entrevista ordenado.
- Identificar problemas a evitar y beneficios a obtener.
- Formular preguntas que ayuden a descubrir necesidades reales, no solo validar una solución propuesta.
- Generar un archivo de salida con este nombre: AAAA-MM-DD-preparacion-entrevista-<tema>.md
- El <tema> debe ser breve y estar sin espacios en minúsculas, ej: turnos-biblioteca.

## Reglas de naming (OBLIGATORIAS)

- Reemplazar AAAA-MM-DD por:
  - la fecha del insumo si está disponible
  - si no hay fecha clara → usar la fecha actual

- Reemplazar <tema> por:
  - un identificador corto del contenido del insumo
  - en minúsculas
  - sin espacios
  - usar guiones si hace falta (ej: turnos-biblioteca, prestamos-libros)

- PROHIBIDO:
  - dejar "AAAA-MM-DD" sin reemplazar
  - dejar "<tema>"
  - usar espacios en el nombre del archivo
  - usar nombres genéricos como "entrevista" o "tema"

- El nombre final del archivo debe ser consistente con el contenido.

Ejemplo válido:
2026-03-12-preparacion-entrevista-turnos-biblioteca.md

## Formato de salida

- Guardar el archivo en: entregas/entrevistas/
- El archivo debe ser nombrado como: AAAA-MM-DD-preparacion-entrevista-<tema>.md

- El archivo debe incluir las siguientes secciones:

## Objetivo
## Hipotesis de necesidad
## Preguntas abiertas
## Preguntas acotadas
## Preguntas cerradas
## Plan de entrevista

## Criterios de calidad

- No inventar información que no esté en el archivo.
- No utilizar otro nombre para el archivo.
- No incluir secciones vacías.
- Las preguntas deben ser claras y comprensibles.
- Combinar preguntas abiertas, acotadas y cerradas;
- Cubrir estado actual y resultado esperado.
- No incluir preguntas sugestivas.
- El objetivo debe reflejar el proposito real de la entrevista. 
- Respetar exactamente la escritura de títulos y secciones del insumo, incluso si van sin acento.