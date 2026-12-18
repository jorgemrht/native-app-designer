# The HTML kit

The design is drawn as HTML pages built from this kit: each class imitates one native component, each element says
which component it is, and the page's controls show the design in every condition that matters. Never draw a screen
free-hand, and never invent a shape the kit lacks for something the platform has: add the missing component to the
page as a composition of kit classes, or say it is custom.

The page is a visual guide. Apple publishes no measures of bars, rows or controls, so the kit's are the ones a probe
read on the iOS 27 simulators and on macOS 27 (`assets/data/apple-measures.json`, with its date, its devices and what it
could not measure, the iPhone Duo's inner screen among them); corners and materials are approximations. Android's
come from the androidx token files. They change with each release: the hand-off names components, never pixels.

## Contents
- Setting up; a page's anatomy
- What every element must say
- Notes for whoever builds it: structure, native components, tips
- Product components: defined once, used everywhere; pages you can walk through
- States, sizes, languages
- The controls and the conditions
- Components: iPhone and iPad · Mac · Android
- Icons
- The audit; looking at the page
- What a page cannot imitate

## Setting up

```bash
python3 <skill>/scripts/kit.py docs docs/design      # README.md, PRODUCT.md, REQUIREMENTS.md + root DESIGN.md; later PALETTE.md, REVIEW.md
python3 <skill>/scripts/kit.py design docs/design    # design.html and the kit, for the platforms the requirements name
python3 <skill>/scripts/kit.py palette docs/design   # kit/tokens.css and the Palette view's tables, from PALETTE.md
python3 <skill>/scripts/check_design.py <project> --write-notes   # SCREENS.md, COMPONENTS.md and design.spec.json from design.html
```

`design` takes `--platforms ios,ipados,macos,android` when the requirements do not say yet, `--name` for the product's
name and `--languages es,en` (the first is the base language and the page's own). The page it creates holds one
sample screen, one sample component and their strings: they show the markup, and are replaced by the product's. The kit is copied into
the project so the page opens from disk, travels with the repository and stays as it was approved when this skill
is updated. Run `install` again to update it; never edit files in `kit/`.

## One page: `design.html`

The whole design is one file with a fixed name, so anyone knows what to open. In order it holds: the kit's
stylesheets and `kit/tokens.css`; a configuration block; a strings block; the generated tables of the Palette view;
the product's modular component definitions; one `<template>` per screen and platform; the kit's scripts. Start from
`python3 <skill>/scripts/kit.py design docs/design`.

The studio has four views: **Screens** (3-column Focus Studio with screen rail, live interactive device, Portrait/Landscape rotation, iOS/Android/Compare mode, and right-hand spec panel with states, actions, business acceptance `rules`, clickable components, SF/Material Symbols, and build tips), **Flow** (State Readiness bar, User Journey with SVG arrows, State Matrix, and Compact Map), **Components** (modular Product catalog grouped by Organisms/Molecules/Atoms with live variant previews and collapsible platform mapping), and **Palette** (click-to-copy swatches, WCAG contrast tables, and official `Color.swift` / `Color.kt` downloads), plus a slide-over **Inspector** separated into Common + iOS / Android overrides.

```html
<script type="application/json" id="pd-config">
{ "product": "Name", "platforms": ["ios", "android"], "languages": ["es", "en"], "start": "inbox",
  "screens": [
    { "id": "inbox", "title": "Inbox", "flow": "capture", "presentation": "root",
      "states": ["full", "empty", "loading", "error"],
      "what": "The notes waiting; the app opens here.",
      "touch": [ { "do": "Tap a note", "then": "opens it to read and edit", "to": "note" },
                 { "do": "Swipe a note", "then": "offers Archive and Delete; Delete asks first", "to": "inbox" } ],
      "notes": { "ios": { "structure": "…", "tips": ["…"] }, "android": { "structure": "…", "tips": ["…"] } } } ] }
</script>
```

- **The configuration is the logic of the product** and is written before anything is drawn: at the structure stage
  the page has its screens and no templates (it shows «No design for…» for each), and `SCREENS.md` is generated from
  it for the person to approve.
- A screen has: `flow` (the task it belongs to); `presentation` (`root`, `tab`, `push`, `sheet`, `popover`,
  `dialog`, `full-screen`, `bottom-sheet`, `window`); `states`; `what` it is, in one line; `touch`, one entry per
  thing the person can do (`do`), what happens (`then`), where it leads (`to`: a screen's id, or `back`, `dismiss`,
  `system`, `end`), and optional `"toState"` / `"outcome": "error" | "validation"` for action-driven state and
  validation branches (clicking them in `View: Flow` previews that target state live on the miniature, and every
  screen card in `View: Screens` also renders clickable per-screen state pills so you can compare different states
  side by side); and `notes` per platform (below). Whatever closes a sheet, a popover or a dialog
  (Cancel, Done, a dialog's button) is `dismiss`, whichever screen lies underneath; the system's back is `back`. `"terminal": true` marks a screen that leads
  nowhere on purpose. `start` names the screen the app opens on.
- `platforms`: any of `ios` (iPhone), `ipados`, `macos`, `android`. `languages`: the product's, the first is the
  base. `devices` (optional) limits the device list per platform:
  `{"ios": ["iphone-17e", "iphone-18-pro-max"], "macos": ["mac-small"]}`, and should list the devices
  `REQUIREMENTS.md` names. iPhone: `iphone-17e`, `iphone-18-pro`, `iphone-air`, `iphone-18-pro-max`,
  `iphone-duo-closed` (the outer screen, 466 × 678, drawn as measured: no top inset, a trailing column 84 wide with
  the status items and a vertical tab bar, a bar 58 tall) and `iphone-duo-open` (the inner one, 951 × 669: nothing
  was measured, so say «not measured» when a design is shown on it). Others: `ipad-mini`, `ipad-11`,
  `ipad-11-landscape`, `ipad-13-landscape`; `mac-small`, `mac-medium`, `mac-large`; `compact`, `medium`,
  `foldable-open` (book vertical hinge), `foldable-tabletop` (tabletop horizontal hinge), `expanded` (`960 × 640`),
  `large` (`1280 × 800`).
  `assets/data/apple-devices.json` has every current Apple device's size, as read from Xcode's simulators.
- On the Mac, `menuBar` declares the menu bar: the menus in the system's order, each with a `role` (`app`, `file`,
  `edit`, `format`, `view`, `window`, `help`, or none for the product's own), a `title` (a string key) and the
  `items` the product adds: `["string.key", "⌘N"]`, `["string.key", "⇧⌘K", "disabled"]`, or `"-"` for a separator.
  The page draws the bar above the window and the Menu control opens each menu.
- A template may serve two platforms (`data-platform="ios ipados"`) only when the structure really is the same.

## What every element must say

| Attribute | On | Meaning |
|---|---|---|
| `data-native="NavigationStack › toolbar"` | every native component | The SwiftUI or Compose component to build it with, as the platform's reference names it. Add `data-doc` with its documentation URL for the less obvious ones. |
| `data-library="AppUI › Banner(.error)"` | a component from the user's own library | A reusable component from an external/local design-system package (SwiftUI package or Compose module). Never penalised as `data-custom`; listed in its own section of `COMPONENTS.md` and `SCREENS.md`. |
| `data-component="status-row"` | a product component | Its name in the inventory. Needs `data-native`, `data-library`, or `data-custom`. |
| `data-custom="reason"` | a custom component | Why nothing native serves, as the person approved it. The audit refuses a `data-custom` element whose `data-component` is `navigation-bar`, `tab-bar`, `toolbar`, `sidebar`, `inspector`, `split-view`, `sheet`, `bottom-sheet`, `popover`, `alert`, `dialog`, `menu`, `app-bar`, `navigation-rail` or `snackbar`: name chrome with these words. |
| `data-role="destructive"` | a destructive action | Use the platform's destructive class too (below). Add `data-confirm="…"` (how it is confirmed) or `data-undo="…"` (how it is undone). |
| `data-prominence="primary"` | the screen's one primary action | More than one per screen is a finding. |
| `data-presentation="sheet"` | a sheet, popover, alert, dialog, menu, cover, inspector | It must contain a control marked `data-dismiss` (its Cancel, Close or Done), or say `data-dismiss-by="tap outside"` when the platform closes it that way and it has no fields. |
| `data-bar="toolbar"` + `data-bar-item` | a bar and its items | `data-bar-max="5"` sets the count above which the audit asks for an overflow menu. |
| `data-command="menu.file.new"` | a Mac toolbar button | The string key of the menu-bar item that does the same. A toolbar can be hidden or customised, so every toolbar action is also a menu command. |
| `data-status="live"` | a state mark | Must contain its word or symbol: colour alone is a finding. |
| `data-t="key"` | any text | Its string key. `data-t-attr="aria-label:key placeholder:key2"` for attributes. Icon-only controls need an `aria-label`. |
| `data-truncate` | text meant to end in an ellipsis on one line | Without it, cut text is a finding; on a control's label it is one anyway. |
| `data-directional` | an icon that must flip in right-to-left | Back, forward, send; never logos, checkmarks, clocks. |
| `data-floating`, `data-overlap-ok` | a floating layer; an intended overlap | Stops the overlap check where content scrolls beneath a floating bar by design. |
| `data-scroll-x` | a row that scrolls sideways | Stops the off-screen check inside it. |
| `data-hit` | an element that is tapped and is not a button, a link or a field | Counts it as a control for labels and touch targets. |
| `data-inline` | a link inside running text | Exempts it from the touch-target check. |
| `disabled`, `aria-disabled="true"` | an inactive control | Exempts its text from the contrast check, as the platforms do. |

Colours come from tokens (`var(--color-primary)`), sizes of text from the text-style classes, text from the strings
table. **Strict HTML5 + modern external CSS separation:** never put `<style>` blocks or `style="…"` inline attributes
inside `design.html` templates (`check_design.py` fails both as `P1`). All styling lives in the external stylesheets
(`kit/ios.css`, `kit/android.css`, `kit/macos.css`, `kit/tokens.css`) using modern CSS (custom properties, logical
properties `inline-start`/`inline-end` for RTL, `:has()`, `color-mix()`).

- `data-native` (or `data-library`) goes on every component and every control, and on the containers that are
  components (a list, a form, a section); a `span` inside a row needs none.
- Kit helpers added for Apple 27 Liquid Glass and Material 3 Expressive: `.ios-bar-btn.icon` (or `.ios-back-btn`
  for a pushed screen's circular 44×44pt Liquid Glass chevron-only back button — iOS 27+ has no text label on the back
  button; always set `aria-label` and `data-icon="back" data-directional`), `.ios-btn.glass`,
  `.ios-btn.glass-prominent`, `.ios-glass-group` (`GlassEffectContainer`), `.md-btn-group` (connected button group),
  `.md-split-btn` (connected split button), `.md-floating-toolbar`, `.md-loading-expressive`, `.md-btn.xs`/`.l`, and
  `.md-emphasized`. For modern consumer/editorial screens and signature data canvases: use `.ios-grouped` (`#f2f2f7`
  light / `#000` dark canvas) with borderless `.ios-hero-card`, `.ios-bento` / `.ios-tile` (`.ios-tile-icon`,
  `.ios-tile-val`, `.ios-tile-sub`), `.ios-card` (`.ios-card-media`, `.ios-media-pill`, `.ios-card-body`),
  `.ios-pill-row` / `.ios-pill` (tinted accent), `.ios-hero` / `.ios-hero-bar`, `.ios-stat-strip` / `.ios-stat`,
  `.ios-metric-hero` / `.ios-metric-val`, `.ios-ring`, `.ios-sparkline`, `.ios-skeleton`, `.ios-sticky-bar`, and
  Android tonal `.md-hero-card`, `.md-bento` / `.md-tile`, `.md-media-card` / `.md-media-cover` / `.md-hero` /
  `.md-stat-strip` / `.md-metric-hero` / `.md-ring` / `.md-sparkline` / `.md-skeleton` / `.md-sticky-bar`. Terminal single-state screens may set `"singleState": true` in
  `#pd-config` (dialogs/alerts are already exempt). **Flow** renders User Journey (live scaled previews with SVG arrows),
  State Matrix, and Compact Map; **Components** renders every `<template data-component>` with `data-sample`; and
  **Palette** renders the colour swatches, contrast tables, and token exports.
- A pushed screen's back button is drawn as `<button class="ios-bar-btn icon" data-native="back button (the system's)">`
  (or `.ios-back-btn`) with `data-icon="back" data-directional` and `aria-label`, and nothing is declared for it in the build.
- A title that is data (a month, a person's name) is designed at its longest value; if that does not fit the bar,
  use the shorter form the platform has (an abbreviated month) or a large title.
- Sample content is realistic and never presented as fact: the page's `intro` says the figures are examples.

## Notes for whoever builds it

Someone who is given a design sees the picture and reproduces the picture. So every screen says, beside its picture,
what it is natively and how to build it. In the page's configuration each screen has `what` (one line) and `notes`,
one entry per platform:

```json
{ "id": "library", "title": "Library", "states": ["full", "empty"],
  "what": "The scores the person has opened; the app opens here.",
  "notes": { "macos": {
    "structure": "One window with a NavigationSplitView: a sidebar, the score, and an inspector.",
    "tips": [ "The sidebar's material is the system's: it takes no background colour.",
              "The inspector is the .inspector modifier: the system gives it its width, its divider and its toolbar button." ] } } }
```

- **`structure`**: the native structure the screen is, in the platform's own name and a few plain words: a split
  view, a tab, a pushed destination in a stack, a sheet, a window.
- The **native components** are not typed: the page lists every `data-native` the screen uses, and its product
  components, by itself.
- **`tips`**: three to six small technical facts that tell a builder how to read the picture, each taken from the
  platform files, never invented: what the system draws by itself and must not be redrawn (a sidebar's material, a
  sheet's grabber, a row's chevron); the style, role or placement that gives the look (`.borderedProminent`, role
  `.destructive`, `.primaryAction`); where the platform puts things (Cancel leading, the confirming action trailing;
  the floating action button in the scaffold's slot); how the screen adapts to the size class and the text size; what
  the platform already does (swipe back, the system back gesture, a title that collapses). No tip repeats what the
  picture shows, and none gives a measure.

The page shows the notes under each screen (the Notes control hides them). `python3 <skill>/scripts/check_design.py <project>
--write-notes` writes them to `SCREENS.md`, with the native components of each screen, and writes `COMPONENTS.md`:
both are generated, so they cannot differ from the pages; run it after every change to a page. A screen with no
structure or no tips for a platform in play fails the check.

## Product components: defined once

A product is built from components, as its SwiftUI and Compose code will be: the palette gives the components their
colours, and the screens are made of components. Whatever appears on two screens, or twice on one, is defined once
and used everywhere, so a change is made in one place and every screen follows.

- **Define** each component in `design.html`, once per platform, in that platform's own composition:
  `<template data-component="expense-row" data-platform="ios ipados" data-level="molecule" data-sample="title:exp.lunch amount:exp.lunch.amount" data-use-when="…" data-avoid-when="…"> …
  </template>`. Its first element says what it is made of in `data-native` (a composition of standard components is
  not custom). What varies from use to use is a parameter in braces: `data-t="{title}"`, `data-icon="{icon}"`,
  `aria-checked="{on}"`.
  - `data-sample="param:value …"` fills every `{param}` for the live preview in the **Components** view (same syntax as `data-with`; required whenever the component has `{param}` placeholders, otherwise the view shows raw `{param}` and `check_design.py` reports `component-sample-missing`).
  - `data-level="atom | molecule | organism"` groups the component in the **Components** catalog and `COMPONENTS.md`.
  - `data-parts="atom-a atom-b"` (optional, on organisms) declares child product components when not already nested via `data-use`.
  - `data-variants="state1 state2"` (optional, on stateful components) adds live state pills on its card in the **Components** view matching `data-state` elements inside the template.
  - `data-use-when` and `data-avoid-when` say, in a few words, when the piece is the right one.
- A parameter can fill any attribute's value (`aria-selected="{on}"` with `data-with="on:true"`); an attribute that is
  present or absent (`data-filled`) cannot be a parameter. A bar's own items (tabs, sidebar sources) are the
  platform's, repeat on every screen by nature and need no product component.
- **One component or two?** What changes only the content is a parameter (`data-with`); what changes with the
  screen's state is a `data-state` inside the definition; a piece made of different parts, or that does something
  different when touched, is another component with its own name.
- **Show** it in the **Components** view (`v=components`): the studio renders every `<template data-component>` directly using its `data-sample` values (no `"system": true` screen needed), alongside its atomic level, usage count, variants, and collapsed platform mapping.
- **Use** it on any screen: `<div data-use="expense-row" data-with="title:exp.lunch amount:exp.lunch.amount"></div>`.
  The kit puts the platform's definition in its place; `data-state`, `data-not-state`, the width attributes and
  `data-go` on the use carry over to it. A value in `data-with` is a string key or a plain word, with no spaces.
- `check_design.py` reports a component used but not defined for the platform, a parameter left unfilled, and the same
  composition drawn by hand on several screens. `--write-notes` lists every product component in `COMPONENTS.md`
  with what it is made of on each platform, when to use it and where it is used: in the app each one is a reusable
  view or composable.

`data-go="screen-id"` on any element makes a click on it show that screen (`data-go-state="empty"` picks its state),
so the person can walk through a flow as they would a prototype.

## States, sizes, languages

- **States**: inside a template, `data-state="empty error"` keeps an element only in those states;
  `data-not-state="loading"` removes it in that one. Every state listed in the configuration must change something.
- **Sizes**: `data-min-width="600"` / `data-max-width="599"` keep an element only at those screen widths (points or
  dp), for layouts that change with the size class. One template then serves every device of the platform.
- **Languages**: every visible string is a key in `#pd-strings`, in every language of the product. Write real
  translations, not machine fragments, and never glue sentences from pieces. The kit adds two pseudo-languages: a
  long one (about 40 % longer) and a right-to-left one that mirrors the layout with the base language's text.

## The controls and the conditions

The page builds its controls from the configuration: Platform, Device, Appearance (auto, light, dark, both side by
side), Screen, State, Text size (Dynamic Type xSmall to AX5 from Apple's table; Android font scale 85 % to 200 %),
Menu (on the Mac: closed, or one menu of the menu bar open), Language, Contrast (standard, increased), Motion (on,
reduced), Transparency (on, reduced), Annotations (native
components with a legend; touch areas with their sizes) and Zoom. Each choice is in the URL's hash, so a condition
can be linked: `design.html#p=ios&a=dark&s=inbox&st=empty&t=AX3&l=long` (use `v=screens`, `v=flow`, `v=components` or `v=palette` to switch views).

Preferences are page controls, not the viewer's OS settings, so anyone can see every condition. What each does to
the kit: increased contrast strengthens secondary text, separators and glass edges and switches system colours to
their increased-contrast values; reduced transparency makes glass opaque; reduced motion stops every animation.

## Components: iPhone and iPad (`.ios`, `ios.css`)

The screen's root gets `.ios` by itself (`.ios.ipados` on iPad). Add `data-class="grouped"` to the `<template>` for a grouped background
(`data-class` adds classes to the screen's root).

| Class | Imitates (write this in `data-native`) |
|---|---|
| `.ios-nav` › `.ios-nav-row` (`.ios-nav-side`, `.ios-nav-title`), `.ios-large-title` | `NavigationStack` toolbar: inline title, large title |
| `.ios-bar-btn` (`.icon`, `.prominent`), `.ios-bar-group` | Toolbar items: a glass button, a prominent (primary) one, a group sharing one glass |
| `.ios-scroll` (`.under-tabbar`), `.ios-pad` | `ScrollView` / the scrolling body |
| `.ios-section` (`-header`, `-footer`), `.ios-rows`, `.ios-row` (`.has-icon`, `.selected`, `.action`, `.destructive`) with `.ios-row-icon`, `.ios-row-body`, `.ios-row-value`, `.ios-chevron` | `List` (`.insetGrouped`) or `Form`: `Section` (`Section › header`, `Section › footer`), rows, `LabeledContent`, `NavigationLink` |
| `.ios-list-plain` | `List` (`.plain`) |
| `.ios-btn` (`.prominent`, `.plain`, `.large`, `.small`, `.destructive`), `.ios-actions` | `Button`: `.borderedProminent`, `.bordered`, `.borderless`; role `.destructive` |
| `.ios-field` (+ `.ios-field-label`, `.ios-field-help`, `.error`) | `TextField`, `SecureField` with its label and message |
| `.ios-search` (`.glass`) | `searchable` field; the glass one sits in the bottom toolbar |
| `.ios-toggle`, `.ios-seg`, `.ios-slider`, `.ios-stepper` | `Toggle`, `Picker(.segmented)`, `Slider`, `Stepper` |
| `.ios-progress`, `.ios-spinner`, `.ios-badge`, `.ios-status` | `ProgressView`, `badge`, a state mark |
| `.ios-tabbar` › `.ios-tabs` › `.ios-tab`, `.ios-tab-search` | `TabView` and `Tab`; `Tab(role: .search)` |
| `.ios-bottombar` | `toolbar` items placed in `.bottomBar` |
| `.ios-dim` + `.ios-sheet` (`.medium`), `.ios-grabber` | `sheet` with detents |
| `.ios-alert` (`.ios-alert-actions`, `.stacked`) | `alert` |
| `.ios-dialog`, `.ios-menu`, `.ios-menu-item` (`.destructive`) | `confirmationDialog`; `Menu`, `contextMenu` |
| `.ios-popover` | `popover` (iPad; it becomes a sheet on iPhone) |
| `.ios-empty` | `ContentUnavailableView` |
| `.ios-split` › `.ios-sidebar`, `.ios-column` (`.content`), `.ios-inspector` | `NavigationSplitView` columns; `inspector` |
| Text: `.t-large-title .t-title .t-title2 .t-title3 .t-headline .t-body .t-callout .t-subheadline .t-footnote .t-caption .t-caption2`; `.secondary .tertiary .tinted .emphasized` | `Font.TextStyle`; label colours |

## Components: Mac (`.macos`, `macos.css`)

The screen is a window. Start with `.mac-window`; add `has-sidebar` when the toolbar floats over a sidebar.

| Class | Imitates |
|---|---|
| `.mac-toolbar` with `.mac-traffic`, `.mac-toolbar-main`, `.mac-title`, `.mac-spacer`, `.mac-tb-btn` (`.prominent`), `.mac-tb-group`, `.mac-search` | The window's toolbar: `toolbar` items, `navigationTitle` and subtitle, `searchable` |
| `.mac-split` › `.mac-sidebar` (`.mac-source-title`, `.mac-source` `.selected`), `.mac-column` (`.list`), `.mac-inspector` | `NavigationSplitView`; `List(.sidebar)`; `inspector` |
| `.mac-scroll`, `.mac-pad`, `.mac-row` (`.tall`, `.selected`), `.mac-table` | `List`, `Table` |
| `.mac-btn` (`.primary`, `.destructive`, `.large`, `.borderless`) | `Button` (push; the default button; role `.destructive`) |
| `.mac-check`, `.mac-radio`, `.mac-switch` (`.mini`), `.mac-popup`, `.mac-seg`, `.mac-field`, `.mac-slider`, `.mac-progress` | `Toggle(.checkbox)`, `Picker(.radioGroup)`, `Toggle(.switch)`, `Picker(.menu)`, `Picker(.segmented)`, `TextField`, `Slider`, `ProgressView` |
| `.mac-form`, `.mac-group` › `.mac-group-row` | `Form` (`.columns`, `.grouped`) |
| `.mac-dim` + `.mac-sheet` (`.mac-sheet-actions`), `.mac-alert`, `.mac-popover`, `.mac-menu` (`.mac-menu-item`) | `sheet`, `alert`, `popover`, `Menu` / `contextMenu` |
| `.mac-settings-bar` | The `Settings` window's panes |
| `.mac-empty`, `.mac-badge`, `.mac-status` | `ContentUnavailableView`, `badge`, a state mark |
| Text: `.mt-large-title .mt-title .mt-title2 .mt-title3 .mt-headline .mt-callout .mt-subheadline .mt-footnote .mt-caption` (body is the default) | macOS built-in text styles |

The menu bar is drawn from `menuBar` in the configuration (above), not with classes: the system draws it, and the
design decides its commands, their names in every language and their shortcuts. List only what the product adds or
changes; the system supplies the standard items of the app, Edit, Window and Help menus. `check_design.py` reports a
Mac page with no menu bar, menus out of the system's order, a shortcut used twice and a toolbar button whose command
is in no menu. Nothing critical at the bottom of a window.

## Components: Android (`.md`, `android.css`)

| Class | Imitates |
|---|---|
| `.md-appbar` (`.center`, `.medium`, `.large`, `.scrolled`) › `.md-icon-btn`, `.md-appbar-title` | `TopAppBar`, `CenterAlignedTopAppBar`, `MediumFlexibleTopAppBar`, `LargeFlexibleTopAppBar` |
| `.md-icon-btn` (`.filled`, `.tonal`, `.outlined`) | `IconButton` and its variants |
| `.md-scroll`, `.md-pad`, `.md-section-title` | The scrolling content of a `Scaffold` |
| `.md-btn` (`.tonal`, `.elevated`, `.outlined`, `.text`, `.error`, `.m`, `.wide`) | `Button`, `FilledTonalButton`, `ElevatedButton`, `OutlinedButton`, `TextButton` |
| `.md-fab` (`.medium`, `.large`, `.above-navbar`) | `FloatingActionButton`, `MediumFloatingActionButton`, `LargeFloatingActionButton`, extended when it has a label |
| `.md-card` (`.elevated`, `.outlined`) › `.md-card-body` | `Card`, `ElevatedCard`, `OutlinedCard` |
| `.md-list-item` (`.two`, `.three`, `.selected`) › `.md-list-item-body`, `.md-trailing`, `.md-avatar`; `.md-divider` | `ListItem`; `HorizontalDivider` |
| `.md-field` (`.outlined`, `.focused`, `.error`) › `.md-field-body`; `.md-supporting` | `TextField`, `OutlinedTextField`, supporting text |
| `.md-search` | `SearchBar` |
| `.md-switch`, `.md-checkbox`, `.md-radio`, `.md-chip` (in `.md-chips`), `.md-slider`, `.md-segmented` | `Switch`, `Checkbox`, `RadioButton`, `FilterChip` / `AssistChip`, `Slider`, `SegmentedButton` |
| `.md-progress`, `.md-loading`, `.md-badge`, `.md-status` | `LinearProgressIndicator`, `CircularProgressIndicator` / `LoadingIndicator`, `Badge`, a state mark |
| `.md-tabs` | `PrimaryTabRow` |
| `.md-navbar` (`.short`) › `.md-nav-item` | `NavigationBar`, `ShortNavigationBar` |
| `.md-layout` › `.md-rail`, `.md-pane` (`.list`, `.supporting`) | `NavigationRail` / `WideNavigationRail`; panes of `ListDetailPaneScaffold` or `SupportingPaneScaffold` |
| `.md-scrim` + `.md-sheet`, `.md-dialog` (`.md-dialog-actions`), `.md-snackbar`, `.md-menu` (`.md-menu-item`) | `ModalBottomSheet`, `AlertDialog`, `Snackbar`, `DropdownMenu` |
| `.md-empty` | An empty state (Material has no component for it: a composition) |
| Text: `.md-display-large … .md-label-small`; `.variant` | The type scale; on-surface-variant |

Use `data-max-width="599"` on the navigation bar and `data-min-width="600"` on the rail, so one template adapts as
`NavigationSuiteScaffold` does.

## Icons

`<i data-icon="trash"></i>` draws the kit's own icon and labels it with the SF Symbol and the Material Symbol to
build with: the element carries them as `data-symbol-ios` and `data-symbol-android`, and
`check_design.py --inventory` lists the symbols each platform uses, for the hand-off. No platform symbol file is in a
page. Available icon keys live in `kit/icons.js` (`window.pdIcons.names()`, 110+ keys mapped to SF Symbols and Material
Symbols; see [iconography.md](iconography.md)). Add `data-filled` for a filled variant (selected tab) and
`data-directional` on back, forward and send.

## The audit; looking at the page

1. `python3 <skill>/scripts/check_design.py <project>` first: what the page declares.
2. Open the page in a browser the agent can drive (the browser pane; from disk it works). Run the audit and read its
   result:
   - evaluate `JSON.stringify(await pd.audit())` in DevTools / browser console, or inspect via the Inspector overlays (`Components`, `Touch targets`, `Screen reader order`, `Safe areas`, `Virtual keyboard`, `Color vision`);
   - the result is also in `#pd-audit-result` as JSON: `pass`, `counts`, `findings` (check, severity, platform,
     screen, element, detail, the conditions it happens in), `notChecked`.
   It renders every screen and state in the base condition, then changes one thing at a time (dark, increased
   contrast, reduced motion and transparency, the largest text size, each language, the long and the right-to-left
   pseudo-languages, each device) and one worst case, and checks: contrast as drawn, cut text, text off the screen,
   touch targets against the platform's default and minimum, controls with no label, overlaps, crowded bars,
   presentations with no way out or shorter than their content, text squeezed into a column a few letters wide, destructive actions drawn like the rest or unguarded, two primary actions,
   unmapped or custom chrome, colour alone, physical left and right, motion under reduced motion.
3. **Look.** Take screenshots at: default; dark; the largest text size; the long language; right to left; the
   smallest device; each state. Read them against [anti-patterns.md](anti-patterns.md). The audit cannot judge how
   it looks, what a label says or the order things are read in.
4. No browser to drive: say `REVIEW: NOT RUN (rendered audit: no browser)` and ask the person to open the page and
   press the button. That is not a pass.

## What a page cannot imitate

Say it on the page (`"limits"` in the configuration is added to the kit's own list in the footer) and in the hand-off: Liquid Glass's
refraction and light; the system's fonts on a device that lacks them; the keyboard; the system's own sheets (share,
photo picker, sign-in, purchase, permission prompts), which are drawn as labelled placeholders and never restyled;
exact bar, row and corner measures on Apple platforms; Material's shape-morphing and spring motion. Where the built
app differs in these, the app is right.
