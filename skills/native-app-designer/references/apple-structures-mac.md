# Apple app structures: the Mac

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-12-01 by a second reader and corrected at the sources.
> Companion to `apple-structures.md` (shared structures, Liquid Glass, the need → structure table, iPhone and iPad).
> Versions: HIG change logs up to 2026-10-28 (Designing for macOS); SwiftUI pages for the 27 SDKs; Xcode 27.3, macOS SDK 27.3.

## Contents
- The Mac at a glance
- Windows and scenes: WindowGroup, Window, UtilityWindow, DocumentGroup, Settings, MenuBarExtra
- Window anatomy, states and styles
- The menu bar
- Split views, sidebars and inspectors on the Mac
- Toolbars on the Mac
- Panels and HUDs
- Sheets, popovers and alerts on the Mac
- Tables, outline views, column views, tab views
- Search, full screen, settings window
- Mac need → structure, in detail
- Outdated lore to avoid (Mac)
- Not found or unchecked

## Sources

| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| hig-macos | HIG Designing for macOS | https://developer.apple.com/design/human-interface-guidelines/designing-for-macos | 2026-10-28 (touch input) | 2026-11-30 |
| hig-windows | HIG Windows | https://developer.apple.com/design/human-interface-guidelines/windows | 2025-06-09 | 2026-11-30 |
| hig-menubar | HIG The menu bar | https://developer.apple.com/design/human-interface-guidelines/the-menu-bar | 2025-06-09 | 2026-11-30 |
| hig-panels | HIG Panels | https://developer.apple.com/design/human-interface-guidelines/panels | no log | 2026-11-30 |
| hig-split | HIG Split views | https://developer.apple.com/design/human-interface-guidelines/split-views | 2025-06-09 | 2026-11-30 |
| hig-sidebars | HIG Sidebars | https://developer.apple.com/design/human-interface-guidelines/sidebars | 2026-06-08 | 2026-11-30 |
| hig-toolbars | HIG Toolbars | https://developer.apple.com/design/human-interface-guidelines/toolbars | 2025-12-16 | 2026-11-30 |
| hig-tabviews | HIG Tab views | https://developer.apple.com/design/human-interface-guidelines/tab-views | 2023-06-05 | 2026-11-30 |
| hig-sheets | HIG Sheets | https://developer.apple.com/design/human-interface-guidelines/sheets | 2026-03-24 | 2026-11-30 |
| hig-popovers | HIG Popovers | https://developer.apple.com/design/human-interface-guidelines/popovers | no log | 2026-11-30 |
| hig-alerts | HIG Alerts | https://developer.apple.com/design/human-interface-guidelines/alerts | 2024-02-02 | 2026-11-30 |
| hig-lists | HIG Lists and tables | https://developer.apple.com/design/human-interface-guidelines/lists-and-tables | 2023-06-21 | 2026-11-30 |
| hig-outline | HIG Outline views | https://developer.apple.com/design/human-interface-guidelines/outline-views | no log | 2026-11-30 |
| hig-column | HIG Column views | https://developer.apple.com/design/human-interface-guidelines/column-views | no log | 2026-11-30 |
| hig-settings | HIG Settings | https://developer.apple.com/design/human-interface-guidelines/settings | 2024-06-10 | 2026-11-30 |
| hig-fullscreen | HIG Going full screen | https://developer.apple.com/design/human-interface-guidelines/going-full-screen | 2025-06-09 | 2026-11-30 |
| hig-layout | HIG Layout | https://developer.apple.com/design/human-interface-guidelines/layout | 2026-09-09 | 2026-11-30 |
| hig-multitasking | HIG Multitasking | https://developer.apple.com/design/human-interface-guidelines/multitasking | 2025-06-09 | 2026-11-30 |
| hig-searchfields | HIG Search fields | https://developer.apple.com/design/human-interface-guidelines/search-fields | 2026-06-08 | 2026-11-30 |
| hig-materials | HIG Materials | https://developer.apple.com/design/human-interface-guidelines/materials | 2025-09-09 | 2026-11-30 |
| liquid-glass | Adopting Liquid Glass | https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass | no date | 2026-11-30 |
| api-windows | Windows (SwiftUI collection) | https://developer.apple.com/documentation/swiftui/windows | current | 2026-11-30 |
| api-windowgroup | WindowGroup | https://developer.apple.com/documentation/swiftui/windowgroup | macOS 11+ | 2026-11-30 |
| api-window | Window | https://developer.apple.com/documentation/swiftui/window | macOS 13+, visionOS 26+; not iOS/iPadOS | 2026-11-30 |
| api-utility | UtilityWindow | https://developer.apple.com/documentation/swiftui/utilitywindow | macOS 15+ | 2026-11-30 |
| api-windowstyle | WindowStyle | https://developer.apple.com/documentation/swiftui/windowstyle | macOS 11+ | 2026-11-30 |
| api-settings | Settings | https://developer.apple.com/documentation/swiftui/settings | macOS 11+ | 2026-11-30 |
| api-menubarextra | MenuBarExtra | https://developer.apple.com/documentation/swiftui/menubarextra | macOS 13+ | 2026-11-30 |
| api-docgroup | DocumentGroup | https://developer.apple.com/documentation/swiftui/documentgroup | iOS 14+, macOS 11+ | 2026-11-30 |
| api-filedoc | FileDocument | https://developer.apple.com/documentation/swiftui/filedocument | listed "11.0–27.3" (deprecated) | 2026-11-30 |
| api-commands | commands(content:) | https://developer.apple.com/documentation/swiftui/scene/commands(content:) | macOS 11+, iOS 14+ | 2026-11-30 |
| api-nsv / api-nsvvis | NavigationSplitView / NavigationSplitViewVisibility | https://developer.apple.com/documentation/swiftui/navigationsplitview · …/navigationsplitviewvisibility | macOS 13+ | 2026-11-30 |
| api-inspector / api-inspectorwidth | inspector / inspectorColumnWidth | https://developer.apple.com/documentation/swiftui/view/inspector(ispresented:content:) · …/inspectorcolumnwidth(min:ideal:max:) | macOS 14+ | 2026-11-30 |
| api-tabview / api-sidebaradaptable / api-grouped | TabView / sidebarAdaptable / grouped | https://developer.apple.com/documentation/swiftui/tabview · …/tabviewstyle/sidebaradaptable · …/tabviewstyle/grouped | grouped: macOS 15+ only | 2026-11-30 |
| api-table | Table | https://developer.apple.com/documentation/swiftui/table | macOS 12+ | 2026-11-30 |
| api-toolbars | Toolbars (SwiftUI) | https://developer.apple.com/documentation/swiftui/toolbars | current | 2026-11-30 |
| hig-modality / api-sheet / api-search | HIG Modality, sheet(isPresented:…), SearchFieldPlacement | as in `apple-structures.md` › Sources | see that file | 2026-11-30 |
| avail | Availability table | `availability.md` (this folder): first versions copied from each symbol's page | — | 2026-12-01 |

Re-read on 2026-12-01: hig-macos (names no macOS version for touch input), hig-windows, hig-menubar, hig-sheets,
hig-toolbars.

## The Mac at a glance

- Large displays: more content in fewer nested levels, less modality; people resize, hide, show and move windows;
  full screen offered; every command in the menu bar; keyboard shortcuts; customisable toolbars [Guideline ·
  hig-macos].
- Touch displays (2026-10-28): touch is for brief interactions; larger tap targets and controls that expand on
  touch, while control size and density stay tuned for keyboard and pointer [Guideline · hig-macos]. Which macOS
  release brings touch [Unchecked: the page names no version].
- Multitasking is the default: several apps' windows at once, layered with shadows and state appearances
  [Guideline · hig-multitasking].
- Don't put controls or critical information at the bottom of a window, nor content behind the camera housing
  [Guideline · hig-layout].

## Windows and scenes

| Scene | Use for | Behaviour the system owns | Source |
|---|---|---|---|
| `WindowGroup` | The main interface; one template, many windows | Several windows at once; tabs gathered into one window; standard window commands; File > New lists it; the title shows in the title bar and Window menu (app name if none); `openWindow(value:)` brings an existing window for the same value forward | [API · api-windowgroup] |
| `Window` | A single, unique window (e.g. a "Connection Doctor"), or the main scene when multiple windows make no sense | Listed in the Window menu; `openWindow(id:)` brings it front if open; if it is the app's only primary scene, closing it quits the app; macOS 13+ and visionOS 26+, not iOS/iPadOS | [API · api-window] |
| `UtilityWindow` | Tool palettes or inspector windows for the focused main window | Reads the focused scene's values; floating level; hides when inactive; only takes focus when needed; Esc dismisses; not minimisable; adds a show/hide item to the View menu; macOS 15+ | [API · api-utility] |
| `DocumentGroup` | Apps that open, create and save files | Document menu commands and multiple documents on macOS; a document browser and multiwindow on iOS | [API · api-docgroup] |
| `Settings` | App-wide settings | Enables App menu > Settings… and its shortcut; often a `TabView` of panes; macOS only | [API · api-settings] |
| `MenuBarExtra` | Functionality available while the app isn't active, or a menu-bar-only utility | Menu or `.window` style; `isInserted` binding; a menu-bar-only app quits if the person removes the extra; `LSUIElement` hides Dock icon and app switcher entry | [API · api-menubarextra] |

- Prefer `WindowGroup` for the main scene in most cases [API · api-window]. Primary windows hold the main navigation;
  auxiliary windows serve one task and have a close button [Guideline · hig-windows].
- Open new windows at the right moments (Mail's compose), not by default; offer "Open in New Window" in a context
  menu or File menu [Guideline · hig-windows]. Never custom window frames or controls; say "window" to people,
  never "scene" [Guideline · hig-windows].
- Scene modifiers a design may set: `defaultSize`, `windowResizability`, `defaultPosition`, `windowStyle`,
  `windowToolbarStyle`, `windowToolbarLabelStyle`, `windowLevel`, `defaultLaunchBehavior`, `restorationBehavior`,
  `windowManagerRole`, `windowBackgroundDragBehavior`, `windowToolbarFullScreenVisibility`, and per view
  `windowDismissBehavior`, `windowFullScreenBehavior`, `windowMinimizeBehavior`, `windowResizeBehavior` [API ·
  api-windows].
- Documents: `FileDocument` is listed as available "11.0–27.3" (deprecated) and `DocumentGroup` lists newer
  `init(allowCreating:editor:makeDocument:)` and `init(viewer:makeReadableDocument:)` initializers [API · api-filedoc,
  api-docgroup].

## Window anatomy, states and styles

- A window = frame (title bar, window controls, optional toolbar, rarely a bottom bar) + body [Guideline ·
  hig-windows].
- States: main (frontmost of the app, one per app), key (receives input, one on screen; a panel can be key),
  inactive (grey controls, no vibrancy) — system-drawn; custom windows must keep these appearances [Guideline ·
  hig-windows].
- Bottom bar: avoid critical items there; only a little info about the window's content (Finder's status bar); more
  → an inspector [Guideline · hig-windows].
- `WindowStyle`: `automatic`, `titleBar`, `hiddenTitleBar` (hides title and title-bar backing so content shows more),
  `plain`, `volumetric` (visionOS) [API · api-windowstyle]. Hiding the title bar does not license drawing a custom
  top bar: custom window UI is discouraged [Guideline · hig-windows] [Inferred].
- Windows have rounder corners to fit floating controls (Liquid Glass, macOS 26+) [API · liquid-glass, avail].

## The menu bar

- Order: Apple menu (system, unmodifiable) · *AppName* · File · Edit · Format · View · app-specific menus · Window ·
  Help · then menu bar extras on the trailing side [Guideline · hig-menubar].
- Keep the system menus and their order; always show the same items (disable, don't hide); standard icons for
  standard actions; support standard shortcuts; one-word menu titles [Guideline · hig-menubar].
- View menu, even if minimal: Show/Hide Tab Bar, Show All Tabs, Show/Hide Toolbar, Customize Toolbar, Show/Hide
  Sidebar, Enter/Exit Full Screen; titles reflect the current state [Guideline · hig-menubar].
- Window menu, even with one window: Minimize, Zoom, window list; panels don't belong in its document list
  [Guideline · hig-menubar, hig-panels].
- Every toolbar item must also exist as a menu command [Guideline · hig-toolbars].
- In full screen the menu bar hides until the pointer reaches the top [Guideline · hig-menubar].
- Menu bar height: 24 pt [Guideline · hig-menubar].
- SwiftUI: `commands(content:)` with `CommandMenu`/`CommandGroup`; each command menu is a top-level menu
  [API · api-commands]. `InspectorCommands` adds the standard inspector commands [API · api-inspector].
- **Menu bar extras**: an icon on the trailing side while the app runs; prefer a symbol (template image recoloured by
  the system); click shows a menu, a popover only when functionality is too complex for a menu; the person decides
  whether it's shown (setting, optionally during setup); the system may hide extras for space, so never rely on them
  and also offer a Dock menu [Guideline · hig-menubar].

## Split views, sidebars and inspectors on the Mac

- Panes vertical, horizontal or both; draggable dividers; prefer the thin divider, 1 pt; set min/max pane sizes that
  keep the divider visible; let people hide panes (editing focus) and offer several ways back (toolbar button, menu
  command with shortcut) [Guideline · hig-split].
- SwiftUI: `NavigationSplitView` for sidebar/content/detail navigation; `HSplitView`/`VSplitView` for generic
  resizable panes [Guideline · hig-split]. macOS always shows the content column of a three-column split view
  [API · api-nsvvis].
- Sidebar: row height, text and glyph size follow the small/medium/large sidebar size, which people set in General
  settings; may auto-hide when the window narrows (Mail); nothing critical at the bottom; icons follow the person's
  system accent colour; Show/Hide Sidebar in the View menu [Guideline · hig-sidebars]. `.sidebarAdaptable` tab view
  is always a sidebar on macOS [API · api-sidebaradaptable].
- Inspector: details of the selection, updating with it — as a split-view pane (`inspector`) or a panel [Guideline ·
  hig-panels]. `inspectorColumnWidth(min:ideal:max:)`; double-clicking the divider restores `ideal` [API ·
  api-inspectorwidth]. An Info window whose content does not follow the selection is a regular window, not a panel
  [Guideline · hig-panels].
- Liquid Glass (macOS 26+): sidebar and inspector float in the glass layer; extend content beneath with
  `backgroundExtensionEffect()` (26); check safe areas next to them [API · liquid-glass, avail].
- **A design may change**: pane count, initial visibility, widths, style, divider style (AppKit), the content under
  the panes. **The system owns**: the sidebar's and inspector's glass/material, row metrics tied to sidebar size, the
  toggle, the reflow [Inferred from hig-sidebars, liquid-glass, api-nsv].

## Toolbars on the Mac

- In the window frame, below or integrated with the title bar; the title can sit inline with controls; items have no
  bezel [Guideline · hig-toolbars].
- Leading: sidebar toggle, back, title, document menu (not customisable). Centre: customisable, overflows first.
  Trailing: always visible, inspector toggles, search, More menu, primary action [Guideline · hig-toolbars].
- Let people customise (`toolbar(id:)`, Customize Toolbar in the View menu) [Guideline · hig-toolbars] [API ·
  api-toolbars].
- Window toolbar styles via `windowToolbarStyle`; label style (icon, title, both) via `windowToolbarLabelStyle`
  [API · api-windows]. Exact style names not fetched [Unchecked].
- Don't put a settings button in the toolbar [Guideline · hig-settings].

## Panels and HUDs

- A panel floats above windows with controls or information for the active window or selection — e.g. Fonts,
  Colors, Inspector; less prominent than the main window [Guideline · hig-panels].
- Simple adjustment controls (sliders, steppers), not typing; short noun title; shown when the app is active,
  hidden when inactive; no minimise button; out of the Window menu's document list; menus say "Show Inspector",
  never "panel" [Guideline · hig-panels].
- HUD style (dark, translucent): only for media apps, when a standard panel would obscure content, and when few
  controls are needed; keep small; one style across modes [Guideline · hig-panels].
- SwiftUI: `UtilityWindow` provides panel behaviour [API · api-utility] [Inferred: the HIG names only `NSPanel`].
- Use a panel, not a sheet, when people repeatedly provide input and observe results (find and replace) [Guideline ·
  hig-sheets].

## Sheets, popovers and alerts on the Mac

- Sheet: a card with rounded corners over a dimmed parent window; people can still use the app's other windows;
  reasonable default size, resizable if useful [Guideline · hig-sheets]. For editing a document or long tasks prefer
  a separate window; for media, full screen [Guideline · hig-sheets].
- Popover: can be detachable, turning into a panel when dragged; keep its look when detached [Guideline ·
  hig-popovers].
- Alert: app icon shown automatically (replaceable); suppression checkbox, accessory view and Help button allowed;
  caution symbol sparingly; Esc or ⌘. cancels [Guideline · hig-alerts].
- Modal dismissal on Mac: a button in the content, not a swipe [Guideline · hig-modality].

## Tables, outline views, column views, tab views

- **Table** (`Table`): sortable by clicking headers (click again reverses); resizable columns; alternating row
  colours for wide tables; horizontal scrolling when columns overflow; scroll bars follow the system setting
  [Guideline · hig-lists] [API · api-table]. Hierarchical data → outline view [Guideline · hig-lists].
- **Outline view**: hierarchy in the first column only, attribute columns after; headings always in multi-column;
  sortable per level; resizable columns; remember expansion; Option-click expands all; centred-ellipsis truncation;
  search field in the toolbar when it's the main view; often the leading pane of a split view [Guideline ·
  hig-outline]. SwiftUI: `OutlineGroup` or `Table(_:children:)` [Guideline · hig-outline] [API · api-table]. Not on
  iOS/iPadOS [Guideline · hig-outline].
- **Column view (browser)**: deep hierarchy navigated back and forth, no sorting needed (Finder's column view); root
  in the first column; preview of a leaf; resizable columns; AppKit `NSBrowser` only — no SwiftUI equivalent named
  [Guideline · hig-column]. On iPad use a split view instead [Guideline · hig-column].
- **Tab view** (tabbed control on top of a pane, Mac only): closely related panes whose controls affect only that
  pane; noun labels; no more than six tabs, otherwise a pop-up menu; inset from the window edges [Guideline ·
  hig-tabviews]. SwiftUI `TabView` with `.grouped` style (macOS 15+) is the nearest [API · api-grouped]
  [Inferred].

## Search, full screen, settings window

- Search: trailing toolbar field for most apps; top of the sidebar to filter it; a sidebar item for a discovery
  area; keep iPad and Mac consistent [Guideline · hig-searchfields].
- Full screen: use the system's (handles the camera housing); people enter with the window button, View menu or
  ⌃⌘F; no custom window-mode menus; adjust layout, don't resize the window; keep the Dock reachable except in games
  [Guideline · hig-fullscreen]. `windowToolbarFullScreenVisibility` controls the toolbar in full screen [API ·
  api-windows].
- Settings window: App menu > Settings… (⌘,); toolbar of panes, non-customisable, always visible, active pane
  marked; title = current pane, or "AppName Settings" if single-pane; dim minimise and zoom; reopen the last pane;
  document-level options in the File menu [Guideline · hig-settings].

## Mac need → structure, in detail

| Need | Structure | SwiftUI |
|---|---|---|
| A few equal areas | Sidebar listing the areas, or tabs as View menu items with shortcuts | `TabView` + `.sidebarAdaptable` or `NavigationSplitView` [API · api-sidebaradaptable] |
| Many areas / hierarchy | Sidebar (≤ 2 levels) + content list + detail | `NavigationSplitView(sidebar:content:detail:)` [Guideline · hig-sidebars] |
| Browse and open one item | Content table/list + detail; "Open in New Window" option | `NavigationSplitView`, `Table`, `WindowGroup(for:)` [API · api-windowgroup] |
| Canvas with things on each side | Sidebar + canvas + inspector; HUD only for media | `NavigationSplitView` + `inspector`, or `UtilityWindow` palettes [API · liquid-glass, api-utility] |
| Document editing | A window per document, File menu, autosave | `DocumentGroup` [API · api-docgroup] |
| Short self-contained task | Sheet on the parent window | `sheet` [API · api-sheet] |
| Repeated input with visible results | Panel | `UtilityWindow` [Inferred] |
| Settings | Settings window | `Settings` [API · api-settings] |
| Menu bar utility | Menu bar extra, menu style | `MenuBarExtra` [API · api-menubarextra] |
| Search-first app | Trailing toolbar search; dedicated sidebar item for discovery | `searchable(placement: .toolbar / .sidebar)` [API · api-search] |
| Single-instance tool or status window | Window listed in the Window menu | `Window` [API · api-window] |

## Outdated lore to avoid (Mac)

- "Hide the title bar and draw your own top bar or floating side panels." → Avoid custom window UI; use the system
  toolbar, sidebar and inspector [Guideline · hig-windows] [API · liquid-glass].
- "A menu bar extra opens a popover." → Show a menu unless the content is too complex [Guideline · hig-menubar].
- "Put a gear button in the toolbar for preferences." → Settings item in the App menu, not the toolbar [Guideline ·
  hig-settings].
- "The Mac is pointer-only." → Macs with touch displays exist; enlarge touch targets without changing density
  [Guideline · hig-macos].
- "Panels for everything secondary." → An inspector is a split-view pane or panel; an Info window is a regular
  window; prefer standard panels to HUDs [Guideline · hig-panels].
- "Window menu is optional with one window." → Provide it, with Minimize and Zoom [Guideline · hig-menubar].
- "Toolbar items can be toolbar-only." → Each needs a menu command [Guideline · hig-toolbars].
- "Custom full-screen modes." → Use the system full screen [Guideline · hig-fullscreen].

## Not found or unchecked

- Names of the `WindowToolbarStyle` styles (unified, expanded, compact…) were not fetched [Unchecked].
- Default or minimum widths of Mac sidebars and inspectors: none published [Inferred: absent from fetched pages].
- How `commands` appear in the iPadOS menu bar: the fetched page only mentions the shortcut HUD on iPadOS, older
  wording than the HIG's iPadOS menu bar [Unchecked].
- `UtilityWindow` as the HIG's "panel" is an inference [Inferred].
