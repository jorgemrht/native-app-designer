# Android foundations: Material 3 and Material 3 Expressive in Compose

The theme every Android design starts from: colour, type, shape, elevation, states, icons, spacing, motion and touch
targets. Components are in `android-components.md`, layouts and navigation in `android-structures.md`.

**Versions this file describes.** Compose Material3 **1.5.0** stable and Material3 Adaptive **1.3.0** stable. Colour,
type, shape and motion values are the ones Compose 1.5.0 draws. **(not certain)** marks what is not confirmed.

## Contents
- Theme entry points: `MaterialTheme` and `MaterialExpressiveTheme`
- Colour roles, baseline light and dark values, dynamic colour
- Type scale and emphasized styles
- Shape scale
- Elevation levels
- State layers and selection
- Icons
- Spacing (measurement tokens), canonical layouts, desktop
- Motion: motion schemes, springs, durations, easing, transition patterns
- Touch target
- What Material 3 Expressive changes against the baseline
- Not certain: say so when a design depends on it

## Theme entry points
- `MaterialTheme(colorScheme, motionScheme, shapes, typography)` is the theme; every M3 component reads its colours,
  shapes, type and motion from it. A design changes the look of all components by changing these four values, never
  by restyling components one by one.
- `MaterialExpressiveTheme(colorScheme?, motionScheme?, shapes?, typography?)` is stable in 1.5.0. When nested
  outside another expressive theme and given nulls, it uses `expressiveLightColorScheme()`, `MotionScheme.expressive()`,
  `Shapes()` and `Typography()`.
- The plain `MaterialTheme` defaults to `MotionScheme.standard()`.
- Some M3 APIs are experimental and need `ExperimentalMaterial3Api` opt-in; Expressive-only
  experimental APIs use `ExperimentalMaterial3ExpressiveApi`.

## Colour roles
The colour scheme is built from five key colours, each with a tonal palette of 13 tones; light and dark schemes come
from `lightColorScheme()` and `darkColorScheme()`. Every role in `ColorScheme` (1.5.0), with what it
is for and the baseline value from `ColorLightTokens` / `ColorDarkTokens` (palette tone in brackets):

| Role | Used for | Light | Dark |
|---|---|---|---|
| primary | Main components such as prominent buttons, active states | #6750A4 (P40) | #D0BCFF (P80) |
| onPrimary | Text/icons on primary | #FFFFFF | #381E72 |
| primaryContainer | Tonal fill for prominent elements: default FAB container | #EADDFF (P90) | #4F378B (P30) |
| onPrimaryContainer | Content on primaryContainer | #21005D | #EADDFF |
| inversePrimary | Primary-coloured action on inverseSurface (snackbar action) | #D0BCFF | #6750A4 |
| secondary | Less prominent components, e.g. filter chips | #625B71 | #CCC2DC |
| onSecondary | | #FFFFFF | #332D41 |
| secondaryContainer | Tonal buttons; navigation bar active indicator | #E8DEF8 | #4A4458 |
| onSecondaryContainer | | #1D192B | #E8DEF8 |
| tertiary | Contrasting accents; small elements that need attention but not at once (the `Badge` component itself is error) | #7D5260 | #EFB8C8 |
| onTertiary | | #FFFFFF | #492532 |
| tertiaryContainer | An input or a selected element that needs an accent; the selected item of a menu | #FFD8E4 | #633B48 |
| onTertiaryContainer | | #31111D | #FFD8E4 |
| error / onError | Error states; stays red under dynamic colour | #B3261E / #FFFFFF | #F2B8B5 / #601410 |
| errorContainer / onErrorContainer | | #F9DEDC / #410E0B | #8C1D18 / #F9DEDC |
| background / onBackground | Screen background (same as surface in baseline) | #FEF7FF / #1D1B20 | #141218 / #E6E0E9 |
| surface / onSurface | Default surface and its text | #FEF7FF / #1D1B20 | #141218 / #E6E0E9 |
| surfaceVariant / onSurfaceVariant | Lower-emphasis surfaces; secondary text and icons | #E7E0EC / #49454F | #49454F / #CAC4D0 |
| surfaceDim | Dimmest surface in both themes; optional, e.g. the rail beside a bright conversation | #DED8E1 | #141218 |
| surfaceBright | Brightest surface in both themes; optional | #FEF7FF | #3B383E |
| surfaceContainerLowest | | #FFFFFF | #0F0D13 |
| surfaceContainerLow | Bottom sheet, Expressive menu and elevated card containers | #F7F2FA | #1D1B20 |
| surfaceContainer | Navigation bar and Expressive filled text field containers | #F3EDF7 | #211F26 |
| surfaceContainerHigh | Dialog and search bar containers | #ECE6F0 | #2B2930 |
| surfaceContainerHighest | Filled card containers; the baseline filled text field | #E6E0E9 | #36343B |
| surfaceTint | **Deprecated**; do not draw with it | primary | primary |
| inverseSurface / inverseOnSurface | Snackbar and plain tooltip containers | #322F35 / #F5EFF7 | #E6E0E9 / #322F35 |
| outline | Boundaries that must reach 3:1, e.g. the baseline outlined text field; not cards, not dividers | #79747E | #938F99 |
| outlineVariant | Dividers, card and Expressive text field borders; chip and button borders only if their content has 4.5:1 | #CAC4D0 | #49454F |
| scrim | Behind modals, at 32% | #000000 | #000000 |
| primaryFixed / primaryFixedDim | Same in light and dark | #EADDFF / #D0BCFF | same |
| onPrimaryFixed / onPrimaryFixedVariant | Text on a fixed fill / quieter text on it | #21005D / #4F378B | same |
| secondaryFixed / Dim, onSecondaryFixed / Variant | | #E8DEF8 / #CCC2DC, #1D192B / #4A4458 | same |
| tertiaryFixed / Dim, onTertiaryFixed / Variant | | #FFD8E4 / #EFB8C8, #31111D / #633B48 | same |

**Softer content on containers.** In light, Material gives four "on container" roles tone 30, and a mock-up draws them so:
onPrimaryContainer #4F378B, onSecondaryContainer #4A4458, onTertiaryContainer #633B48, onErrorContainer #8C1D18.
`expressiveLightColorScheme()` draws them too; `lightColorScheme()` still draws tone 10 (the table). Dark stays as in the
table.

Rules:
- One role, one job: primary for the main action, secondary for selected or dismissive elements, tertiary for small
  accents; the same role on every action and datum flattens the hierarchy.
- Surface for the body, surfaceContainer for navigation, at every breakpoint; overlapping regions take different surface
  roles. In wide windows the other surface-container roles build hierarchy and nested areas, always applied the same way.
  `…Container` roles are fills, never text. Fixed roles ignore dark theme: not where contrast matters.
- Schemes have three contrast levels (standard, medium, high); only intended pairs stay legible in all. Use roles, never
  palette tones or hex, in custom components. A role of your own is the last resort: give it a palette, a tone for light
  and for dark, its pair and its contrast.
- Quick contrast rule on tonal palettes: 40 tones apart give 3:1, 50 give 4.5:1. HSL lightness is not tone: do not judge
  contrast by it.
- Pair every colour with its "on" role; on-primary over primary, on-primary-container over primary-container; tertiary
  container on primary gives poor contrast.
- Emphasis comes from surface/on-surface-variant pairings and font weight; disabled states may use "on" colours with
  alpha. Disabled content uses opacity 0.38 (`StateLayerTokens.DisabledOpacity`).
- Generate schemes with the Material Theme Builder, which exports `Color.kt` and `Theme.kt`.

### Dynamic colour
- Colours derived from the user's wallpaper, on Android 12 and above.
- API: `dynamicLightColorScheme(context)` / `dynamicDarkColorScheme(context)`, guarded by `Build.VERSION.SDK_INT >= S`;
  S is API 31.
- Fallback: below Android 12, use a custom light or dark `ColorScheme` (the brand scheme).
- **Choosing.** Brand scheme: brand and uniformity come first, enterprise users who gain nothing from personal colour, or
  a migration that must not break the app; it gives up personal colour and the contrast the person controls. Dynamic:
  personalisation matters, colour follows wallpaper or content, or people should control contrast. A mix is valid: the
  person's own place (profile, account) follows their wallpaper and the rest keeps the brand.
- Dynamic colour is designed to meet contrast standards.
- Content-based colour (album art, photo), when the content leads the product or helps a feature: in a contained area, or
  a whole screen devoted to that content (a player), with its source image visible; at most two scheme sources per
  screen; never over error or success colours.
- Extra semantic colours (success, warning) come as four roles each (colour, on, container, on container); harmonise them
  towards primary, but never brand colours nor those that identify something exactly (transit lines, a code).
- A brand colour that comes back too light or too dark: switch colour match on or off in the Theme Builder and compare; it
  moves the tones towards the input and keeps contrast if roles stay in pairs.
- For a mock-up: design with the brand scheme and show it under at least one dynamic scheme, checked with red, yellow,
  green and blue seeds in light and dark; the brand colour does not survive dynamic colour unless the app opts out.

## Type scale
Baseline values from `TypeScaleTokens` (sizes in sp; letter spacing "tracking" in sp). Font: `FontFamily.SansSerif`
(Roboto on Android); the variable typeface is Roboto Flex.

| Style | Size | Line height | Weight | Tracking | Emphasized weight |
|---|---|---|---|---|---|
| displayLarge | 57 | 64 | 400 | -0.25 | 500 |
| displayMedium | 45 | 52 | 400 | 0 | 500 |
| displaySmall | 36 | 44 | 400 | 0 | 500 |
| headlineLarge | 32 | 40 | 400 | 0 | 500 |
| headlineMedium | 28 | 36 | 400 | 0 | 500 |
| headlineSmall | 24 | 32 | 400 | 0 | 500 |
| titleLarge | 22 | 28 | 400 | 0 | 500 |
| titleMedium | 16 | 24 | 500 | 0.15 | 700 |
| titleSmall | 14 | 20 | 500 | 0.1 | 700 |
| bodyLarge | 16 | 24 | 400 | 0.5 | 500 |
| bodyMedium | 14 | 20 | 400 | 0.25 | 500 |
| bodySmall | 12 | 16 | 400 | 0.4 | 500 |
| labelLarge | 14 | 20 | 500 | 0.1 | 700 |
| labelMedium | 12 | 16 | 500 | 0.5 | 700 |
| labelSmall | 11 | 16 | 500 | 0.5 | 700 |

- What each role is for: **display**, short text or numbers, best on large screens; **headline**, short high-emphasis text
  on small screens; **title**, short medium-emphasis text that divides secondary regions; **body**, long reading;
  **label**, text inside components and captions.
- Each of the 15 styles has an `…Emphasized` twin (`displayLargeEmphasized` … `labelSmallEmphasized`) with the same
  size, line height and tracking and a heavier weight (400→500, 500→700).
- titleLarge is weight 400, not Medium. Apps may use a reduced set of styles.
- From 1.5.0 `Typography` has overloads taking `defaultFontFamily`; before, `fontFamily` is set per style.
- Text scales with the user's font size (sp). From Android 14 the system scales fonts up to 200 %, non-linearly; design
  and test every screen at 200 % as well.
- Components use baseline styles by default; swap to the emphasized twin for badges, the primary button, extended FAB,
  selected list or menu items, unread items and headlines.
- Typeface: Roboto is the default for both "brand" (display, headline) and "plain" (body, label) slots. A brand font goes
  in the first; body and label need a readable one; keep the sizes. A heavy face may need wider tracking, one with long
  ascenders another line height: change both the baseline and the emphasized set. Fallback order with a variable font:
  Roboto Flex, Roboto, Noto Sans.
- Narrow widths suit navigation bar labels; no wide type in an app bar title, no light body text.
- Line height by script: Latin, Greek, Cyrillic, Hebrew as in the table; Arabic, Chinese, Japanese, Korean, Hindi, Thai,
  Vietnamese and most others ~7% taller; Burmese, Telugu ~30%; Nastaliq ~100%. Fixed-height components may not adapt:
  check them.
- Links in text are underlined, in primary (tertiary if quieter). Changing or tabular numbers use tabular figures.
- Editorial type (oversized, custom axes) is for one-off hero moments; one style per layout, never labels or plain
  information.
- Component type roles (examples): top app bar title `titleLarge`; button label `labelLarge`; list headline
  `bodyLarge`, supporting `bodyMedium`; dialog headline `headlineSmall`, body `bodyMedium`.

## Shape scale
`Shapes` (theme) and `ShapeDefaults` / `ShapeTokens`:

| Token | Corner radius | Notes |
|---|---|---|
| none | 0 | `RectangleShape` |
| extraSmall | 4dp | snackbar, plain tooltip, list items at rest; baseline menus and text fields |
| small | 8dp | groups inside a menu, chips while pressed (baseline chips); checkbox is 2dp of its own |
| medium | 12dp | cards, Expressive chips and text fields |
| large | 16dp | FAB 56, Expressive menus and list groups, scroll fields |
| largeIncreased | 20dp | new in Expressive set; medium FAB |
| extraLarge | 28dp | dialogs, date/time pickers, bottom sheet top corners |
| extraLargeIncreased | 32dp | new |
| extraExtraLarge | 48dp | new |
| full | fully rounded (`CircleShape` is 50%) | buttons (round), switches, FAB menu items |

- The five classic slots (`extraSmall` … `extraLarge`) are constructor parameters of `Shapes`; `largeIncreased`,
  `extraLargeIncreased` and `extraExtraLarge` are properties of the 1.5.0 class.
- The default extraLarge is 28dp, not 24dp.
- Nested corners: inner radius = outer radius − padding, never the same value. No large or full corners on dense cards.
- Grouped items (split button, menu, connected group) have asymmetric corners: large outside, small inside, from the same
  scale. To change a component's roundness, move it to another step of the scale, never a loose number. Cut corners need
  more padding, or they clip content.
- Emphasis can come from contrast: a square element among round ones, or the reverse, marks a state or draws the eye. Not
  everything has to be round. Text and figures stay still while a shape behind them moves or grows.
- Abstract shapes are for images, avatars and decoration, with a reason; not for text-heavy containers, and no shape
  carries a fixed meaning. Morph only for interaction, progress or a change of state.
- `MaterialShapes` (35 polygon shapes such as Cookie, Clover, Burst, Sunny, Pill) is **experimental** in 1.5.0.

## Elevation
`ElevationTokens`: Level0 0dp · Level1 1dp · Level2 3dp · Level3 6dp · Level4 8dp · Level5 12dp.
- A level is only an order in depth: it has no shadow or colour of its own. Separate surfaces by surface and
  surfaceContainer roles, which are not tied to levels; surface tint is deprecated. `Surface` still has
  `tonalElevation`: do not design with tonal overlays.
- Shadow only where colour is not enough: over a busy background, or to show a lifted, dragged or floating element. A FAB
  always keeps its shadow, except inside a rail. Few levels per screen; keep component defaults; a raised element may drop
  back when a higher one appears.
- Resting elements use levels 0–3; 4 and 5 are only for hover and drag. Hover raises one level.
- Typical levels: app bar 0 at rest, 2 when content scrolls under it (what is seen is the change to surfaceContainer);
  navigation bar 2 (baseline); FAB, dialog, search, date and time pickers, snackbar, floating toolbar 3; menu, rich
  tooltip 2; elevated card, chip and button 1; modal bottom and side sheet 1; dragged items 4 (filled and outlined cards
  3); navigation rail and a FAB in it, docked side sheet, filled card, full-screen dialog 0.

## State layers
`StateLayerTokens`: hover 0.08 · focus 0.10 · pressed 0.10 · dragged 0.16 · disabled 0.38. The state layer is the
content colour at that opacity laid over the container. 1.5.0 adds inset focus rings as an option to opacity layers,
through the new `material3-ripple` artifact and `LocalRippleThemeConfiguration`. Android 12+ draws the sparkle ripple.
- One layer at a time, 40dp inside a 48dp target. States belong to actionable parts, never to a whole app bar, sheet,
  dialog or navigation container. One hover, one focus and one press at a time per screen.
- Each state has two visual signs, not only a tint: layer and ring, layer and shape, layer and elevation.
- Keyboard focus adds a ring: 3dp thick, in secondary, 2dp outside the element (3dp inside where it would be clipped, as
  in text fields, where it is primary).
- A FAB, navigation items, tabs, sheets, dialogs, whole menus, badges and tooltips have no disabled state: hide them when
  unavailable, or explain inside the destination. What is disabled answers to nothing.
- Only cards, chips, list items and sliders are dragged; a button, a bar or a dialog is not.
- Selection: long press (or tapping the avatar) enters it, taps add items, long press and drag across items takes many at
  once (unless that gesture moves them); a toolbar action or unselecting the last one leaves it. It shows by a check, a
  checkbox, a change of surface or several; in navigation and tabs, one item only.
- With a pointer, checkboxes show always if selecting is the main task, otherwise on hover and on all rows after the first
  pick; Ctrl/Cmd+click adds one by one, Shift+click a range, click and drag a group, Ctrl/Cmd+A all.

## Icons
- One Material Symbols style and one weight per product; at 24dp never weight 100 (minimum 200). Fill 1 marks the selected
  item. Grade −25 for light icons on dark. Match weight and size to the adjacent text.
- Sizes 20, 24, 40, 48dp. 24dp keeps a 48dp target; 20dp with a 40dp target only for dense, pointer-first layouts. Below
  20dp, complex or key icons need a text label; navigation items always have one.
- Custom icon on the 24dp grid: 20dp live area, 2dp stroke (1.5dp in a complex one), 2dp outer corners, square inner
  corners and stroke ends in the outlined style, whole-number coordinates; keylines: square 18, circle 20, rectangles
  20×16. Front view, no perspective, nothing outside the 24dp.

## Spacing
`MeasurementTokens` define a spacing scale used inside components (paddings, gaps): Space0 0 · Space25 2 · Space50 4 ·
Space75 6 · Space100 8 · Space125 10 · Space150 12 · Space175 14 · Space200 16 · Space250 20 · Space300 24 · Space400 32
· Space450 36 · Space500 40 · Space600 48 · Space700 56 · Space800 64 · Space900 72 (dp).
- **Screen margins**: compact 16dp; medium and wider 24dp. Gap between panes: 24dp. They may differ on purpose on one
  screen: a photo grid edge to edge, the search field and text further in.
- Padding and gaps first; margins only for space beyond the parent's padding, or in page layout.
- Column grid for alignment: 4 columns in compact, 8 on an unfolded foldable (4 per pane), more as it widens.
- **Panes**: compact 1; medium 1 (2, at 50% each, only for light content such as settings); expanded and wider 2;
  extra-large may have 3, never more. A fixed pane is 360dp in expanded, 412dp in large and wider; at least one pane is
  flexible.
- Lines of text stay between 40 and 60 characters: widen the margins, not the line.
- On tablets and unfolded foldables keep essential actions out of the top quarter and off the very bottom edge.
- Align a screen to few vertical lines (margin, title, content); a picture may break them, controls may not. Space groups
  first; add outlines or cards only when space is not enough: a frame also says "this can be touched", so do not frame
  what is only read.
- Equal gaps between equals, and the same leading size in every row of a kind: a different space means another group.
- In large windows show more content at once (panes, columns, revealed text) with components at their normal size.
  Shrinking components is only by the person's choice, for comparing a lot of data: steps of 4dp of height (0, −1, −2,
  −3), same text size, content centred; never in dialogs, menus or snackbars; targets, and the control that changes it,
  stay at 48dp.
- At 200% text, spacing and padding stay the same. A missing step follows the multiplier: space225 = 18dp.
- Components on an 8dp grid, type and icons on 4dp; list item side space 16dp.

### Canonical layouts
- **List-detail**: selected row only when two panes show; back arrow in the detail only when one does. Nothing selected:
  the detail pane shows an empty state. Collapsing with an item selected normally keeps the detail; with several selected,
  the list with its selection. Two panes even at extra-large.
- **Supporting pane** (content that means nothing without the main one): below the main pane in compact (or a bottom
  sheet) and medium; beside it, fixed at 360dp, in expanded. Main pane about two thirds.
- **Feed**: full-width stacked cards in compact; more columns from medium; size and position show importance.

### Large and desktop windows
- One pane only: cap its width and centre it. Buttons and text fields keep their width; never fill the pane.
- Rail instead of bar from medium (with two panes at medium, the bar stays); consider it expanded by default at
  extra-large.
- Replace bottom sheets: right-click menu for long-press or overflow actions, side sheet without scrim for tools, dialog
  for decisions. A sheet that stays must be detached from the bottom edge.
- At every size, phones included, a drag, pinch, pull or hover action also has a visible single-click control (+/−,
  refresh, overflow).
- Dragged items turn translucent and valid targets are outlined; over an invalid one the pointer shows "not allowed" and
  the item goes back or fades out. With a pointer, dragging starts at once, with no long press.

### Emphasis
- One main task per screen: its action is the largest element, in primary, low enough to reach and with space around it.
  Settings are grouped and quieter; a result or statistics screen uses fewer expressive tactics than the hero.
- Options before a main action go as one group of list rows above it, not each with its own style.
- Hero moment (a session, a call, playing): hide the navigation bar, let one shape dominate, and leave pause and stop
  below, quieter and apart.
- Several figures: containers of the same shape and size, aligned, never overlapping, smaller only by importance.

## Motion
### Motion scheme (springs)
`MotionScheme` gives six specs: `defaultSpatialSpec`, `fastSpatialSpec`, `slowSpatialSpec` for anything that changes
shape or bounds, and `defaultEffectsSpec`, `fastEffectsSpec`, `slowEffectsSpec` for colour and alpha, which must not
overshoot. Two built-in schemes:

| Spec | Standard: damping / stiffness | Expressive: damping / stiffness |
|---|---|---|
| fastSpatial | 0.9 / 1400 | 0.6 / 800 |
| defaultSpatial | 0.9 / 700 | 0.8 / 380 |
| slowSpatial | 0.9 / 300 | 0.8 / 200 |
| fastEffects | 1.0 / 3800 | 1.0 / 3800 |
| defaultEffects | 1.0 / 1600 | 1.0 / 1600 |
| slowEffects | 1.0 / 800 | 1.0 / 800 |

- Standard is for utilitarian elements and interactions that repeat; expressive for prominent elements and hero moments.
- Expressive spatial springs overshoot (damping < 1): shapes bounce slightly; effects never bounce in either scheme.
- Expressive for most products, standard for utilitarian ones; one scheme, swapped only for selected elements. Fast for
  small components, default for partial-screen (sheet, rail), slow for full screen. A product may define its own
  `MotionScheme` if neither fits.
- Hand off the token's name, not its numbers: the values differ by device. With a pointer, small parts may move faster; a
  large one crossing the window goes slower or simpler. What is dragged follows the finger as it moves.
- **CSS equivalents for an HTML mock-up** (cubic-bezier, ms):

| Spec | Expressive | Standard |
|---|---|---|
| fastSpatial | 0.42,1.67,0.21,0.90 · 350 | 0.27,1.06,0.18,1 · 350 |
| defaultSpatial | 0.38,1.21,0.22,1 · 500 | 0.27,1.06,0.18,1 · 500 |
| slowSpatial | 0.39,1.29,0.35,0.98 · 650 | 0.27,1.06,0.18,1 · 750 |
| fast / default / slow effects | 0.31,0.94,0.34,1 · 150 / 0.34,0.80,0.34,1 · 200 / 0.34,0.88,0.34,1 · 300 | same |

- `LocalMotionScheme` is deprecated in 1.5.0; read `MaterialTheme.motionScheme`. Bottom sheets now
  follow the theme's motion scheme while dragging. Chips' pressed-shape morph and the contained search
  bar use `FastSpatial`.

### Duration and easing tokens (`MotionTokens`, still shipped)
- Legacy: Material no longer maintains this system and keeps it only for transitions.
- Durations (ms): Short1 50 · Short2 100 · Short3 150 · Short4 200 · Medium1 250 · Medium2 300 · Medium3 350 ·
  Medium4 400 · Long1 450 · Long2 500 · Long3 550 · Long4 600 · ExtraLong1 700 · ExtraLong2 800 · ExtraLong3 900 ·
  ExtraLong4 1000.
- Easing (cubic-bezier): Emphasized 0.2,0,0,1 · EmphasizedAccelerate 0.3,0,0.8,0.15 · EmphasizedDecelerate
  0.05,0.7,0.1,1 · Standard 0.2,0,0,1 · StandardAccelerate 0.3,0,1,1 · StandardDecelerate 0,0,0,1 · Legacy 0.4,0,0.2,1 ·
  LegacyAccelerate 0.4,0,1,1 · LegacyDecelerate 0,0,0.2,1 · Linear 0,0,1,1. Emphasized is really a two-part path with no
  single cubic-bezier; the value here is its Standard fallback.
- Pairs: stays on screen Emphasized 500 ms; enters EmphasizedDecelerate 400; leaves for good EmphasizedAccelerate 200;
  leaves but can come back (a collapsed side panel) Emphasized; small utility changes Standard 300 / 250 in / 200 out.
  Exits are shorter than entrances.
- By area: 50–200 ms small controls, 250–400 part of the screen, 450–600 large; 700–1000 only ambient motion nobody
  triggered.
- Components in 1.5.0 take their motion from the motion scheme (springs); durations and easings remain for custom
  transitions that need a fixed time.
- Which Compose API for which motion: show/hide `AnimatedVisibility`; size change `animateContentSize()`; swap content
  `AnimatedContent`; one property `animate*AsState`; several values `Transition`; continuous `InfiniteTransition`;
  shared content between screens `sharedElement` / `sharedBounds`.
- Navigation Compose 2.8.0+ cross-fades between screens by itself on the back swipe; `popEnterTransition` /
  `popExitTransition` replace it.

### Transition patterns
| Move | Pattern | Not for |
|---|---|---|
| Card, image, FAB or search box opens into its detail | Container transform; hero moments, shallow hierarchy | deep or frequent navigation |
| One level down or up | Platform forward/backward: slide with fade | peers, hero moments |
| Between tabs, carousel or gallery items | Lateral: slide together, no fade | hierarchy, top-level destinations |
| Between navigation bar or rail destinations | Top level: quick fade out, then in | — |
| Menu, snackbar, dialog, sheet, bar | Enter/exit: expands along one axis away from the nearest edge, no uniform scale; a sheet never fades; a docked side sheet narrows the content instead of covering it | changing screen |
| Loading | Skeleton with a subtle pulse from top left to bottom right, content fades in without moving | — |

One direction per transition; no bouncy springs or decorative effects in everyday ones. Clean fades: the old content fades
out completely before the new one fades in; if they must cross, briefly and in the fastest part of the move. No jump cuts
between screens.

## Touch target
- `Modifier.minimumInteractiveComponentSize()` reserves at least 48dp × 48dp around interactive elements smaller than
  that; M3 components apply it (e.g. checkbox 18dp box in a 40dp state layer, still 48dp to touch). It is configurable
  through `LocalMinimumInteractiveComponentSize`.
- Do not place touch targets under the gesture-navigation insets.

## What Material 3 Expressive changes against the baseline
- **Theme**: `MaterialExpressiveTheme` swaps the motion scheme to expressive (bouncier spatial springs) and the light
  colour scheme to `expressiveLightColorScheme()`.
- **Colour**: `expressiveLightColorScheme()` equals `lightColorScheme()` except four roles moved from tone 10 to tone
  30: onPrimaryContainer #4F378B, onSecondaryContainer #4A4458, onTertiaryContainer #633B48, onErrorContainer #8C1D18
  (softer content on containers). There is no expressive dark function; dark uses `darkColorScheme`.
- **Type and shape**: the expressive theme still uses default `Typography()` and `Shapes()`. Expressive adds emphasized
  type styles and three larger shape steps (20, 32, 48dp) to the classes, available in either theme.
- **Components** (available under either theme; Expressive is a set of new components and options, not a switch):
  five button sizes (32/40/56/96/136dp) with round or square shapes that morph when pressed or selected; toggle
  buttons; button groups; split button; icon button sizes and widths; medium and large FABs and the FAB menu; flexible
  top app bars; short navigation bar and wide navigation rail; floating and docked toolbars; wavy progress and the
  loading indicator; expressive list items, menus, chips and text fields. They are stable only
  from Material3 1.5.0 (1.4 needed `@ExperimentalMaterial3ExpressiveApi`); `LoadingIndicator`, `MaterialShapes` and
  `AppBarWithSearch` stay experimental in 1.5.0. Details are in android-components.md and
  android-structures.md.
- M3 Expressive extends Material 3, it does not replace it, and goes with Android 16's visual style.

- **Expressive vs Standard guidance & intensity budget (Compose M3 1.5.0):**
  - *Intensity budget (`quiet` / `clear` / `expressive`):* **quiet** for surfaces, body text and routine rows; **clear**
    for navigation, selection and secondary actions; **expressive** for at most one element per screen, and one or two
    hero moments in the whole product, where it matters emotionally and is central to it. The aim is that the key action
    is found sooner, not decoration. Prefer Standard M3 for dense admin, settings, finance or repeated-work flows.
  - *Scoping & dark-mode gotcha:* `MaterialExpressiveTheme` applies `MotionScheme.expressive()` to the entire subtree
    (scope `MotionScheme.standard()` on dense utilitarian regions), and passing `colorScheme = null` defaults to light
    even in dark mode — always pass the resolved light/dark/dynamic `ColorScheme`.
  - *Solid semantic surfaces (not glass) & containment:* Material 3 uses solid semantic `surface` / `surfaceContainer*`
    layers, never Liquid Glass or frosted-blur shells (keep any translucency strictly on media overlays with an opaque
    contrast fallback). Never hardcode `Color.White`/`Color.Black`; put custom brand/status pairs in an
    `ExtendedColorScheme` via `CompositionLocalProvider`. Cap authored containers at ~1 per 3 content units (max 2
    levels deep, zero cards-in-cards); use `outline` for functional control boundaries (`≥ 3 : 1`) and `outlineVariant`
    for decorative separation only.
  - *Icons:* `material-icons-extended` is no longer recommended or updated — use **Material Symbols** exported as Vector
    Drawables (`Rounded` for expressive consumer UI and `Outlined` for crisp utility, this skill's choice; `Sharp`,
    straight corners, for brands that round shapes do not suit; never mix styles) with variable axes `FILL` (`0→1`),
    `wght` (`100–700`; `300–500` is the working range), `GRAD` (`-25` in dark mode) and `opsz` (`20/24/40/48`). See
    [iconography.md](iconography.md).
  - *Motion & loading:* **Expressive** springs (noticeable overshoot) for hero moments, primary CTAs and onboarding;
    **Standard** springs (minimal bounce) for utilitarian/dense flows. For async loading (`< 200 ms` immediate feedback;
    `200 ms–5 s` unpredictable = local indeterminate or M3E `LoadingIndicator`; measurable long work = determinate
    `Linear`/`CircularProgressIndicator`), keep stale data visible during refresh.
  - *Typography & Shape:* **Emphasized** styles (one weight step heavier, identical metrics so no reflow) for hero
    sections, callouts and active states; **Baseline** styles for standard reading, unselected list rows, settings and
    forms. **Expressive** shapes and morphing for state changes; **Standard** restrained containers for dense data
    cards/tables.
- **Window width breakpoints (Compose's window size classes):** Compact
  `< 600dp` (single pane, bottom bar, 16dp horizontal margins), Medium `600–839dp` (one pane with a collapsed rail, or two
  light panes with the bar; 24dp margins), Expanded `840–1199dp` (two panes, rail; also most phones in landscape), Large
  `1200–1599dp` (two panes, rail collapsed or expanded by amount of content), Extra-large `1600dp+` (expanded rail, up to
  3 panes). Check with `isWidthAtLeastBreakpoint(...)` /
  `isHeightAtLeastBreakpoint(...)`.

## Not certain: say so when a design depends on it

- Default `Typography` under Expressive: there are no expressive type defaults yet; Roboto stays the default.
- Use `expressiveLightColorScheme()` and `MaterialExpressiveTheme`: those are the names that exist in 1.5.0.
