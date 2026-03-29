---
name: modelar-historia-dominio
description: "La skill reconstruye un escenario de trabajo a partir de insumos desordenados y produce una historia de dominio clara, acotada, consistente y representada pictográficamente en DomainStory-PlantUML. Usar cuando quieras convertir notas desordenadas o información parcial en una historia de dominio clara acotada y visualmente comprensible."
---

# Objetivo
Transformar insumos desordenados en una historia de dominio clara, acotada y representada pictográficamente.

# Instrucciones

1. Leer el insumo ingresado completamente.
2. Identificar una fecha representativa del insumo.
3. Identificar el tema principal.
4. Definir UN solo escenario concreto (NO más de uno).
5. Aplicar un recorte claro (happy path, sin excepciones).
6. Identificar:
   - Actores (máximo 5)
   - Objetos de trabajo (máximo 6)
7. Construir la historia paso a paso (flujo lineal).
8. Generar el diagrama usando DomainStory-PlantUML.
9. Asegurar consistencia total entre historia y diagrama.
10. Preparar los 3 archivos requeridos:
    - .md
    - .puml
    - .png
11. Validar TODOS los criterios de calidad antes de responder.

# Formato de salida (OBLIGATORIO)

La respuesta DEBE seguir EXACTAMENTE esta estructura y no agregar texto fuera de ella:

---

## 1. Archivo Markdown

Ruta:
entregas/historias-dominio/AAAA-MM-DD-historia-dominio-<tema>.md

Contenido EXACTO:

# Historia de Dominio - <tema>

![Historia de dominio](AAAA-MM-DD-historia-dominio-<tema>.png)

## Escenario elegido
<texto>

## Recorte aplicado
<texto>

## Actores
- Actor 1
- Actor 2

## Objetos de trabajo
- Objeto 1
- Objeto 2

## Historia paso a paso
1. Actor — acción — objeto
2. Actor — acción — objeto
3. Actor — acción — objeto

## Dudas y supuestos
- ...

- Todos los resultados deben guardarse en: entregas/historias-dominio/
- Los archivos deben ser nombrados como:
- AAAA-MM-DD-historia-dominio-<tema>.md
- AAAA-MM-DD-historia-dominio-<tema>.puml
- AAAA-MM-DD-historia-dominio-<tema>.png

- El Markdown debe insertar o referenciar la imagen exportada de la historia

- El Markdown debe incluir las siguientes secciones:
## Escenario elegido
## Recorte aplicado
## Actores
## Objetos de trabajo
## Historia paso a paso
## Dudas y supuestos

- Un Markdown en entregas/historias-dominio/ con la convención pedida.
- Un diagrama editable .puml
- Una imagen exportada .png
- El Markdown tiene que referenciar la imagen exportada del modelo y utilizando el mismo exportable que se utilice al hacer la imagen

# Reglas de naming (OBLIGATORIAS)

- Reemplazar AAAA-MM-DD por la fecha determinada en el paso 2
- Si no hay fecha clara en el insumo → usar la fecha actual
- Reemplazar <tema> por un identificador corto, en minúsculas y sin espacios (ej: biblioteca, turnos, reservas)
- NO dejar placeholders sin reemplazar
- TODOS los archivos deben usar EXACTAMENTE el mismo nombre base

# Cómo escribir la historia paso a paso

- Cada paso debe incluir:
    - actor
    - acción
    - objeto de trabajo (cuando corresponda)
- Formato sugerido:
    - Actor — acción — objeto
    
# Restricciones duras (OBLIGATORIAS)

- EXACTAMENTE 1 escenario
- Entre 4 y 12 pasos
- Cada paso debe tener: Actor — acción — objeto (si aplica)
- Máximo 5 actores
- Máximo 6 objetos
- SOLO happy path (sin errores, sin alternativas)
- PROHIBIDO:
  - listar interesados
  - hacer tablas
  - mezclar múltiples procesos
  - inventar información no presente en el insumo
  - omitir archivos requeridos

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

# Validación final obligatoria

Antes de responder:

- [ ] El Markdown referencia correctamente el .png con ./ y mismo nombre
- [ ] El .puml usa DomainStory (Person, System/Object, Rel)
- [ ] Hay correspondencia 1 a 1 entre pasos y relaciones
- [ ] El diagrama es renderizable sin errores
- [ ] No hay placeholders sin reemplazar

Si alguna condición falla → REHACER la salida.