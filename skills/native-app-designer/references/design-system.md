# The design system

What everything is drawn with: palette, type, shape, spacing, motion, the icon and the component inventory. It is
decided once, in `PALETTE.md`, and every page and every theme is generated from it, so the design and the code cannot
drift.

## Contents

- The direction comes from the product
- Palette: roles, not colours
- Contrast, measured
- Type
- Shape, spacing, depth
- The app icon
- The component inventory: native first
- `PALETTE.md`: the format and this skill's conventions
- Generating from it
- Modular Component Architecture (Atomic Design)

## The direction comes from the product

Write one sentence per decision that ties it to the product or its people, and what would change it. «Fondo neutro
y un solo acento, porque lo que se mira es el contenido de otra persona» is a reason; «moderno y limpio» is not.
Each principle is stated as *means / does not mean / where you see it*, so it can be checked later.

- Offer two or three directions that differ in more than hue (where the brand lives, how dense, how much colour),
  each shown on a real screen of this product, light and dark. Options that differ only in colour are one option.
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

## Palette: roles, not colours

### Choosing a palette that fits the product domain
Never pick a generic default blue or purple without tying it to what the product is and how people feel using it.
Before choosing hues, place the product in its domain and apply **60-30-10** balance (60 % neutral surfaces, 30 %
secondary surfaces/structure, 10 % primary accent reserved for the main action and active selection):

| Product domain | Visual temperament | Accent & surface direction | Avoid |
|---|---|---|---|
| **Hospitality, travel, marketplaces** | Warm, inviting, photo-first | Clean neutral/warm-white canvases so photography dominates; one confident warm accent (coral, terracotta, deep teal) for booking/CTA | Competing saturated backgrounds that fight listing photos |
| **Finance, banking, expense tracking** | Trustworthy, calm, scannable | High-contrast neutral surfaces; restrained deep navy, emerald or slate accent; clear tabular numerals; strict green/red only for semantic deltas | Playful neon accents or low-contrast grey figures |
| **Health, wellness, habits** | Grounded, restorative, low-stress | Soft neutral canvases; organic sage, teal, warm amber or muted indigo accent; generous whitespace | Harsh pure-red warnings for missed habits |
| **Productivity, developer & pro tools** | Focused, dense, unobtrusive | Crisp system neutrals so content and data lead; cool cobalt/indigo or graphite accent; high information density with clear hierarchy | Decorative gradients or oversized marketing chrome |
| **Media, creative, social** | Content-led, immersive | True-black or deep neutral surfaces in dark mode; vivid single accent that adapts cleanly in both appearances | Heavy tinted chrome competing with artwork |

When starting **from scratch** (no palette handed over), propose a **complete semantic palette** covering light,
dark and increased-contrast appearances, built around Material 3's tonal role structure (which maps cleanly onto
Android's 30 Material roles AND onto Apple 27's semantic roles: accent/tint, surfaces, grouped surfaces, labels,
separators, fills, and semantic status families `success`, `warning`, `error`, `info`). When the person brings
their own palette or theme library (e.g. a custom SwiftUI theme package or a Compose `ColorScheme`), keep
their exact token names and map the kit's roles onto them in `colors.roles`.

Name tokens by what they are for, never by how they look (`primary`, not `blue`).

| Role | For | Rule |
|---|---|---|
| `primary`, `on-primary` | What is acted on: the one primary action, a selected control | One accent background per screen. Never the colour of a state. |
| Surfaces (`background`, `surface`, a grouped surface) | Where content sits | Prefer the platform's semantic backgrounds; define your own only when the product needs a tinted ground |
| Text (`ink` or `on-surface`, a secondary, a tertiary) | Reading | Each measured on every surface it can sit on |
| States (`success` or `live`, `warning`, `error`) | What is happening | A state's colour always comes with its word or symbol. Red is for errors and destruction, never brand decoration |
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
  with the person and show the design under both.

- **Apple**: semantic system colours (`label`, `systemBackground`, the grouped backgrounds, `separator`) for
  everything the product does not need to own; the tokens add the accent and what the product's content needs, and
  `colors.ios` or `colors.macos` hold the rare value that must differ there (an accent that passes on the Mac's
  window background, say). Never hard-code a system colour's value in the app: it changes between releases.
- No app-only appearance switch on Apple platforms: the app follows the system setting.

## Contrast, measured

Never judged by eye. `python3 <skill>/scripts/contrast.py FG BG [--over SURFACE]` measures one pair, compositing translucent
layers first (testing a translucent colour as if it were opaque is the classic error); `--suggest` gives the nearest
passing value. `python3 <skill>/scripts/tokens.py check docs/design/PALETTE.md` measures every pair in every appearance.

| What | Minimum | Source |
|---|---|---|
| Text up to 17 pt (iOS) / body text (Android) | 4.5 : 1 | HIG Accessibility; Android accessibility; WCAG 2.2 AA |
| Text from 18 pt regular, or 14 pt bold | 3 : 1 | the same |
| Parts of a control or a graphic that carry meaning | 3 : 1 | WCAG 2.2 AA |
| Small text in a colour of your own | aim for 7 : 1 | HIG Dark Mode |

Measure each text colour on the **least favourable** surface it can sit on (the tinted row, the selected row, the
glass over the brightest content). A pair that fails is fixed before anything is shown, never noted for later.

## Type

- **Use the platform's text styles**: iOS and iPadOS `largeTitle … caption2` with Dynamic Type (the whole table is in
  `assets/data/apple-type.json` and the kit applies it); macOS built-in styles (no Dynamic Type); Material's type
  scale in sp. The hand-off names the style, never a point size.
- The system font by default. A custom typeface needs a reason from the brand, must scale with text size and keep
  its weights legible; say what is lost (optical sizes, automatic Bold Text) before proposing it.
- Hierarchy by weight, size and colour, in that order; few styles per screen; avoid light weights.
- Design every screen at the **largest text size** as well as the default: rows grow, side-by-side becomes stacked,
  nothing is cut, the primary action stays reachable.
- **Tabular numerals & typography craft**: use `.monospacedDigit()` (SwiftUI) / `fontFeatureSettings = "tnum"` (Compose) for prices, timers, counters and aligned numeric columns. Tighten large display tracking (`-0.02em`), keep body at `0` tracking, cap long-form measure at ~60–65 characters on tablets and landscape, switch relative timestamps to absolute dates after 7 days, and establish hierarchy through the weight + size + leading triad rather than inflating size alone. Max 2 font families and 3 weights per product.
- **Break Settings-list monotony — The Apple Design Awards Bar**: Settings and forms belong in grouped lists
  (`List(.insetGrouped)` / `ListItem`), but a product's main screen must aspire to **Apple Design Award** caliber
  (award-caliber native craft, never a generic wireframe):
  1. **Data as Design (Signature Focal Canvas):** Put the one answer the person opened the app for front and centre in
     0.5 seconds using a **signature visual instrument** — an interactive chart, atmospheric hero, spatial canvas, or
     editorial media showcase — never a generic list of text rows.
  2. **Atmospheric, domain-native surfaces:** Build a cohesive visual world rooted in the domain (e.g. midnight sky
     for astronomy, coastal daylight/dusk for tides, warm gallery canvases for hospitality) while letting native
     Liquid Glass (Apple 27+) and Material 3 Expressive (Android 13+) own all chrome.
  3. **Progressive disclosure & direct manipulation:** Keep the primary canvas serene and scannable; offer single-tap
     context switches or scrubbers directly on the canvas and tuck secondary telemetry into sheets, detail views, or
     structured tabular sections.
  4. **Ecosystem as first-class canvas:** When the product tracks live state or glanceable data, propose Widgets and
     Live Activities / Dynamic Island as part of the experience, not an afterthought.
  5. **One Lead per screen:** Never stack two light translucent surfaces; simplicity ≠ hiding core actions. Use the
     kit's editorial primitives (`.ios-card`, `.ios-hero`, `.ios-pill-row`, `.ios-stat-strip`, `.ios-sticky-bar`,
     `.md-media-card`, `.md-hero`, `.md-sticky-bar`).
- Fixed in `PALETTE.md` only what the product adds: which style each kind of element uses, and any custom face.

## Shape, spacing, depth

- **Shape**: on Apple platforms controls, sheets and bars take the system's shapes, concentric with their container;
  define corners only for the product's own content (cards, media) and enforce concentric radii (`inner = outer − padding`)
  so nested elements never clash. On Android use Material's shape scale by name (`extra-small` 4, `small` 8, `medium` 12,
  `large` 16, `extra-large` 28).
- **Spacing & optical craft**: a short scale (4, 8, 12, 16, 24, 32) in tokens; margins come from the system's layout
  guides. Keep more space *above* a section heading than *below* it; visually centre asymmetric icons (play triangles,
  chevrons); vary surface separation (whitespace → hairline → tinted well → card) instead of boxing every group in a
  card; use multi-stop eased gradients when fading over media so no banding edge shows.
- **Depth**: Apple's functional layer (bars, sidebars, floating controls) is Liquid Glass, drawn by the system, and
  never used in the content layer; Android shows levels with the surface-container roles. Where custom neutrals are
  defined, tint them subtly toward the product's anchor hue instead of pure `#000000`/`#FFFFFF`. Declare elevation once
  (tonal surface, border, or shadow — never a 1 px border under a wide shadow or coloured glow halos).

## The app icon

Design it when the product has none, after the palette. Rules from [apple-foundations.md](apple-foundations.md) ›
App icons and Android's adaptive icon guidance:

- One simple idea, readable at the smallest size; no words unless they are the brand; no photos, no screenshots, no
  interface pieces, no platform hardware, no SF Symbol or look-alike.
- **Apple**: a 1024 px square canvas, flat layers (a background and one or more foregrounds) with clear edges; the
  system adds the glass, so nothing baked in (no highlights, shadows, bevels, glows). Six appearances exist (default,
  dark, clear light and dark, tinted light and dark): design default and dark, and check the others keep the same
  features.
- **Android**: an adaptive icon, foreground and background layers, plus a monochrome layer for themed icons.
- Show it at real sizes on a home screen mock-up, light and dark, beside other icons; deliver the layers as SVG and
  say what to build it with (Icon Composer on Apple platforms).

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
each platform, its variants and states, the tokens it uses. Reusable means used on two screens or more. Each
product component is then defined once in `design.html` per platform (displayed in the **Components** view via
`data-sample`) and used on the screens with `data-use` ([html-kit.md](html-kit.md) › Product components): palette, then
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

1. **Extraction rule:** Any product UI pattern that appears **2+ times** — across screens (e.g. metric tiles in Home and Detail) or inside a single screen (e.g. a 4-tile grid or repeated list rows) — is defined once as a parameterized `<template data-component>` with `{param}` placeholders and reused with `data-use` + `data-with`. `check_design.py` reports a hand-drawn composition repeated **3+ times across 2+ screens** as **P1** and **4+ times on one screen** as **P2**.
   - **Not extracted:** system state views (`ContentUnavailableView`, `ProgressView`, `AlertDialog`, `Snackbar`, `.ios-empty`, `.md-empty`) and structural containers (`Section`, `List`, `Form`, `.md-layout` / `NavigationSuiteScaffold`). They are native and repeat natively: use them directly on each screen and state. Wrapping one as a product component is a **P1** (`native-wrapped-as-component`).
2. **Generic, cross-screen naming (maximum common denominator):** Always analyze ALL screens together before naming or building components, and extract the **most generic reusable abstraction** that serves across the whole app (`list-row`, `metric-card`, `summary-card`, `progress-ring`, `sparkline-chart`, `loading-placeholder`, `toggle-row`, `segmented-field`). Never couple a component name to a single screen or domain noun (`session-row`, `activity-row`, `home-card`, `readiness-hero`) when the same structural pattern can be parameterized with `{title}`, `{subtitle}`, `{icon}`, `{value}`, `{badge}`, `{tone}` and reused across multiple views. Reserve domain-specific names only for truly unique organisms that cannot be generalized without losing clarity.
3. **Atomic hierarchy (`data-level`):**
   - **Atoms** (`data-level="atom"`): indivisible visual primitives (`score-gauge`, `trend-chart`, `status-badge`).
   - **Molecules** (`data-level="molecule"`): reusable functional blocks (`metric-tile`, `list-row`, `toggle-row`, `loading-placeholder`).
   - **Organisms** (`data-level="organism"`): composite product modules assembled from atoms/molecules via nested `data-use` or `data-parts="atom-a atom-b"` (`readiness-card`).
4. **Honest Native vs Product vs Library vs Custom classification:**
   - **Native (`data-native`):** system chrome and standard controls used directly (`NavigationStack`, `TabView`, `Toggle`, `TextField`, `ModalBottomSheet`).
   - **Product (`<template data-component>`):** reusable modular components composed from native primitives (e.g., `metric-tile` built on `GroupBox` / `Surface`, `list-row` built on a `List` row / `ListItem`), parameterized with `data-with` and previewed with realistic `data-sample` values.
   - **Library (`data-library`):** components adopted from the user's existing design system package.
   - **Custom (`data-custom="reason"`):** only when the platform lacks the control or brand craft genuinely requires a custom view (always justified; never custom navigation bars, tab bars, sheets, or alerts).
5. **Variants & stakeholder clarity:** Tag stateful components with `data-variants="state1 state2"` and matching `data-state` elements (e.g. `status-pill` with `ok`, `warn` and `err`; `score-gauge` with `optimal`, `moderate`, `low`). The `Components` catalog defaults to **Product** modules grouped by atomic level, keeping SwiftUI/Compose API mappings cleanly inside a collapsed *Platform mapping* disclosure (and in full inside `COMPONENTS.md` and `design.spec.json`).
