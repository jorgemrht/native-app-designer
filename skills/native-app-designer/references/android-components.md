# Android components: Material 3 (Expressive) in Compose

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-12-01 by a second reader and corrected at the sources.

**Versions.** Compose Material3 **1.5.0** stable (2026-11-18) `[API · m3rel]`. Stability column = annotations in the
frozen 1.5.0 API file (`api/1.5.0-beta01.txt`): **S** stable, **X** `@ExperimentalMaterial3Api`, **E**
`@ExperimentalMaterial3ExpressiveApi` `[API · api150]`. Numbers come from the token files at androidx commit
`76990c62ac` (2026-11-24, tokens `// VERSION: 41.1.19` except where android-foundations.md lists otherwise), whose dp
values match those on the 1.5.0 release day `[API · tokens]`. All sizes in dp. **First stable version**: the
Expressive parts (button sizes, toggle buttons, button groups, split button, icon-button sizes, medium and large FABs,
FAB menu, wavy and loading indicators, segmented list items, expressive menus, `VerticalSlider`) are stable only from
1.5.0, experimental in 1.4 `[API · m3rel]`; other versions are noted in each section. An app on an older Material3
uses the fallbacks in availability.md. Shapes named by
the scale in android-foundations.md (extraSmall 4, small 8, medium 12, large 16, largeIncreased 20, extraLarge 28,
full = pill/circle).

## Contents
- What a design may change, for every component
- Buttons; toggle buttons; button groups; split button; icon buttons; segmented buttons
- FABs and the FAB menu
- Cards; chips; list items; dividers; carousels
- Text fields; search bars
- Checkbox, radio, switch, slider
- Date and time pickers
- Menus; tabs; badges
- Progress and loading indicators; pull to refresh
- Snackbar; tooltips; dialogs; bottom sheets
- Not found or unchecked

## Sources
| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| m3rel | Compose Material3 releases | https://developer.android.com/jetpack/androidx/releases/compose-material3 | 1.5.0, 2026-11-18 | 2026-11-30 |
| api150 | Material3 API file | androidx `compose/material3/material3/api/1.5.0-beta01.txt` | 1.5.0 API | 2026-11-30 |
| tokens | Token files | androidx `.../material3/tokens` at `76990c62ac` | 41.1.19 | 2026-11-30 |
| src | Component source | androidx `.../material3/*.kt` at `76990c62ac` / `ac364f3c7f5` | — | 2026-11-30 |
| button | Buttons | https://developer.android.com/develop/ui/compose/components/button | no date shown | 2026-11-30 |
| iconbtn | Icon button | https://developer.android.com/develop/ui/compose/components/icon-button | no date shown | 2026-11-30 |
| segmented | Segmented button | https://developer.android.com/develop/ui/compose/components/segmented-button | no date shown | 2026-11-30 |
| split | Split button | https://developer.android.com/develop/ui/compose/components/split-button | no date shown | 2026-11-30 |
| fab | FAB | https://developer.android.com/develop/ui/compose/components/fab | no date shown | 2026-11-30 |
| fabmenu | FAB menu | https://developer.android.com/develop/ui/compose/components/fab-menu | no date shown | 2026-11-30 |
| card | Cards | https://developer.android.com/develop/ui/compose/components/card | no date shown | 2026-11-30 |
| chip | Chips | https://developer.android.com/develop/ui/compose/components/chip | no date shown | 2026-11-30 |
| lists | Lists and grids | https://developer.android.com/develop/ui/compose/lists | no date shown | 2026-11-30 |
| textin | Text fields | https://developer.android.com/develop/ui/compose/text/user-input | no date shown | 2026-11-30 |
| search | Search bar | https://developer.android.com/develop/ui/compose/components/search-bar | no date shown | 2026-11-30 |
| checkbox / radio / switch / slider | Selection pages | https://developer.android.com/develop/ui/compose/components/{checkbox,radio-button,switch,slider} | no date shown | 2026-11-30 |
| dates / times / timedlg | Pickers | .../components/datepickers, /time-pickers, /time-pickers-dialogs | no date shown | 2026-11-30 |
| menu | Menus | https://developer.android.com/develop/ui/compose/components/menu | no date shown | 2026-11-30 |
| tabs | Tabs | https://developer.android.com/develop/ui/compose/components/tabs | no date shown | 2026-11-30 |
| badges | Badges | https://developer.android.com/develop/ui/compose/components/badges | no date shown | 2026-11-30 |
| progress / loading | Progress, loading indicator | .../components/progress, /loading-indicator | no date shown | 2026-11-30 |
| snackbar / tooltip | | .../components/snackbar, /tooltip | no date shown | 2026-11-30 |
| dialog / sheets | Dialogs, bottom sheets | .../components/dialog, /bottom-sheets, /bottom-sheets-partial | no date shown | 2026-11-30 |
| divider / carousel / ptr | | .../components/divider, /carousel, /pull-to-refresh | no date shown | 2026-11-30 |
| theming | Material 3 in Compose | https://developer.android.com/develop/ui/compose/designsystems/material3 | no date shown | 2026-11-30 |
| ref | Kotlin API reference | https://developer.android.com/reference/kotlin/androidx/compose/material3/ + `package-summary`, `SplitButtonLayout.composable`, `SplitButton.composable`, `LinearWavyProgressIndicator.composable`, `ToggleFloatingActionButton.composable`, `MediumExtendedFloatingActionButton.composable`, `TextFieldLabelPosition`, `SearchBar.composable` | current reference | 2026-12-01 |

## What a design may change, for every component
- Through the theme (all components at once): colour roles, shape scale, type scale, motion scheme `[API · theming]`.
- Per component, through parameters and its `…Defaults` object: `colors` (`…Defaults.…Colors(...)`), `shape` or
  `shapes`, `elevation`, `border`, `contentPadding`, icon and label slots, and size through modifiers
  `[API · theming, api150]`.
- The component fixes: its anatomy and slots, state-layer behaviour, ripple, the 48dp minimum touch target, motion
  driven by the theme's motion scheme, accessibility semantics, and inset handling of bars `[API · src, tokens]`.
- Anything outside those parameters (a new part, a different structure) is a custom component `[Inferred]`.

## Buttons (common buttons)
Composables: `Button` (filled), `FilledTonalButton`, `ElevatedButton`, `OutlinedButton`, `TextButton` — all **S**
`[API · api150]`.
- Filled: high emphasis, primary action ("submit", "save"). Tonal: primary or significant actions with less weight.
  Elevated: like tonal, separates from a patterned background. Outlined: medium emphasis, alternatives ("Cancel",
  "Back"). Text: low emphasis, links ("Learn more") `[Guideline · button]`.
- Sizes (Expressive) — height / icon / side padding / icon-label gap / label style / square-shape corner `[API · tokens, button]`:

| Size | `ButtonDefaults` | Height | Icon | Side padding | Gap | Label | Square shape | Pressed |
|---|---|---|---|---|---|---|---|---|
| XSmall | `ExtraSmallContainerHeight` | 32 | 20 | 12 | 4 | labelLarge | medium 12 | small 8 |
| Small (default) | `MinHeight` | 40 | 20 | 16 (baseline button 24) | 8 | labelLarge | medium 12 | small 8 |
| Medium | `MediumContainerHeight` | 56 | 24 | 24 | 8 | titleMedium | large 16 | medium 12 |
| Large | `LargeContainerHeight` | 96 | 32 | 48 | 12 | headlineSmall | extraLarge 28 | large 16 |
| XLarge | `ExtraLargeContainerHeight` | 136 | 40 | 64 | 16 | headlineLarge | extraLarge 28 | large 16 |

- Shapes: round (full) or square; both morph to the pressed shape while pressed `[API · tokens, button]`. Outline
  width 1 (XS–M), 2 (L), 3 (XL) `[API · tokens]`.
- Elevation: filled/tonal 0 (hover 1); elevated 1 (hover 2) `[API · tokens]`.
- Sizing a standard `Button`: `ButtonDefaults.contentPaddingFor(size)`, `iconSizeFor`, `iconSpacingFor`,
  `textStyleFor`, `Modifier.heightIn(size)` `[API · button]`.
- Limits: one filled (highest-emphasis) button per view is the guidance for toggle buttons; keep emphasis levels
  distinct `[Guideline · button]`.

## Toggle buttons
`ToggleButton`, `ElevatedToggleButton`, `FilledTonalToggleButton`, `OutlinedToggleButton` — **S** `[API · api150]`.
- Same five sizes. When checked, a square button becomes round and a round button becomes square (selected shape
  round→medium/large/extraLarge by size) `[API · tokens, button]`. Shapes via `ToggleButtonDefaults.shapesFor(size)`
  or `ToggleButtonShapes(shape, pressedShape, checkedShape)` `[API · button]`.
- Filled toggle: "most visual impact after the floating action button"; use for final actions, ideally one per page.
  Outlined: on plain backgrounds, not over images or video `[Guideline · button]`.

## Button groups
`ButtonGroup` — **S**; with `ButtonGroupDefaults`, `Modifier.animateWidth(...)` and an overflow indicator
`[API · api150, m3rel]`.
- Standard group: 12 gap, height 40 (small); a pressed button widens by 15% and neighbours give way
  `[API · tokens]`.
- Connected group (replaces segmented-button visuals): 2 gap, outer corners full, inner corners 8 (pressed 4,
  selected 50%) `[API · tokens]`.
- No guide page exists (`button-groups` 404) `[API · button]`.

## Split button
`SplitButtonLayout(leadingButton, trailingButton)` with `SplitButtonDefaults.LeadingButton`, `TrailingButton(checked,
onCheckedChange)`, `TonalLeadingButton`, `TonalTrailingButton` — **S** `[API · api150, split]`. Its reference page
says "Added in 1.5.0" and shows no deprecation. A `SplitButton` page with the same parameters also exists, "Added in
1.5.0-alpha26" with no stable version listed `[API · ref]`, and the notes deprecate `SplitButtonLayout` for it in
1.5.0-alpha25 `[API · m3rel]`. Whether stable 1.5.0 ships `SplitButton` is `[Unchecked]`; the design is the same.
- Leading button runs the main action; trailing opens related options (usually a menu); trailing icon rotates and its
  shape changes when open `[Guideline · split]`. Filled for important/final actions, tonal for medium emphasis
  `[Guideline · split]`.
- Sizes XS–XL as buttons (32/40/56/96/136), gap 2, outer corners full; inner corners 4 (XS–M), 8 (L), 12 (XL),
  pressed/hovered 8–20; trailing icon 22/22/26/38/50 `[API · tokens]`.

## Icon buttons
`IconButton` (standard), `FilledIconButton`, `FilledTonalIconButton`, `OutlinedIconButton`; toggles
`IconToggleButton`, `FilledIconToggleButton`, `FilledTonalIconToggleButton`, `OutlinedIconToggleButton` — **S**
`[API · api150]`.
- Icon must have a clear meaning; default type opens something, toggle type is on/off (favourite) `[Guideline · iconbtn]`.
- Five sizes, three widths (narrow / uniform default / wide), round or square `[Guideline · iconbtn]`:

| Size | Height | Icon | Side padding narrow / default / wide | Square shape |
|---|---|---|---|---|
| XSmall | 32 | 20 | 4 / 6 / 10 | medium |
| Small (default) | 40 | 24 | 4 / 8 / 14 | medium |
| Medium | 56 | 24 | 12 / 16 / 24 | large |
| Large | 96 | 32 | 16 / 32 / 48 | extraLarge |
| XLarge | 136 | 40 | 32 / 48 / 72 | extraLarge |
`[API · tokens]` Shape morph via `IconButtonDefaults.shapes()` / `toggleableShapes()` `[API · iconbtn]`.

## Segmented buttons
`SingleChoiceSegmentedButtonRow`, `MultiChoiceSegmentedButtonRow`, `SegmentedButton` — **S** `[API · api150]`.
- Single- or multi-select of two to five options; more than five or more complex choices → chips `[Guideline · segmented]`.
- Height 40, outline 1, icon 18, label labelLarge, outer shape full; per-item shape `SegmentedButtonDefaults.itemShape(index, count)`
  `[API · tokens, segmented]`.

## Floating action buttons
`FloatingActionButton`, `SmallFloatingActionButton`, `MediumFloatingActionButton`, `LargeFloatingActionButton`,
`ExtendedFloatingActionButton`, `SmallExtendedFloatingActionButton`, `MediumExtendedFloatingActionButton`,
`LargeExtendedFloatingActionButton`, `ToggleFloatingActionButton` — **S** `[API · api150, ref]`. Medium and large
FABs, the small/medium/large extended FABs and the toggle FAB are 1.5.0 (the medium extended FAB's reference says
"Added in 1.5.0"; the others show no version) `[API · ref; Inferred for the rest]`.
- One primary action per screen, usually bottom right (create, add contact, centre map) `[Guideline · fab]`. The
  medium FAB is recommended for most situations, best in compact and medium windows `[Guideline · fab]`.

| FAB | Size | Icon | Shape |
|---|---|---|---|
| Small | 40 | 24 | medium 12 |
| Baseline (`FloatingActionButton`) | 56 | 24 | large 16 |
| Medium | 80 | 28 | largeIncreased 20 |
| Large | 96 | 36 | extraLarge 28 |
| Extended small / medium / large | height 56 / 80 / 96; icon 24 / 28 / 36; side 16 / 26 / 28; label labelLarge / titleLarge / headlineSmall | | large / largeIncreased / extraLarge |
`[API · tokens]` Elevation level 3 (6dp), hover level 4 `[API · tokens]`. Colour sets: primary container
(default), secondary, tertiary containers and primary/secondary/tertiary `[API · tokens]`.
- A design may change `containerColor`, `contentColor`, `shape`, elevation `[API · fab]`.

### FAB menu
`FloatingActionButtonMenu`, `FloatingActionButtonMenuItem`, `ToggleFloatingActionButton` — **S** `[API · api150]`.
- Opens from a FAB to show two to six related actions; replaces speed dials and stacked small FABs; one menu size for
  every FAB size; not used with extended FABs; primary, secondary, tertiary colour sets `[Guideline · fabmenu]`.
- Items: height 56, full shape, icon 24, label titleMedium, side padding 24, 4 between items; close button 56, icon 20
  `[API · tokens]`.

## Cards
`Card` (filled), `ElevatedCard`, `OutlinedCard` — **S** `[API · api150]`.
- One subject per card (product, story, message); clickable through the `onClick` overload; no built-in scroll or
  dismiss — combine with `SwipeToDismissBox` `[Guideline · card]`.
- Shape medium 12; elevation filled 0, elevated 1 (dragged 4), outlined 0 with 1dp outline; icon 24
  `[API · tokens]`. Change: `colors`, `elevation`, `border`, `shape` `[API · card]`.

## Chips
`AssistChip`, `ElevatedAssistChip`, `FilterChip`, `ElevatedFilterChip`, `InputChip`, `SuggestionChip`,
`ElevatedSuggestionChip` — **S** `[API · api150]`.
- Assist: guides a task; filter: refines content, shows a check when selected; input: user-entered information,
  removable with X, can have an avatar; suggestion: dynamic hints `[Guideline · chip]`.
- Expressive: filter and input chips morph from 12dp corners unselected to full when selected (`FilterChipDefaults.shapes()`,
  `InputChipDefaults.shapes()`); assist and suggestion chips "are merged into expressive buttons" — for new designs
  use buttons for single actions `[Guideline · chip]`.
- Height 32; icons 18; avatar 24; padding 16 sides (filter), 12 (input), 8 with a leading icon; 4 icon-label gap;
  outline 1 unselected; baseline shape small 8 `[API · tokens]`.

## List items
`ListItem` (headline, overline, supporting, leading, trailing content), `SegmentedListItem` (Expressive, segmented
container) — **S** `[API · api150, m3rel]`.
- One line 56, two lines 72, three lines 88; leading/trailing padding 16; top/bottom 10; gap 12; leading avatar 40,
  leading icon 24 (expressive 20), image 56×56, video 100×56 or 114×64; headline bodyLarge, supporting bodyMedium,
  overline and trailing text labelSmall `[API · tokens]`.
- Expressive shapes: item corners extraSmall 4, selected/pressed large 16; segmented gap 2; container (group) large 16
  `[API · tokens]`.
- The lists guide only shows `headlineContent`; no line limits stated `[API · lists]`.

## Dividers
`HorizontalDivider`, `VerticalDivider` — **S**; `Divider` is deprecated `[API · api150]`. Thickness 1, colour
outlineVariant; inset 16 in lists `[API · tokens, divider]`.

## Carousels
`HorizontalMultiBrowseCarousel`, `HorizontalUncontainedCarousel` (1.3.0, experimental until 1.5.0),
`HorizontalCenteredHeroCarousel` (1.4.0) — **S**;
`Modifier.carouselParallaxScrollEffect` (multi-aspect) **X** `[API · api150, m3rel]`.
- Layouts: multi-browse (mixed sizes, browse many), uncontained (one size, flows past the edge), hero (one large item
  plus a peek), full-screen (one item, vertical) `[Guideline · carousel]`. The guide implements only multi-browse and
  uncontained; no full-screen composable found `[API · carousel, api150]`.
- Change: `preferredItemWidth` (multi-browse, hero), `itemWidth` (uncontained), `itemSpacing`, `contentPadding`,
  `Modifier.maskClip(shape)` `[API · carousel, m3rel]`. No carousel token file exists `[API · tokens]`.

## Text fields
`TextField` (filled), `OutlinedTextField`, `SecureTextField`, `OutlinedSecureTextField` (secure fields from 1.4.0) —
**S** `[API · api150, m3rel]`.
- `TextField` is the recommended Material field; outlined for denser forms or when fields must read as bordered
  `[Guideline · textin; second half Inferred]`. Passwords: `SecureTextField` (hides input, blocks cut/copy); default
  obfuscation is now `TextObfuscationMode.System` `[API · textin, m3rel]`.
- Height 56 (not a token; Compose default `TextFieldDefaults.MinHeight`) `[Unchecked]`; icons 24; input and label
  bodyLarge, supporting text bodySmall; filled shape 4 top corners only, indicator 1 (focused 2); outlined shape 4,
  outline 1 (focused 3) `[API · tokens]`.
- Expressive: same behaviour, rounder corners and tonal colours — `TextFieldDefaults.roundedShape`,
  `TextFieldDefaults.tonalColors()`; outlined with `labelPosition = TextFieldLabelPosition.Inside()`; also `Above` and
  `Cutout` `[API · textin, api150]`. `TextFieldLabelPosition` is "Added in 1.4.0"; `Attached` is deprecated: "Use
  Inside" for filled, "Cutout" for outlined `[API · ref]`.
- Line limits `TextFieldLineLimits.SingleLine` / `MultiLine(min, max)`; value-based `BasicTextField`, M2 `TextField`
  and `VisualTransformation` are deprecated "starting in Compose 1.13" `[API · textin]`.
- Dropdown field: `ExposedDropdownMenuBox` + `ExposedDropdownMenu` **S**, menu shape 4, elevation 2 `[API · api150, tokens]`.

## Search bars
`SearchBar` (slot, with `SearchBarState`; "Added in 1.4.0") **S**; its older overloads are experimental and deprecated
`[API · ref]`; `TopSearchBar` **X**; `DockedSearchBar` **X** (some overloads deprecated); `ExpandedFullScreenSearchBar`,
`ExpandedDockedSearchBar` (1.4.0), `ExpandedDockedSearchBarWithGap`, `ExpandedFullScreenContainedSearchBar` **S**;
`AppBarWithSearch` **X** (1.5.0) `[API · api150, m3rel]`.
- Use when search is the app's primary focus: a persistent field that expands into results `[Guideline · search]`.
- Bar height 56, full shape, input bodyLarge, icons 24, avatar 30, padding 16; docked results shape extraLarge 28;
  full-screen header 72; contained variant margins 24 (bar) / 12 (view), bar-results gap 2 `[API · tokens]`.
- Expanded full screen on compact windows, docked on larger ones `[Inferred]` (from the composable names).

## Checkbox
`Checkbox`, `TriStateCheckbox` — **S** `[API · api150]`. Multiple selection from a list, on/off for an item, consent
`[Guideline · checkbox]`. Box 18 with 2dp corners, outline 2, state layer 40, target 48; 1.5.0 recalibrated box and
marks to the spec `[API · tokens, m3rel]`. Change: `CheckboxColors` only `[API · checkbox]`.

## Radio button
`RadioButton` — **S**. One choice from a set; icon 20, state layer 40 `[API · tokens]`. Make the whole row selectable
(`Modifier.selectable`, `selectableGroup`) `[API · radio]`. The radio page says to use a switch for multiple selection;
the checkbox page says checkboxes — follow the checkbox page `[Guideline · radio, checkbox]`.

## Switch
`Switch` — **S**. Toggle a setting or feature on/off `[Guideline · switch]`. Track 52×32, outline 2; handle 16
unchecked, 24 checked, 28 pressed; icon 16 inside the handle via `thumbContent`; state layer 40 `[API · tokens, switch]`.
Change: `SwitchDefaults.colors(...)`, `thumbContent` `[API · switch]`.

## Sliders
`Slider`, `RangeSlider`, `VerticalSlider` — **S** (stateless overloads deprecated in 1.5.0) `[API · api150, m3rel]`.
- Continuous or discrete (`steps`, ends count as steps); for volume, brightness, price range `[Guideline · slider]`.
- Track 16 high, full shape; handle 4 wide × 44 high (2 wide when pressed/focused) with 6 gap either side; stop
  indicator 4; value label labelLarge `[API · tokens]`. Change: `SliderDefaults.colors`, custom `thumb` and `track`
  `[API · slider]`.

## Date pickers
`DatePicker`, `DateRangePicker`, `DatePickerDialog` — **S** `[API · api150]`.
- Modes: docked (inline, compact layouts; the guide builds the popup by hand), modal (dialog), modal input
  (`DisplayMode.Input`) `[Guideline · dates]`.
- Modal 360 wide × 568 high, shape extraLarge 28, elevation 3; header 120 (range 128), headline headlineLarge; day cell
  40×40 full shape, today outlined 1; year cell 72×36; date input dialog 328×512 `[API · tokens]`.
- Change: `DatePickerColors`, shape, tonal elevation, selectable dates, year range `[API · dates]`.

## Time pickers
`TimePicker` (dial), `TimeInput` (keyboard), `TimePickerDialog`, `VibrantTimePickerDialog` (Expressive), `ScrollField`,
`TimePickerLayoutType` — **S** `[API · api150, m3rel]`.
- Dial or input; `is24Hour` from state; the guide's dialogs are hand-built wrappers around `AlertDialog`/`Dialog`
  `[API · times, timedlg]`. The Material `TimePickerDialog` exists since 1.4.0; 1.5.0 adds `VibrantTimePickerDialog`
  and the scrollable picker with `ScrollField` `[API · m3rel, api150]`.
- Dial 256, selector handle 48, time fields 96×80 (input 96×72) in displayLarge (input displayMedium), period selector
  52×80 vertical or 216×38 horizontal, container extraLarge 28 `[API · tokens]`.

## Menus
`DropdownMenu`, `DropdownMenuItem`, `ExposedDropdownMenuBox`, `DropdownMenuPopup`, `DropdownMenuGroup`,
`SelectableDropdownMenuItem`, `CheckableDropdownMenuItem` — **S**; `DropdownMenuItemChecked`/`Selected` helpers **E**
`[API · api150]`.
- Temporary list of choices from a trigger (usually an icon button); scrolls when long; not lazy `[Guideline · menu]`.
- Baseline: shape extraSmall 4, elevation 2, items 48 high `[API · tokens; item height Unchecked]`.
- Expressive segmented menus: container large 16, groups small 8 with 2 gap, item 44 high, item padding 16/8,
  selected item medium 12, icons 20, text bodyLarge + bodyMedium supporting `[API · tokens]`. Built with
  `MenuDefaults.groupShape(index, count)`, `itemShape(...)` `[API · menu]`.

## Tabs
`PrimaryTabRow`, `SecondaryTabRow`, `PrimaryScrollableTabRow`, `SecondaryScrollableTabRow`, `Tab`, `LeadingIconTab` —
**S**; `TabRow`, `ScrollableTabRow` deprecated `[API · api150]`.
- Primary tabs under the top app bar for main content sections; secondary inside a content area when a second level
  is needed `[Guideline · tabs]`.
- Height 48 (64 with icon and text); indicator 3 (primary, rounded) or 2 (secondary); label titleSmall; icon 24
  `[API · tokens]`.

## Badges
`Badge`, `BadgedBox` — **S**. Small dot 6; large (with number) 16 high, labelSmall, full shape, colour error
`[API · tokens, badges]`. Max characters not stated `[API · badges]`.

## Progress and loading indicators
`LinearProgressIndicator`, `CircularProgressIndicator` **S** (one overload each deprecated); `LinearWavyProgressIndicator`,
`CircularWavyProgressIndicator` **S**; `LoadingIndicator`, `ContainedLoadingIndicator` **E** `[API · api150]`.
- Determinate or indeterminate `[Guideline · progress]`. Wavy for a more expressive style; wave hard to see at small
  sizes `[Guideline · progress]`.
- Loading indicator: waits "under five seconds"; recommended to replace most indeterminate circular indicators; never
  decorative; contained version adds a circular container for contrast `[Guideline · loading]`. 48 container, 38
  active shape `[API · tokens]`.
- Linear track 4 (large 10), stop 4, gap 4; wave amplitude 3, wavelength 40 (indeterminate 20); circular 40 (large
  48), stroke 4, wave amplitude 1.6, wavelength 15 `[API · tokens]`.
- The 1.5.0 notes call the wavy ones `WavyLinearProgressIndicator` / `WavyCircularProgressIndicator`; the API file,
  the reference ("Added in 1.5.0") and the 1.6.0-alpha01 notes name them `LinearWavyProgressIndicator` /
  `CircularWavyProgressIndicator` `[API · api150, ref, m3rel]`.

### Pull to refresh
`PullToRefreshBox` **S** (1.3.0), indicator customisable (`containerColor`, `color`) or replaced; `PullToRefreshDefaults.LoadingIndicator`
**E** `[API · ptr, api150]`.

## Snackbar
`SnackbarHost`, `Snackbar` — **S**. Brief message at the bottom, optional single action (Undo), disappears after a few
seconds (`SnackbarDuration.Short` default, `Long`, `Indefinite`) `[Guideline · snackbar]`. Height 48 (two lines 68),
shape extraSmall 4, elevation 3, text bodyMedium, action labelLarge, colours inverseSurface `[API · tokens]`.

## Tooltips
`TooltipBox`, `PlainTooltip`, `RichTooltip` — **X** `[API · api150]`.
- Plain: labels an icon button; rich: title, text, optional action. Shown on long press or hover `[Guideline · tooltip]`.
- Plain: shape 4, 24–56 high, 40–320 wide, padding 8×4, bodySmall, 4 from anchor. Rich: shape medium 12, elevation 2,
  subhead titleSmall, text bodyMedium `[API · tokens]`.

## Dialogs
`AlertDialog`, `BasicAlertDialog` **S** (one `AlertDialog` overload deprecated); `Dialog` (foundation, unstyled)
`[API · api150, dialog]`.
- For confirming (delete), requesting input, choosing from a list; dialogs interrupt `[Guideline · dialog]`.
- `AlertDialog` slots: icon, title, text, confirm and dismiss buttons `[API · dialog]`. Shape extraLarge 28,
  elevation 3, headline headlineSmall, body bodyMedium, icon 24, actions labelLarge `[API · tokens]`. Sample padding
  24, actions 8 apart, end-aligned `[API · dialog]`.
- Full-screen dialogs: see android-structures.md.

## Bottom sheets
`ModalBottomSheet`, `BottomSheetScaffold`, `SheetState` — **X**; standalone `BottomSheet` **X**; `Scrim`,
`DragHandleShapes`, `VerticalDragHandle` **S** `[API · api150, m3rel]`.
- Shape extraLarge top corners (28), drag handle 32×4, elevation 1 `[API · tokens]`. Full behaviour and when to use:
  android-structures.md.

## Not found or unchecked
- `[Unchecked]` Text field height 56 and menu item height 48: not in the token files read.
- `[Unchecked]` Search bar compact/expanded placement guidance: the search page covers only `SearchBar`.
- Names in the 1.5.0 release notes against the API reference `[API · m3rel, ref]`: `FloatingToolbar` is not a
  composable (only `FloatingToolbarDefaults`/`State`; use `HorizontalFloatingToolbar`/`VerticalFloatingToolbar`);
  `Wavy…ProgressIndicator` is `…WavyProgressIndicator`; `SplitButton` is settled above. Write the reference names.
- No guide pages (404): `button-groups`, `toggle-button`, `list-item`.
- Guidance limits on numbers of chips, menu items and snackbar lines were not stated on any fetched page.
