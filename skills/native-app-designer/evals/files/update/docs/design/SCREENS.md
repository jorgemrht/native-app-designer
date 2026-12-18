# Riego: screen by screen

Generated from the design pages by `check_design.py <project> --write-notes`. Do not edit: change the page and run it again.

> The pages are a visual guide. Build each screen with the native structure and components named here, never by
> copying the drawing; where the system draws something differently, the system is right.

## The screens

| Screen | Flow | Presented as | Reached from | States |
|---|---|---|---|---|
| Hoy (`home`) | regar | root | Hoy, Planta | full, empty |
| Planta (`plant`) | regar | push | Hoy | default, overdue |

## Hoy (`home`) · design.html

Las plantas que toca regar hoy; la app se abre aquí.

**States:** full, empty

**Presented as:** root

**When touched:**

- Tocar una planta → abre su ficha (Planta)
- Deslizar una planta hacia la derecha → la marca como regada: sale de la lista de hoy y se fija su próxima fecha (Hoy)
- Tocar Añadir → abre la hoja para dar de alta una planta (flujo Añadir, aún sin diseñar)

### iPhone

- **Structure:** La raíz de una NavigationStack, con título grande y una List(.insetGrouped).
- **Native components:** `ContentUnavailableView`, `List(.insetGrouped)`, `NavigationLink › VStack(Text, Text), swipeActions(edge: .leading)`, `NavigationStack › toolbar`, `Section › footer`, `ToolbarItem(.primaryAction) › Button`, `navigationTitle (large)`
- **Product components** (in COMPONENTS.md): `plant-row`
- **Tips for building it:**
  - Marcar como regada es swipeActions(edge: .leading) con un Button «Regada» y allowsFullSwipe: la página no puede imitar el gesto.
  - Cada fila es un NavigationLink, que dibuja él mismo el chevron; la fila entera es el destino.
  - Sin plantas para hoy, la lista deja paso a un ContentUnavailableView, que centra su símbolo, su título y su texto.
  - Añadir es la única acción principal: un ToolbarItem en .primaryAction.

## Planta (`plant`) · design.html

La ficha de una planta: cada cuánto se riega, cuándo se regó y cuándo toca.

**States:** default, overdue

**Presented as:** push

**When touched:**

- Tocar atrás → vuelve a Hoy
- Tocar Regar ahora → la marca como regada, fija su próxima fecha y vuelve a Hoy (Hoy)

### iPhone

- **Structure:** Una pantalla apilada en la NavigationStack de Hoy, con título en línea y un Form.
- **Native components:** `Button`, `Form`, `LabeledContent`, `NavigationStack › toolbar`, `back button (the system's)`, `navigationTitle (inline)`
- **Tips for building it:**
  - El botón atrás es el del sistema: no se declara ni se dibuja.
  - Cada dato es un LabeledContent: la etiqueta a un lado y el valor al otro los alinea el sistema.
  - «Regar ahora» es un Button en su propia Section, al final del contenido: nunca fijado al borde inferior (aprendizaje activo en PRODUCT.md).
  - Cuando el riego va con retraso, el valor de «Toca» usa el color de error de la paleta y lo dice con palabras, no solo con el color.

