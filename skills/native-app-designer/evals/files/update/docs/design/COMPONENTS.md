# Components

Generated from the design pages by `check_design.py <project> --write-notes`. Do not edit: change the page and run it again.

What the app is built from: the product's own components, each one reusable view or composable built once, then the
platform's native components the pages use.

### Product components

Each is one reusable view (SwiftUI) or composable (Compose), built once and used on the screens listed.

| Component | Platform | Made of | Use it when | Not when | Used on |
|---|---|---|---|---|---|
| `plant-row` | iPhone | NavigationLink › VStack(Text, Text), swipeActions(edge: .leading) | Una planta en una lista, que abre su ficha | Un dato de la ficha: usa LabeledContent | home |
| `plant-row` | iPad | NavigationLink › VStack(Text, Text), swipeActions(edge: .leading) | Una planta en una lista, que abre su ficha | Un dato de la ficha: usa LabeledContent | not used yet |

### iPhone

| Native component | Uses | Screens | Documentation |
|---|---|---|---|
| `Button` | 1 | plant |  |
| `ContentUnavailableView` | 1 | home |  |
| `Form` | 1 | plant |  |
| `LabeledContent` | 4 | plant |  |
| `List(.insetGrouped)` | 1 | home |  |
| `NavigationLink › VStack(Text, Text), swipeActions(edge: .leading)` | 3 | home |  |
| `NavigationStack › toolbar` | 2 | home, plant |  |
| `Section › footer` | 1 | home |  |
| `ToolbarItem(.primaryAction) › Button` | 1 | home |  |
| `back button (the system's)` | 1 | plant |  |
| `navigationTitle (inline)` | 1 | plant |  |
| `navigationTitle (large)` | 1 | home |  |

### Symbols

| Icon in the pages | SF Symbol | Material Symbol | Used on |
|---|---|---|---|
| `add` | `plus` | `add` | iPhone: home |
| `back` | `chevron.backward` | `arrow_back` | iPhone: plant |
| `check` | `checkmark` | `check` | iPhone: home |
| `forward` | `chevron.forward` | `chevron_right` | iPhone: home |

### Custom components

None: every element is native.
