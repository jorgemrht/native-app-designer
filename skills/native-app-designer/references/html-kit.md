# The HTML kit

The design is drawn as HTML pages built from this kit: each class imitates one native component, each element says
which component it is, and the page's controls show the design in every condition that matters. Never draw a screen
free-hand, and never invent a shape the kit lacks for something the platform has: add the missing component to the
page as a composition of kit classes, or say it is custom.

The page is a visual guide. Bars, rows and controls have the sizes of iOS 27, macOS 27 and Material 3
(`assets/data/apple-measures.json` also lists what is not known, the iPhone Duo's inner screen among them); corners and
materials are approximations. They change with each release: the hand-off names components, never pixels.

## Contents
- Always, for any drawing: what else to open · the page, `design.html` · what every element says · product components · notes, states and words
- Setting up · Configuration for special cases · Attributes for special cases
- Under a sheet, and with the keyboard up · Parameters and variants of a component
- The conditions · Icons · What a page cannot imitate

## Always: what else to open

`guide.py html-kit always` prints what any drawing needs. Open the rest by name, only when it happens:

| When | Section |
|---|---|
| There is no `design.html` yet | `setting` |
| A screen or a state is only on some platforms; the device list; a product with one appearance; a finding the person accepted; a Mac's menu bar | `configuration` |
| A library's component, an approved custom one, a floating layer, a row that scrolls sideways, a Mac toolbar, text meant to end in an ellipsis, any other exception to a check | `attributes` |
| A sheet, a popover, a dialog or an alert; a screen with a field in focus | `keyboard` |
| A component with optional parts, variants or children, or doubts about one or two | `parameters` |
| An icon the kit may not have; the audit with no script to run it; the hand-off's limits | `icons`, `conditions`, `imitate` |

## Always: the page, `design.html`

The whole design is one file with a fixed name, so anyone knows what to open. In order it holds: the kit's
stylesheets and `kit/tokens.css`; a configuration block; a strings block; the generated tables of the Palette view;
the product's modular component definitions; one `<template>` per screen and platform; the kit's scripts. Start from
`python3 <skill>/scripts/kit.py design docs/design`.

The studio shows it in four views: Screens, Flow, Components and Palette.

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
  `alert`, `dialog`, `full-screen`, `bottom-sheet`, `window`; a widget or a notification is `root`, with
  `"terminal": true` if it leads nowhere; `"from": "the Garden tab"` if it opens from a screen nobody asked to draw); `states` (`"singleState": true` when only one can happen); `what` it is, in one line; `touch`, one entry per
  thing the person can do (`do`), what happens (`then`), where it leads (`to`: a screen's id, or `back`, `dismiss`,
  `system`, `end`), and optional `"toState"` / `"outcome": "error" | "validation"` for action-driven state and
  validation branches; and `notes` per platform (below). Whatever closes a sheet, a popover or a dialog
  (Cancel, Done, a dialog's button) is `dismiss`, whichever screen lies underneath; the system's back is `back`. `"terminal": true` marks a screen that leads
  nowhere on purpose. `rules` (optional) lists what must hold, one sentence each, to accept the screen. `start` names the screen the app opens on.
- A template may serve two platforms (`data-platform="ios ipados"`) only when the structure really is the same.

## Always: what every element says

| Attribute | On | Meaning |
|---|---|---|
| `data-native="NavigationStack › toolbar"` | every native component | The SwiftUI or Compose component to build it with, as the platform's reference names it. Add `data-doc` with its documentation URL for the less obvious ones. |
| `data-component="status-row"` | a product component | Its name in the inventory. Needs `data-native`, `data-library`, or `data-custom`. |
| `data-role="destructive"` | a destructive action | Use the platform's destructive class too (below). Add `data-confirm="…"` (how it is confirmed) or `data-undo="…"` (how it is undone). |
| `data-prominence="primary"` | the screen's one primary action | More than one per screen is a finding. |
| `data-presentation="sheet"` | a sheet, popover, alert, dialog, menu, cover, inspector | It must contain a control marked `data-dismiss` (its Cancel, Close or Done), or say `data-dismiss-by="tap outside"` when the platform closes it that way and it has no fields. |
| `data-bar="toolbar"` + `data-bar-item` | a bar and its items | `data-bar-max="5"` sets the count above which the audit asks for an overflow menu. |
| `data-status="live"` | a state mark | Must contain its word or symbol: colour alone is a finding. |
| `data-t="key"` | any text | Its string key. `data-t-attr="aria-label:key placeholder:key2"` for attributes. Icon-only controls need an `aria-label`. |
| `data-directional` | an icon that must flip in right-to-left | Back, forward, send; never logos, checkmarks, clocks. |

Colours come from tokens (`var(--color-accent)`, `var(--color-label-secondary)`), sizes of text from the text-style classes, text from the strings
table. **Strict HTML5 + modern external CSS separation:** never put `<style>` blocks or `style="…"` inline attributes
inside `design.html` templates (`check_design.py` fails both as `P1`). The kit's stylesheets are never edited: what is
the product's own (its focal piece, the space between headings and cards) goes in **`docs/design/design.css`**: create it
and add its `<link>` after `kit/tokens.css`. It is written using modern CSS (custom properties, logical
properties `inline-start`/`inline-end` for RTL, `:has()`, `color-mix()`). Begin each rule with the platform's class
  (`.ios .bed-tile`): the kit resets buttons and inputs, and a rule with one class alone loses to that reset.

- `data-native` (or `data-library`) goes on every component and every control, and on the containers that are
  components (a list, a form, a section); a `span` inside a row needs none.
- A pushed screen's back button is drawn as `<button class="ios-bar-btn icon" data-native="back button (the system's)">`
  (or `.ios-back-btn`) with `data-icon="back" data-directional` and `aria-label`, and nothing is declared for it in the build.
- A title that is data (a month, a person's name) is designed at its longest value; if that does not fit the bar,
  use the shorter form the platform has (an abbreviated month) or a large title.
- Sample content is realistic and never presented as fact: the page's `intro` says the figures are examples.
- An icon is `<i data-icon="trash"></i>`: the kit draws it and names the symbol to build with.

## Always: product components

A product is built from components, as its SwiftUI and Compose code will be: the palette gives the components their
colours, and the screens are made of components. Any structure that is, or could be, on more
than one screen, or twice on one, is defined once and used everywhere, so a change is made in one place and every screen follows.

- **Define** each component in `design.html`, once per platform, in that platform's own composition:
  `<template data-component="expense-row" data-platform="ios ipados" data-level="molecule" data-sample="title:exp.lunch amount:exp.lunch.amount" data-use-when="…" data-avoid-when="…"> …
  </template>`. Its first element says what it is made of in `data-native` (a composition of standard components is
  not custom). What varies from use to use is a parameter in braces: `data-t="{title}"`, `data-icon="{icon}"`,
  `aria-checked="{on}"`.
  - `data-sample="param:value …"` fills every `{param}` for the live preview in the **Components** view (same syntax as `data-with`; required whenever the component has `{param}` placeholders, otherwise the view shows raw `{param}` and `check_design.py` reports `component-sample-missing`).
  - `data-use-when` and `data-avoid-when` say, in a few words, when the piece is the right one.
  - Optional parts, variants and children: `guide.py html-kit parameters`.
- **Show** it in the **Components** view (`v=components`): each card is cut out of the real screens, with the size, ground and
  surroundings the piece has there, one pill for every way it looks on them (the one `data-sample` describes goes first), its level and
  where it is used on that platform. Only a piece that no screen shows is drawn alone from `data-sample`. A card that looks unlike the
  screen, or a state missing from its pills, is a fault to correct: look at them all after changing a component.
- **Use** it on any screen: `<div data-use="expense-row" data-with="title:exp.lunch amount:exp.lunch.amount"></div>`.
  The kit puts the platform's definition in its place; `data-state`, `data-not-state`, the width attributes and
  `data-go` on the use carry over to it. A value in `data-with` is a string key or a plain word, with no spaces.
- `check_design.py` reports a component used but not defined for the platform, a parameter left unfilled, and the same
  composition drawn by hand on several screens. `--write-notes` lists every product component in `COMPONENTS.md`
  with what it is made of on each platform, when to use it and where it is used: in the app each one is a reusable
  view or composable.

`data-go="screen-id"` on any element makes a click on it show that screen (`data-go-state="empty"` picks its state),
so the person can walk through a flow as they would a prototype.
## Always: notes, states and words

Someone who is given a design sees the picture and reproduces the picture. So every screen says, beside its picture,
what it is natively and how to build it. In the page's configuration each screen has `what` (one line) and `notes`,
one entry per platform:

```json
{ "id": "library", "title": "Library", "states": ["full", "empty"],
  "what": "The scores the person has opened; the app opens here.",
  "notes": { "macos": {
    "structure": "One window with a NavigationSplitView: a sidebar, the score, and an inspector.",
    "tips": [ "The sidebar's material is the system's: it takes no background colour.",
              "The inspector is the .inspector modifier: the system gives it its width and its divider; its button is ours, at the trailing end of the toolbar." ] } } }
```

- **`structure`**: the native structure the screen is, in the platform's own name and a few plain words: a split
  view, a tab, a pushed destination in a stack, a sheet, a window.
- The **native components** are not typed: the page lists every `data-native` the screen uses, and its product
  components, by itself.
- **`tips`**: three to six small technical facts from the platform files, never invented: what the system draws by itself (a sidebar's material, a
  row's chevron); the style, role or placement that gives the look (`.borderedProminent`, `.destructive`, `.primaryAction`); how it adapts to the size
  class and the text size; what the platform already does (swipe back, a title that collapses). None repeats the picture or gives a measure.

The page shows the notes under each screen (the Notes control hides them). `python3 <skill>/scripts/check_design.py <project>
--write-notes` writes them to `SCREENS.md`, with the native components of each screen, and writes `COMPONENTS.md`:
both are generated, so they cannot differ from the pages; run it after every change to a page. A screen with no
structure or no tips for a platform in play fails the check.

- **States**: inside a template, `data-state="empty error"` keeps an element only in those states;
  `data-not-state="loading"` removes it in that one. Every state listed in the configuration must change something.
- **Sizes**: `data-min-width="600"` / `data-max-width="599"` keep an element only at those screen widths (points or
  dp), for layouts that change with the size class. One template then serves every device of the platform.
- **Languages**: every visible string is a key in `#pd-strings`, in every language of the product. Write real
  translations, not machine fragments, and never glue sentences from pieces. The kit adds two pseudo-languages: a
  long one (about 40 % longer) and a right-to-left one that mirrors the layout with the base language's text.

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

## Configuration for special cases

- **Where a screen or a state exists**: `"platforms": ["ios", "ipados"]` on a screen keeps it to those;
  `"statesOn": {"qr": ["ios", "ipados"], "drop": ["macos"]}` keeps a state to some. Without them it exists everywhere and
  must be drawn everywhere. Two states drawn the same are a finding (`state-looks-the-same`).
- `waivers` (optional, beside `screens`): the findings the person accepted,
  `[{"check": "contrast", "screen": "home", "platform": "ios", "why": "…", "accepted": "Ana, 2027-01-12"}]`. The audit and
  `check_design.py` list them apart instead of failing. `why` and `accepted` are required, and a P0 is never waived.
- `appearance` (optional): `"dark"` or `"light"` for a product that has only one (`preferredColorScheme`), a decision to record with its reason. The page,
  the audit and the pictures then draw that one alone; both columns of `PALETTE.md` carry the same values.
- `platforms`: any of `ios` (iPhone), `ipados`, `macos`, `tvos`, `watchos`, `android`. `languages`: the product's, the first is the
  base. `devices` (optional) limits the device list per platform:
  `{"ios": ["iphone-17e", "iphone-18-pro-max"], "macos": ["mac-small"]}`, and should list the devices
  `REQUIREMENTS.md` names. iPhone: `iphone-17e`, `iphone-18-pro`, `iphone-air`, `iphone-18-pro-max`,
  `iphone-duo-closed` (the outer screen, 466 × 678, with no top inset, a trailing column 84 wide with
  the status items and a vertical tab bar, a bar 58 tall) and `iphone-duo-open` (the inner one, 951 × 669: in
  landscape its bars go at the sides; the kit draws them on top, so say so when a design is shown on it). Others: `ipad-mini`, `ipad-11`,
  `ipad-11-landscape`, `ipad-13-landscape`, `ipad-window` (a narrow window of an iPad); `watch-46`, `watch-40` (look at both: `capture.mjs --device watchos=watch-40`); `mac-small`, `mac-medium`, `mac-large`; `compact`, `medium`,
  `foldable-open` (book vertical hinge), `foldable-tabletop` (tabletop horizontal hinge), `expanded` (`960 × 640`),
  `large` (`1280 × 800`).
  `assets/data/apple-devices.json` has every current Apple device's size, in points.
- On the Mac, `menuBar` declares the menu bar: the menus in the system's order, each with a `role` (`app`, `file`,
  `edit`, `format`, `view`, `window`, `help`, or none for the product's own), a `title` (a string key) and the
  `items` the product adds: `["string.key", "⌘N"]`, `["string.key", "⇧⌘K", "disabled"]`, or `"-"` for a separator.
  The page draws the bar above the window and the Menu control opens each menu.
- In `View: Flow` a click on a touch with `toState` previews that state on the miniature; in `View: Screens` each card has a
  pill per state, to compare them side by side.

## Attributes for special cases

| Attribute | On | Meaning |
|---|---|---|
| `data-library="AppUI › Banner(.error)"` | a component from the user's own library | A reusable component from an external/local design-system package (SwiftUI package or Compose module). Never penalised as `data-custom`; listed in its own section of `COMPONENTS.md` and `SCREENS.md`. |
| `data-custom="reason"` | a custom component | Why nothing native serves, as the person approved it. The audit refuses a `data-custom` element whose `data-component` is `navigation-bar`, `tab-bar`, `toolbar`, `sidebar`, `inspector`, `split-view`, `sheet`, `bottom-sheet`, `popover`, `alert`, `dialog`, `menu`, `app-bar`, `navigation-rail` or `snackbar`: name chrome with these words. |
| `data-command="menu.file.new"` | a Mac toolbar button | The string key of the menu-bar item that does the same. A toolbar can be hidden or customised, so every toolbar action is also a menu command. |
| `data-truncate` (`="2"`, `="3"`) | text meant to end in an ellipsis on one line (or two, three) | Without it, cut text is a finding; on a control's label it is one anyway. In a list row that opens the whole text it is right, for what the person wrote and never for a setting or an identifier. |
| `data-floating`, `data-overlap-ok` | a floating layer; an intended overlap | Stops the overlap check where content scrolls beneath a floating bar by design. |
| `data-scroll-x` | a row that scrolls sideways | Stops the off-screen check inside it. |
| `data-hit` | an element that is tapped and is not a button, a link or a field | Counts it as a control for labels and touch targets. |
| `data-align-free` | something set off its column on purpose | Exempts it from the `misaligned` check, which reads the usual text and language, not the long one or right to left. |
| `data-inline` | a link inside running text | Exempts it from the touch-target check. |
| `disabled`, `aria-disabled="true"` | an inactive control | Exempts its text from the contrast check, as the platforms do. |

## Under a sheet, and with the keyboard up

- `data-behind="profile"` on a screen's `<template>` (with `data-behind-state="connected"`) draws that real screen under a
  sheet, a dialog, an alert or a popover. Never draw the background again, nor a grey outline of it. It cannot be touched
  and the audit skips it. The screen below keeps its `data-class`. When your own
  class changes the colour of words, scope it to the screen's pieces, not to everything inside: the sheet on top is inside too. `.ios-dim` or `.mac-dim` goes above it for a sheet or an alert; a confirmation dialog has none.
- A `.ios-dialog` grows out of the button that opened it. The kit finds that button by itself when the screen behind has
  one with `data-go` to this screen; on the same screen, mark it `data-anchor-source`. `data-edge="top | bottom |
  trailing"` moves it to another side.
- `data-keyboard="naming duplicate"` on the `<template>` draws the system's keyboard in those states (`all` for every one).
  `data-keyboard-type="decimal"` (amounts), `"number"` (codes) or `"phone"` draws the digits instead of the letters; `"email"` and `"url"` add
  their own keys. `data-keyboard-return="search | go | next | send | join | done"` names the last key after what it does.
  A screen that opens with a field in focus is designed with it: half the height is gone.

## Parameters and variants of a component

- `data-level="atom | molecule | organism"` groups the component in the **Components** catalog and `COMPONENTS.md`.
- `data-parts="atom-a atom-b"` (optional, on organisms) declares child product components when not already nested via `data-use`.
- `data-variants="state1 state2"` (optional, on stateful components) adds live state pills on its card in the **Components** view matching `data-state` elements inside the template.
- **Optional parts.** `{name?}` is a parameter a use may leave out: its attribute goes with it (`data-go="{go?}"`), and
  `data-if="{name?}"` on an element takes the whole element. One component then serves with a button, with two or with none:
  `<button data-if="{second?}" data-go="{second-go?}" data-t="{second?}"></button>`.
- A parameter can fill any attribute's value (`aria-selected="{on}"` with `data-with="on:true"`); an attribute that is
  present or absent (`data-filled`) cannot be a parameter. A bar's own items (tabs, sidebar sources) are the
  platform's, repeat on every screen by nature and need no product component.
- **One component or two?** What changes only the content is a parameter (`data-with`); what changes with the
  screen's state is a `data-state` inside the definition; a piece made of different parts, or that does something
  different when touched, is another component with its own name.

## The conditions

Platform, device, appearance, screen, state, text size, language, contrast, motion and transparency are controls of the page and live in the
URL's hash, so a condition can be linked: `design.html#p=ios&a=dark&s=inbox&st=empty&t=AX3&l=long` (`v=screens`, `flow`, `components` or `palette`
changes the view). `capture.mjs` draws them for you; with only a browser to drive, evaluate `JSON.stringify(await pd.audit())` in the
page. The audit renders every screen and state, then changes one condition at a time. With no browser at all, say `REVIEW: NOT RUN (rendered
audit: no browser)` and ask the person to open the page and press the button: that is not a pass.

## Icons

`<i data-icon="trash"></i>` draws the kit's own icon and labels it with the SF Symbol and the Material Symbol to
build with: the element carries them as `data-symbol-ios` and `data-symbol-android`, and
`check_design.py --inventory` lists the symbols each platform uses, for the hand-off. No platform symbol file is in a
page. Available icon keys live in `kit/icons.js` (110+ keys mapped to SF Symbols and Material
Symbols; see [iconography.md](iconography.md)). Add `data-filled` for a filled variant (every tab of iOS already is) and
`data-directional` on back, forward and send.

## What a page cannot imitate

Say it on the page (`"limits"` in the configuration is added to the kit's own list in the footer) and in the hand-off: Liquid Glass's
refraction and light; the system's fonts on a device that lacks them; the keyboard; the system's own sheets (share,
photo picker, sign-in, purchase, permission prompts), which are drawn as labelled placeholders and never restyled;
exact bar, row and corner measures on Apple platforms; Material's shape-morphing and spring motion. Where the built
app differs in these, the app is right.
