# Apple app structures: the Mac

> Windows, scenes, the menu bar, panels and the structures only the Mac has, for macOS 27.
> Companion to `apple-structures.md` (shared structures, Liquid Glass, the need → structure table, iPhone and iPad).
> A number in brackets after an API is the first macOS version that has it. «(not certain)» marks what Apple leaves open.

## Contents
- The Mac at a glance
- Pointer, and touch for hidden controls
- Windows and scenes
- Window anatomy, states and styles
- The menu bar
- Split views, sidebars and inspectors on the Mac
- Toolbars on the Mac
- Panels and HUDs
- Sheets, popovers and alerts on the Mac
- Tables, outline views, column views, tab views
- Search, full screen, settings window
- Mac need → structure, in detail
- An iPad app on the Mac (Mac Catalyst)
- Outdated lore to avoid (Mac)
- Not certain: say so when a design depends on it

## The Mac at a glance

- Large displays: more content in fewer nested levels, less modality; people resize, hide, show and move windows;
  full screen offered; every command in the menu bar; keyboard shortcuts; customisable toolbars.
- Touch exists on the Mac, on a touch display or on an iPad connected with Sidecar, so any app can be touched. It is always
  secondary and for brief interactions: control size and density stay tuned for keyboard and pointer, and small controls
  expand while touched. Nothing is reachable by touch alone.
- Multitasking is the default: several apps' windows at once, layered with shadows and state appearances.
- Don't put controls or critical information at the bottom of a window, nor content behind the camera housing. A sheet's
  or a dialog's own buttons do close its content.

## Pointer, and touch for hidden controls

- The pointer says what it can do: arrow, I-beam over text, pointing hand on a link, open and closed hand to move content,
  resize arrows on edges and dividers, cross for precise selection. While dragging: copy, link (alias), disappears when dropped,
  not allowed here. Use the system's (`pointerStyle(_:)` in SwiftUI).
- Dragging: an item is picked and dragged in one movement, without selecting it first. Dragged out of an inactive window, an
  unselected item leaves that window's selection as it was. Option copies only if it is held when the item is dropped.
- System gestures keep their meaning in a canvas, a page viewer or an image: swipe sideways for the previous or next page, pinch to
  zoom, turn two fingers to rotate, secondary click for the context menu, force click to look up or preview.
- Trackpad and touch, action by action: click = tap; double click (open) = double tap; two-finger slide = one-finger slide;
  secondary click = touch and hold; click and drag = touch and hold, then drag. What needs a modifier key with the pointer
  has an equivalent by touch.
- A small or packed control of your own grows when touched, stays large while held and for a moment after. The system's steppers,
  sliders and dials already do.
- Controls that appear on hover, on a Mac with touch:
  - Only the essential ones need it; not tooltips, nor what touch already does (a carousel's arrows). Don't leave them always
    visible for touch's sake.
  - A tap where the control lives reveals it, without activating it or changing the selection; it hides after use or a few
    seconds. The essential ones are in the context menu too.
  - Sidebar: tapping a row or header does its normal action and reveals only its controls. Tabbed window: any tap shows the
    selected tab's close button; if that tab is closed by touch, the button passes to the one now selected.

## Windows and scenes

| Scene | Use for | Behaviour the system owns |
|---|---|---|
| `WindowGroup` | The main interface; one template, many windows | Several windows at once; tabs gathered into one window; standard window commands; File > New lists it; the title shows in the title bar and Window menu (app name if none); `openWindow(value:)` brings an existing window for the same value forward |
| `Window` | A single, unique window (e.g. a "Connection Doctor"), or the main scene when multiple windows make no sense | Listed in the Window menu; `openWindow(id:)` brings it front if open; if it is the app's only primary scene, closing it quits the app; macOS 13+ and visionOS 26+, not iOS/iPadOS |
| `UtilityWindow` | Tool palettes or inspector windows for the focused main window | Reads the focused scene's values; floating level; hides when inactive; only takes focus when needed; Esc dismisses; not minimisable; adds a show/hide item to the View menu; macOS 15+ |
| `DocumentGroup` | Apps that open, create and save files | Document menu commands and multiple documents on macOS; a document browser and multiwindow on iOS |
| `Settings` | App-wide settings | Enables App menu > Settings… and its shortcut; often a `TabView` of panes; macOS only |
| `MenuBarExtra` | Functionality available while the app isn't active, or a menu-bar-only utility | Menu or `.window` style; `isInserted` binding; a menu-bar-only app quits if the person removes the extra; `LSUIElement` hides Dock icon and app switcher entry |

- Prefer `WindowGroup` for the main scene in most cases. Primary windows hold the main navigation;
  auxiliary windows serve one task and have a close button.
- Open new windows at the right moments (Mail's compose), not by default; offer "Open in New Window" in a context
  menu or File menu. Never custom window frames or controls; say "window" to people,
  never "scene".
- Scene modifiers a design may set: `defaultSize`, `windowResizability`, `defaultPosition`, `windowStyle`,
  `windowToolbarStyle`, `windowToolbarLabelStyle`, `windowLevel`, `defaultLaunchBehavior`, `restorationBehavior`,
  `windowManagerRole`, `windowBackgroundDragBehavior`, `windowToolbarFullScreenVisibility`, and per view
  `windowDismissBehavior`, `windowFullScreenBehavior`, `windowMinimizeBehavior`, `windowResizeBehavior`.
- Documents: `FileDocument` (from 11.0) is deprecated in 27.3. A document is now a `Document`, or only a `ReadableDocument` in
  a viewer, or a `WritableDocument`; `DocumentGroup` has the newer `init(allowCreating:editor:makeDocument:)` and
  `init(viewer:makeReadableDocument:)` initializers.
- The system can give document windows autosave, the browser of earlier versions, Rename, Move To, Duplicate, Revert and Lock:
  don't draw them; say which ones the app offers, and draw the document that can only be read.

## Window anatomy, states and styles

- A window = frame (title bar, window controls, optional toolbar, rarely a bottom bar) + body.
- States: main (frontmost of the app, one per app), key (receives input, one on screen; a panel can be key),
  inactive (grey controls, no vibrancy) — system-drawn; custom windows must keep these appearances.
- Bottom bar: avoid critical items there; only a little info about the window's content (Finder's status bar); more
  → an inspector.
- `WindowStyle`: `automatic`, `titleBar`, `hiddenTitleBar` (hides title and title-bar backing so content shows more),
  `plain`, `volumetric` (visionOS). Hiding the title bar does not license drawing a custom
  top bar: custom window UI is discouraged.
- A view of your own with a translucent ground: choose what it blends with, what is behind the window or what is inside it, and
  whether its text is vibrant, by what must stand out; look at it over a busy desktop too.
- Windows have rounder corners to fit floating controls (Liquid Glass, macOS 26+).

## The menu bar

- Order: Apple menu (system, unmodifiable) · *AppName* · File · Edit · Format · View · app-specific menus · Window ·
  Help · then menu bar extras on the trailing side.
- Keep the system menus and their order; always show the same items (disable, don't hide); standard icons for
  standard actions; support standard shortcuts; one-word menu titles.
- *AppName* menu, in order: About (alone, then a separator; no version number; a short app name, 16 characters at most) ·
  Settings…, with the app's own configuration items in the same group · Services · Hide, Hide Others, Show All · Quit.
- File menu, in order: New *Thing* (names what is created) · Open… · Open Recent (names, never paths; newest first; Clear Menu) ·
  Close, or Close Tab · Save · Duplicate · Rename… · Move To… · Export As… · Revert To · Page Setup… · Print…. Duplicate
  rather than Save As or Copy To; Export As only for formats the app does not normally handle. An app without files renames
  or drops this menu.
- Where the app takes pictures or documents, offer the system's Import from iPhone or iPad (take a photo, scan) for the selected item
  (`ImportFromDevicesCommands`).
- Edit menu: Undo and Redo name what they act on (Undo Typing); the command is Delete, never Erase or Clear; Find goes in File
  when people search for files or objects instead of inside the text.
- Format menu only if the app edits styled text (Font and Text submenus).
- The product's own menus go between View and Window, from general to specific, following its hierarchy (mailboxes, then
  messages). Every command is listed, also the rare and the advanced.
- View menu, even if minimal: Show/Hide Tab Bar, Show All Tabs, Show/Hide Toolbar, Customize Toolbar, Show/Hide
  Sidebar, Enter/Exit Full Screen; titles reflect the current state.
- Window menu, even with one window: Minimize, Zoom, the tab commands if windows have tabs, Bring All to Front, and the open windows in
  alphabetical order. Panels and modals are not in that list, but a panel may have a Show/Hide item (`UtilityWindow` puts its own
  in View: leave it there). Closing is in File, appearance in View, and Zoom is not full screen.
- Help menu: the app's help, a separator, then very few extras. A Help button opens the help at the topic of that
  screen.
- An item that changes while a modifier is held (Minimize → Minimize All): one modifier only, a shortcut to what can also be
  done another way, and only in the menu bar, not in context or Dock menus.
- Every toolbar item must also exist as a menu command.
- In full screen the menu bar hides until the pointer reaches the top.
- Menu bar height: 24 pt.
- SwiftUI: `commands(content:)` with `CommandMenu`/`CommandGroup`; each command menu is a top-level menu.
  `InspectorCommands` adds the standard inspector commands.
- **Menu bar extras**: an icon on the trailing side while the app runs; prefer a symbol (template image recoloured by
  the system); click shows a menu, a popover only when functionality is too complex for a menu; the person decides
  whether it's shown (setting, optionally during setup); the system may hide extras for space, so never rely on them
  and also offer a Dock menu.
- **Dock menu** (secondary click on the Dock icon): a few high-value items of your own beside the system's: open or
  recent windows, and what helps with no window open (New Message). Each one also exists elsewhere.

## Split views, sidebars and inspectors on the Mac

**What to draw** (`NavigationSplitView`)

| The window | Sidebar | Sidebar toggle | The rest |
|---|---|---|---|
| On opening, whatever its shape | Shown: a full-height column flush with the leading edge, up to the top of the window, the window controls over it | Inside the sidebar, at the trailing end of its top band | Beside it: its own stretch of toolbar with title and actions |
| Hidden by the person | Gone | In the toolbar, right after the window controls | Takes the whole window |
| Narrowed towards its minimum | Gives way first, by itself; then the inspector [This skill's rule] | As when hidden | The detail keeps a width it can be used at |

- Rows are 32 pt as they come, symbol and title, the selected one filled. No card, margin or shadow round the sidebar, and one
  toggle only.
- Unlike the iPad there is no portrait case and no single column with Back: state the window's minimum size and draw the window at it.
- What people always need is not only in the sidebar: when it is hidden, the command is still in the toolbar or the menu bar.
- Panes vertical, horizontal or both; draggable dividers; prefer the thin divider, 1 pt; set min/max pane sizes that
  keep the divider visible; let people hide panes (editing focus) and offer several ways back (toolbar button, menu
  command with shortcut). A thicker divider only between tables whose row lines would swallow the thin one.
- SwiftUI: `NavigationSplitView` for sidebar/content/detail navigation; `HSplitView`/`VSplitView` for generic
  resizable panes. macOS always shows the content column of a three-column split view.
- Sidebar: row height, text and glyph size follow the small/medium/large sidebar size, which people set in General
  settings, so rows must hold at the three; nothing critical at the bottom; Show/Hide Sidebar in the View menu.
  `.sidebarAdaptable` tab view is always a sidebar on macOS.
- The person's accent colour replaces the product's in buttons, selection and sidebar icons: look at the design with one the
  product did not choose. A meaning that needs its own colour uses a fixed-colour sidebar icon, sparingly.
- Inspector: details of the selection, updating with it — as a split-view pane (`inspector`) or a panel.
  `inspectorColumnWidth(min:ideal:max:)`; double-clicking the divider restores `ideal`. An Info window whose content
  does not follow the selection is a regular window, not a panel.
- Liquid Glass (macOS 26+): the sidebar's and the inspector's material is the system's; extend content beneath with
  `backgroundExtensionEffect()` (26); check safe areas next to them.
- **A design may change**: pane count, initial visibility, widths, style, divider style (AppKit), the content under
  the panes. **The system owns**: the sidebar's and inspector's glass/material, row metrics tied to sidebar size, the
  toggle, the reflow.

## Toolbars on the Mac

- In the window frame, below or integrated with the title bar; the title can sit inline with controls; items have no
  bezel.
- Leading: sidebar toggle (inside the sidebar while it shows), back, title, document menu (not customisable). Centre:
  customisable, overflows first. Trailing: always visible, inspector toggles, search, More menu, primary action.
- Let people customise (`toolbar(id:)`, Customize Toolbar in the View menu).
- Window toolbar styles via `windowToolbarStyle`; label style (icon, title, both) via `windowToolbarLabelStyle`. Exact
  style names: (not certain).
- Don't put a settings button in the toolbar.

## Panels and HUDs

- A panel floats above windows with controls or information for the active window or selection — e.g. Fonts,
  Colors, Inspector; less prominent than the main window.
- Simple adjustment controls (sliders, steppers), not typing; short noun title; shown when the app is active,
  hidden when inactive; no minimise button; out of the Window menu's document list; menus say "Show Inspector",
  never "panel".
- HUD style (dark, translucent): only for media apps, when a standard panel would obscure content, and when few
  controls are needed; keep small; one style across modes; colour only in small, high-contrast touches for what matters.
- SwiftUI: `UtilityWindow` provides panel behaviour.
- Use a panel, not a sheet, when people repeatedly provide input and observe results (find and replace).

## Sheets, popovers and alerts on the Mac

- Sheet: a card with rounded corners over a dimmed parent window; people can still use the app's other windows;
  reasonable default size, resizable if useful. For editing a document or long tasks prefer
  a separate window; for media, full screen.
- Popover: can be detachable, turning into a panel when dragged; keep its look when detached.
- Alert, 260 pt wide, with the app icon at 64 pt (automatic, replaceable). Title and message of one line each: icon and text
  centred. If either wraps: icon and text at the leading edge.
  - Buttons side by side when both titles fit (110 pt each), the default at the trailing end; otherwise stacked, the default first
    and Cancel last. A destructive button is not the default and takes no Return key. Esc or ⌘. cancels.
  - Suppression checkbox, accessory view and Help button allowed. Caution symbol sparingly: for a loss people may not expect, not when
    overwriting or removing is the very purpose (saving over a file, emptying the trash).
- Modal dismissal on Mac: a button in the content, not a swipe.

## Tables, outline views, column views, tab views

- **Table** (`Table`): sortable by clicking headers (click again reverses); resizable columns; alternating row colours
  for wide tables; horizontal scrolling when columns overflow; scroll bars follow the system setting. Hierarchical data
  → outline view. Headings, here and in outlines: nouns or short noun phrases, title case, no full stop or colon; a single
  column without one needs a title that says what it holds.
- **Outline view**: hierarchy in the first column only, attribute columns after; headings always in multi-column;
  sortable per level; resizable columns; remember expansion; Option-click expands all; centred-ellipsis truncation;
  search field in the toolbar when it's the main view; often the leading pane of a split view. SwiftUI: `OutlineGroup`
  or `Table(_:children:)`. Not on iOS/iPadOS. If cells can be edited, one click edits; a double click may do something else,
  such as opening the file: write both.
- **Column view (browser)**: deep hierarchy navigated back and forth, no sorting needed (Finder's column view); root in
  the first column; preview of a leaf; resizable columns; AppKit `NSBrowser` only — no SwiftUI equivalent. On iPad use a
  split view instead.
- **Tab view** (tabbed control on top of a pane, Mac only): closely related panes whose controls affect only that pane;
  noun labels; no more than six tabs, otherwise a pop-up menu; inset from the window edges. SwiftUI `TabView` with
  `.grouped` style (macOS 15+) is the nearest. It is what changes the view in the main area; a segmented control does it in a
  toolbar or an inspector.

## Search, full screen, settings window

- Search: trailing toolbar field for most apps; top of the sidebar to filter it; a sidebar item for a discovery
  area; keep iPad and Mac consistent.
- Full screen: use the system's (handles the camera housing); people enter with the window button, View menu or ⌃⌘F; no
  custom window-mode menus; adjust layout, don't resize the window; keep the Dock reachable except in games. A game does not
  change the display mode or resolution on entering. Say which auxiliary windows may appear over the full-screen one or share
  the screen with it as a tile, and which stay out.
  `windowToolbarFullScreenVisibility` controls the toolbar in full screen.
- Settings window: App menu > Settings… (⌘,); toolbar of panes, non-customisable, always visible, active pane
  marked; title = current pane, or "AppName Settings" if single-pane; dim minimise and zoom; reopen the last pane;
  document-level options in the File menu.

## Mac need → structure, in detail

| Need | Structure | SwiftUI |
|---|---|---|
| A few equal areas | Sidebar listing the areas, or tabs as View menu items with shortcuts | `TabView` + `.sidebarAdaptable` or `NavigationSplitView` |
| Many areas / hierarchy | Sidebar (≤ 2 levels) + content list + detail | `NavigationSplitView(sidebar:content:detail:)` |
| Browse and open one item | Content table/list + detail; "Open in New Window" option | `NavigationSplitView`, `Table`, `WindowGroup(for:)` |
| Canvas with things on each side | Sidebar + canvas + inspector; HUD only for media | `NavigationSplitView` + `inspector`, or `UtilityWindow` palettes |
| Document editing | A window per document, File menu, autosave | `DocumentGroup` |
| Short self-contained task | Sheet on the parent window | `sheet` |
| Repeated input with visible results | Panel | `UtilityWindow` |
| Settings | Settings window | `Settings` |
| Menu bar utility | Menu bar extra, menu style | `MenuBarExtra` |
| Search-first app | Trailing toolbar search; dedicated sidebar item for discovery | `searchable(placement: .toolbar / .sidebar)` |
| Single-instance tool or status window | Window listed in the Window menu | `Window` |

## An iPad app on the Mac (Mac Catalyst)

Only when the project uses it.
- Say which idiom the design assumes. iPad: everything drawn at 77 % (17 pt text becomes 13). Mac: 100 %, sharper and
  with Mac controls, but sizes and layout must be reviewed: text styles instead of fixed sizes, art of its own, and only the
  changes of look that Mac controls also allow. Either way, a Mac version of the icon.
- Ask first whether it belongs on the Mac, if its core is the gyroscope, the rear camera, AR, or handwriting and marking up.
- Tab bar → sidebar in a split view (a segmented control if the app is flat), its areas also in the View menu. Popover with
  properties → inspector. Buttons at the sides or bottom → window toolbar. One column → several. What matters most goes near the
  top of the window.
- Every command in the menu bar; context menus on objects; Next and Previous buttons where the iPad only swipes pages.

## Outdated lore to avoid (Mac)

- "Hide the title bar and draw your own top bar or floating side panels." → Avoid custom window UI; use the system
  toolbar, sidebar and inspector.
- "A menu bar extra opens a popover." → Show a menu unless the content is too complex.
- "Put a gear button in the toolbar for preferences." → Settings item in the App menu, not the toolbar.
- "The Mac is pointer-only." → It can be touched too; small controls expand while touched, without changing density.
- "The sidebar is a floating card with a margin." → A full-height column against the window's edge.
- "Panels for everything secondary." → An inspector is a split-view pane or panel; an Info window is a regular
  window; prefer standard panels to HUDs.
- "Window menu is optional with one window." → Provide it, with Minimize and Zoom.
- "Toolbar items can be toolbar-only." → Each needs a menu command.
- "Custom full-screen modes." → Use the system full screen.

## Not certain: say so when a design depends on it

- Default or minimum widths of Mac sidebars and inspectors: no official figures.
