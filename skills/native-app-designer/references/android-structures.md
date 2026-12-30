# Android structures: Material 3 (Expressive) layouts and navigation in Compose

The frames an Android screen is built on: bars, rails, panes, sheets, dialogs, insets, back and folds, by window size.
Components are in `android-components.md`, tokens in `android-foundations.md`.

**Versions.** Compose Material3 **1.5.0** stable and `material3-adaptive-navigation-suite` 1.5.0; Material3
Adaptive (`adaptive`, `adaptive-layout`, `adaptive-navigation`, `adaptive-navigation3`) **1.3.0** stable. Sizes in dp. Stability in those versions: **S** stable, **X** `ExperimentalMaterial3Api`, **A**
`ExperimentalMaterial3AdaptiveApi`. The Expressive composables below (flexible app bars, docked and floating toolbars,
short bar, wide rails, FAB menu) are stable only from Material3 1.5.0; in 1.4 they needed
`@ExperimentalMaterial3ExpressiveApi`. An app on an older Material3 uses the fallbacks in availability.md. Where
Material's recommended measure differs from the one Compose draws, both are given: draw Material's. **(not certain)**
marks what is not confirmed.

## Contents

- Window size classes
- Edge to edge, insets and system bars
- Scaffold
- Top app bars
- Bottom app bar and toolbars
- Navigation bar and short navigation bar
- Navigation rail and wide rail
- Navigation drawers
- NavigationSuiteScaffold
- Canonical layouts
- Bottom sheets
- Dialogs
- FAB and FAB menu
- Search as a structure
- Predictive back
- Foldable postures
- Need → structure
- SDK 36+ and adaptive Compose details
- Not certain: say so when a design depends on it

## Window size classes
| Class | Width | Typical | Height class | Height |
|---|---|---|---|---|
| Compact | < 600dp | 99.96% of phones in portrait | Compact | < 480dp (99.78% of phones in landscape) |
| Medium | 600–839dp | 93.73% of tablets in portrait; most unfolded inner displays in portrait | Medium | 480–899dp (phones portrait, tablets landscape) |
| Expanded | 840–1199dp | 97.22% of tablets in landscape; unfolded inner displays in landscape | Expanded | ≥ 900dp (94.25% of tablets in portrait) |
| Large | 1200–1599dp | large tablets | — | — |
| Extra-large | ≥ 1600dp | desktop displays | — | — |
- Width is usually what matters; check height too: a phone in landscape is usually expanded width with compact height. Two
  panes are possible there if both are short, and bars take little height.
- Classes describe the app's window, not the device; never "isTablet" logic. They change at runtime (rotation,
  split screen, fold, desktop windowing).
- API: `currentWindowAdaptiveInfoV2()` (adaptive 1.3.0) → `windowSizeClass`, with large and extra-large widths by
  default; `currentWindowAdaptiveInfo(supportLargeAndXLargeWidth)` (1.2.0) is deprecated in 1.3.0 and returns them only
  with `true`.
- Design order: if a compact layout exists, design expanded next, then decide medium.
- At each size ask five things: what is revealed, divided, resized, moved or swapped. More space is never the same thing
  made bigger: a row shows its description, a FAB becomes extended, the rail opens. A button inside a card fills it or
  hugs its text, as suits that card.
- The compact layout must also hold up in a bubble (a small floating window), and a phone app may open first at medium or
  large width, in a desktop window.
- Apps targeting Android 16 (API 36): on displays ≥ 600dp smallest width, orientation, aspect-ratio and resizability
  locks are ignored and the app fills the window, without pillarboxing; games are exempt, and a temporary opt-out
  (compatibility mode) ends at target 37. Design every screen for both orientations. Don't stretch elements full width
  on large windows; long lines and stretched buttons read poorly.

## Edge to edge, insets and system bars
- Apps targeting SDK 35 (Android 15) draw under the status and navigation bars: edge-to-edge is enforced. Below that,
  call `enableEdgeToEdge()`. Design every screen with content under transparent bars.
- Status bar: transparent or translucent; translucent when content scrolls under it; set icon style for contrast.
  Opaque bars are a don't.
- Gesture navigation: transparent handle that adapts its colour; never add a background; no touch targets under the
  gesture insets. 3-button navigation: the system adds a translucent scrim; a transparent bar
  is fine when a bottom app bar or navigation bar sits there.
- Insets: `safeDrawing` (most common: keep content clear of system UI), `safeGestures` (keep app gestures clear of
  system gestures), `safeContent` (both); plus `statusBars`, `navigationBars`, `systemBars`, `ime`, `displayCutout`,
  `captionBar`, `systemGestures`, `mandatorySystemGestures`, `tappableElement`, `waterfall`.
- M3 bars handle their own insets: top app bars (top, horizontal), `BottomAppBar` and `NavigationBar` (bottom,
  horizontal), `NavigationRail` and drawer sheets (vertical, start), `ModalBottomSheet` (bottom).
  `Scaffold` passes the rest as content padding.
- Immersive mode may hide the bars; the user must be able to reveal them. Keep inputs above the keyboard.

## Scaffold
`Scaffold` **S**: slots `topBar`, `bottomBar`, `floatingActionButton` (position `FabPosition`), `snackbarHost`, content
with padding. It is the screen frame every structure below plugs into. A design changes what goes in each slot and the
container colour; the slot positions are fixed.

## Top app bars
| Bar | Composable | Status | Height | Title |
|---|---|---|---|---|
| Small | `TopAppBar` (`titleHorizontalAlignment`, `subtitle`) | S | 64 | titleLarge; subtitle labelMedium |
| Centre-aligned | `CenterAlignedTopAppBar`, or `TopAppBar` with `titleHorizontalAlignment = CenterHorizontally` | S | 64 | titleLarge |
| Medium flexible | `MediumFlexibleTopAppBar` | S | 112 expanded; 136 with subtitle; collapses to 64 | headlineMedium; subtitle labelLarge |
| Large flexible | `LargeFlexibleTopAppBar` | S | 120 expanded; 152 with subtitle; collapses to 64 | displaySmall; subtitle titleMedium |
| Medium / Large (baseline) | `MediumTopAppBar`, `LargeTopAppBar` | S | 112 / 152 | headlineSmall / headlineMedium |
| Two rows | `TwoRowsTopAppBar` | S | — | — |
| With search | `AppBarWithSearch` | X | search field 56, full shape | bodyLarge |
- Small: screens with little navigation or few actions. Centre-aligned: a single primary action. Medium/large: more
  prominence for the title. Use medium flexible and large flexible instead of medium and large; they add flexible
  heights, multi-line titles, centring, subtitles and images.
- **Limits**: one action, two at most, most used first; more go in a toolbar, not in an overflow menu, though trailing
  actions may collapse into one as the window narrows. A single main action may be a filled or tonal (wide) icon button,
  alone. The main action changes or leaves the whole page (Send, Save, Edit); what concerns one element goes beside that
  element. Leading: back, or a menu icon that opens the modal rail. Title never truncated: one line in the small bar; a
  long one takes a medium or large flexible bar, two lines at most. Full window width, square corners, never lower than
  its height. The baseline medium and large bars are not recommended, and centre-aligned is now a setting of the small
  one. Never turned into a search bar on scroll.
- Search app bar, for home screens where search is key: hint starts with "Search"; up to two trailing icons on a phone,
  avatar apart, four on large windows; the field fills the space up to 312 wide, then half of any extra. Field in
  surfaceContainer with its hint in onSurfaceVariant; with content under the bar, surfaceContainerHighest; on a darker
  page, surfaceBright. Text on the field at 3:1 or more (4.5:1 in this skill, as for any small text). The leading slot may
  hold the product's logo, decorative or as home or refresh; it never opens the rail.
- An image or logo may replace the title in a small bar.
- Slots: `navigationIcon` (start), `title`, `subtitle`, `actions` (end). Icons 24 in 48 targets; 4 start/end padding;
  avatar 32. Neighbouring icon buttons have no gap: their targets touch. Actions overflow with `AppBarRow` +
  `overflowIndicator`. A contextual bar (selection mode) is the same `TopAppBar` with changed title and actions.
- Scroll: `pinnedScrollBehavior` (never moves), `enterAlwaysScrollBehavior` (hides on scroll down, returns on any scroll
  up), `exitUntilCollapsedScrollBehavior` (medium/large collapse to the small bar and expand only at the top).
- Colour: container surface at rest, surfaceContainer when content is under it; no shadow (the level 2 token is only an
  order in depth). Title and leading icon onSurface; subtitle and trailing icons onSurfaceVariant. The bar may instead
  turn transparent on scroll so that its buttons float over the content: then every icon button needs its own container,
  and Back can take the narrow width.
- May change: colours (`TopAppBarDefaults.topAppBarColors`), alignment, which scroll behaviour, expanded height,
  window insets. Fixed: slot order, heights per variant, icon sizes, inset handling.
- Size classes: the same bars on every class; on expanded layouts each pane may carry its own bar.

## Bottom app bar and toolbars
- `BottomAppBar` **S**: actions start, FAB end, height 80, elevation 2. Not recommended: the docked
  toolbar replaces it.
- Expressive: use the **docked toolbar** `FlexibleBottomAppBar` **S** instead: shorter, with a more flexible
  arrangement; height 64, side padding 16, item spacing 4–32; `AppBarRow` moves extra actions into overflow.
- **Floating toolbar**: `HorizontalFloatingToolbar`, `VerticalFloatingToolbar` **S**, with `FloatingToolbarDefaults`
  (standard and vibrant colours), optional FAB, `FloatingToolbarScrollBehavior` (hide on scroll), exit direction. No
  composable is called just `FloatingToolbar`. Height (horizontal) or width (vertical) 64, full shape, elevation 3, 8
  inner padding, 4 between items, 16 from screen edge (horizontal) / 24 (vertical); attached FAB 56 (medium 80) with 8
  gap.
- Colours. Standard: surfaceContainer, icons onSurfaceVariant, selected secondaryContainer with onSecondaryContainer, its
  FAB secondaryContainer. Vibrant: primaryContainer, icons onPrimaryContainer, selected surfaceContainer with onSurface,
  its FAB tertiaryContainer. A floating one may lose its shadow over plain content.
- When: docked for global actions that stay the same across pages; floating for actions on this page's content. **Never
  a navigation bar and a toolbar together**: the bar on primary pages, the toolbar on the pages under them. A floating
  toolbar may switch between closely related pages, not carry the app's navigation.
- Docked: full width, square corners, 16 minimum at the ends, 32 between items by default, evenly spaced on compact; may
  stay or leave on scroll. From medium, centre everything, or centre the key action and send the rest to the edges; on
  large screens it may be rounded and separate many tools with dividers. Floating: as wide as its items, inside the
  window margins, the rest in an overflow at the trailing end; stays, leaves or collapses to one action (never both at
  once); no square buttons. One emphasised action at most: a filled button or the FAB beside it, never an extended FAB
  or a FAB menu.
- Vertical floating toolbar: from medium up, on the edge opposite the rail, whose items are then centred; no wide
  buttons. Several toolbars only on large windows. Vibrant colours for a temporary mode such as editing.

## Navigation bar and short navigation bar
- Use for three to five equal top-level destinations, compact windows, the same destinations across screens. Fewer than
  three → tabs; more than five → tabs inside a page or the modal expanded rail. Pages, not single tasks.
- Every item has a label of one or two words, never removed, truncated or shrunk, on one line at the normal text size. With
  larger text it may wrap and the bar grows in height, the whole label in sight up to 200 %. Filled icon when active,
  outlined when not. FAB above it, never over it. Reselecting scrolls to the top; no swiping between destinations. May
  hide on scroll, except with a screen reader on. Sheets, dialogs and the keyboard may cover it for a while, nothing for
  good.
- Colours: active icon onSecondaryContainer on its secondaryContainer indicator, active label secondary and bolder than the
  rest; inactive icon and label onSurfaceVariant. A badge sits on the icon's top trailing corner.
- Decide for each product what returning to a destination does, and write it in the notes: keep its scroll, tab and search
  (apps where people switch often), or start afresh.
- `NavigationBar` + `NavigationBarItem` **S**, not recommended, replaced by the short ("flexible") bar: height 80, icon
  24, full-shape (pill) active indicator 64×32, active label onSurface. Container surfaceContainer, like the short one.
- Expressive `ShortNavigationBar` + `ShortNavigationBarItem` **S**: height 64. Vertical items (icon above label,
  indicator 56×32, labelMedium) in compact windows; horizontal items (icon start, indicator 40 high, 16 side padding)
  centred with `ShortNavigationBarArrangement.Centered` in medium windows. Vertical items share the width equally;
  horizontal ones keep a fixed width and the spare space goes to the ends. Never horizontal in compact.
- May change: colours, item icons (filled when selected), labels, badges. Fixed: heights, item layout, indicator
  shape, ordering left to right.
- Size classes: compact → bar; medium → a rail with one pane, the short bar with horizontal items with two panes or when
  height matters less than width; expanded+ → rail. Never on desktop, never with a rail at the same time.

## Navigation rail and wide rail
- Use for top-level destinations that must be reachable anywhere, three to seven destinations, tablet or desktop
  layouts.
- One-word labels, broken over two lines if they must, never truncated or shrunk: whole up to 200 % text, the item growing
  in height. Menu icon and FAB always at the top, the FAB above the items at elevation 0; items at the top or centred
  (centred on tablets). The collapsed rail stays in sight; the expanded one may be hidden behind its menu icon. Outside
  every pane, on the leading edge.
- Colours: container surface, modal surfaceContainer; items as in the navigation bar, the active label in secondary.
- Badge: collapsed, on the icon's top trailing corner; expanded, beside the label.
- It stays fixed while content scrolls vertically; if content passes under it sideways, a divider on its inner edge or a
  slight elevation. A logo at the top must not look like a button nor open the rail.
- `NavigationRail` + `NavigationRailItem` **S**, not recommended, replaced by the collapsed wide rail: 80 wide, header
  slot (FAB or menu), items 64 high (icon above label).
- Expressive `WideNavigationRail` + `WideNavigationRailItem` **S**: collapsed 96 wide (vertical items, indicator
  56×32, labelMedium, 4 between items); expanded 220–360 wide (horizontal items 56 high, labelLarge, the indicator
  hugging icon and label with 16 at each side and 8 between, while the whole width answers the touch); toggled by a menu
  button in the `header`, whose icon changes to say that it now closes. Top space 44; 40 at least from the header to the
  first item.
- `ModalWideNavigationRail` **S**: expanded rail over content with a scrim, large (16) corners, elevation 2;
  `hideOnCollapse = true` makes it a dismissible drawer replacement. With more than five destinations use the modal
  expanded rail; consider it from more than four. Expanding turns the FAB into an extended FAB and may show secondary
  destinations; standard beside the content where there is width (the page reflows to what is left), modal over it where
  there is not.
- May change: header content, colours, item content. Fixed: widths, item layouts, inset handling.

## Navigation drawers
- **Not recommended since M3 Expressive (May 2025): use the expanded rail, standard or modal**. Keep a drawer only in an
  app that already has one: every destination with an icon or none, the most used first, dividers between groups and never
  between single items.
- `ModalNavigationDrawer` + `ModalDrawerSheet`, `DismissibleNavigationDrawer` + `DismissibleDrawerSheet`,
  `PermanentNavigationDrawer` + `PermanentDrawerSheet`, `NavigationDrawerItem` **S**.
- Uses: content categories, account links, feature discovery in complex apps; standard drawers share space, modal
  ones cover content; open by swipe or menu icon.
- Width 360; item (active indicator) 56 high, 336 wide, full shape; sheet end corners 16; modal elevation 1,
  container surfaceContainerLow; headline titleSmall, labels labelLarge.
- Status in code: not deprecated in 1.5.0, but `NavigationSuiteType` has no drawer in its
  preferred set, and the modal wide rail covers the modal-drawer case.

## NavigationSuiteScaffold
- `NavigationSuiteScaffold` **S** (artifact `material3-adaptive-navigation-suite`) shows one navigation component
  chosen from the window and swaps it at runtime; items are declared once.
- Types: `ShortNavigationBarCompact`, `ShortNavigationBarMedium`, `WideNavigationRailCollapsed`,
  `WideNavigationRailExpanded`, `NavigationBar`, `NavigationRail`, `NavigationDrawer`, `None`.
- Preferred logic `NavigationSuiteScaffoldDefaults.navigationSuiteType(adaptiveInfo)`: compact width → short bar
  (compact); tabletop posture or compact height → short bar (medium, horizontal items); otherwise → collapsed wide
  rail.
- Older `calculateFromAdaptiveInfo`: compact width or height, or tabletop → `NavigationBar`; otherwise `NavigationRail`;
  use `navigationSuiteType` instead.
- Override with `layoutType` (medium with two panes needs it, to get the bar). May change: container and content
  colours, per-type item colours, a primary action (FAB) slot aligned to the end by default.

## Canonical layouts
| Layout | For | Compact | Medium | Expanded+ | Compose |
|---|---|---|---|---|---|
| List-detail | Browse a list and open one item (mail, messages, contacts, settings categories) | List or detail, one at a time | One at a time (recommended), or two halves | List and detail side by side | `ListDetailPaneScaffold`, `NavigableListDetailPaneScaffold` (**A**; navigable from adaptive 1.1.0) |
| Supporting pane | Main content plus content meaningful only beside it (comments, related items, tool palettes) | Supporting content below or in a bottom sheet | Below the main pane, full width | Beside it, 360 fixed (412 from large); the main one takes the rest, about two thirds | `SupportingPaneScaffold`, `NavigableSupportingPaneScaffold` (**A**) |
| Feed | Many equivalent items (news, social) | One column | Grid | Grid with spans | `LazyVerticalGrid` with `GridCells.Adaptive(minSize)` |
- List-detail state rules: expanded→narrower keeps the detail visible (with several items selected, the list with its
  selection; if it showed the list before, it returns to it); narrower→expanded with a detail shows both with the item
  selected; with only the list shows list and a placeholder detail.
- **Medium with two panes**: only for light content (settings) or to jump quickly between items. Each takes 50 %, with no
  custom width, and navigation is the bar or the modal rail, not a rail that takes their width. Dense content or
  concentration keeps one pane with the rail.
- **Two equal panes with a rail** (expanded and up): the second keeps 50 % of the window and the rail takes its width from
  the first, so the gap stays at the centre, on the fold.
- **An extra pane**: tools in constant use go beside the content; one short task (checking the basket, answering a comment,
  creating an event) floats over the page at every size; a sheet docked at the bottom becomes floating or goes beside the
  content from medium. In extra-large a side sheet may be the third pane, and the rail stays, collapses or hides.
- **Panes that can be resized**: the handle snaps to 360, 412 or half, and a tap on it (or double tap, or long press) also
  switches sizes, so it is never drag only. Remember the width the person chose, also after rotating; only a supporting
  pane goes back to its default when reopened. A floating pane that can be moved or resized has buttons for it; on large
  windows its scrim is optional.
- Up to three panes (list, detail, extra / main, supporting, extra). Back behaviours: `PopUntilScaffoldValueChange`
  (default), `PopUntilContentChange`, `PopUntilCurrentDestinationChange`, `PopLatest`. A supporting pane opened on a
  small window gets a close X at its top end.
- Adaptive 1.1.0 adds pane expansion (users drag a handle to change the split); 1.2.0 the "reflow" (a pane moves
  under another) and "levitate" (a pane floats over another, with shadow) adapt strategies; 1.3.0 pane margins and
  edge-to-edge. Pane spacing and widths are the scaffold's; a design picks which panes exist and their content.
- The scaffolds are still experimental (`ExperimentalMaterial3AdaptiveApi`) in adaptive 1.3.0.
- **Two ways to build list-detail; the design is the same.** A design names the pattern and its panes, and the notes
  say: with Navigation 3, `ListDetailSceneStrategy` (`rememberListDetailSceneStrategy`, artifact
  `androidx.compose.material3.adaptive:adaptive-navigation3`); otherwise `NavigableListDetailPaneScaffold`, which wraps
  `ListDetailPaneScaffold` and adds navigation and predictive back animations.
- **For whoever builds a multi-pane screen** (rules for the build, not the drawing): the adaptive scaffolds
  (`NavigationSuiteScaffold`, `ListDetailPaneScaffold`) do not pass their `PaddingValues` to the content inside, so each
  screen applies its own insets (a list through `contentPadding`), and never `safeDrawingPadding` on the scaffold
  itself; a `Scaffold`'s `innerPadding` is applied once and consumed (`consumeWindowInsets`); the detail pane shows no
  back arrow while the list is beside it.

## Bottom sheets
- `ModalBottomSheet` (**X**): secondary content anchored to the bottom, over a scrim; partial height then full when
  dragged (`skipPartiallyExpanded = false`), dismissed by drag, scrim tap or back. `BottomSheetScaffold` (**X**):
  standard sheet that coexists with content.
- Top corners 28, drag handle 32×4 in onSurfaceVariant at 40 %, elevation 1, container surfaceContainerLow. In 1.5.0
  anchors are explicit (no automatic removal of the partial state) and drags follow the motion scheme.
- May change: shape, colours, scrim colour, drag handle, partial-state use. Fixed: anchoring to bottom, predictive
  back animation, inset handling.
- Width: full up to 640, then capped at 640 with 56 margins at top and sides; top margin 72 on narrower windows; drag
  handle with 16 above and below (22 in Compose); the 640 is also Compose's `SheetMaxWidth`
- A modal sheet opens at half the screen height at most and can be pulled up to full; its content then scrolls inside.
  Full height shows a close affordance; a standard sheet at full height shows an app bar with a collapse icon that takes it
  back to its first position. Tapping the handle steps through the heights; the scrim always closes. A sheet with several
  heights and no handle needs a button that changes the height: dragging is never the only way. Use a modal one
  instead of a menu or a simple dialog on phones when items are many or need icons and descriptions; the standard one
  for content used along with the screen (a player, map details).
- Size classes: on compact, the home for supporting content and short tasks; from medium, when there is room beside the
  content, it can become a side sheet. For long or complex work from medium up, a floating sheet that stays.
- **Side sheet**: standard (beside the content, which shrinks) on medium and up; modal on compact. 400 wide at most, 24
  side padding, trailing edge (left in right-to-left), full height; always a close button; scrolls vertically only, by
  itself. Standard: surface, level 0, square corners, no scrim. Modal: surfaceContainerLow, level 1, only the inner
  corners rounded, at 16, over a scrim. Detached: inset 16, all corners 16.
- What it holds: headline titleLarge in onSurfaceVariant, close at the end, a back arrow at the start (side padding 16
  there) when it has a second level; 12 between these. Actions at the start side of a bottom area 72 high, 16 above and
  24 below, separated by a divider. Predictive back detaches it from the top and bottom edges. A side sheet composable
  does not exist in 1.5.0 (only the experimental static `BottomSheet`/`Sheet`).

## Dialogs
- `AlertDialog` **S**: interrupts for a decision — confirm a destructive action, request short input, choose from a
  list; slots icon, title, text, confirm and dismiss. 28 corners, level 3, headline headlineSmall, container
  surfaceContainerHigh.
- `Dialog` (unstyled) for complex content; the app sets size and shape; background dims. Don't place
  dialogs over a fold hinge; reposition them so they are reachable on large displays.
- **Full-screen dialog**: no Material 3 composable; built from `Dialog` with `DialogProperties(usePlatformDefaultWidth
  = false)` plus a `Scaffold` and top app bar. For a task of several steps with inputs, changes
  not saved at once, or pickers opened from it. **Compact only: from medium it is a basic dialog**, 560 wide at most.
- Its bar: 56 high, close X as the only navigation, the confirm action as a text button with a precise verb (Save, Send,
  Create), never disabled; 24 padding, square corners. A long title goes in the content. Closing with unsaved changes asks
  to discard in a basic dialog; confirming does not. Field errors inline, all at once; a failed save in a dialog.
  Title titleLarge; the bar goes from surface to surfaceContainer on scroll. It may also carry a bottom action bar, 56 high.
- Basic dialogs sit centred on a scrim; on large windows they may move, 56 from the edges.

## FAB and FAB menu
- One primary action per screen, in `Scaffold.floatingActionButton`: bottom end on compact and medium; in the rail's
  header from expanded, or on medium if the screen already has a rail. Medium FAB (80) recommended for most cases, best
  on compact and medium windows.
- `FloatingActionButtonMenu` **S**: two to six related actions from the FAB; replaces speed dial; not with extended
  FABs, a toolbar or a navigation rail.
- A FAB stays put while the page scrolls (an extended one may collapse); `Modifier.animateFloatingActionButton` hides and
  shows it when the page or tab changes.
- Sizes and shapes: android-components.md.

## Search as a structure
- `SearchBar` (**S**) when search is the main activity: a persistent field that expands into a results view.
  `AppBarWithSearch` (**X**, 1.5.0) puts the field in the top app bar; `ExpandedFullScreenSearchBar` and
  `ExpandedDockedSearchBar` (**S**, 1.4.0) are its two results surfaces.
- Size classes: full-screen results on compact; docked results under the field from medium. The bar
  stays in its pane, near what it searches; as a destination of its own it can sit in the navigation bar.
- Search and the modal sheet animate predictive back automatically from Material3 1.3.0, on Android 14+.

## Predictive back
- System animations: back-to-home, cross-task, cross-activity. On Android 15+ they show for apps migrated to the
  supported back APIs; on Android 13–14 only behind a developer option. For apps targeting Android 16 (API 36) running
  on Android 16+, they are on by default and `onBackPressed` is no longer called;
  `android:enableOnBackInvokedCallback="false"` opts out.
  
- Navigation Compose 2.8.0+ cross-fades screens by default and supports custom pop transitions. Material3 1.3.0+, on
  Android 14+: `SearchBar` and `ModalBottomSheet` animate automatically; drawers as opt-in, when `drawerState` is
  passed. The navigable pane scaffolds (adaptive 1.1.0+) animate pane changes. In a rail it closes only the modal
  expanded one.
- Design rule: every screen, sheet, drawer and pane must be leavable by the back gesture; no custom back buttons
  beyond the top app bar's navigation icon. Intercepting back at the root disables back-to-home.

## Foldable postures
- Postures: folded, open flat, half opened — **tabletop** (horizontal fold) or **book** (vertical fold). APIs:
  `FoldingFeature` (`State.FLAT`, `HALF_OPENED`; `occlusionType`), and in Compose
  `currentWindowAdaptiveInfoV2().windowPosture` → `Posture.isTabletop`, `hingeList` of `HingeInfo`.
- Keep controls and text off the fold; don't let dialogs or menus cover it; split content top/bottom in tabletop,
  left/right in book. In tabletop, `NavigationSuiteScaffold` switches to a bar.
- Unfolded landscape suits two panes with a rail; folded suits one column with a bar; preserve state across fold
  changes. Rear display and dual-screen modes exist (`WindowAreaController`).

## Need → structure
| Need | Compact (< 600) | Medium (600–839) | Expanded (840+) |
|---|---|---|---|
| A few (3–5) equal top-level destinations | `ShortNavigationBar` (vertical items) or `NavigationBar`, via `NavigationSuiteScaffold` | One pane: collapsed `WideNavigationRail`; two panes: short bar with horizontal items | Collapsed or expanded `WideNavigationRail` (`NavigationRail`) |
| Many destinations (6+) | Bar with the main 3–5 plus a `ModalWideNavigationRail` from a menu icon | `ModalWideNavigationRail` from the rail's menu button | Expanded `WideNavigationRail` (up to 7 in a rail; more, or secondary ones, when expanded) |
| Browse a list and open one item | `NavigableListDetailPaneScaffold`: list, then detail full screen; back returns | Same, one pane at a time; two halves only to jump quickly between items | List and detail side by side |
| Main view with supporting content | `NavigableSupportingPaneScaffold`: supporting below or in a `ModalBottomSheet` | Supporting below the main pane | Supporting beside it, 360 fixed (412 from large) |
| A short self-contained task | `ModalBottomSheet`; full-screen dialog when it has inputs or several steps | `Dialog` or sheet | `Dialog` or supporting pane |
| A decision that interrupts | `AlertDialog` | `AlertDialog` | `AlertDialog` |
| Settings | List of categories (`ListItem`) with a `TopAppBar`; detail pushed | List-detail, one pane or two halves | List-detail (categories / preferences) |
| Search as the main activity | `SearchBar`/`AppBarWithSearch` expanding to `ExpandedFullScreenSearchBar` | Docked results | `ExpandedDockedSearchBar`, or results in a list-detail |
| One primary action on a screen | FAB (medium) in `Scaffold`, or a filled button at the content's end | FAB, or FAB in the rail header | FAB in the rail header, or a button in the pane |

Between sizes, swap a component only for one that does the same job: bar for rail, bottom sheet for menu, full-screen
dialog for basic one. Never a button for a chip or a menu, and take care between list rows and cards.

## SDK 36+ and adaptive Compose details
- **Full-screen edge-to-edge `Dialog`**: requires **both** `usePlatformDefaultWidth = false` and
  `decorFitsSystemWindows = false` in `DialogProperties` with `Modifier.fillMaxSize()`.
- **Multi-pane Navigation 3**: use `ListDetailSceneStrategy` and `SupportingPaneSceneStrategy` (`adaptive-navigation3`)
  instead of legacy `ListDetailPaneScaffold`/`SupportingPaneScaffold`; deactivate full-screen mobile detail mode when
  displaying multi-pane.
- **Predictive back (SDK 36+)**: use `androidx.navigationevent` (`NavigationBackHandler`,
  `rememberNavigationEventState`, `rememberNavigationEventDispatcherOwner` — never bind one state to multiple active
  handlers).
- **Edge-to-edge & IME**: on Android 16 (API 36), the edge-to-edge opt-out is disabled. Prefer
  `Modifier.fitInside(WindowInsetsRulers.Ime.current)` over `imePadding()` (with
  `android:windowSoftInputMode="adjustResize"` in the manifest), and set `window.isNavigationBarContrastEnforced =
  false` when a bottom bar extends to the edge.
- **Anti-letterboxing (API 36+)**: remove `resizeableActivity="false"`, fixed `screenOrientation`,
  `minAspectRatio`/`maxAspectRatio`, and runtime `requestedOrientation`.
- **Dirty bottom-sheet guard**: when a sheet has unsaved edits, disable gesture/back/outside dismiss via
  `ModalBottomSheetProperties(shouldDismissOnBackPress = false, shouldDismissOnClickOutside = false)` +
  `sheetGesturesEnabled = false` and provide an explicit Close/Cancel button that confirms.
- **Secure text fields**: always use non-saveable `remember { TextFieldState() }` for `SecureTextField` / passwords
  (never `rememberTextFieldState()`, which persists to `Bundle`).

## Not certain: say so when a design depends on it

- Hiding the collapsed rail: Material advises against it, yet accepts it on a secondary destination whose back button leads
  to the main one. Keep it in sight unless that page needs the width.
