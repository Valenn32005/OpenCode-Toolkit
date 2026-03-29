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

# Reglas del modelo

- La cercanía al centro expresa relación operativa con el sistema, no jerarquía.
- El centro representa el sistema analizado, NO un interesado.
- No inventar interesados sin evidencia mínima.
- Si la ubicación es dudosa → marcar como "dudoso" y explicarlo.
- Un interesado aparece UNA sola vez (sin duplicados).

# Instrucciones

1. Leer completamente el insumo.
2. Identificar fecha representativa.
3. Identificar el sistema analizado.
4. Detectar interesados:
   - explícitos (mencionados directamente)
   - inferidos (solo si hay evidencia indirecta clara)
5. Normalizar nombres:
   - unificar sinónimos (ej: “bibliotecaria” y “encargada” → uno solo)
6. Clasificar cada interesado en UNA capa.
7. Definir:
   - relación con el sistema
   - justificación (UNA sola frase breve)
   - estado: explícito / inferido / dudoso
8. Construir tabla de registro.
9. Generar diagrama Onion Model (PlantUML).
10. Validar criterios de calidad antes de responder.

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

- con exportable .png la referencia debe ser: ![Onion Model](./AAAA-MM-DD-interesados-<tema>.png)

# Restricciones

- Máximo 12 interesados (≤12)
- Cada interesado aparece UNA sola vez
- Justificación = UNA frase breve
- PROHIBIDO:
  - inventar interesados sin evidencia
  - duplicar actores con distinto nombre
  - mezclar múltiples sistemas
  - omitir archivos requeridos
- Cada interesado debe tener:
  - capa válida
  - relación clara
  - estado asignado


# Formato de salida 
- Todos los resultados deben guardarse en: entregas/interesados/
- Los archivos deben ser nombrados como:
- AAAA-MM-DD-interesados-<tema>.md  
- AAAA-MM-DD-interesados-<tema>.puml  
- AAAA-MM-DD-interesados-<tema>.png  

La respuesta DEBE seguir EXACTAMENTE esta estructura y no agregar texto fuera de ella:

---

## 1. Archivo Markdown

Ruta:
entregas/interesados/AAAA-MM-DD-interesados-<tema>.md

Contenido EXACTO:

```md
# Interesados - <tema>

![Onion Model](AAAA-MM-DD-interesados-<tema>.png)

## Sistema analizado
<texto>

## Criterio de capas
- Our System: <texto>
- Containing System: <texto>
- Wider Environment: <texto>

## Resumen del modelo
<texto>

## Registro de interesados

| ID | Interesado | Capa | Relación con el sistema | Justificación | Estado |
|----|------------|------|--------------------------|--------------|--------|
| 1  | ...        | ...  | ...                      | ...          | ...    |

## Cobertura faltante
- ...

## Próximas acciones
- ...


- Un Markdown en entregas/interesados/ con la convención pedida
- Un diagrama editable (.puml)
- Una imagen exportada del modelo (.png)
- El Markdown tiene que referenciar la imagen exportada del modelo y utilizando el mismo exportable que se utilice al hacer la imagen

La respuesta DEBE contener EXACTAMENTE 3 archivos y NADA MÁS:

1. Un archivo Markdown (.md)
2. Un archivo PlantUML (.puml)
3. Una imagen del modelo (.png)

PROHIBIDO:
- generar .drawio
- generar .svg
- generar más de un archivo por tipo
- repetir archivos

# Reglas de naming (OBLIGATORIAS)

- Reemplazar AAAA-MM-DD por la fecha determinada en el paso 2
- Si no hay fecha clara en el insumo → usar la fecha actual
- Reemplazar <tema> por un identificador corto, en minúsculas y sin espacios (ej: biblioteca, turnos, reservas)
- NO dejar placeholders sin reemplazar
- TODOS los archivos deben usar EXACTAMENTE el mismo nombre base

## 2. Archivo PlantUML

Ruta:
entregas/interesados/AAAA-MM-DD-interesados-<tema>.puml

Contenido EXACTO (NO resumen, NO explicación, NO texto adicional):

@startuml

rectangle "Wider Environment" {

  rectangle "Containing System" {

    rectangle "Our System" {

      rectangle "<Sistema analizado>" as Sistema

      ' Interesados en Our System
      rectangle "<Interesado 1>"
      rectangle "<Interesado 2>"

    }

    ' Interesados en Containing System
    rectangle "<Interesado 3>"
    rectangle "<Interesado 4>"

  }

  ' Interesados en Wider Environment
  rectangle "<Interesado 5>"
  rectangle "<Interesado 6>"

}

@enduml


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


# Validación final obligatoria

Antes de responder:

- [ ] El .puml usa estructura en capas (rectángulos anidados)
- [ ] El sistema está en el centro
- [ ] Cada interesado está en su capa correcta
- [ ] NO hay flechas ni relaciones
- [ ] El Markdown y el diagrama tienen los mismos interesados
- [ ] El Markdown referencia correctamente el .png
- [ ] No hay placeholders sin reemplazar

Si alguna condición falla → REHACER la salida.