---
name: modelar-historia-dominio
description: "La skill ayuda a reconstruir un escenario de trabajo a partir de notas desordenadas y producir una historia de dominio clara acotada y reutilizable. Usar cuando quieras convertir notas desordenadas o información parcial en una historia de dominio clara acotada y visualmente comprensible."
---

# Objetivo
Transformar insumos desordenados en una historia de dominio clara, acotada y representada pictográficamente.

# Instrucciones
- Leer el insumo ingresado.
- Identificar fecha y tema del insumo.
- Definir un unico escenario y aplicar un recorte.
- Listar actores y objetos de trabajo.
- Construir la historia paso a paso.
- Generar diagrama pictográfico usando:
    - DomainStory-PlantUML (.puml) o
    - Egon (.egn)
- Elegir una sola opción y ser consistente.
- Exportar el diagrama como imagen .svg o .png
- Validar criterios de calidad antes de finalizar.
- Guardar archivos con la convención correcta.

# Formato de salida 
- Todos los resultados deben guardarse en: entregas/historias-dominio/
- Los archivos deben ser nombrados como:
- AAAA-MM-DD-historia-dominio-<tema>.md
- AAAA-MM-DD-historia-dominio-<tema>.puml o AAAA-MM-DD-historia-dominio-<tema>.egn
- AAAA-MM-DD-historia-dominio-<tema>.svg o AAAA-MM-DD-historia-dominio-<tema>.png
- El Markdown debe insertar o referenciar la imagen exportada de la historia

- El .md debe incluir las siguientes secciones:
## Escenario elegido
## Recorte aplicado
## Actores
## Objetos de trabajo
## Historia paso a paso
## Dudas y supuestos

# Cómo escribir la historia paso a paso

- Cada paso debe incluir:
    - actor
    - acción
    - objeto de trabajo (cuando corresponda)
- Formato sugerido:
    - Actor — acción — objeto
    
# Restricciones de salida

- Un solo escenario.
- Entre 4 y 12 pasos (4–12).
- Hasta 5 actores (≤ 5).
- Hasta 6 objetos de trabajo.(≤6).
- la primera versión debe enfocarse en un solo escenario y preferentemente en el happy path 

# Criterios de calidad

Antes de finalizar:

- La primera versión del modelo debe enfocarse en un solo escenario y preferentemente en el happy path
- Verificar que cada paso de la historia tenga actor, acción y objeto de trabajo cuando corresponda.
- Exigir que el Markdown inserte o referencie la imagen exportada de la historia.
- Evitar mezclar varios procesos distintos en una sola historia.
- No inventar información que no esté en el insumo.
- No utilizar otro nombre para el archivo.
- No incluir secciones vacías.
- El objetivo debe reflejar el propósito real. 
- Respetar exactamente la escritura de títulos y secciones del insumo, incluso si van sin acento.
- Mantener consistencia entre la historia y el diagrama.
- Determinar la fecha actual o una fecha representativa del insumo y usarla para nombrar los archivos en formato AAAA-MM-DD.
- Si aparecen múltiples objetivos distintos → dividir en historias separadas.
- Si cambian los actores principales → probablemente sea otro escenario.
- Si no se puede representar como un flujo único → dividir.

# Entrega esperada

- Un Markdown en entregas/historias-dominio/ con la convención pedida.
- Un diagrama editable .puml o .egn
- Una imagen exportada .svg o .png

