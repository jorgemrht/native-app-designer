# From the need to each platform's own structure

The structure is decided once, from what the person needs, before any screen. Name it by what the platform calls it,
say why it fits and what would change the choice, and design on it. Each platform gets its own answer: one design
painted on four devices is four wrong designs.

This file chooses. The detail of each structure (its parts, how it behaves at each size, what a design may change)
is in [apple-structures.md](apple-structures.md), [apple-structures-mac.md](apple-structures-mac.md) and
[android-structures.md](android-structures.md); read the one you chose before drawing it.

## Contents

- The table
- How to choose
- When the request leads away from native
- One product on several platforms
- Sizes: decide by size class, never by device
- Native behavioral grammar (14 everyday situations: iOS 27 vs Android 13+ M3E)

## The table

Sources: the need tables of the three structures files, which cite the guideline behind each cell.

| The need | iPhone | iPad | Mac | Android, compact | Android, medium and expanded |
|---|---|---|---|---|---|
| A few equal top-level areas | Tab bar (`TabView`), one navigation stack per tab | Tab bar near the top that can become a sidebar (`.sidebarAdaptable`) | Sidebar in a split view | Navigation bar (`NavigationSuiteScaffold`) | Navigation rail, collapsed or expanded |
| Many areas, or a hierarchy | A few tabs plus lists that drill down | Adaptable tab bar with sections, or a split view with a sidebar | Split view: sidebar (two levels at most), content list, detail | Navigation bar for the main three to five, plus a modal rail from a menu icon | Expanded rail, or a permanent drawer |
| Browse a collection and open one item | List or grid, then push | Two-column split view, the selection highlighted | Two or three columns; a table when items have attributes | List-detail scaffold: list, then detail | List and detail side by side |
| A main view with something on each side (a canvas, a document, a map) | The view full screen; tools in toolbars; the inspector becomes a sheet | Split view: sidebar, the view, `inspector` | The same: `NavigationSplitView` plus `inspector`. Never floating panels of your own | Supporting-pane scaffold: supporting content below or in a bottom sheet | Main and supporting panes, 70 / 30 on expanded |
| Editing documents | `DocumentGroup`: the system's document browser, then the editor | The same, a window per document | The same: a window per document, the File menu | The app's own list of documents and an editor | List-detail |
| A short self-contained task | Sheet, with Cancel and Done | Sheet with page or form sizing | Sheet on its window; a separate window if it is long | Modal bottom sheet, or a full-screen dialog | Dialog or a pane |
| A decision that interrupts | Alert, or a confirmation dialog from the control that asked | The same | Alert | `AlertDialog` | `AlertDialog` |
| Settings | A screen of the app for general options; task options in the task; rare ones in the system's Settings | The same | The `Settings` window, opened from the app menu | A list of categories, each pushed | List-detail: categories and their options |
| Search as the main activity | A search tab, or search in the bottom toolbar | A tab or sidebar item for discovery; a trailing toolbar field | A trailing toolbar search field | `SearchBar` that opens full screen | Search bar with docked results |
| One primary action on the screen | A prominent button in the toolbar or at the end of the content | The same | The toolbar's primary action, or a default button in the content | Floating action button | Floating action button in the rail's header, or a button in the pane |
| A utility that is always at hand | A widget, a control or a Live Activity | The same | A menu bar extra, with a menu | A widget or a quick-settings tile | The same |
| Media to see without distraction | Full-screen cover | Full-screen cover, bars hidden while viewing | The system's full screen | Immersive mode | The same |

## How to choose

1. **Write the need in the person's words**, without naming a component: «a la izquierda la lista de simuladores, en
   el centro el simulador, a la derecha quién está conectado».
2. **Find its row.** Several rows may apply at once: the top level of the app is one row, each area inside it
   another.
3. **Take the platform's answer whole.** A split view comes with its sidebar toggle, its collapse on narrow widths
   and its selection; a tab bar comes with one stack per tab. Do not take the picture and leave the behaviour.
4. **Say why and what would change it**: «Tab bar porque son cuatro áreas iguales que la persona alterna; si
   crecieran a siete, pasaría a una lista con secciones».
5. **Check what the structure lets you change** in the platform's components file before promising anything about
   its look.

Signals that decide between neighbours:

| If | Then |
|---|---|
| The areas are peers the person switches between | Tabs or a navigation bar; not a menu |
| The areas are steps of one task | A flow in one stack, not tabs |
| One item is looked at while the list stays useful | Split view or list-detail; a push on a phone |
| Something is adjusted while watching the result | An inspector or a supporting pane; a sheet at a partial height on a phone; never a modal that hides the result |
| The task must be finished or abandoned | A sheet or a dialog, with its Cancel |
| It is an action, not a place | A button or a menu, never a tab |
| It is needed while the app is not in front | The platform's surface for that (menu bar extra, widget, notification), not a window kept open |

## When the request leads away from native

Sometimes the person asks for what the platform does not have: a custom top bar, panels that float over the content,
a tab bar on Android, a hamburger menu on iPhone. Answer in this order:

1. **What it stops being**: which native structure it replaces.
2. **What it costs**: the behaviours that come free with the native one (collapse, keyboard and pointer support,
   accessibility, the next OS's look) and now have to be designed, built and kept.
3. **The native way to get what they want.** There almost always is one: content extended under a sidebar instead of
   a transparent panel; a title menu instead of a custom header; a navigation rail instead of a side menu.
4. **If they still want it**: record the decision in `PRODUCT.md` with what was given up, mark the component custom
   on the page and in the hand-off, and design it fully (every state, every size, every accessibility setting).

A request that only names a look («que la barra lateral sea del color del fondo») is checked against what the
component lets a design change. Where the system owns it, say so and draw it as the system does.

## One product on several platforms

- **Translate the need, never transplant the control.** The same need has a different answer on each platform; the
  row above is the translation.
- **The same things can be done everywhere.** A wider window shows more at once; it does not add or remove
  functions.
- **Each platform keeps its own words and gestures**: Back and the edge swipe on iPhone, the system back gesture on
  Android, the menu bar and keyboard shortcuts on the Mac.
- **Shared between platforms**: the product's objects, its words, its palette's meaning, its states. Not shared:
  navigation, bars, presentations, controls, type scale, motion.

## Sizes: decide by size class, never by device

- **Apple**: compact and regular, per axis. An iPad window can be as narrow as a phone; an iPhone Duo's inner
  display is regular width. A split view collapses to a stack in compact width; an inspector becomes a sheet; a
  popover becomes a sheet.
- **Android**: window size classes by width: compact under 600 dp, medium 600 to 839, expanded 840 to 1199, then
  large and extra-large. They describe the window, not the device, and change while the app runs.
- **Mac**: any window size the person chooses, down to the minimum the design sets. Say what the minimum is and what
  hides first when the window narrows.
- Design the compact layout and the widest one, then decide the sizes between them. On the page, show each.

## Native behavioral grammar (14 everyday situations: iOS 27 vs Android 13+ M3E)

Knowing the component name is not enough; you must respect **when, where, and under what trigger** each platform uses it. Never leak a mode-specific control into the default browsing state, and never transplant one platform's interaction idiom onto the other.

| Situation | iOS / iPadOS 27 (SwiftUI · Liquid Glass) | Android 13+ (Compose · Material 3 Expressive) |
|---|---|---|
| **1. Multi-select, delete, reorder in a list** | Default state is **clean** (no leading circles or handles). Tap *Select* / `EditButton` in toolbar → enters `EditMode` (leading selection circles, trailing `≡` handles, bottom batch toolbar). Single-row quick actions via `swipeActions` + accessible `accessibilityAction`. | Default state is **clean**. Long-press a row → enters **Contextual Action Mode** (`TopAppBar` morphs into selection count + batch actions + `×`). Permanent checkboxes belong only in explicit multi-choice pickers or pure checklists. |
| **2. Filtering & sorting a list** | Toolbar filter `Menu` (`line.3.horizontal.decrease` / `arrow.up.arrow.down`) or `Picker(.segmented)` for 2–4 fixed scopes. Never put Android-style `FilterChip` strips above every list. | Horizontal scrollable `FilterChip` row (`LazyRow`) below `TopAppBar` + sort trigger in toolbar. |
| **3. Primary creation action (`+`)** | Prominent `+` button (`.glassProminent`) at the trailing end of the top toolbar. Never float a FAB over `TabView` or stack a wide button above tabs. | `FloatingActionButton` or `ExtendedFloatingActionButton` anchored bottom-end above `NavigationBar` (with scroll bottom clearance so the last row is never covered). |
| **4. Going back / dismissing** | Circular Liquid Glass back button (chevron `<` only, no text) leading in toolbar + left-edge swipe; in sheets `×` / *Cancel* + swipe-down. | `arrow_back` in `TopAppBar` + system **Predictive Back** from both side edges (keep interactive horizontal controls clear of `24–32 dp` `safeGestures` edge zones). |
| **5. Destructive actions & undo** | Reversible/frequent (archive, delete note) → act immediately and register with `UndoManager` (shake / toolbar or menu Undo — never an Android-style snackbar or floating banner). Irreversible (delete account) → `.confirmationDialog` (Action Sheet) or `.alert` with red `.destructive` role, never default, always paired with *Cancel*. | Reversible → act immediately + `Snackbar` with *Undo*. Irreversible → `AlertDialog` (or `ModalBottomSheet` for multiple choices) with explicit result verb. |
| **6. Secondary item actions** | Long-press `contextMenu` (with preview), toolbar/row `Menu` (`ellipsis` horizontal `•••`), and `swipeActions` (leading positive, trailing destructive). | `DropdownMenu` from `more_vert` (vertical 3 dots) or `ModalBottomSheet` when there are 4+ actions or descriptive icons. |
| **7. Search** | `.searchable` integrated into the floating bottom bar (`Tab(role: .search)` separated at the trailing side of `TabView`) or navigation bar — never a hand-drawn web input box in the body. | `SearchBar` / `DockedSearchBar` or `search` icon in `TopAppBar` expanding into a full-screen `SearchView` with recent queries. |
| **8. Settings & preferences** | `Form` / `List(.insetGrouped)` with `Section` headers and explanatory `footer` text below; `Toggle` trailing, `Picker(.menu)` or push sub-screens for choices. | Flat or tonal `surfaceContainerLow` `ListItem` rows (`supportingContent` displays current value), trailing M3 `Switch`, and `AlertDialog` / `ModalBottomSheet` for choices. |
| **9. Forms & inline validation** | Grouped `Form` rows inside a `.sheet` (`×` cancel leading, `✓` / verb prominent trailing); field hints and errors in native `Section` footer below the group. Never block with an alert for a field error. | `OutlinedTextField` / `FilledTextField` with floating label + `supportingText` below (`isError = true` turns red) inside `ModalBottomSheet` or full-screen `Scaffold`. |
| **10. Adaptive top-level navigation** | Floating Liquid Glass `TabView` on iPhone (3–5 tabs + optional search); `TabView(.sidebarAdaptable)` or `NavigationSplitView` on iPadOS & iPhone Duo open. | `NavigationBar` on `Compact` (`< 600 dp`); `NavigationRail` on `Medium` (`600–839 dp` / foldable open); `PermanentNavigationDrawer` / `ListDetailPaneScaffold` on `Expanded` (`≥ 840 dp`). |
| **11. Transient feedback & offline notice** | Tonal inline banner or brief floating Liquid Glass pill — never a black Material `Snackbar` over `TabView`. | M3 `Snackbar` anchored above `NavigationBar` (max 1 short action like *Undo* / *Retry*) or tonal inline banner for persistent offline state. |
| **12. Sheets, detents & popovers** | `.sheet` with `.presentationDetents([.medium, .large])` and grabber; `.popover` anchored to source control on iPad/Mac. | `ModalBottomSheet` (or persistent `BottomSheetScaffold` over maps/players) with M3 drag handle; never iPad-style arrow popovers. |
| **13. Push vs Sheet vs Alert** | **Push**: drill deeper in hierarchy. **Sheet**: self-contained task (create, edit, filter) with explicit exit. **Alert**: critical interruption or irreversible decision only (≤ 3 short buttons). | Same mental model: **Push** (`NavHost` destination) for drill-down, **ModalBottomSheet** for scoped tasks, **AlertDialog** strictly for critical/irreversible decisions. |
| **14. Empty, loading & cached-error states** | `ContentUnavailableView` (SF Symbol + title + explanation + CTA), `.redacted(reason: .placeholder)` skeletons for initial load, inline banner for offline while keeping cached data visible. | Centered M3 empty/error composition (Material Symbol + title + body + `Button`), expressive `LoadingIndicator` / tonal placeholders for load, tonal banner / `Snackbar` for offline with cached data intact. |
