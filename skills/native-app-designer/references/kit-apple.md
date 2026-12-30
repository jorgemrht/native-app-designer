# The kit's classes: Apple platforms

Each class imitates one native component. Ask for the pieces you need: `python3 <skill>/scripts/guide.py kit ios alert widget`
prints only their rows.

## Contents

- iPhone and iPad · Mac · Apple TV · Apple Watch

## Components: iPhone and iPad (`.ios`, `ios.css`)

The screen's root gets `.ios` by itself (`.ios.ipados` on iPad). Add `data-class="grouped"` to the `<template>` for a grouped background
(`data-class` adds classes to the screen's root). On a screen of two colours, set
`--pd-status-ink` (time and battery) and `--pd-home-ink` (home indicator) in that class, each for the ground under it.

| Class | Imitates (write this in `data-native`) |
|---|---|
| `.ios-nav` › `.ios-nav-row` (`.ios-nav-side`, `.ios-nav-title`), `.ios-large-title` | `NavigationStack` toolbar: inline title, large title |
| `.ios-bar-btn` (`.icon`, `.prominent`), `.ios-bar-group` | Toolbar items: a glass button, a prominent (primary) one, a group sharing one glass |
| `.ios-scroll` (`.under-tabbar`), `.ios-pad` | `ScrollView` / the scrolling body |
| `.ios-section` (`-header`, `-footer`), `.ios-rows`, `.ios-row` (`.has-icon`, `.selected`, `.action`, `.destructive`) with `.ios-row-icon`, `.ios-row-body`, `.ios-row-value` (`.is-error` for a value that is wrong or late), `.ios-chevron` | `List` (`.insetGrouped`) or `Form`: `Section` (`Section › header`, `Section › footer`), rows, `LabeledContent`, `NavigationLink` |
| `.ios-list-plain` | `List` (`.plain`) |
| `.ios-btn` (`.prominent`, `.plain`, `.large`, `.small`, `.destructive`), `.ios-actions` | `Button`: `.borderedProminent`, `.bordered`, `.borderless`; role `.destructive`. It is 34 pt high: in the app's own screens give it `.large`, or 44 pt to touch |
| `.ios-field` (the label `.ios-field-label` goes above it and the message `.ios-field-help` below it, as siblings, never inside; `.error` on both; the `input` inside has its `id` or `aria-label`) | `TextField`, `SecureField` with its label and message |
| `.ios-search` (`.glass`) | `searchable` field; the glass one sits in the bottom toolbar |
| `.ios-toggle`, `.ios-seg`, `.ios-slider`, `.ios-stepper` | `Toggle`, `Picker(.segmented)`, `Slider`, `Stepper` |
| `.ios-progress`, `.ios-spinner` (`.large`, `.small`), `.ios-badge`, `.ios-status` | `ProgressView`, `badge`, a state mark |
| `.ios-tabbar` › `.ios-tabs` › `.ios-tab`, `.ios-tab-search` | `TabView` and `Tab`; `Tab(role: .search)`. The kit fills every tab's symbol; only the chosen one takes the accent |
| `.ios-dock` (also `.ios-bottom-dock`; Android `.md-bottom-dock`) › `.ios-btn.prominent.large` | `safeAreaInset(edge: .bottom)`: the main action of a form or a short step, at the bottom and right above the keyboard. The kit makes room for the keyboard: add no padding for it |
| `.ios-bottombar` | `toolbar` items placed in `.bottomBar` |
| `.ios-dim` + `.ios-sheet` (`.medium`), `.ios-grabber` | `sheet` with detents. In dark its ground is one step lighter than the screen's, as the system does it; a palette fixes it with `grouped-background-sheet` |
| `.ios-alert` › `h3`, `p`, `.ios-alert-actions` (`.stacked`) › `.ios-btn` (`.destructive`) | `alert`: 320 pt, text at the leading edge, regular glass, grey capsules with the label's colour: side by side, Cancel written first; `.stacked` when a title does not fit or there are three, the default written first and Cancel last. At the accessibility sizes the kit stacks them itself. `.ios-btn.prominent` is the default action: accent fill and always white words, so not with a light accent. The system's drawing, never styled by the product |
| `.ios-dialog` › `h3`, `p`, `.ios-alert-actions` › `.ios-btn.destructive` | `confirmationDialog`, **only with two or more actions** (one destructive action is `.ios-alert`): a glass balloon out of its button, no dimming and **no Cancel** (tapping outside closes it: `data-dismiss-by="tap outside"`) |
| `.ios-menu` › `.ios-menu-item` (`.destructive`), `hr` | `Menu`, `contextMenu`: the symbol leads; symbol and words in the label's colour |
| `.onoff-group` › `button.onoff[role=switch][aria-checked]` › `.onoff-top` › icon + `.onoff-button` › icon (`power`), `.onoff-text` › `strong`, `small.when-on`, `small.when-off` | Tiles that are on or off as a whole: `Toggle` with its own `ToggleStyle`. `.onoff-button` is a `span`, the sign that it can be pressed, not a second control; the two `small` say «On» and «Off». It may be a product component. `--onoff-on` on the group sets the ground when on: a soft tint of the accent, never the accent itself, because the words on it keep the label's colour |
| `.ios-camera-stage.live` › `.ios-camera-subject` or `img.ios-camera-bg` (a photo), `.ios-camera-hint` | Scanning a code, `DataScannerViewController`, on a screen with `data-class="dark-canvas"`: whole-screen image, one line of help. `data-presentation` goes on the screen's `<template>`, not on the stage. The subject is what the camera sees; put `.found` on the code itself for the system's highlight. `.ios-camera-stage.grid` and the shutter belong to a photo camera only |
| `.ios-home`, `.ios-widget` (`.small`, `.medium`, `.large`; `.extra-large` on iPad; the kit gives each device its size; `data-look="tinted \| clear"` in a `data-state`), `.ios-notification` | The Home Screen, a widget's frame and a notification, in the system's neutral colours: only what is inside the widget is the product's. Its button is `.ios-btn` as it is, 34 pt (`.small`, 28); the kit stops its text at xLarge, since the frame does not grow: write `dynamicTypeSize(...DynamicTypeSize.xLarge)` in the notes |
| `.ios-lock` › `.ios-lock-date`, `.ios-lock-clock`, `.ios-accessories` › `.ios-accessory` (`.circular`, `.rectangular`, `.inline`), `.ios-lock-stack` | The Lock Screen: accessory widgets in one light colour, and at the bottom the notifications and a Live Activity |
| `.ios-activity` (`.compact`, `.minimal`, `.expanded`, `.lock`), with `.ios-activity-leading`, `-trailing`, `-bottom` in the expanded one | A Live Activity (`ActivityConfiguration`, `DynamicIsland`). The first three go in a `.pd-screen` over whatever app is open and are always black; `.lock` goes in `.ios-lock-stack` and may take the product's ground with `--activity-ground`. Draw the four and how it ends |
| `.ios-popover` (`data-arrow="top \| bottom \| leading \| trailing"`: the side its arrow comes out of; `--arrow` moves it along) | `popover` (iPad; it becomes a sheet on iPhone) |
| `.ios-page-dots` › `i` (`aria-current="true"` on one) | `TabView(.page)`: at most ten pages |
| `.ios-menubar` › `button` (the first is the app's name; `aria-expanded="true"` on the open one) | The iPad's menu bar, which appears when the person pulls down from the top or moves the pointer there: `commands`. Draw it in a state of its own, never always on |
| `.ios-empty` | `ContentUnavailableView` |
| `.ios-split` › `.ios-sidebar`, `.ios-column` (plain: the detail, which takes the width; `.content`: the middle one of three), `.ios-inspector` | `NavigationSplitView` columns; `inspector`. See «Split views» below |
| Text: `.t-large-title .t-title .t-title2 .t-title3 .t-headline .t-body .t-callout .t-subheadline .t-footnote .t-caption .t-caption2`; `.secondary .tertiary .tinted .emphasized` | `Font.TextStyle`; label colours |

**For a product's main screens**: `.ios-grouped` (the grouped canvas) with borderless `.ios-hero-card`, `.ios-bento` › `.ios-tile` (`-icon`, `-val`, `-sub`), `.ios-card`
(`-media`, `-body`), `.ios-pill-row` › `.ios-pill`, `.ios-hero`, `.ios-hero-bar`, `.ios-stat-strip` › `.ios-stat`, `.ios-metric-hero` › `.ios-metric-val`, `.ios-ring`, `.ios-sparkline`,
`.ios-skeleton`, `.ios-sticky-bar`. Glass: `.ios-btn.glass`, `.glass-prominent`, `.ios-glass-group` (`GlassEffectContainer`). A pushed screen's back button is `.ios-back-btn`.

## Split views (iPad and Mac)

Write the columns; the kit does what the system does: puts its button to hide and show the sidebar (never draw it), hides the sidebar in
portrait and shows it in landscape on iPad, shows it on the Mac, lets its edge be dragged (320 to 400 on iPad, 180 to 400 on the Mac)
and leaves one column in a narrow window. The inspector «Sidebar» and the button in the drawing change it.

- The detail has its own bar with its title, also when it is empty: with the sidebar hidden, that bar holds the button that brings it back. When the content opens with its own title (a note, a document), the bar goes without one.
- What must be reachable with the sidebar hidden, the message of an empty app included, does not live only in the sidebar: it hides with it.
- One row carries `.selected`: the one the detail shows. Rows of a sidebar have no chevron.
- `data-compact="sidebar"` on the split: in a narrow window the list is what is seen; without it, the detail.
- `data-sidebar-states="adding"`: states whose menu or balloon grows from the sidebar, so it is kept open in them.
- `capture.mjs` draws them all in `sheet--ipados--<screen>--sidebar--…`: landscape, hidden, portrait with it shown, narrow window. Look at each.

## Components: Mac (`.macos`, `macos.css`)

The screen is a window. Start with `.mac-window`; add `has-sidebar` when the toolbar floats over a sidebar.

| Class | Imitates |
|---|---|
| `.mac-toolbar` with `.mac-traffic`, `.mac-toolbar-main`, `.mac-title`, `.mac-spacer`, `.mac-tb-btn` (`.prominent`), `.mac-tb-group`, `.mac-search` | The window's toolbar: `toolbar` items, `navigationTitle` and subtitle, `searchable` |
| `.mac-split` › `.mac-sidebar` (`.mac-source-title`, `.mac-source` `.selected`), `.mac-column` (`.list`), `.mac-inspector` | `NavigationSplitView`; `List(.sidebar)`; `inspector` |
| `.mac-scroll`, `.mac-pad`, `.mac-row` (`.tall`, `.selected`, `.inactive` with it when the list has no focus), `.mac-table` | `List`, `Table` |
| `.mac-btn` (`.primary`, `.destructive`, `.large`, `.borderless`) | `Button` (push; the default button; role `.destructive`) |
| `.mac-check`, `.mac-radio`, `.mac-switch` (`.mini`, `.small`), `.mac-spinner` (`.large`), `.mac-stepper`, `.mac-popup`, `.mac-seg`, `.mac-field`, `.mac-slider`, `.mac-progress` | `Toggle(.checkbox)`, `Picker(.radioGroup)`, `Toggle(.switch)`, `Picker(.menu)`, `Picker(.segmented)`, `TextField`, `Slider`, `ProgressView` |
| `.mac-form`, `.mac-group` › `.mac-group-row` | `Form` (`.columns`, `.grouped`) |
| `.mac-dim` + `.mac-sheet` (`.mac-sheet-actions`), `.mac-alert` (`.mac-app-icon`, `h3`, `p`, `.mac-alert-actions`: write Cancel first and the default last; the kit lays it out as the Mac does: centred when title and message take one line each, at the leading edge when one wraps, buttons side by side while they fit, else one per line with the default on top), `.mac-popover`, `.mac-menu` (`.mac-menu-item`), `.mac-notification` | `sheet`, `alert`, `popover`, `Menu` / `contextMenu` |
| `.mac-settings-bar` | The `Settings` window's panes |
| `.mac-empty`, `.mac-badge`, `.mac-status` | `ContentUnavailableView`, `badge`, a state mark |
| Text: `.mt-large-title .mt-title .mt-title2 .mt-title3 .mt-headline .mt-callout .mt-subheadline .mt-footnote .mt-caption` (body is the default) | macOS built-in text styles |

The menu bar is drawn from `menuBar` in the configuration (above), not with classes: the system draws it, and the
design decides its commands, their names in every language and their shortcuts. List only what the product adds or
changes; the system supplies the standard items of the app, Edit, Window and Help menus. `check_design.py` reports a
Mac page with no menu bar, menus out of the system's order, a shortcut used twice and a toolbar button whose command
is in no menu. Nothing critical at the bottom of a window.

## Components: Apple TV (`.tvos`)

Its own classes, never `.ios-*` or `.mac-*`; what each draws is in [apple-tv.md](apple-tv.md). Shapes and materials are approximate.

`tv-tabs`, `tv-nav-title` (`navigationTitle`), `tv-scroll`, `tv-title` … `tv-caption2`, `tv-list` (`plain` for `List`, bare for `Form`) with `tv-section` and `tv-row` (`destructive`, `tv-value`), `tv-shelf`, `tv-card`, `tv-btn` (`prominent`, `destructive`), `tv-field`, `tv-spinner`, `tv-empty`, `tv-alert` and `tv-dialog` (`h3`, `p`, `tv-alert-actions` with `tv-btn`) over a `tv-dim`; `data-focused` on the one element with the focus

## Components: Apple Watch (`.watchos`)

Its own classes; what each draws is in [apple-watch.md](apple-watch.md).

`watch-nav`, `watch-title`, `watch-bar-btn`, `watch-scroll`, `watch-row`, `watch-btn` (`prominent`, `destructive`), `watch-empty`, `watch-face` (a black face to place a complication on, without the app's clock), `wt-large-title` … `wt-footnote`
