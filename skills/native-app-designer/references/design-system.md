# The design system

What everything is drawn with: palette, type, shape, spacing, motion, the icon and the component inventory. It is
decided once, in `PALETTE.md`, and every page and every theme is generated from it, so the design and the code cannot
drift.

## Contents

- The direction comes from the product
- Palette: roles, not colours
- Apple platforms: the roles
- Contrast, measured
- Type
- Shape, spacing, depth
- The component inventory: native first
- `PALETTE.md`: the format and this skill's conventions
- Generating from it
- Modular Component Architecture (Atomic Design)

## The direction comes from the product

Write one sentence per decision that ties it to the product or its people, and what would change it. «Fondo neutro
y un solo acento, porque lo que se mira es el contenido de otra persona» is a reason; «moderno y limpio» is not.
Each principle is stated as *means / does not mean / where you see it*, so it can be checked later.

- **Offer at least three designs by three palettes, on the two or three main screens, before the rest is drawn**
  ([options.md](options.md)). The person picks by looking.
- **Calibrate product kind, three dials and colour posture before drawing:**
  - Classify the product first: *utility / productivity tool* (restrained chrome, high clarity, platform-familiar lists
    and tables) versus *consumer / editorial / media app* (expressive hero, bespoke atmosphere, richer focal canvas).
  - Set three explicit dials in `PRODUCT.md` / `PALETTE.md`:
    1. **Visual variance** — *low* (standard platform shell and strict grid) to *high* (asymmetric focal hierarchy and
       varied section rhythm).
    2. **Information density** — *compact* (data/pro tools, 32–40 pt controls with ≥ 44 pt / 48 dp hit targets) to
       *airy* (consumer and onboarding flows with generous breathing room).
    3. **Motion intensity** — *functional* (state transitions only) to *expressive* (choreographed entrance plus 1–2
       signature interactions; zero decorative motion when low).
  - Declare the **colour posture** up front (4 postures, see [domain-presets.md](domain-presets.md)): *Restrained* (accent < 8 % of viewport, reserved for primary actions and selection), *Committed* (one brand surface carries 30–60 %), *Full Palette* (3–4 bounded semantic roles), or *Drenched* (the surface itself is the colour).
  - Name one **Signature** per screen (the single domain-specific visual instrument or live control) and run the
    *anti-template test*: if swapping the app name lets a competitor use the screen unchanged, push specificity further.
- The platform's own look is the base: its text styles, its controls, its materials. The product's character goes in
  the **content layer** (imagery, the accent on the one primary action, illustration, words) and in precise details,
  never in restyled system chrome. On Apple platforms brand colour belongs mostly in content, and on controls only
  for the primary action and status ([apple-foundations.md](apple-foundations.md) › Colour).
- From an existing project or a handed-over palette: keep the names and values, measure them, and report what fails
  with the nearest passing value. Do not rename what the project already names.

## The look, defined

What «attractive» means and how it is checked is in [design-judgement.md](design-judgement.md) › What attractive means, with how
to find the product's own idea. For the palette it comes to this:

| Look at | Good | Not yet |
|---|---|---|
| Colour | Chosen from the product's world (the sky, the material, the place it is about): a deep ink, a tinted ground, one signal that means something | Plain system blue, green and orange on white, grey and black, unless the person asks for it |
| Surface | The state or the subject colours a real surface, from edge to edge and under the bars | Colour only on buttons and small icons |
| Both appearances | Light as considered as dark | Light is white and grey; dark is black with the same parts |

**Finding the palette.** First say which colours could fit this kind of product and why (what it does, how its person
feels using it, what its competitors already own). Then try several palettes on the real screen, more than are shown,
adjusting until contrast and harmony balance. Show the person **three or more**, always with screenshots, and let their
reaction steer the next round.

## The palette must survive the components

What the person approves has to be what the app shows. On Apple platforms the components take
their colours from the palette's roles, so:

- Every colour drawn is one of those roles, or a product colour named as its own token with the component that takes it
  (a focal surface is a tinted card). No colour that exists only in the picture.
- How its components colour themselves: the primary button is a solid `accent` with `accent-prominent-label`; the
  secondary is the system's bordered button and the tertiary is borderless (in a bar or floating over the content, the
  main one is tinted glass, `.glassProminent`, never an opaque fill); a card is `background-secondary` or, grouped,
  `grouped-background-secondary`; banners and statuses take their family's roles. Draw them that way.
- Before asking for approval, show a sheet with the chosen palette on the components in play (buttons in their three
  levels, card, row, field, toggle, banner), light and dark, and measure it. A library on the project's disk is read for
  how it colours them; this list is the fallback.

## Palette: roles, not colours

### Choosing a palette that fits the product domain
Never pick a generic default blue or purple without tying it to what the product is and how people feel using it.
Before choosing hues, place the product in its domain and apply **60-30-10** balance (60 % neutral surfaces, 30 %
secondary surfaces/structure, 10 % primary accent reserved for the main action and active selection):

| Product domain | Visual temperament | Accent & surface direction | Avoid |
|---|---|---|---|
| **Hospitality, travel, marketplaces** | Warm, inviting, photo-first | Clean neutral/warm-white canvases so photography dominates; one confident warm accent (coral, terracotta, deep teal) for booking/CTA | Competing saturated backgrounds that fight listing photos |
| **Finance, banking, expense tracking** | Trustworthy, calm, scannable | High-contrast neutral surfaces; restrained deep navy, emerald or slate accent; clear tabular numerals; the gain and loss pair only for changes in value, set by locale (green up in English, red up in Chinese) and with an arrow or a sign | Playful neon accents or low-contrast grey figures |
| **Health, wellness, habits** | Grounded, restorative, low-stress | Soft neutral canvases; organic sage, teal, warm amber or muted indigo accent; generous whitespace | Harsh pure-red warnings for missed habits |
| **Productivity, developer & pro tools** | Focused, dense, unobtrusive | Crisp system neutrals so content and data lead; cool cobalt/indigo or graphite accent; high information density with clear hierarchy | Decorative gradients or oversized marketing chrome |
| **Media, creative, social** | Content-led, immersive | True-black or deep neutral surfaces in dark mode; vivid single accent that adapts cleanly in both appearances | Heavy tinted chrome competing with artwork |

When starting **from scratch** (no palette handed over), Apple platforms use **the roles of the template** with their values
(next section) and the product brings its accent; Android uses Material 3's roles, derived from that same accent. The
template already holds all of it for light, dark and increased contrast. On Apple platforms the surface directions
above and the presets' neutrals describe the content (imagery, a hero, an illustration), not these roles. When the person brings
their own palette or theme library (e.g. a custom SwiftUI theme package or a Compose `ColorScheme`), keep
their exact token names and map the kit's roles onto them in `colors.roles`.

Name tokens by what they are for, never by how they look (`primary`, not `blue`).

| Role | For | Rule |
|---|---|---|
| `primary`, `on-primary` | What is acted on: the one primary action, a selected control | One accent background per screen. Never the colour of a state. |
| Surfaces (`background`, `surface`, a grouped surface) | Where content sits | Prefer the platform's semantic backgrounds; define your own only when the product needs a tinted ground |
| Text (`ink` or `on-surface`, a secondary, a tertiary) | Reading | Each measured on every surface it can sit on |
| States (`success` or `live`, `warning`, `error`) | What is happening | A state's colour always comes with its word or symbol. Red is for errors and destruction, never brand decoration. When the brand itself is red, `error` is another red, told apart at a glance (deeper, or toward magenta), and an error always has its symbol and sentence |
| `separator`, fills | Structure | Ink at low strength, so they follow both appearances |

- **Light and dark are designed together** and are equals; a dark palette is not an inversion. Every colour that
  changes has a value in `colors.light` and the same name in `colors.dark`.
- **Increased contrast** gets its own values (`colors.light-hc`, `colors.dark-hc`) for every custom colour that does
  not already pass with margin: system colours switch by themselves, yours do not.
- **One palette or one per platform is the person's decision.** Ask it in the system stage with your recommendation
  and record it. *One palette*: `colors.light` and `colors.dark` hold everything and every platform draws from them.
  *Split*: the shared colours stay there and what one platform needs goes in `colors.android`, `colors.ios` or
  `colors.macos`, each with its own `light` and `dark`, winning there over a shared colour of the same name. The
  page, the Swift catalogue and the Compose theme each read the shared palette plus their platform's.
- **The person's own names are the names.** When they bring a palette, or the project already has colour names, the
  tokens keep those names (`brand`, `ink`, `accentPrimary`), in the page, in the Swift catalogue and in `Color.kt`. The
  platforms draw with a few role names (`primary`, `on-primary`, `surface`, `on-surface`, `error`, and on Android the
  rest of Material's roles); map each role onto the person's colour in `colors.roles`, never by renaming theirs:
  `primary: "{colors.light.brand}"`. `colors.roles.android` holds a mapping only Android needs. Check their palette
  as you would your own (contrast, a role for every state) and say plainly where it falls short.
- **Android**: Material draws with about thirty colour roles ([android-foundations.md](android-foundations.md) ›
  Colour roles), and a role that is neither defined nor mapped is drawn in Material's baseline purple, on the page
  and in the app. So with Android in play every role the kit draws with is defined or mapped, and
  `tokens.py check --platforms android` fails until it is. Three ways, the person choosing between the first two:
  map the roles onto the shared colours in `colors.roles` (one palette); or give Android its own
  (`python3 <skill>/scripts/tokens.py roles docs/design/PALETTE.md` derives the missing roles from the product's primary,
  with the tone Material gives each role, and prints an `android:` block to paste under `colors:`); or define each
  by hand. Look at the result on `design.html`'s Palette view. The derived chroma approximates Material's tonal palettes, it is not
  their algorithm: say so in the hand-off. After the primary changes, run it with `--all` and replace the block.
  Dynamic colour replaces the brand scheme with the person's wallpaper colours unless the app opts out: decide it
  with the person and show the design under both, the dynamic one with several wallpaper hues.

- **Apple**: those roles for everything (next section); the product adds the accent and what its content needs, and
  `colors.ios` or `colors.macos` hold the rare value that must differ there (an accent that passes on the Mac's
  window background, say). Never hard-code a system colour's value in the app: it changes between releases.
- No app-only appearance switch on Apple platforms: the app follows the system setting.

## Apple platforms: the roles

iPhone, iPad, Mac, Apple TV and Apple Watch draw with the same role names.
`assets/data/apple-palette.json` holds their values, the template starts from them and the kit
draws them when a palette does not name a role. Never retype or approximate one.

| Family | Tokens | In the app |
|---|---|---|
| Text | `label`, `label-secondary` … `label-quinary`, `placeholder`, `link` | `.primary`, `.secondary` … `.quinary`, `.placeholder`, `.link` |
| Plain screen | `background`, `-secondary`, `-tertiary` | `Color(.systemBackground)`, `Color(.secondarySystemBackground)` …; on the Mac, the window's own |
| Grouped screen | `grouped-background`, `-secondary`, `-tertiary` | `Color(.systemGroupedBackground)` …; `List` and `Form` bring it |
| Control backgrounds | `fill`, `-secondary` … `-quinary` | `.fill`, `.fill.secondary` … |
| Lines | `separator`, `separator-opaque` | `.separator`, `Color(.opaqueSeparator)` |
| Meaning | `accent`, `error`, `success`, `warning`, `info`, each with `-background`, `-label`, `-prominent-label` | `.tint`; `.red`, `.green`, `.orange`, `.blue`; a `-background` is its colour at 12 % in light, 24 % in dark |
| Overlays | `dimming`, `shadow` | the system's own, with the sheet or the alert |

- **The accent is the product's**: replace `accent` and its three roles in all four appearances. `accent-background` is
  the accent at 12 % in light and 24 % in dark, with `accent-label` as its text; `accent-prominent-label` is the text on
  a solid fill, measured. With no brand colour, the system's blue stays.
- **The other roles start at their default value.** Grounds, surfaces and fills change with the direction the person
  chose (above), under the same names; `tokens.py check` lists the ones that left it, to be matched with that recorded
  decision. A handed-over palette keeps its own names, as above.
- The system's `label-secondary`, `accent`, `error` and other status colours reach about 3 : 1 as text outside Increase
  Contrast: what everyone must read takes `label`, and a status is `-label` on `-background` with its word or symbol.
- In the app, use the system's semantic colours, or the roles of the project's own library. `tokens.py swift` writes only
  the colours the product changed or added.

## Contrast, measured

Never judged by eye. `python3 <skill>/scripts/contrast.py FG BG [--over SURFACE]` measures one pair, compositing translucent
layers first (testing a translucent colour as if it were opaque is the classic error); `--suggest` gives the nearest
passing value. `python3 <skill>/scripts/tokens.py check docs/design/PALETTE.md` measures every pair in every appearance.

| What | Minimum |
|---|---|
| Text up to 17 pt (iOS) / body text (Android) | 4.5 : 1 |
| Text from 18 pt regular, or 14 pt bold | 3 : 1 |
| Parts of a control or a graphic that carry meaning | 3 : 1 |
| Small text in a colour of your own | aim for 7 : 1 |

Measure each text colour on the **least favourable** surface it can sit on (the tinted row, the selected row, the
glass over the brightest content). A pair that fails is fixed before anything is shown, never noted for later.

## Type

- **Use the platform's text styles**: iOS and iPadOS `largeTitle … caption2` with Dynamic Type (the whole table is in
  `assets/data/apple-type.json` and the kit applies it); macOS built-in styles (no Dynamic Type); Material's type
  scale in sp. The hand-off names the style, never a point size.
- The system font by default. A custom typeface needs a reason from the brand, must scale with text size and keep its
  weights legible; say what is lost (optical sizes, automatic Bold Text) before proposing it. Use it for headlines and
  subheadings and leave body and captions to the system's, made for small sizes. It obeys the same minimums (11 pt on
  iPhone and iPad, 10 on the Mac, 23 on Apple TV, 12 on Apple Watch), and larger ones if it is thin.
- Hierarchy by weight, size and colour, in that order; few styles per screen; avoid light weights.
- Design every screen at the **largest text size** as well as the default: rows grow, side-by-side becomes stacked,
  nothing is cut, the primary action stays reachable.
- **Tabular numerals & typography craft**: use `.monospacedDigit()` (SwiftUI) / `fontFeatureSettings = "tnum"` (Compose) for prices, timers, counters and aligned numeric columns. Leave the tracking of the system font alone: it already changes with the size ([apple-foundations.md](apple-foundations.md) has the values a mock-up copies); tighten only a custom display face. Cap long-form measure at ~60–65 characters on tablets and landscape, switch relative timestamps to absolute dates after 7 days, and establish hierarchy through the weight + size + leading triad rather than inflating size alone. Max 2 font families and 3 weights per product.
- **No Settings list on the main screen**: Settings and forms belong in grouped lists
  (`List(.insetGrouped)` / `ListItem`), but a product's main screen has its own
  ([design-judgement.md](design-judgement.md) › Lists, rows and collections):
  1. **Data as Design (Signature Focal Canvas):** Put the one answer the person opened the app for front and centre in
     0.5 seconds using a **signature visual instrument** — an interactive chart, atmospheric hero, spatial canvas, or
     editorial media showcase — with the familiar list beside it when scanning is the job.
  2. **Atmospheric, domain-native surfaces:** Build a cohesive visual world rooted in the domain (e.g. midnight sky
     for astronomy, coastal daylight/dusk for tides, warm gallery canvases for hospitality) while letting native
     Liquid Glass (Apple 27+) and Material 3 Expressive (Android 13+) own all chrome.
  3. **Progressive disclosure & direct manipulation:** Keep the primary canvas serene and scannable; offer single-tap
     context switches or scrubbers directly on the canvas and tuck secondary telemetry into sheets, detail views, or
     structured tabular sections.
  4. **Ecosystem as first-class canvas:** When the product tracks live state or glanceable data, propose Widgets and
     Live Activities / Dynamic Island (on Android, Live Updates) as part of the experience, not an afterthought.
  5. **One Lead per screen:** Never stack two light translucent surfaces; simplicity ≠ hiding core actions. Use the
     kit's editorial primitives (`.ios-card`, `.ios-hero`, `.ios-pill-row`, `.ios-stat-strip`, `.ios-sticky-bar`,
     `.md-media-card`, `.md-hero`, `.md-sticky-bar`).
- Fixed in `PALETTE.md` only what the product adds: which style each kind of element uses, and any custom face.

## Shape, spacing, depth

- **Shape**: on Apple platforms controls, sheets and bars take the system's shapes, concentric with their container;
  define corners only for the product's own content (cards, media) and enforce concentric radii (`inner = outer − padding`)
  so nested elements never clash. On Android use Material's shape scale by name (`extra-small` 4, `small` 8, `medium` 12,
  `large` 16, `large-increased` 20, `extra-large` 28, `extra-large-increased` 32, `extra-extra-large` 48, `full`), never a
  loose number.
- **Spacing & optical craft**: a short scale (4, 8, 12, 16, 24, 32) in tokens; margins come from the system's layout
  guides. Keep more space *above* a section heading than *below* it; visually centre asymmetric icons (play triangles,
  chevrons); vary surface separation (whitespace → hairline → tinted well → card) instead of boxing every group in a
  card; use multi-stop eased gradients when fading over media so no banding edge shows.
- **Depth**: Apple's functional layer (bars, sidebars, floating controls) is Liquid Glass, drawn by the system, and
  never used in the content layer; Android shows levels with the surface-container roles. Where custom neutrals are
  defined, tint them subtly toward the product's anchor hue instead of pure `#000000`/`#FFFFFF`. Declare elevation once
  (tonal surface, border, or shadow — never a 1 px border under a wide shadow or coloured glow halos).

## The component inventory: native first

For every element the structure needs, in this order:

1. **The project's own component**, if the project has one for it.
2. **The platform's standard component**, with its name and the style or role that gives the look
   ([apple-components-controls.md](apple-components-controls.md),
   [apple-components-presentation.md](apple-components-presentation.md),
   [android-components.md](android-components.md)). Check what it lets a design change and what the system owns.
3. **A composition of standard components** (a row made of a label, a value and a switch is not custom).
4. **A custom component**, only when none of the above serves, and only after telling the person: it is not native,
   why nothing native fits, what is lost (the system's look on each new OS, accessibility for free, familiarity),
   and getting an explicit yes. Record it in `PRODUCT.md` › Decisions, mark it `data-custom` on the page with its
   reason, and design all of it: every state, size, text size, appearance and accessibility setting.

The inventory lives in `PALETTE.md` › Components as one line per component: what it is for, the native component on
each platform, its variants and states, the tokens it uses. Each
product component is then defined once in `design.html` per platform (displayed in the **Components** view via
`data-sample`) and used on the screens with `data-use` ([html-kit.md](html-kit.md) › Always: product components): palette, then
components, then screens, as the app's own code is built.

## `PALETTE.md`: the format and this skill's conventions

`PALETTE.md`, in the product's folder, holds the palette and the few other tokens (the type the product adds,
corners, spacing, motion). It is not called `DESIGN.md` because projects use that name for a file of their own; its
front matter keeps the YAML layout of Google's DESIGN.md format, so tools that read that format read it. It follows that format (version
`alpha`): YAML tokens in the front
matter (`colors`, `typography`, `rounded`, `spacing`, `motion`, `components`), then prose sections in this order:
Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Motion & Micro-interaction, Voice & Content
Strategy, Components, Do's and Don'ts. The tokens are the values; the prose says how to apply them. Start from
`assets/templates/PALETTE.md`.

Conventions this skill adds, all inside what the format allows:

| Convention | Meaning |
|---|---|
| `colors.light`, `colors.dark` | Every colour that changes with the appearance, same names in both. Required. |
| `colors.light-hc`, `colors.dark-hc` | Values under increased contrast; a missing name falls back to the base. |
| `colors.roles` (and `colors.roles.android`, `.ios`, `.macos`) | The names the platforms draw with, mapped onto the person's own colour names: `primary: "{colors.light.brand}"`. A role is never both a colour and a mapping. |
| `colors.ios`, `colors.macos`, `colors.android` | What one platform adds or changes, each with `light` and `dark` (and `-hc`), same names in both. `{colors.android.light.x}` is read in the appearance being checked. |
| `typography.ios`, `.macos`, `.android` | Styles per platform; a flat style applies to all. |
| A length in `px` | A point on Apple platforms and a dp on Android; text is pt and sp. |
| A component with `textColor` and `backgroundColor` | A contrast pair, measured by the check. |
| `minContrast` on a component | 3, 4.5 (default) or 7. |
| `over` on a component | The surface a translucent background sits on. |
| A reference `{colors.light.x}` | Read as the same name in the appearance being checked or generated. |

Prose rules that make it checkable: each colour's role and where it must not be used; «a colour always comes with
its word»; the contrast policy with its numbers; Do's and Don'ts a reviewer can test. Record the person's own words
with their date where they decided something.

## Generating from it

```bash
python3 <skill>/scripts/tokens.py check docs/design/PALETTE.md --platforms ios,android   # the platforms in play
python3 <skill>/scripts/tokens.py roles docs/design/PALETTE.md                            # Material's missing roles, to paste under colors:
python3 <skill>/scripts/kit.py palette docs/design
python3 <skill>/scripts/tokens.py swift docs/design/PALETTE.md -o <dir> --prefix <Brand>
python3 <skill>/scripts/tokens.py compose docs/design/PALETTE.md -o <dir> --package <package>
```

- `tokens.css` is what every page reads; never type a colour into a page.
- The Swift output is an asset catalogue (one colour set per token, with dark and high-contrast appearances) and a
  tokens file; the Compose output is `Color.kt`, `Shape.kt`, `Type.kt` and a `Theme.kt` on `MaterialExpressiveTheme`.
  Generate them into the hand-off, and into the app's own project only on the person's yes: that changes their code.
- Change a value in `PALETTE.md`, then generate again. A page or a theme edited by hand has drifted.

## Modular Component Architecture (Atomic Design)

A native app is built as a **modular system**, never as isolated screens drawn by hand. Before drawing any screen in `design.html`, audit all planned screens and states and extract every reusable pattern as a `<template data-component>`:

**What is a component.** It passes all four, or it is part of its screen:
- **One purpose**, said in one line without «and»: «a profile, its state and its switch», never «the options, the settings
  button and the delete button».
- **Its structure is, or could be, on more screens.** Ask of every group of pieces, of any kind: «with other words and another
  symbol, would another screen use this?». If so, it is a component today, even if one screen has it. Compare by what a block is
  made of and what it is for, not by its name or its content: the same pieces in the same order on two screens are one component.
- **The platform does not have it whole.** A `Toggle` with its label, a menu's option, a `LabeledContent`, a notification or
  an alert are the system's: write them where they go. They repeat because the platform does. A container the
  product fills (`ContentUnavailableView`) is not whole: the filled block is a component **built with it**.
- **What varies is a parameter.** A value fixed inside that another use would change means it was not finished.

Look for the piece **inside** what repeats: when two screens share three sections, the component is not the three
sections but the row, the badge or the drawing in them. The sections are written on each screen. And one thing is one
component: the same person, file or place in a list, a sidebar and a picker is one row, not three (a widget has its own layout, `apple-patterns-2.md` P11): what changes with the place is a parameter (a class such as `size:small`), and
`data-variants` is only for what changes with the state.
`check_design.py` reports `component-is-section` and `native-wrapped-as-component` (P1), `block-not-component`,
`component-used-once`, `component-is-fragment` and `components-look-alike` (P2).

**Look for them; do not wait to be told.** After drawing, and again whenever a screen is added or changed, go through every screen,
state and platform and list each group of pieces still drawn by hand. Give each a verdict: component, the system's, or only of this
screen, and why. The checker's `block-not-component` finds candidates by their pieces, but it cannot see purpose: the reading is yours.
Differences between two uses are parameters, and what one use lacks is an optional part (`{name?}`, `data-if`), not a second component.

**The whole, not a fragment.** The component is the piece a person would name when pointing at the screen. Parts
that always go together and say one thing are one component, not pieces that every screen joins again. Where only some of them fit, the
same component leaves the rest out. The name says what it tells or does, never what it looks like: a new drawing must not make it false.

**Its card is the screen's.** Open the Components view on every platform, in light and dark, and put each card beside a screen that uses
it: same size, ground, order of its parts and states. A difference means the piece depends on styles its screen adds; correct the
component, not the card.

**Components made of components.** A card that owns its drawing, its words and its button is one organism built from smaller
pieces (`data-use` inside a component), used on every screen and platform where that state appears. Prefer it to a card
and a loose button beneath it.

**Depth, so that it is not flat.** Three planes: the subject's colour or image from edge to edge, running under the bars; the content
on it; and the system's glass on top. The large surface may have a soft gradient of one hue, lighter above. No drawn edge of light,
coloured shadow or imitation glass on a card: those belong to the system's material. Rows stay quiet. The strongest colour goes to the state or action
that matters most, not to its opposite: *Connect* stands out, *Disconnect* does not. Idle is neutral, so that active is
noticed. Measure text over the gradient at its worst point.

- **Extract** every structure that repeats or could repeat, across screens or inside one, as a `<template data-component>` with
  `{param}` placeholders, used with `data-use` and `data-with`. System views and containers
  (`ProgressView`, `Section`, `List`, `Form`, `NavigationSuiteScaffold`) are used directly:
  wrapping one is a P1.
- **Name it for what it tells or does**, reading all the screens first: `list-row`, `metric-card`, `progress-ring`, not `home-card`
  or `session-row`, unless it cannot be generalised without losing clarity.
- **Level**: `atom` (a gauge, a badge), `molecule` (a tile, a row), `organism` (a card made of them, with nested
  `data-use`).
- **Say honestly what it is**: `data-native` for the system's; a product component for a composition of native pieces;
  `data-library` for the person's own package; `data-custom="reason"` only where nothing native serves, and never for a
  bar, a sheet or an alert.
- **States** are parameters or `data-state` elements inside. The component's card shows every one the screens have, taken from them, with
  the resting one first (`data-sample`). `data-variants` is only for one that no screen shows.
