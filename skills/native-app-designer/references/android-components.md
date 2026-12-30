# Android components: Material 3 (Expressive) in Compose

Every Material 3 component a design can name: when to use it, its sizes, its limits and what may change. Layouts and
navigation are in `android-structures.md`, tokens in `android-foundations.md`.

**Versions.** Compose Material3 **1.5.0** stable. The letter after a name is its stability in 1.5.0: **S**
stable, **X** `@ExperimentalMaterial3Api`, **E** `@ExperimentalMaterial3ExpressiveApi`. All sizes in dp. **First stable
version**: the Expressive parts (button sizes, toggle buttons, button groups, split button, icon-button sizes, medium
and large FABs, FAB menu, wavy and loading indicators, segmented list items, expressive menus, `VerticalSlider`) are
stable only from 1.5.0, experimental in 1.4; other versions are noted in each section. An app on an older Material3 uses
the fallbacks in availability.md. Shapes named by the scale in android-foundations.md (extraSmall 4, small 8, medium 12,
large 16, largeIncreased 20, extraLarge 28, full = pill/circle).

Where Compose draws a measure that differs from Material's, Material's is the design value and Compose's is noted beside
it. "Not recommended" marks baseline parts that still ship in Compose but that a new design leaves out. **(not
certain)** marks what is not confirmed.

## Contents
- What a design may change, for every component
- Buttons; toggle buttons; button groups; split button; icon buttons; segmented buttons
- FABs and the FAB menu
- Cards; chips; list items; dividers; carousels
- Text fields; search bars
- Checkbox, radio, switch, slider
- Date and time pickers; scroll field
- Menus; tabs; badges
- Progress and loading indicators; pull to refresh
- Snackbar; tooltips; dialogs; bottom sheets
- Not certain: say so when a design depends on it

## What a design may change, for every component
- Through the theme (all components at once): colour roles, shape scale, type scale, motion scheme.
- Per component, through parameters and its `…Defaults` object: `colors` (`…Defaults.…Colors(...)`), `shape` or
  `shapes`, `elevation`, `border`, `contentPadding`, icon and label slots, and size through modifiers.
- The component fixes: its anatomy and slots, state-layer behaviour, ripple, the 48dp minimum touch target, motion
  driven by the theme's motion scheme, accessibility semantics, and inset handling of bars.
- Anything outside those parameters (a new part, a different structure) is a custom component.

## Buttons (common buttons)
Composables: `Button` (filled), `FilledTonalButton`, `ElevatedButton`, `OutlinedButton`, `TextButton` — all **S**.
- Filled: high emphasis, primary action ("submit", "save"). Tonal: primary or significant actions with less weight.
  Elevated: like tonal, separates from a patterned background. Outlined: medium emphasis, alternatives ("Cancel",
  "Back"). Text: low emphasis, links ("Learn more").
- One high-emphasis button per screen: an extended FAB or a filled button, not both as equals. Two buttons go side by side
  while they fit, never stacked by habit; the quieter one first, the stronger one at the trailing side.
- Sizes (Expressive) — height / icon / side padding / icon-label gap / label style / square-shape corner:

| Size | `ButtonDefaults` | Height | Icon | Side padding | Gap | Label | Square shape | Pressed |
|---|---|---|---|---|---|---|---|---|
| XSmall | `ExtraSmallContainerHeight` | 32 | 20 | 12 | 4 | labelLarge | medium 12 | small 8 |
| Small (default) | `MinHeight` | 40 | 20 | 16 (baseline button 24) | 8 | labelLarge | medium 12 | small 8 |
| Medium | `MediumContainerHeight` | 56 | 24 | 24 | 8 | titleMedium | large 16 | medium 12 |
| Large | `LargeContainerHeight` | 96 | 32 | 48 | 12 | headlineSmall | extraLarge 28 | large 16 |
| XLarge | `ExtraLargeContainerHeight` | 136 | 40 | 64 | 16 | headlineLarge | extraLarge 28 | large 16 |

- Shapes: round (full) or square; both morph to the pressed shape while pressed. Outline
  width 1 (XS–M), 2 (L), 3 (XL).
- Elevation: filled/tonal 0 (hover 1); elevated 1 (hover 2).
- Sizing a standard `Button`: `ButtonDefaults.contentPaddingFor(size)`, `iconSizeFor`, `iconSpacingFor`,
  `textStyleFor`, `Modifier.heightIn(size)`.
- Limits: filled is for the action that completes a flow, ideally one per page; label 1–3 words, sentence case, one line
  at the default text size, never truncated; at 200% text it may take two lines. One icon at most, leading; text buttons
  are not underlined.
- Elevated only to separate from a busy background. Outlined and text not over images or video, nor next to things that
  look like them (chips, large text). Other role pairs, such as tertiary with onTertiary, are allowed if the label keeps
  its contrast.
- Too many buttons on a screen: move the extra actions to chips, links, icon buttons or the rail.
- Placement: trailing edge in dialogs; for example end-aligned below the content on compact, start-aligned beside it on
  large. Cap the width: no long flat button; icon and label stay centred together; same order at every size. Small side
  padding is 16; the older 24 is not recommended.

## Toggle buttons
`ToggleButton`, `ElevatedToggleButton`, `FilledTonalToggleButton`, `OutlinedToggleButton` — **S**.
- Same five sizes. When checked, a square button becomes round and a round button becomes square (selected shape
  round→medium/large/extraLarge by size). Shapes via `ToggleButtonDefaults.shapesFor(size)`
  or `ToggleButtonShapes(shape, pressedShape, checkedShape)`.
- Filled toggle: the strongest after the FAB; use for final actions, ideally one per page. Outlined: on plain
  backgrounds, not over images or video.
- Only for binary choices (save, favourite); outlined icon off, filled icon on; the label keeps a similar length in both
  states. There is no text toggle.
- Colours, container / content:

| Style | Off | On |
|---|---|---|
| Filled | surfaceContainer / onSurfaceVariant | primary / onPrimary |
| Tonal | secondaryContainer / onSecondaryContainer | secondary / onSecondary |
| Elevated | surfaceContainerLow / primary | primary / onPrimary |
| Outlined | outlineVariant line / onSurfaceVariant | inverseSurface / inverseOnSurface |

## Button groups
`ButtonGroup` — **S**; with `ButtonGroupDefaults`, `Modifier.animateWidth(...)` and an overflow indicator.
- Standard group: height 40 and gap 12 (small); a pressed button widens by 15% and neighbours give way. The gap follows
  the size: XS 18, S 12, M, L and XL 8.
- Connected group: replaces segmented buttons. 2 gap at every size, outer corners full; XS and S items at least 48 wide
  with 48 targets. Inner corners XS, S and M 8, L 16, XL 20; pressed 4, 12 and 16; selected 50%.
- Connected = single or multi-select with toggle buttons, one colour style, low emphasis (it changes what the page
  shows); never when nothing in it can be selected. Standard = related key actions, high emphasis, same size and shape
  (mixed sizes only for a hero moment).
- Filled, tonal or outlined buttons only: text and standard icon buttons have no container, so the group is not seen.
- One line, never wrapped; trailing buttons may collapse into an overflow menu. The connected group spans its surface,
  with a maximum width on larger windows; the standard one hugs its buttons. Several groups may be stacked, without
  reacting to each other.
- On compact make the buttons narrower or smaller until they fit, on large windows wider or larger; icon buttons never
  beyond the wide width, and the main action stays the most prominent at every size.

## Split button
`SplitButtonLayout(leadingButton, trailingButton)` with `SplitButtonDefaults.LeadingButton`,
`TrailingButton(checked, onCheckedChange)`, `TonalLeadingButton`, `TonalTrailingButton` — **S** from 1.5.0.
`SplitButton`, with the same parameters (1.5.0-alpha26), is meant to replace `SplitButtonLayout` (deprecated in
1.5.0-alpha25). Whether stable 1.5.0 ships `SplitButton` is (not certain); the design is the same.
- Leading button runs the main action; trailing opens related options (usually a menu). Filled for important/final
  actions, tonal for medium emphasis; elevated and outlined in the same cases as buttons.
- Sizes XS–XL as buttons (32/40/56/96/136), gap 2, outer corners full; inner corners 4 (XS–M), 8 (L), 12 (XL),
  pressed/hovered 8/12/12/20/20; trailing icon 22/22/26/38/50. Side padding: leading half start/end 12/10, 16/12, 24/24,
  48/48, 64/64; trailing half 13/13/15/29/43 on each side. Both halves have 48 targets.
- Open: the trailing half becomes a full circle or pill, its icon centred and turned 180°, with a 10% state layer over the
  same colour; standard motion, not the bouncy one.
- Leading label one or two words with an icon (either alone is possible); never change the trailing icon; menu 4 from the
  button, aligned to the trailing one when there is room.

## Icon buttons
`IconButton` (standard), `FilledIconButton`, `FilledTonalIconButton`, `OutlinedIconButton`; toggles
`IconToggleButton`, `FilledIconToggleButton`, `FilledTonalIconToggleButton`, `OutlinedIconToggleButton` — **S**.
- Icon must have a clear meaning; default type opens something, toggle type is on/off (favourite).
- Five sizes, three widths (narrow / uniform default / wide), round or square:

| Size | Height | Icon | Side padding narrow / default / wide | Square shape | Pressed | Outline |
|---|---|---|---|---|---|---|
| XSmall | 32 | 20 | 4 / 6 / 10 | medium | 8 | 1 |
| Small (default) | 40 | 24 | 4 / 8 / 14 | medium | 8 | 1 |
| Medium | 56 | 24 | 12 / 16 / 24 | large | 12 | 1 |
| Large | 96 | 32 | 16 / 32 / 48 | extraLarge | 16 | 2 |
| XLarge | 136 | 40 | 32 / 48 / 72 | extraLarge | 16 | 3 |

- Shape morph via `IconButtonDefaults.shapes()` / `toggleableShapes()`: round and square share the pressed corners, and
  selecting swaps the resting shape (round to square, square to round).
- Toggle colours: filled, tonal and outlined as in Toggle buttons; standard goes from onSurfaceVariant to primary.
- XS and S need a 48×48 target. Emphasis: filled, tonal, outlined, standard. Only common, unmistakable actions, a few at
  once; equal importance, equal size, and the main one (play, stop) stands out by size or colour. A tooltip names the
  action, not the icon. No toggle for something without a selected state.
- Default icons filled; toggles outlined when off, filled when on; with no filled version, semibold, or bold if that is
  not enough: selection never rests on colour alone.

## Segmented buttons
`SingleChoiceSegmentedButtonRow`, `MultiChoiceSegmentedButtonRow`, `SegmentedButton` — **S**.
- **Not recommended since M3 Expressive (May 2025): new designs use the connected button group**. What follows is for
  apps that already have them.
- Single- or multi-select of two to five options; more than five or more complex choices → chips.
- Height 40, outline 1, icon 18, label labelLarge, outer shape full; per-item shape
  `SegmentedButtonDefaults.itemShape(index, count)`. The selected segment swaps its icon for a check; all text or all
  icons; labels never wrap; maximum width on large windows.

## Floating action buttons
`FloatingActionButton`, `SmallFloatingActionButton`, `MediumFloatingActionButton`, `LargeFloatingActionButton`,
`ExtendedFloatingActionButton`, `SmallExtendedFloatingActionButton`, `MediumExtendedFloatingActionButton`,
`LargeExtendedFloatingActionButton`, `ToggleFloatingActionButton` — **S**. Medium and large FABs, the small/medium/large
extended FABs and the toggle FAB are 1.5.0.
- One primary action per screen, usually bottom right (create, add contact, centre map). The
  medium FAB is recommended for most situations, best in compact and medium windows; the 56 one when
  other actions share a compact screen, the large one from expanded.
- **Not recommended**: the small FAB (40), the baseline `ExtendedFloatingActionButton` (use the small extended one) and
  surface-coloured FABs.
- One per screen, and none where the content is the action or the action is already shown; constructive actions only, never
  destructive, minor or overflow ones; filled icon; no badge on it; no FAB inside a card; margins 16.
- It stays put while scrolling. It hides and returns when the page or tab changes, in the same place and only if it still
  applies; it never slides sideways with a tab's content.
- Place: trailing bottom on compact and medium; upper leading corner (in the rail) from expanded.

| FAB | Size | Icon | Shape |
|---|---|---|---|
| Small | 40 | 24 | medium 12 |
| Baseline (`FloatingActionButton`) | 56 | 24 | large 16 |
| Medium | 80 | 28 | largeIncreased 20 |
| Large | 96 | 36 | extraLarge 28 |
| Extended small / medium / large | height 56 / 80 / 96; icon 24 / 28 / 36; side 16 / 26 / 28; icon-label gap 8 / 12 / 16; label titleMedium / titleLarge / headlineSmall (labelLarge is the baseline one) | | large / largeIncreased / extraLarge |

- Elevation level 3 (6dp), hover level 4. Colour sets: primary container (default), secondary, tertiary containers and
  primary/secondary/tertiary.
- Extended: when the icon alone is unclear, or a long scroll needs the action at hand. Label 1–2 words, never wrapped;
  never icon only, though the icon is optional; at least 80 wide, hugging its text rather than the column grid. Large
  suits a compact screen with a single prominent action; medium or large, bigger windows, where the extended FAB is at
  its best.
- Its place: trailing or centred at the bottom on compact and medium, above the navigation bar; bottom right (also in
  right-to-left languages) or in the rail from expanded. Never in the upper half of a phone, on a card, in a dialog,
  over a docked toolbar or beside a floating one. In a set of actions (beside "Back") use a filled button.
- It may collapse to a FAB when scrolling down and extend again when scrolling up.
- A design may change `containerColor`, `contentColor`, `shape`, elevation.

### FAB menu
`FloatingActionButtonMenu`, `FloatingActionButtonMenuItem`, `ToggleFloatingActionButton` — **S**.
- Opens from a FAB to show two to six related actions; replaces speed dials and stacked small FABs; one menu size for
  every FAB size; not used with extended FABs; primary, secondary, tertiary colour sets.
- Items: height 56, full shape, icon 24, icon-label gap 8, label titleMedium, side padding 24, 4 between items; close
  button 56, icon 20, 8 from the items.
- The set that matches the FAB, in contrast: close button in primary / onPrimary, items in primaryContainer /
  onPrimaryContainer; the same with secondary and tertiary.
- Every item has a label, never truncated, hugging its text; keep the icons. Not beside a toolbar or a navigation rail.
  Trailing edge; margins 16, 24 on large and extra-large; scrolls behind the close button when short of height.
- The FAB turns into the close button from its top trailing corner: under a medium FAB it ends 40 from the bottom, under a
  large one 56. An item may grow into the screen it opens.

## Cards
`Card` (filled), `ElevatedCard`, `OutlinedCard` — **S**.
- One subject per card (product, story, message); clickable through the `onClick` overload; no built-in scroll or
  dismiss — combine with `SwipeToDismissBox`.
- **One big button or a container of buttons and links, never both**: nothing tappable on a tappable card. A tappable card
  has ripple, hover and one focus stop; a container card has none of them, only its buttons do.
- Shape medium 12; icon 24. Filled: surfaceContainerHighest, elevation 0; elevated: surfaceContainerLow, 1; outlined:
  surface with a 1dp outlineVariant line, 0. Dragged: elevated 4, the others 3. Change: `colors`, `elevation`, `border`,
  `shape`.
- Side padding 16; at most 8 between cards. The three variants work alike: choose by the
  separation wanted. No card where a heading, spacing or a divider would do; on compact consider a list instead.
- One swipe action per card, nothing swipeable inside (no carousel); on phones a card never scrolls inside, it expands.
  Overflow menu in a trailing corner. Filters and sorting sit outside the collection. Text on an image needs a scrim.
- A card being moved rises above the others, which rest at one level. Reordering or dismissing by drag also has a tap
  route: a tap or long press opens a menu with move and delete, which does not hide the card.
- Larger windows: more columns, not wider cards; a horizontal card may turn vertical, with a larger image, from expanded.

## Chips
`AssistChip`, `ElevatedAssistChip`, `FilterChip`, `ElevatedFilterChip`, `InputChip`, `SuggestionChip`,
`ElevatedSuggestionChip` — **S**.
- Assist: guides a task; filter: refines content, may show a check when selected; input: user-entered information,
  removable with X, can have an avatar; suggestion: dynamic hints.
- Expressive filter and input chips morph from 12dp corners unselected to full when selected, 8 while pressed
  (`FilterChipDefaults.shapes()`, `InputChipDefaults.shapes()`). A chip for a person, with avatar, is always full.
- Height 32; icons 18; avatar 24; label labelLarge. Side padding 16 (filter) or 12 (input), 8 on a side with an icon, 4
  beside an avatar; 4 between parts.
- Unselected: onSurfaceVariant text and icon, outlineVariant line 1. Selected: secondaryContainer with
  onSecondaryContainer, no line.
- That line is too faint alone: show that chips can be tapped with a label before the set ("Select type"), the page's
  context, a verb or a leading icon, or the line in outline (3:1).
- Assist and suggestion chips are not recommended: in new designs a single action is a button, size XS, square and
  outlined, or elevated over an image.
- Labels up to 20 characters, no articles; filter labels are nouns, never negative. 8 between chips; a set scrolls
  sideways or wraps. If it scrolls, a leading button shows every chip at once, unfolding them or in a menu. Never a
  single filter chip; one behaviour (single or multi) for all sets on a page. Elevated only over images.
- Two-action chips are at least 88 wide so both targets are 48. A filter chip may end in an icon that opens a menu or
  removes it; an input chip always has its remove icon, and tapping the rest selects it to be edited or moved (Backspace
  or Delete removes it).

## List items
`ListItem` (headline, overline, supporting, leading, trailing content), `SegmentedListItem` (Expressive, segmented
container) — **S**.
- New designs take the segmented (Expressive) list; the baseline one, square full-width rows, is not recommended.
- One line 56, two lines 72, three lines 88; leading/trailing padding 16; top/bottom 10; gap 12; leading avatar 40,
  leading icon 24 (expressive 20), image 56×56, video 100×56 or 114×64; headline bodyLarge, supporting bodyMedium,
  overline and trailing text labelSmall. Leading, text and trailing parts are centred; at 88 or more, or three lines, they
  align to the top.
- Segmented style: gap 2, inner corners extraSmall 4, group corners large 16, 16 all round when selected or pressed. Gaps
  for contained lists; dividers only for uncontained or complex ones.
- Selected: secondaryContainer over the whole row, everything on it onSecondaryContainer, plus a second sign: a check, a
  radio or a checkbox.
- Round or expressive image shapes are for people and entities; products, places and videos are square or rectangular,
  corners 8.
- Supporting text one to three lines, then truncated; brief label; the same element in the same place in every row; lines
  of 40–60 characters.
- **Only a multi-action row holds a second action.** A row that opens something, or is picked with a radio or checkbox,
  has no other button inside. One selection mode per list and one selection control per row: checkboxes for several,
  radios for one, switches to turn a setting on.
- Trailing icon = status, not tappable; a trailing action is an icon button, two or three at most.
- Swipe actions also need a visible route; a full swipe runs the end-most one. In Compose `SwipeToDismissBox` only
  dismisses: revealing buttons is a custom part.
- Expandable row: the trailing arrow sits in a circle, surface when closed and surfaceContainer when open; children unfold
  under it. A row being reordered: tertiaryContainer, corners 16, over a surfaceContainerLow drop zone.
- Edge to edge on compact, list-detail from medium; on large windows cards or columns instead of long rows.

## Dividers
`HorizontalDivider`, `VerticalDivider` — **S**; `Divider` is deprecated. Thickness 1, colour
outlineVariant; inset 16 in lists. Inset: 16 leading, 0 trailing; middle-inset: 16 both; 8 above
and below, 4 to its supporting text. Full width separates unrelated sections or tappable from static areas; inset
separates related items with an icon or avatar; a vertical one, text from media on larger windows. Try spacing first;
rows that repeat may need none.

## Carousels
`HorizontalMultiBrowseCarousel`, `HorizontalUncontainedCarousel` (1.3.0, experimental until 1.5.0),
`HorizontalCenteredHeroCarousel` (1.4.0) — **S**; `Modifier.carouselParallaxScrollEffect` (multi-aspect) **X**.
- Layouts: multi-browse (mixed sizes, browse many), uncontained (one size, flows past the edge; its multi-aspect form
  takes widths from 9:16 to 16:9 when items really differ in shape), hero (one large item plus a peek; centred, a small
  one on each side), full-screen (one item, vertical). Compose has no full-screen composable. Larger windows show more
  large items; people expect about ten in all.
- Change: `preferredItemWidth` (multi-browse, hero), `itemWidth` (uncontained), `itemSpacing`, `contentPadding`,
  `Modifier.maskClip(shape)`.
- Measures: side padding 16, 8 above and below, 8 between items, item corners 28, small item 40–56 wide; full-screen 0
  padding, 16 between.
- Compact: up to three items when they carry text, kept to two lines. Snap for multi-browse, hero and full-screen; free
  scroll only for uncontained. Text-heavy items → uncontained, or cards. Full-screen only in portrait on compact and
  medium.
- On a page that scrolls vertically, "Show all" goes below the carousel, or an arrow icon button beside or in line with
  its header; it opens every item in a vertical page under the same header. On touch, no arrows over the carousel or at
  its sides. With a pointer, previous and next buttons appear on hover or focus, the wheel or two fingers scroll the
  row, and hero and full-screen ones may add page dots.
- Animations removed: no parallax, items do not grow, all have one size and reach the window's edge; in a hero the next
  item is cut by it.

## Text fields
`TextField` (filled), `OutlinedTextField`, `SecureTextField`, `OutlinedSecureTextField` (secure fields from 1.4.0) —
**S**.
- `TextField` (filled) is the default; outlined only where the filled container has too little contrast with its
  background; one variant per form or page. Passwords: `SecureTextField` (hides input, blocks cut/copy); default
  obfuscation is now `TextObfuscationMode.System`.
- **Expressive, the one to draw**: height 56, corners medium 12, side padding 16, icons 24; filled surfaceContainer with
  **no line under it**, or outlined with a 1 outlineVariant line and the label inside, no notch. Input and resting label
  bodyLarge; floating label labelSmall in onSurfaceVariant, also when focused; focus is a 3 ring in primary. Supporting
  text labelSmall, 2 below.
- Its error: errorContainer with an error outline; label, supporting text and trailing icon in error, typed text onSurface.
- In Compose: `TextFieldDefaults.roundedShape`, `TextFieldDefaults.tonalColors()`, and
  `labelPosition = TextFieldLabelPosition.Inside()` for both variants; also `Above` and `Cutout` (the baseline outlined
  notch). `TextFieldLabelPosition` exists from 1.4.0; `Attached` is deprecated.
- Baseline, what the plain composables draw: filled surfaceContainerHighest, 4 top corners, indicator 1 (focused 2);
  outlined corners 4, outline 1 (focused 3); side padding 12, supporting text bodySmall 4 below.
- Minimum width 280 in both (`TextFieldDefaults.MinWidth`).
- 20 between fields, so an error fits without moving the form. Label always visible, one line, never truncated. Error text
  replaces the supporting text, says how to fix it, and comes with an error icon. Mark required fields (or the optional
  ones when most are required). Counter where there is a limit. Images inside 24 high.
- Single line for short answers (it scrolls sideways), growing for free text. Prefix and suffix, in onSurface, for
  currency, limit or domain; with a suffix the input may be end-aligned. A read-only field says so in its supporting text.
- Trailing slot: clear, voice, show password or a menu arrow, with a 48 target.
- Full width only on compact; beyond it columns, panes or a maximum width. Connected fields: three at most (more → a
  dropdown), one line of error each, under its own field, which separates from the next until it is solved.
- Line limits `TextFieldLineLimits.SingleLine` / `MultiLine(min, max)`; value-based `BasicTextField`, M2 `TextField` and
  `VisualTransformation` are deprecated from Compose 1.13.
- Dropdown field: `ExposedDropdownMenuBox` + `ExposedDropdownMenu` **S**, elevation 2, drawn as in Menus; it may filter
  while typing or mark the nearest match. Dates: see Date pickers.

## Search bars
`SearchBar` (slot, with `SearchBarState`; from 1.4.0) **S**; its older overloads are experimental and deprecated;
`TopSearchBar` **X**; `DockedSearchBar` **X** (some overloads deprecated); `ExpandedFullScreenSearchBar`,
`ExpandedDockedSearchBar` (1.4.0), `ExpandedDockedSearchBarWithGap`, `ExpandedFullScreenContainedSearchBar` **S**;
`AppBarWithSearch` **X** (1.5.0).
- Use when search is the app's primary focus: a persistent field that expands into results.
- Contained style (current): bar 56 high at rest and focused, full shape, surfaceContainerHigh; margins 24 at rest, 12
  focused; 360–720 wide. Input bodyLarge, icons 24 (the leading one onSurface), avatar 30; 4 from the edge to a 48 icon
  target and 4 from it to the text, 16 with no icons.
- Focused view: background surfaceContainerLow; results full screen on compact, docked from medium: 2 below the bar,
  corners medium 12, 240 high to 2/3 of the screen (1/2 in Compose's gap variant), scrim over the content.
- Results are a list: gaps between groups, labels such as "Recent" or "Contacts", leading icons or avatars.
- Divided style, not recommended: full-screen header 72, docked shape extraLarge 28.
- Leading slot: a navigation button (menu or back) or a plain search icon that does nothing. Focused, it is a back arrow
  that closes the results and restores the bar; with text typed, an X at the end clears it. At most two trailing icons,
  avatar included.
- The bar stays fixed or leaves with the content and returns on scrolling up; results scroll under it.
- Entry: search app bar when search is global and primary; bar under the title for one view's content; icon button when
  secondary. Hint says what is searched ("Search messages"). Its container and the background at least two surface steps
  apart.

## Checkbox
`Checkbox`, `TriStateCheckbox` — **S**. Multiple selection from a list, on/off for an item, consent. Box 18 with 2dp
corners, outline 2, state layer 40, target 48; Change: `CheckboxColors` only. Related options in a list take checkboxes,
not switches; a parent box selects all and goes indeterminate when some are on; tapping it then ticks every child. Box and
label are one target, and the label stays onSurface. Error, ticked or not: box or outline in error, mark in onError, with
the message as text beside it, since the component has none.

## Radio button
`RadioButton` — **S**. One choice from a set; icon 20, state layer 40. Make the whole row selectable
(`Modifier.selectable`, `selectableGroup`). Multiple selection takes checkboxes. Five options or fewer, stacked
vertically, each with its label (onSurface, selected or not) under the group's own title; more, or little room → dropdown
menu. Normally one is preselected; none only when choosing for the person would be wrong (a sensitive or required
answer). A chosen group cannot be emptied: if answering is optional add "None", "Not applicable" or "Clear selection".
Never radios under a radio; checkboxes that refine the chosen option may go under it.

## Switch
`Switch` — **S**. Toggle a setting or feature on/off. Track 52×32, outline 2; handle 16
unchecked (24 with an icon), 24 checked, 28 pressed; icon 16 inside the handle via `thumbContent`; state layer 40. Off:
track surfaceContainerHighest, outline and handle in outline; on: track primary, handle onPrimary.
Change: `SwitchDefaults.colors(...)`, `thumbContent`. Acts at once, no Save; standalone options with a label
saying what "on" does, never "On" or "Off", in onSurface in every state. Two opposing views (list or map) → connected
button group; several related options → checkboxes. Handle icons only plain ones such as check and X; no text inside.

## Sliders
`Slider`, `RangeSlider`, `VerticalSlider` — **S** (stateless overloads deprecated in 1.5.0).
- Continuous or discrete (`steps`, ends count as steps); for volume, brightness, price range.
- Default (XS) track 16 high, full shape; handle 4 wide × 44 high (2 wide when pressed/focused) with 6 gap either side;
  stop indicator 4, 4 from the end. Change: `SliderDefaults.colors`, custom `thumb` and `track`.
- Active track and handle primary, inactive track secondaryContainer, stops onSecondaryContainer (onPrimary on the active
  side).
- Value bubble only while the handle is used, one at a time on a range: inverseSurface with inverseOnSurface labelLarge,
  48×44, 12 above the handle; not needed if the value is already on screen. For an exact value, a number field after the
  slider, both kept in step.
- Sizes XS / S / M / L / XL: track 16 / 24 / 40 / 56 / 96, handle 44 / 44 / 52 / 68 / 108, track corner 8 / 8 / 12 / 16
  / 28; icon inside the track only from M (24 / 24 / 32), never on centred or range sliders; it moves to the inactive side
  at a low value and may change at zero (volume to mute). XL for a hero control only.
- Standard starts at the minimum, centred at a middle default, range has two handles and is never vertical; a vertical one
  has zero at the bottom. Always a text label beside it. Takes effect while dragging; tapping the track jumps there. Keep
  the end stop unless the track has 3:1 against its background or minus and plus icons mark the ends; few stops.

## Date pickers
`DatePicker`, `DateRangePicker`, `DatePickerDialog` — **S**.
- Modes: docked (a field with a calendar under it; the popup is built by hand), modal (dialog), modal input
  (`DisplayMode.Input`). Docked is for medium and expanded windows; on compact use the modal full screen, with X and
  Save.
- Never the modal calendar for a far date such as a birthday: modal input, docked, or a plain field. Ranges scroll months
  vertically; a single date changes month by swiping sideways, and tapping the year opens the year list. The picker never
  scales with the window. Leave out Clear when it is not needed.
- Modal 360 wide × 524 high (Compose draws 568), shape extraLarge 28, elevation 3; header 120, headline headlineLarge
  (range: 128, titleLarge, month names titleSmall); day cell 40×40 full shape; year cell 72×36; date input dialog 328×512.
- Docked calendar: 360×456, corners 16, day cells 48 with a 40 circle, directly under its field.
- Colours: container surfaceContainerHigh; chosen day primary with onPrimary; today a 1 primary outline and number; the
  days between two dates a continuous secondaryContainer band.
- **The date can always be typed**: the modal calendar carries an edit icon that switches to typing, with a calendar icon
  to go back; in a field, the calendar icon opens the calendar and typing stays free.
- Date field: the supporting text gives the format (MM/DD/YYYY); accept dashes, spaces, slashes, dots and leading zeros;
  tidy the date on leaving the field, never add slashes while the person types.
- Change: `DatePickerColors`, shape, tonal elevation, selectable dates, year range.

## Time pickers
`TimePicker` (dial), `TimeInput` (keyboard), `TimePickerDialog`, `VibrantTimePickerDialog` (Expressive), `ScrollField`,
`TimePickerLayoutType` — **S**.
- Dial or input; `is24Hour` from state. `TimePickerDialog` exists since 1.4.0 (before it, a hand-built wrapper around
  `AlertDialog`/`Dialog`); 1.5.0 adds `VibrantTimePickerDialog` and the scrollable picker with `ScrollField`.
- Three kinds: **scroll** (compact, inline, the first choice when the content should stay visible), **input** (keyboard),
  **dial** (dialogs only). Inline first, without a container; if it does not fit, a scroll picker in a menu; a modal last,
  with its container, a scrim, Cancel and OK (tapping the scrim cancels).
- Dial and scroll always offer the switch to input: a keyboard icon goes to it, a clock icon returns to the dial, a swipe
  icon to the scroll one.
- Expressive measures ("vibrant" in Compose), the ones to draw. Modal container surfaceContainer, corners 28, padding 12
  (24 in the horizontal dial), no "Select time" heading. Hour and minute are scroll fields 100×120 (132 wide over a
  vertical dial) with a 16 wide ":" in displayLarge emphasized.
- AM and PM are two separate buttons, 8 apart: 56 wide in a modal, 40 inline, 100 (16 apart) in the horizontal dial.
  Selected primaryContainer, corners 16 (12 inline and horizontal); unselected surfaceContainerLowest, fully round.
- Dial face 256 in surfaceContainerLowest, handle 48, track 2, centre 8. It opens on the hour, and choosing it moves to
  the minutes.
- 24-hour follows the system setting: no AM/PM, so narrower; the dial has 0–11 outside and 12–23 inside.
- Baseline (`TimePickerDialog`), not recommended: time fields 96×80 (input 96×72) in displayLarge (input displayMedium),
  period selector 52×80 vertical or 216×38 horizontal, 24 padding, 24-hour fields 114 wide.
- Only when any minute is valid: preset times → button group or menu. Dial never cut or scrolled: horizontal layout when
  height is short or the window is large, then scroll or input. Errors go below and mark the wrong field.

**Scroll field** (new in Expressive, in Compose): picks a measure by scrolling or typing.
- For numbers and short lists: weight, distance, temperature, a timer. Not for a time of day (time picker) nor long runs
  such as five-digit amounts: widen the interval or use a text field.
- Container surfaceContainerLowest, corners 16 or more, 200 high (120 minimum), at least 100 wide for 1–2 digits, 144 for
  3, 186 for 4. The value in the centre is displayLarge emphasized in onSurface; those above and below displayMedium in
  outline, 16 apart and visibly cropped, so it is clear that it scrolls. On larger windows it may grow with its container.
- **Always a way to type**: a keyboard toggle beside it, or a separate text field. Typing shows a 2 primary outline with
  the value in primary; the error goes below and marks the wrong one.
- The value snaps to the centre; tapping the one above or below (48 target) moves to it.
- Inline; if not, in a non-modal popup; a modal only as a last resort. Several side by side each carry a visible label
  (hours, minutes, seconds).

## Menus
`DropdownMenu`, `DropdownMenuItem`, `ExposedDropdownMenuBox`, `DropdownMenuPopup`, `DropdownMenuGroup`,
`SelectableDropdownMenuItem`, `CheckableDropdownMenuItem` — **S**; `DropdownMenuItemChecked`/`Selected` helpers **E**.
- Temporary list of choices from a trigger (usually an icon button, which keeps its icon and only looks pressed while the
  menu is open); scrolls when long; not lazy.
- **Expressive vertical menu, the one for new designs**: container large 16, 2 padding, groups small 8 with 2 gap; item
  44 high, padding 16/8, 12 between parts, corners 4 (first and last 12 on their outer side, selected 12); icons 20;
  text labelLarge, supporting bodySmall, trailing text labelLarge. Built with `MenuDefaults.groupShape(index, count)`,
  `itemShape(...)`.
- Standard colours: surfaceContainerLow, selected item tertiaryContainer / onTertiaryContainer. Vibrant, sparingly:
  tertiaryContainer, selected tertiary / onTertiary. The selected item also carries a check.
- Baseline menu, still available: surfaceContainer, shape extraSmall 4, elevation 2; items 48 high, 112–280 wide, 12 side
  padding and between parts, icons 24.
- Groups: one or two gaps at most. A menu that scrolls, or a field's dropdown, separates with a divider instead, and a
  scrolling one keeps its scrollbar in sight. An action that cannot run now is disabled, not removed. One action per
  item: no switch or button inside. Multi-select stays open until dismissed.
- Context menu: actions for one element (a photo, selected text), by press and hold, or right click with a pointer.
- Next to its trigger, flipped when it would be cut. Compact with long labels or many items → bottom sheet; medium and up
  → menu. No submenus in Compose. Actions needed all the time → toolbar.

## Tabs
`PrimaryTabRow`, `SecondaryTabRow`, `PrimaryScrollableTabRow`, `SecondaryScrollableTabRow`, `Tab`, `LeadingIconTab` —
**S**; `TabRow`, `ScrollableTabRow` deprecated.
- Primary tabs under the top app bar for main content sections; secondary inside a content area, always below a primary
  row, when a second level is needed. A single level is primary.
- Height 48 (64 with icon and text); indicator 3 (primary, rounded) or 2 (secondary), both in primary; label titleSmall;
  icon 24. The 1 divider is included in those heights (47 and 63 without it). Primary indicator at least 24 long; 8
  between inline icon and text, 4 to a badge.
- Selected: label and icon in primary (primary tabs) or onSurface (secondary); the rest onSurfaceVariant.
- Fixed: four at most, equal widths; on wide windows each as wide as the widest, grouped at the centre or the start while
  the row spans the window. More, or long labels → scrollable, the first tab 52 from the leading edge, never looping.
- Related content at one level, never steps of a sequence. Icons on all tabs or none; short labels: fixed ones may take a
  second line, and if they still do not fit the row scrolls instead of cutting them. Swiping the content changes the tab,
  so nothing else swipes sideways in it. Tabs move with the app bar, never behind it.

## Badges
`Badge`, `BadgedBox` — **S**. Small dot 6; large (with number) 16 high, labelSmall, full shape, error with onError. Four
characters at most, the + included (999+); 4 side padding; up to 34 wide. It overlaps the top trailing corner of the
icon: from that corner to the badge's bottom leading corner, 6 down and 6 in (small), 14 down and 12 in (large, which
grows outwards). In an expanded rail and on a tab with inline text it goes beside the label. The small one where space is
tight (app bars). Gone once the destination is opened. Default colour.

## Progress and loading indicators
`LinearProgressIndicator`, `CircularProgressIndicator` **S** (one overload each deprecated);
`LinearWavyProgressIndicator`, `CircularWavyProgressIndicator` **S**; `LoadingIndicator`, `ContainedLoadingIndicator`
**E**.
- Determinate or indeterminate. Wavy for a more expressive style; flat at small sizes, where the wave is hard to see.
- Loading indicator: waits under five seconds; recommended to replace most indeterminate circular indicators; never
  decorative. 48 container, 38 active shape, a ratio it keeps as it grows with the pane. Bare, in primary; contained,
  onPrimaryContainer on primaryContainer, only over other content or in pull to refresh.
- Active part and end stop in primary, track in secondaryContainer. Linear track 4 (thick 8), stop 4, gap 4; wavy, the
  whole is 10 high (thick 14), amplitude 3, wavelength 40 (indeterminate 20). Circular 40, 48 when wavy, stroke 4,
  amplitude 1.6, wavelength 15; thick 52, stroke 8.
- By expected wait: under 200 ms nothing; 200 ms to 5 s loading indicator; over 5 s progress indicator, and let people
  leave if it is very long.
- One indicator for a group, not one per item; one variant per process across the app. Indeterminate turns determinate
  when the progress is known, but a loading indicator never turns into a progress one.
- Loading and circular 24–240, centred on what loads or in the space where items will appear. Linear along the container's
  edge, 4 in from each end, not under 40 wide. The end stop belongs only to the linear determinate one: keep it unless the
  track has 3:1. At 1% a dot already shows. Inside a button: circular, flat, no track, in the label's colour.
- `WavyLinearProgressIndicator` / `WavyCircularProgressIndicator` do not exist: the word Wavy goes in the middle.

### Pull to refresh
`PullToRefreshBox` **S** (1.3.0), indicator customisable (`containerColor`, `color`) or replaced;
`PullToRefreshDefaults.LoadingIndicator` **E**. For content that changes often, at the top of lists; the loading
indicator takes its container and stays until the refresh ends; pulling back before the threshold cancels. **On phones
too it has a visible twin**: a refresh action in the app bar, its menu or beside the content.

## Snackbar
`SnackbarHost`, `Snackbar` — **S**. Brief message at the bottom, optional single action (Undo). Height 48 (two lines 68),
shape extraSmall 4, elevation 3, opaque inverseSurface; text bodyMedium in inverseOnSurface, action labelLarge in
inversePrimary, never the message's colour.
- Without an action it leaves after 4–10 s; **with an action it stays until used or dismissed**.
  `showSnackbar` does the same by default: `Short` without an action label, `Indefinite` with one.
- One at a time, never stacked; newer information may replace an outdated one at once. One line, two at most on compact;
  no icon, inline link or filled button; an action too long goes on its own line. No "Dismiss" needed. Never the only way
  to do something. It never moves or traps focus.
- Above the FAB, which does not move, the navigation bar and a docked toolbar, never over or behind them. Wide windows:
  one line of 40–60 characters, always at the same start or centre position, not flush to an edge.

## Tooltips
`TooltipBox`, `PlainTooltip`, `RichTooltip` — **X**.
- Plain: labels an icon button; rich: title, text, optional action. Shown on long press or hover.
- Plain for controls without text, one line; useless where a label shows. Rich: subhead on one line, up to two text
  buttons side by side. Nothing critical in either. Gone 1.5 s after leaving; one at a time. Above the element (below it
  in an app bar), 4 away, 8 from bare text; rich at the bottom trailing side. It shifts in steps of 8 to stay on screen
  and never covers its element.
- A persistent rich one opens by tapping, or by itself to present something new (then with a subhead), and stays until
  the person touches something else; not on icon buttons.
- Plain: inverseSurface with inverseOnSurface, shape 4, 24–56 high, 40–320 wide, padding 8×4, bodySmall. Rich:
  surfaceContainer, shape medium 12, elevation 2, padding 12 above, 8 below, 16 at the sides; subhead titleSmall and text
  bodyMedium in onSurfaceVariant, action in primary.

## Dialogs
`AlertDialog`, `BasicAlertDialog` **S** (one `AlertDialog` overload deprecated); `Dialog` (foundation, unstyled).
- For confirming (delete), requesting input, choosing from a list; dialogs interrupt.
- `AlertDialog` slots: icon, title, text, confirm and dismiss buttons. Shape extraLarge 28, elevation 3,
  surfaceContainerHigh, headline headlineSmall, body bodyMedium, icon 24 in secondary. Actions are text buttons in
  primary, both of them: labelLarge, 8 apart, end-aligned.
- 280–560 wide; 24 padding all round; 16 icon–title and title–body, 24 body–actions; centred with an icon, start-aligned
  without.
- Two actions at most: confirm nearest the trailing edge, dismiss before it; a single one only to acknowledge. Long labels
  stack, confirm on top. No third "Learn more": more detail opens inline, or comes before the dialog. Confirm may be
  disabled until a choice is made, dismiss never. Title: a clear question or statement, two lines at most (four at 200%
  text), no apology or bare "Are you sure?". Title and actions stay fixed if the body scrolls. Low or medium importance →
  snackbar.
- Full-screen dialogs: see android-structures.md.

## Bottom sheets
`ModalBottomSheet`, `BottomSheetScaffold`, `SheetState` — **X**; standalone `BottomSheet` **X**; `Scrim`,
`DragHandleShapes`, `VerticalDragHandle` **S**.
- Shape extraLarge top corners (28), drag handle 32×4, elevation 1. Full behaviour and when to use:
  android-structures.md.

## Not certain: say so when a design depends on it

- Material sets no limit on the number of chips in a set or of items in a menu.
- Compose names that are easy to get wrong: use `HorizontalFloatingToolbar` / `VerticalFloatingToolbar`
  (`FloatingToolbar` is not a composable) and `…WavyProgressIndicator`.
