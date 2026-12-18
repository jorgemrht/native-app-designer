# Android foundations: Material 3 and Material 3 Expressive in Compose

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-12-01 by a second reader and corrected at the sources.

**Versions this file describes.** Compose Material3 **1.5.0** stable, released 2026-11-18 (1.6.0-alpha01 the same
day; no RC or beta open) `[API · m3rel]`. Material3 Adaptive **1.3.0** stable, released 2026-08-12 (1.4.0-alpha03,
2026-10-07) `[API · adrel]`. Token files: androidx `compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens`
at commit `76990c62ac531d3642e624e35eeadfe2298505b7` (2026-11-24, "Update Material 3 tokens to v41.1.19"): 123 files
carry `// VERSION: 41.1.19`; `ColorLightTokens`, `ColorDarkTokens`, `BottomAppBarTokens`, `NavigationDrawerTokens`,
`TimeInputTokens` carry `v0_210`; `DateInputModalTokens` `v0_161`; `StandardMenuTokens`, `SegmentedMenuTokens`,
`VibrantMenuTokens` `24.1.2` `[API · tokens]`. That commit states "There are no visual changes in this CL"; every
dp/sp/float value matches the files at `ac364f3c7f5` (2026-11-18, the 1.5.0 release day) `[Inferred · tokens,
tokens150]`. The 1.5.0 artifact is built from a release branch that is not on GitHub, so
main on release day is the closest readable source `[Inferred]`.

## Contents
- Theme entry points: `MaterialTheme` and `MaterialExpressiveTheme`
- Colour roles, baseline light and dark values, dynamic colour
- Type scale and emphasized styles
- Shape scale
- Elevation levels
- State layers
- Spacing (measurement tokens)
- Motion: motion schemes, springs, durations, easing
- Touch target
- What Material 3 Expressive changes against the baseline
- Not found or unchecked

## Sources
| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| m3rel | Compose Material3 releases | https://developer.android.com/jetpack/androidx/releases/compose-material3 | 1.5.0, 2026-11-18 | 2026-11-30 |
| adrel | Compose Material3 Adaptive releases | https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive | 1.3.0, 2026-08-12 | 2026-11-30 |
| tokens | androidx token files | github.com/androidx/androidx/tree/76990c62ac/compose/material3/material3/src/commonMain/kotlin/androidx/compose/material3/tokens | 41.1.19 (mostly) | 2026-11-30 |
| tokens150 | same folder, release day | same path at `ac364f3c7f575c0e10f089b254a8eedb5b7d705a` | mixed versions | 2026-11-30 |
| api150 | Material3 API signature file | androidx `compose/material3/material3/api/1.5.0-beta01.txt` | frozen API of 1.5.0 | 2026-11-30 |
| src | `MaterialTheme.kt`, `ColorScheme.kt`, `Shapes.kt`, `Typography.kt`, `MotionScheme.kt`, `InteractiveComponentSize.kt` | androidx `compose/material3/material3/src/commonMain/.../material3/` at `ac364f3c7f5` | — | 2026-11-30 |
| theming | Material Design 3 in Compose | https://developer.android.com/develop/ui/compose/designsystems/material3 | no date shown | 2026-11-30 |
| anim | Animations in Compose | https://developer.android.com/develop/ui/compose/animation/introduction | no date shown | 2026-11-30 |
| layout | Layout basics (design guide) | https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-basics | no date shown | 2026-11-30 |
| sysbars | System bars (design guide) | https://developer.android.com/design/ui/mobile/guides/foundations/system-bars | no date shown | 2026-11-30 |
| dg-ios | Translate iOS designs to Android (design guide) | https://developer.android.com/design/ui/mobile/guides/foundations/translate-designs | no date shown | 2026-12-01 |
| a14 | Android 14 features: non-linear font scaling to 200% | https://developer.android.com/about/versions/14/features | Android 14 | 2026-12-01 |
| pbcompose | Add predictive back animations (Compose) | https://developer.android.com/develop/ui/compose/system/predictive-back-setup | no date shown | 2026-12-01 |
| ref | Kotlin API reference | https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary | current reference | 2026-12-01 |

## Theme entry points
- `MaterialTheme(colorScheme, motionScheme, shapes, typography)` is the theme; every M3 component reads its colours,
  shapes, type and motion from it. A design changes the look of all components by changing these four values, never
  by restyling components one by one `[API · src]`.
- `MaterialExpressiveTheme(colorScheme?, motionScheme?, shapes?, typography?)` is stable in 1.5.0. When nested
  outside another expressive theme and given nulls, it uses `expressiveLightColorScheme()`, `MotionScheme.expressive()`,
  `Shapes()` and `Typography()` `[API · api150, src]`.
- The plain `MaterialTheme` defaults to `MotionScheme.standard()` `[API · src]`.
- Some M3 APIs are experimental and need `ExperimentalMaterial3Api` opt-in `[API · theming]`; Expressive-only
  experimental APIs use `ExperimentalMaterial3ExpressiveApi` `[API · api150]`.

## Colour roles
The colour scheme is built from five key colours, each with a tonal palette of 13 tones; light and dark schemes come
from `lightColorScheme()` and `darkColorScheme()` `[API · theming]`. Every role in `ColorScheme` (1.5.0), with what it
is for and the baseline value from `ColorLightTokens` / `ColorDarkTokens` (palette tone in brackets) `[API · tokens]`:

| Role | Used for | Light | Dark |
|---|---|---|---|
| primary | Main components such as prominent buttons, active states, the tint of elevated surfaces `[Guideline · theming]` | #6750A4 (P40) | #D0BCFF (P80) |
| onPrimary | Text/icons on primary | #FFFFFF | #381E72 |
| primaryContainer | Tonal fill for prominent elements: default FAB container `[API · tokens]` | #EADDFF (P90) | #4F378B (P30) |
| onPrimaryContainer | Content on primaryContainer | #21005D | #EADDFF |
| inversePrimary | Primary-coloured action on inverseSurface (snackbar action) `[Inferred]` | #D0BCFF | #6750A4 |
| secondary | Less prominent components, e.g. filter chips `[Guideline · theming]` | #625B71 | #CCC2DC |
| onSecondary | | #FFFFFF | #332D41 |
| secondaryContainer | Tonal buttons; navigation bar active indicator `[API · tokens]` | #E8DEF8 | #4A4458 |
| onSecondaryContainer | | #1D192B | #E8DEF8 |
| tertiary | Contrasting accents that balance primary and secondary `[Guideline · theming]` | #7D5260 | #EFB8C8 |
| onTertiary | | #FFFFFF | #492532 |
| tertiaryContainer | | #FFD8E4 | #633B48 |
| onTertiaryContainer | | #31111D | #FFD8E4 |
| error / onError | Error states | #B3261E / #FFFFFF | #F2B8B5 / #601410 |
| errorContainer / onErrorContainer | | #F9DEDC / #410E0B | #8C1D18 / #F9DEDC |
| background / onBackground | Screen background (same as surface in baseline) | #FEF7FF / #1D1B20 | #141218 / #E6E0E9 |
| surface / onSurface | Default surface and its text | #FEF7FF / #1D1B20 | #141218 / #E6E0E9 |
| surfaceVariant / onSurfaceVariant | Lower-emphasis surfaces; secondary text and icons | #E7E0EC / #49454F | #49454F / #CAC4D0 |
| surfaceDim | Dimmest surface | #DED8E1 | #141218 |
| surfaceBright | Brightest surface | #FEF7FF | #3B383E |
| surfaceContainerLowest | | #FFFFFF | #0F0D13 |
| surfaceContainerLow | Modal drawer and bottom sheet containers `[API · tokens]` | #F7F2FA | #1D1B20 |
| surfaceContainer | Navigation bar and menu containers `[API · tokens]` | #F3EDF7 | #211F26 |
| surfaceContainerHigh | Dialog container `[API · tokens]` | #ECE6F0 | #2B2930 |
| surfaceContainerHighest | Filled text field and filled card containers `[API · tokens]` | #E6E0E9 | #36343B |
| surfaceTint | Tint of tonal elevation; equals primary | primary | primary |
| inverseSurface / inverseOnSurface | Snackbar and plain tooltip containers `[API · tokens]` | #322F35 / #F5EFF7 | #E6E0E9 / #322F35 |
| outline | Borders of outlined components | #79747E | #938F99 |
| outlineVariant | Dividers, decorative borders | #CAC4D0 | #49454F |
| scrim | Behind modals | #000000 | #000000 |
| primaryFixed / primaryFixedDim | Same in light and dark | #EADDFF / #D0BCFF | same |
| onPrimaryFixed / onPrimaryFixedVariant | | #21005D / #4F378B | same |
| secondaryFixed / Dim, onSecondaryFixed / Variant | | #E8DEF8 / #CCC2DC, #1D192B / #4A4458 | same |
| tertiaryFixed / Dim, onTertiaryFixed / Variant | | #FFD8E4 / #EFB8C8, #31111D / #633B48 | same |

Rules:
- Pair every colour with its "on" role; the guide names on-primary over primary and on-primary-container over
  primary-container, and warns that tertiary container on primary gives poor contrast `[Guideline · theming]`.
- Emphasis comes from surface/on-surface-variant pairings and font weight; disabled states may use "on" colours with
  alpha `[Guideline · theming]`. Disabled content uses opacity 0.38 (`StateLayerTokens.DisabledOpacity`) `[API · tokens]`.
- The guide recommends generating schemes with the Material Theme Builder, which exports `Color.kt` and `Theme.kt`
  `[Guideline · theming]`.

### Dynamic colour
- Colours derived from the user's wallpaper, "available on Android 12 and above" `[API · theming]`.
- API: `dynamicLightColorScheme(context)` / `dynamicDarkColorScheme(context)`, guarded by `Build.VERSION.SDK_INT >= S`
  `[API · theming, api150]`; S is API 31 `[Inferred]` (the page names no level).
- Fallback: below Android 12, use a custom light or dark `ColorScheme` (the brand scheme) `[Guideline · theming]`.
- Dynamic colour is designed to meet contrast standards `[Guideline · theming]`.
- For a mock-up: design with the brand scheme and show it under at least one dynamic scheme; the brand colour does not
  survive dynamic colour unless the app opts out `[Inferred]`.

## Type scale
Baseline values from `TypeScaleTokens` (sizes in sp; letter spacing "tracking" in sp). Font: `FontFamily.SansSerif`
(Roboto on Android); the variable typeface token names "Roboto Flex" `[API · tokens]`.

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

- Each of the 15 styles has an `…Emphasized` twin (`displayLargeEmphasized` … `labelSmallEmphasized`) with the same
  size, line height and tracking and a heavier weight (400→500, 500→700) `[API · tokens, src]`.
- The guide's table matches these sizes/line heights `[API · theming]`; it labels titleLarge "Roboto Medium" where
  the token weight is 400; follow the tokens `[API · tokens]`. Apps may use a reduced set of styles
  `[Guideline · theming]`.
- The guide says the M3 `Typography` class has no `defaultFontFamily` and that `fontFamily` is set per style
  `[API · theming]`; the 1.5.0 release notes add `Typography` overloads taking `defaultFontFamily` `[API · m3rel]`. The
  release notes are newer; treat the guide as stale on this point `[Inferred]`.
- Text scales with the user's font size (sp). From Android 14 the system scales fonts up to 200 %, non-linearly, and
  the page asks for UI testing "with the maximum font size enabled (200%)" `[API · a14]`; design every screen at
  200 % as well `[Inferred]`.
- Component type roles (examples): top app bar title `titleLarge`; button label `labelLarge`; list headline
  `bodyLarge`, supporting `bodyMedium`; dialog headline `headlineSmall`, body `bodyMedium` `[API · tokens]`.

## Shape scale
`Shapes` (theme) and `ShapeDefaults` / `ShapeTokens` `[API · src, tokens]`:

| Token | Corner radius | Notes |
|---|---|---|
| none | 0 | `RectangleShape` |
| extraSmall | 4dp | menus, snackbar, tooltips, outlined text field |
| small | 8dp | chips (baseline), checkbox is 2dp of its own |
| medium | 12dp | cards |
| large | 16dp | FAB 56, navigation drawer end corners |
| largeIncreased | 20dp | new in Expressive set; medium FAB |
| extraLarge | 28dp | dialogs, date/time pickers, bottom sheet top corners |
| extraLargeIncreased | 32dp | new |
| extraExtraLarge | 48dp | new |
| full | 50% | `CircleShape`: buttons (round), switches, FAB menu items |

- The five classic slots (`extraSmall` … `extraLarge`) are constructor parameters of `Shapes`; `largeIncreased`,
  `extraLargeIncreased` and `extraExtraLarge` are properties of the 1.5.0 class `[API · src]`.
- The theming guide's sample overrides the scale as 4/8/12/16/24dp and does not call them defaults; the default
  extraLarge is 28dp `[API · theming, tokens]`.
- `MaterialShapes` (35 polygon shapes such as Cookie, Clover, Burst, Sunny, Pill) is **experimental** in 1.5.0
  `[API · m3rel, api150]`.

## Elevation
`ElevationTokens` `[API · tokens]`: Level0 0dp · Level1 1dp · Level2 3dp · Level3 6dp · Level4 8dp · Level5 12dp.
- M3 shows elevation "mainly using tonal color overlays" (surfaceTint = primary), plus shadows; `Surface` has both
  `tonalElevation` and `shadowElevation` `[API · theming]`.
- Typical levels: app bar 0 at rest, 2 when content scrolls under it; navigation bar 2 (baseline); FAB 3; dialog 3;
  menu 2; card elevated 1; modal drawer 1; bottom sheet 1; dragged items 4 `[API · tokens]`.
- In the 1.5.0 colour model the surfaceContainer roles express levels by colour; prefer them to tonal overlays for new
  designs `[Inferred]`.

## State layers
`StateLayerTokens` (1.5.0 at `tokens150`, `StateTokens` then): hover 0.08 · focus 0.10 · pressed 0.10 · dragged 0.16 ·
disabled 0.38 `[API · tokens, tokens150]`. The state layer is the content colour at that opacity laid over the
container. 1.5.0 adds inset focus rings as an option to opacity layers, through the new `material3-ripple` artifact
and `LocalRippleThemeConfiguration` `[API · m3rel]`. Android 12+ draws the sparkle ripple `[API · theming]`.

## Spacing
`MeasurementTokens` define a spacing scale used inside components (paddings, gaps) `[API · tokens]`:
Space0 0 · Space25 2 · Space50 4 · Space75 6 · Space100 8 · Space125 10 · Space150 12 · Space175 14 · Space200 16 ·
Space250 20 · Space300 24 · Space400 32 · Space450 36 · Space500 40 · Space600 48 · Space700 56 · Space800 64 ·
Space900 72 (dp).
- No token sets screen margins or a column grid; the layout basics guide gives no numbers, only consistent alignment
  and spacing, safe areas and reachable navigation `[Guideline · layout]`. The iOS-translation guide calls 16dp "a
  good standard on small screens" for margins, on an 8dp grid for components and 4dp for type and icons
  `[Guideline · dg-ios]`; list item leading/trailing space is 16dp too `[API · tokens]`.

## Motion
### Motion scheme (springs)
`MotionScheme` gives six specs: `defaultSpatialSpec`, `fastSpatialSpec`, `slowSpatialSpec` for anything that changes
shape or bounds, and `defaultEffectsSpec`, `fastEffectsSpec`, `slowEffectsSpec` for colour and alpha, which must not
overshoot `[API · src]`. Two built-in schemes `[API · src, tokens]`:

| Spec | Standard: damping / stiffness | Expressive: damping / stiffness |
|---|---|---|
| fastSpatial | 0.9 / 1400 | 0.6 / 800 |
| defaultSpatial | 0.9 / 700 | 0.8 / 380 |
| slowSpatial | 0.9 / 300 | 0.8 / 200 |
| fastEffects | 1.0 / 3800 | 1.0 / 3800 |
| defaultEffects | 1.0 / 1600 | 1.0 / 1600 |
| slowEffects | 1.0 / 800 | 1.0 / 800 |

- Standard is "for utilitarian UI elements and recurring interactions"; expressive is "Material's recommended motion
  scheme for prominent UI elements and hero interactions" `[API · src]`.
- Expressive spatial springs overshoot (damping < 1): shapes bounce slightly; effects never bounce in either scheme
  `[Inferred · tokens]`.
- `LocalMotionScheme` is deprecated in 1.5.0; read `MaterialTheme.motionScheme` `[API · m3rel]`. Bottom sheets now
  follow the theme's motion scheme while dragging `[API · m3rel]`. Chips' pressed-shape morph and the contained search
  bar use `FastSpatial` `[API · tokens]`.

### Duration and easing tokens (`MotionTokens`, still shipped)
- Durations (ms): Short1 50 · Short2 100 · Short3 150 · Short4 200 · Medium1 250 · Medium2 300 · Medium3 350 ·
  Medium4 400 · Long1 450 · Long2 500 · Long3 550 · Long4 600 · ExtraLong1 700 · ExtraLong2 800 · ExtraLong3 900 ·
  ExtraLong4 1000 `[API · tokens]`.
- Easing (cubic-bezier): Emphasized 0.2,0,0,1 · EmphasizedAccelerate 0.3,0,0.8,0.15 · EmphasizedDecelerate
  0.05,0.7,0.1,1 · Standard 0.2,0,0,1 · StandardAccelerate 0.3,0,1,1 · StandardDecelerate 0,0,0,1 · Legacy 0.4,0,0.2,1 ·
  LegacyAccelerate 0.4,0,1,1 · LegacyDecelerate 0,0,0.2,1 · Linear 0,0,1,1 `[API · tokens]`.
- Components in 1.5.0 take their motion from the motion scheme (springs); durations and easings remain for custom
  transitions that need a fixed time `[Inferred · src]`.
- Which Compose API for which motion: show/hide `AnimatedVisibility`; size change `animateContentSize()`; swap content
  `AnimatedContent`; one property `animate*AsState`; several values `Transition`; continuous `InfiniteTransition`;
  shared content between screens `sharedElement` / `sharedBounds` `[API · anim]`. The animation index gives no motion
  values or scheme guidance `[API · anim]`.
- Navigation Compose 2.8.0+ "automatically cross-fades between screens when the user swipes back"; `popEnterTransition`
  / `popExitTransition` replace it `[API · pbcompose]`.

## Touch target
- `Modifier.minimumInteractiveComponentSize()` reserves at least 48dp × 48dp around interactive elements smaller than
  that; M3 components apply it (e.g. checkbox 18dp box in a 40dp state layer, still 48dp to touch)
  `[API · src, tokens]`. It is configurable through `LocalMinimumInteractiveComponentSize` `[API · src]`.
- Do not place touch targets under the gesture-navigation insets `[Guideline · sysbars]`.

## What Material 3 Expressive changes against the baseline
- **Theme**: `MaterialExpressiveTheme` swaps the motion scheme to expressive (bouncier spatial springs) and the light
  colour scheme to `expressiveLightColorScheme()` `[API · src]`.
- **Colour**: `expressiveLightColorScheme()` equals `lightColorScheme()` except four roles moved from tone 10 to tone
  30: onPrimaryContainer #4F378B, onSecondaryContainer #4A4458, onTertiaryContainer #633B48, onErrorContainer #8C1D18
  (softer content on containers). There is no expressive dark function; dark uses `darkColorScheme` `[API · src]`.
- **Type and shape**: the expressive theme still uses default `Typography()` and `Shapes()`; the source carries a TODO to
  add expressive typography defaults `[API · src]`. Expressive adds emphasized type styles and three larger shape
  steps (20, 32, 48dp) to the classes, available in either theme `[API · src]`.
- **Components** (available under either theme; Expressive is a set of new components and options, not a switch):
  five button sizes (32/40/56/96/136dp) with round or square shapes that morph when pressed or selected; toggle
  buttons; button groups; split button; icon button sizes and widths; medium and large FABs and the FAB menu; flexible
  top app bars; short navigation bar and wide navigation rail; floating and docked toolbars; wavy progress and the
  loading indicator; expressive list items, menus, chips and text fields `[API · m3rel, api150]`. They are stable only
  from Material3 1.5.0 (1.4 needed `@ExperimentalMaterial3ExpressiveApi`); `LoadingIndicator`, `MaterialShapes` and
  `AppBarWithSearch` stay experimental in 1.5.0 `[API · m3rel]`. Details are in android-components.md and
  android-structures.md.
- The theming guide calls M3 Expressive "an expansion of Material Design 3" and says it complements Android 16's visual
  style `[Guideline · theming]`.

- **Expressive vs Standard guidance & intensity budget (Compose M3 1.5.0, verified 2026-12-16):**
  - *Intensity budget (`quiet` / `clear` / `expressive`):* **quiet** for surfaces, body text and routine rows; **clear** for navigation, selection and secondary actions; **expressive** for at most one primary CTA, hero transition or brand moment. Prefer Standard M3 for dense admin, settings, finance or repeated-work flows.
  - *Scoping & dark-mode gotcha:* `MaterialExpressiveTheme` applies `MotionScheme.expressive()` to the entire subtree (scope `MotionScheme.standard()` on dense utilitarian regions), and passing `colorScheme = null` defaults to light even in dark mode — always pass the resolved light/dark/dynamic `ColorScheme`.
  - *Solid semantic surfaces (not glass) & containment:* Material 3 uses solid semantic `surface` / `surfaceContainer*` layers, never Liquid Glass or frosted-blur shells (keep any translucency strictly on media overlays with an opaque contrast fallback). Never hardcode `Color.White`/`Color.Black`; put custom brand/status pairs in an `ExtendedColorScheme` via `CompositionLocalProvider`. Cap authored containers at ~1 per 3 content units (max 2 levels deep, zero cards-in-cards); use `outline` for functional control boundaries (`≥ 3 : 1`) and `outlineVariant` for decorative separation only.
  - *Icons:* `material-icons-extended` is no longer recommended or updated — use **Material Symbols** exported as Vector Drawables (`Rounded` for expressive consumer UI, `Outlined` for crisp utility — never mix styles) with variable axes `FILL` (`0→1`), `wght` (`300–500`), `GRAD` (`-25` in dark mode) and `opsz` (`20/24/40/48`). See [iconography.md](iconography.md).
  - *Motion & loading:* **Expressive** springs (noticeable overshoot) for hero moments, primary CTAs and onboarding; **Standard** springs (minimal bounce) for utilitarian/dense flows. For async loading (`< 200 ms` immediate feedback; `200 ms–5 s` unpredictable = local indeterminate or M3E `LoadingIndicator`; measurable long work = determinate `Linear`/`CircularProgressIndicator`), keep stale data visible during refresh.
  - *Typography & Shape:* **Emphasized** styles (one weight step heavier, identical metrics so no reflow) for hero sections, callouts and active states; **Baseline** styles for standard reading, lists, settings and forms. **Expressive** shapes and morphing for state changes; **Standard** restrained containers for dense data cards/tables.
- **Window width breakpoints (M3 Adaptive, verified 2026-12-16):** Compact `< 600dp` (single pane, bottom bar, 16dp horizontal margins), Medium `600–839dp` (collapsed navigation rail, wider margins/gutters), Expanded `840–1199dp` (multi-pane list-detail, standard rail), Large `1200–1599dp` (expanded rail / multi-pane), Extra-large `1600dp+` (up to 3 panes). Check with `isWidthAtLeastBreakpoint(...)` / `isHeightAtLeastBreakpoint(...)`.

## Not found or unchecked
- `[Unchecked]` Default `Typography` under Expressive: no expressive type defaults exist in source yet; whether Google
  recommends a specific typeface (Google Sans Flex, Roboto Flex) for apps could not be confirmed on developer.android.com.
- The 1.5.0 release notes name the expressive theming as `MaterialTheme.expressiveLightColorScheme` and
  `MaterialTheme.materialExpressTheme`; neither name exists in the 1.5.0 API file, which has the top-level
  `expressiveLightColorScheme()` and `MaterialExpressiveTheme`, as does the API reference `[API · api150, ref]`. Trust
  the API file.
- Pages that do not exist (404): `designsystems/material3-expressive`, `animation/motion-scheme`.
