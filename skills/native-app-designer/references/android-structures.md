# Android structures: Material 3 (Expressive) layouts and navigation in Compose

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-12-01 by a second reader and corrected at the sources.

**Versions.** Compose Material3 **1.5.0** stable (2026-11-18) and `material3-adaptive-navigation-suite` 1.5.0
`[API · m3rel, navsuite-api]`; Material3 Adaptive (`adaptive`, `adaptive-layout`, `adaptive-navigation`,
`adaptive-navigation3`) **1.3.0** stable (2026-08-12), 1.4.0-alpha03 latest `[API · adrel]`. Token numbers from androidx
commit `76990c62ac` (2026-11-24, tokens `// VERSION: 41.1.19`; versions per file in android-foundations.md), dp values
identical to the 1.5.0 release day `[API · tokens]`. Stability: **S** stable, **X** `ExperimentalMaterial3Api`,
**A** `ExperimentalMaterial3AdaptiveApi`, read from the frozen API files `1.5.0-beta01.txt` (material3,
navigation suite) and `1.3.0-beta01.txt` (adaptive) `[API · api150, adapt-api]`. The Expressive composables below
(flexible app bars, docked and floating toolbars, short bar, wide rails, FAB menu) are stable only from Material3
1.5.0; in 1.4 they needed `@ExperimentalMaterial3ExpressiveApi` `[API · m3rel]`. An app on an older Material3 uses
the fallbacks in availability.md.

## Contents

- Sources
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
- Verified SDK 36+ & Adaptive Compose updates (2026-12-16)
- Not found or unchecked

## Sources
| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| m3rel | Compose Material3 releases | https://developer.android.com/jetpack/androidx/releases/compose-material3 | 1.5.0, 2026-11-18 | 2026-11-30 |
| adrel | Material3 Adaptive releases | https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive | 1.3.0, 2026-08-12 | 2026-11-30 |
| api150 / navsuite-api / adapt-api | API signature files | androidx `compose/material3/{material3,material3-adaptive-navigation-suite}/api/1.5.0-beta01.txt`, `compose/material3/adaptive/*/api/1.3.0-beta01.txt` | frozen APIs | 2026-11-30 |
| tokens / src | Token files and source | androidx `compose/material3/...` at `76990c62ac` / `ac364f3c7f5` | 41.1.19 | 2026-11-30 |
| appbars | App bars | https://developer.android.com/develop/ui/compose/components/app-bars | no date shown | 2026-11-30 |
| navbar | Navigation bar | https://developer.android.com/develop/ui/compose/components/navigation-bar | no date shown | 2026-11-30 |
| rail | Navigation rail | https://developer.android.com/develop/ui/compose/components/navigation-rail | no date shown | 2026-11-30 |
| drawer | Navigation drawer | https://developer.android.com/develop/ui/compose/components/drawer | no date shown | 2026-11-30 |
| suite | Build adaptive navigation | https://developer.android.com/develop/ui/compose/layouts/adaptive/build-adaptive-navigation | no date shown | 2026-11-30 |
| wsc | Use window size classes | https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes | no date shown | 2026-11-30 |
| adaptive / dos | Adaptive layouts; dos and don'ts | https://developer.android.com/develop/ui/compose/layouts/adaptive , .../adaptive/adaptive-dos-and-donts | no date shown | 2026-11-30 |
| canon | Canonical layouts | https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts | no date shown | 2026-11-30 |
| listdetail | Build a list-detail layout | https://developer.android.com/develop/ui/compose/layouts/adaptive/list-detail | no date shown | 2026-11-30 |
| supporting | Build a supporting pane layout | https://developer.android.com/develop/ui/compose/layouts/adaptive/build-a-supporting-pane-layout | no date shown | 2026-11-30 |
| fold / foldmodes | Foldables | .../adaptive/foldables/learn-about-foldables , .../support-foldable-display-modes | no date shown | 2026-11-30 |
| insets / m3insets | Window insets; Material insets | https://developer.android.com/develop/ui/compose/system/insets , .../system/material-insets | no date shown | 2026-11-30 |
| sysbars | System bars (design) | https://developer.android.com/design/ui/mobile/guides/foundations/system-bars | no date shown | 2026-11-30 |
| pb / pbcompose | Predictive back | https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture , .../compose/system/predictive-back-setup | no date shown | 2026-11-30 |
| layout | Layout basics | https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-basics | no date shown | 2026-11-30 |
| sheets / sheetspartial | Bottom sheets | .../compose/components/bottom-sheets , /bottom-sheets-partial | no date shown | 2026-11-30 |
| dialog / fab / fabmenu / scaffold / search / app-bars-dynamic / theming | Component pages | .../compose/components/{dialog,fab,fab-menu,scaffold,search-bar,app-bars-dynamic}, .../designsystems/material3 | no date shown | 2026-11-30 |
| a16 | Android 16 behavior changes (apps targeting 36) | https://developer.android.com/about/versions/16/behavior-changes-16 | Android 16 | 2026-12-01 |
| ref | Kotlin API reference | https://developer.android.com/reference/kotlin/androidx/compose/material3/ + symbol (`currentWindowAdaptiveInfo`, `…V2`, `ListDetailPaneScaffold`, `VerticalFloatingToolbar`) | current reference | 2026-12-01 |

`/compose/layouts/insets` returns 404; the page lives at `/compose/system/insets`.

## Window size classes
| Class | Width | Typical | Height class | Height |
|---|---|---|---|---|
| Compact | < 600dp | 99.96% of phones in portrait | Compact | < 480dp (99.78% of phones in landscape) |
| Medium | 600–839dp | 93.73% of tablets in portrait; most unfolded inner displays in portrait | Medium | 480–899dp (phones portrait, tablets landscape) |
| Expanded | 840–1199dp | 97.22% of tablets in landscape; unfolded inner displays in landscape | Expanded | ≥ 900dp (94.25% of tablets in portrait) |
| Large | 1200–1599dp | large tablets | — | — |
| Extra-large | ≥ 1600dp | desktop displays | — | — |
`[API · wsc]`
- Width is usually what matters; check height too: a phone in landscape is medium width but compact height, where two
  panes are impractical `[Guideline · wsc]`.
- Classes describe the app's window, not the device; never "isTablet" logic. They change at runtime (rotation,
  split screen, fold, desktop windowing) `[Guideline · wsc]`.
- API: `currentWindowAdaptiveInfoV2()` (adaptive 1.3.0) → `windowSizeClass`, with large and extra-large widths by
  default; `currentWindowAdaptiveInfo(supportLargeAndXLargeWidth)` (1.2.0) is deprecated in 1.3.0 and returns them
  only with `true` `[API · ref, adrel]`. The wsc page's sample still calls the deprecated one `[API · wsc]`.
- Design order: if a compact layout exists, design expanded next, then decide medium `[Guideline · wsc]`.
- Apps targeting Android 16 (API 36): on displays ≥ 600dp smallest width, orientation, aspect-ratio and resizability
  locks are ignored and the app fills the window, without pillarboxing; games are exempt, and a temporary opt-out
  (compatibility mode) ends at target 37 `[API · a16]`. Design every screen for both orientations `[Inferred]`. Don't stretch elements full width on large
  windows; long lines and stretched buttons read poorly `[Guideline · dos]`.

## Edge to edge, insets and system bars
- Apps targeting SDK 35 (Android 15) draw under the status and navigation bars: edge-to-edge is enforced. Below that,
  call `enableEdgeToEdge()` `[API · insets, sysbars]`. Design every screen with content under transparent bars.
- Status bar: transparent or translucent; translucent when content scrolls under it; set icon style for contrast.
  Opaque bars are a don't `[Guideline · sysbars]`.
- Gesture navigation: transparent handle that adapts its colour; never add a background; no touch targets under the
  gesture insets `[Guideline · sysbars]`. 3-button navigation: the system adds a translucent scrim; a transparent bar
  is fine when a bottom app bar or navigation bar sits there `[Guideline · sysbars]`.
- Insets: `safeDrawing` (most common: keep content clear of system UI), `safeGestures` (keep app gestures clear of
  system gestures), `safeContent` (both); plus `statusBars`, `navigationBars`, `systemBars`, `ime`, `displayCutout`,
  `captionBar`, `systemGestures`, `mandatorySystemGestures`, `tappableElement`, `waterfall` `[API · insets]`.
- M3 bars handle their own insets: top app bars (top, horizontal), `BottomAppBar` and `NavigationBar` (bottom,
  horizontal), `NavigationRail` and drawer sheets (vertical, start), `ModalBottomSheet` (bottom) `[API · m3insets]`.
  `Scaffold` passes the rest as content padding `[API · m3insets]`.
- Immersive mode may hide the bars; the user must be able to reveal them. Keep inputs above the keyboard
  `[Guideline · sysbars, layout]`.

## Scaffold
`Scaffold` **S**: slots `topBar`, `bottomBar`, `floatingActionButton` (position `FabPosition`), `snackbarHost`,
content with padding `[API · scaffold, api150]`. It is the screen frame every structure below plugs into
`[API · appbars]`. A design changes what goes in each slot and the container colour; the slot positions are fixed
`[Inferred]`.

## Top app bars
| Bar | Composable | Status | Height | Title |
|---|---|---|---|---|
| Small | `TopAppBar` (`titleHorizontalAlignment`, `subtitle`) | S | 64 | titleLarge; subtitle labelMedium |
| Centre-aligned | `CenterAlignedTopAppBar`, or `TopAppBar` with `titleHorizontalAlignment = CenterHorizontally` | S | 64 | titleLarge |
| Medium flexible | `MediumFlexibleTopAppBar` | S | 112 expanded; 136 with subtitle; collapses to 64 | headlineMedium; subtitle labelLarge |
| Large flexible | `LargeFlexibleTopAppBar` | S | 120 expanded; 152 with subtitle `[Inferred from token names]`; collapses to 64 | displaySmall; subtitle titleMedium |
| Medium / Large (baseline) | `MediumTopAppBar`, `LargeTopAppBar` | S | 112 / 152 | headlineSmall / headlineMedium |
| Two rows | `TwoRowsTopAppBar` | S | — | — |
| With search | `AppBarWithSearch` | X | search field 56, full shape | bodyLarge |
`[API · appbars, api150, tokens, src]`
- Small: screens with little navigation or few actions. Centre-aligned: a single primary action. Medium/large: more
  prominence for the title `[Guideline · appbars]`. Medium flexible and large flexible "are recommended over" medium
  and large; they add flexible heights, multi-line titles, centring, subtitles and images `[Guideline · appbars]`.
- Slots: `navigationIcon` (start), `title`, `subtitle`, `actions` (end) `[API · appbars]`. Icons 24 in 48 targets;
  4 start/end padding; avatar 32 `[API · tokens]`. Actions overflow with `AppBarRow` + `overflowIndicator`
  `[API · appbars, api150]`. A contextual bar (selection mode) is the same `TopAppBar` with changed title and actions
  `[API · app-bars-dynamic]`.
- Scroll: `pinnedScrollBehavior` (never moves), `enterAlwaysScrollBehavior` (hides on scroll down, returns on any
  scroll up), `exitUntilCollapsedScrollBehavior` (medium/large collapse to the small bar and expand only at the top)
  `[API · appbars]`. Elevation 0 at rest, level 2 (3dp, tonal) when content is under it `[API · tokens]`.
- May change: colours (`TopAppBarDefaults.topAppBarColors`), alignment, which scroll behaviour, expanded height,
  window insets. Fixed: slot order, heights per variant, icon sizes, inset handling `[API · api150, appbars]`.
- Size classes: the same bars on every class; on expanded layouts each pane may carry its own bar `[Inferred]`.

## Bottom app bar and toolbars
- `BottomAppBar` **S**: actions start, FAB end, height 80, elevation 2 `[API · appbars, tokens]`.
- Expressive: use the **docked toolbar** `FlexibleBottomAppBar` **S** instead: "shorter height and more flexible"
  arrangement; height 64, side padding 16, item spacing 4–32; `AppBarRow` moves extra actions into overflow
  `[Guideline · appbars; API · tokens]`.
- **Floating toolbar**: `HorizontalFloatingToolbar`, `VerticalFloatingToolbar` **S**, with `FloatingToolbarDefaults`
  (standard and vibrant colours), optional FAB, `FloatingToolbarScrollBehavior` (hide on scroll), exit direction
  `[API · api150, ref]`. The 1.5.0 notes say `FloatingToolbar`; no composable has that name `[API · m3rel, ref]`. Height (horizontal) or width (vertical) 64, full shape, elevation 3, 8 inner padding, 4 between
  items, 16 from screen edge (horizontal) / 24 (vertical); attached FAB 56 (medium 80) with 8 gap
  `[API · tokens]`. No guide page exists (`components/toolbar` returned 404 on 2026-11-30).
- When: docked toolbar for a screen's actions on compact windows; floating toolbar for contextual actions over
  content (editor, viewer) that can hide on scroll `[Inferred]`. A bottom toolbar is not navigation: destinations go
  in the navigation bar `[Inferred · navbar]`.

## Navigation bar and short navigation bar
- Use for three to five equal top-level destinations, compact windows, the same destinations across screens
  `[Guideline · navbar]`.
- `NavigationBar` + `NavigationBarItem` **S**: height 80, icon 24, full-shape (pill) active indicator `[API · tokens, src]`. Container surfaceContainer, indicator secondaryContainer `[API · tokens]`.
- Expressive `ShortNavigationBar` + `ShortNavigationBarItem` **S**: height 64. Vertical items (icon above label,
  indicator 56×32, labelMedium) in compact windows; horizontal items (icon start, indicator 40 high, 16 side padding)
  centred with `ShortNavigationBarArrangement.Centered` in medium windows `[Guideline · navbar; API · tokens]`.
- May change: colours, item icons (filled when selected), labels, badges. Fixed: heights, item layout, indicator
  shape, ordering left to right `[API · api150, tokens]`.
- Size classes: compact → bar; medium → short bar with horizontal items or a rail; expanded+ → rail
  `[Guideline · navbar, suite]`.

## Navigation rail and wide rail
- Use for top-level destinations that must be reachable anywhere, three to seven destinations, tablet or desktop
  layouts `[Guideline · rail]`.
- `NavigationRail` + `NavigationRailItem` **S**: 80 wide, header slot (FAB or menu), items 64 high (icon above label)
  `[API · rail, tokens, src]`.
- Expressive `WideNavigationRail` + `WideNavigationRailItem` **S**: collapsed 96 wide (vertical items, indicator
  56×32, labelMedium); expanded 220–360 wide (horizontal items 56 high, labelLarge); toggled by a menu button in the
  `header`, top space 44 `[Guideline · rail; API · tokens]`.
- `ModalWideNavigationRail` **S**: expanded rail over content with a scrim, large (16) corners, elevation 2;
  `hideOnCollapse = true` makes it a dismissible drawer replacement. With more than four destinations consider the
  modal expanded rail `[Guideline · rail; API · tokens]`.
- May change: header content, colours, item content. Fixed: widths, item layouts, inset handling
  `[API · api150, tokens]`.

## Navigation drawers
- `ModalNavigationDrawer` + `ModalDrawerSheet`, `DismissibleNavigationDrawer` + `DismissibleDrawerSheet`,
  `PermanentNavigationDrawer` + `PermanentDrawerSheet`, `NavigationDrawerItem` **S** `[API · api150]`.
- Uses: content categories, account links, feature discovery in complex apps; standard drawers share space, modal
  ones cover content; open by swipe or menu icon `[Guideline · drawer]`.
- Width 360; item (active indicator) 56 high, 336 wide, full shape; sheet end corners 16; modal elevation 1,
  container surfaceContainerLow; headline titleSmall, labels labelLarge `[API · tokens]`.
- Status: not deprecated in 1.5.0, but Expressive replaces it in practice: `NavigationSuiteType` has no drawer in its
  preferred set, and the modal wide rail covers the modal-drawer case `[API · navsuite-api, src; Inferred]`.

## NavigationSuiteScaffold
- `NavigationSuiteScaffold` **S** (artifact `material3-adaptive-navigation-suite`) shows one navigation component
  chosen from the window and swaps it at runtime; items are declared once `[API · suite, navsuite-api]`.
- Types: `ShortNavigationBarCompact`, `ShortNavigationBarMedium`, `WideNavigationRailCollapsed`,
  `WideNavigationRailExpanded`, `NavigationBar`, `NavigationRail`, `NavigationDrawer`, `None` `[API · navsuite-api]`.
- Preferred logic `NavigationSuiteScaffoldDefaults.navigationSuiteType(adaptiveInfo)`: compact width → short bar
  (compact); tabletop posture or compact height → short bar (medium, horizontal items); otherwise → collapsed wide
  rail `[API · src]`.
- Older `calculateFromAdaptiveInfo`: compact width or height, or tabletop → `NavigationBar`; otherwise
  `NavigationRail`; the source recommends `navigationSuiteType` instead `[API · suite, src]`.
- Override with `layoutType` (the guide's example uses a drawer from expanded width) `[API · suite]`. May change:
  container and content colours, per-type item colours, a primary action (FAB) slot aligned to the end by default
  `[API · suite, src]`.

## Canonical layouts
| Layout | For | Compact | Medium | Expanded+ | Compose |
|---|---|---|---|---|---|
| List-detail | Browse a list and open one item (mail, messages, contacts, settings categories) | List or detail, one at a time | One at a time | List and detail side by side | `ListDetailPaneScaffold`, `NavigableListDetailPaneScaffold` (**A**; navigable from adaptive 1.1.0) |
| Supporting pane | Main content plus content meaningful only beside it (comments, related items, tool palettes) | Supporting content below or in a bottom sheet | Split 50/50 | 70% main / 30% supporting | `SupportingPaneScaffold`, `NavigableSupportingPaneScaffold` (**A**) |
| Feed | Many equivalent items (news, social) | One column | Grid | Grid with spans | `LazyVerticalGrid` with `GridCells.Adaptive(minSize)` |
`[Guideline · canon; API · adapt-api]`
- List-detail state rules: expanded→narrower keeps the detail visible; narrower→expanded with a detail shows both
  with the item selected; with only the list shows list and a placeholder detail `[Guideline · canon]`.
- Up to three panes (list, detail, extra / main, supporting, extra) `[API · listdetail, supporting]`. Back behaviours:
  `PopUntilScaffoldValueChange` (default), `PopUntilContentChange`, `PopUntilCurrentDestinationChange`, `PopLatest`
  `[API · listdetail]`. A supporting pane opened on a small window gets a close X at its top end
  `[Guideline · supporting]`.
- Adaptive 1.1.0 adds pane expansion (users drag a handle to change the split); 1.2.0 the "reflow" (a pane moves
  under another) and "levitate" (a pane floats over another, with shadow) adapt strategies; 1.3.0 pane margins and
  edge-to-edge `[API · adrel]`. Pane spacing and widths are the scaffold's; a design picks which panes exist and their content
  `[Inferred]`.
- The scaffolds are still experimental (`ExperimentalMaterial3AdaptiveApi`) in adaptive 1.3.0 `[API · adapt-api, ref]`.
- **Two official ways to build list-detail; the design is the same.** Read on 2026-12-01: the list-detail page
  recommends `NavigableListDetailPaneScaffold` («simplifies implementing a list-detail layout»; it «wraps
  `ListDetailPaneScaffold` and adds built-in navigation and predictive back animations») and never mentions
  Navigation 3 `[API · listdetail]`. The Navigation 3 pages offer the same pattern as a scene: «the
  `androidx.compose.material3.adaptive:adaptive-navigation3` artifact provides a `ListDetailSceneStrategy`», with
  `rememberListDetailSceneStrategy` `[API · https://developer.android.com/guide/navigation/navigation-3/custom-layouts]`.
  Neither page says which to prefer. Google's own agent skill (`android/skills`, `jetpack-compose/adaptive`, read in
  `skill-reference/`) tells its agent to use the Navigation 3 scene and not the scaffolds. So a design names the
  pattern and its panes, and the notes say: with Navigation 3, `ListDetailSceneStrategy`; otherwise
  `NavigableListDetailPaneScaffold`.
- **For whoever builds a multi-pane screen** (Google's own skill `android/skills`, `system/edge-to-edge` and
  `jetpack-compose/adaptive`, read in `skill-reference/`; rules for the build, not the drawing): the adaptive
  scaffolds (`NavigationSuiteScaffold`, `ListDetailPaneScaffold`) «don't propagate PaddingValues to their inner
  contents», so each screen applies its own insets (a list through `contentPadding`), and never
  `safeDrawingPadding` on the scaffold itself; a `Scaffold`'s `innerPadding` is applied once and consumed
  (`consumeWindowInsets`); the detail pane shows no back arrow while the list is beside it.

## Bottom sheets
- `ModalBottomSheet` (**X**): secondary content anchored to the bottom, over a scrim; partial height then full when
  dragged (`skipPartiallyExpanded = false`), dismissed by drag, scrim tap or back `[API · sheets, sheetspartial]`.
  `BottomSheetScaffold` (**X**): standard sheet that coexists with content `[API · api150]`.
- Top corners 28, drag handle 32×4, elevation 1, container surfaceContainerLow `[API · tokens]`. In 1.5.0 anchors are
  explicit (no automatic removal of the partial state) and drags follow the motion scheme `[API · m3rel]`.
- May change: shape, colours, scrim colour, drag handle, partial-state use. Fixed: anchoring to bottom, predictive
  back animation, inset handling `[API · api150, pbcompose]`.
- Size classes: on compact, the home for supporting content and short tasks; on expanded the same content becomes a
  supporting pane or side sheet `[Guideline · canon; Inferred]`. A side sheet composable does not exist in 1.5.0
  (only the experimental static `BottomSheet`/`Sheet`) `[API · api150, m3rel]`.

## Dialogs
- `AlertDialog` **S**: interrupts for a decision — confirm a destructive action, request short input, choose from a
  list; slots icon, title, text, confirm and dismiss `[Guideline · dialog]`. 28 corners, level 3, headline
  headlineSmall, container surfaceContainerHigh `[API · tokens]`.
- `Dialog` (unstyled) for complex content; the app sets size and shape; background dims `[API · dialog]`. Don't place
  dialogs over a fold hinge; reposition them so they are reachable on large displays `[Guideline · fold, dos]`.
- **Full-screen dialog**: no Material 3 composable; built from `Dialog` with `DialogProperties(usePlatformDefaultWidth
  = false)` plus a `Scaffold` and top app bar with a close X and a confirm action `[Unchecked]`. Use only for a short
  self-contained task on compact windows; on medium and larger windows present it as a normal dialog `[Unchecked]`.

## FAB and FAB menu
- One primary action per screen, bottom end, in `Scaffold.floatingActionButton`; in a rail's header on medium and
  larger windows `[Guideline · fab, rail]`. Medium FAB (80) recommended for most cases, best on compact and medium
  windows `[Guideline · fab]`.
- `FloatingActionButtonMenu` **S**: two to six related actions from the FAB; replaces speed dial; not with extended
  FABs `[Guideline · fabmenu]`. `Modifier.animateFloatingActionButton` hides it on scroll `[API · fabmenu]`.
- Sizes and shapes: android-components.md.

## Search as a structure
- `SearchBar` (**S**) when search is the main activity: a persistent field that expands into a results view
  `[Guideline · search]`. `AppBarWithSearch` (**X**, 1.5.0) puts the field in the top app bar;
  `ExpandedFullScreenSearchBar` and `ExpandedDockedSearchBar` (**S**, 1.4.0) are its two results surfaces
  `[API · api150, m3rel]`.
- Size classes: full-screen results on compact; docked results under the field on larger windows `[Inferred]` (from
  the composable names).
- Search and the modal sheet animate predictive back automatically from Material3 1.3.0, on Android 14+
  `[API · pbcompose, m3rel]`.

## Predictive back
- System animations: back-to-home, cross-task, cross-activity. On Android 15+ they show for apps that opted in (pb)
  or "migrated to the supported back handling APIs" (pbcompose); on Android 13–14 only behind a developer option
  `[API · pb, pbcompose]`. For apps targeting Android 16 (API 36) running on Android 16+, they are on by default and
  `onBackPressed` is no longer called; `android:enableOnBackInvokedCallback="false"` opts out `[API · a16, listdetail]`.
  The pb page itself says "Predictive back is enabled by default" with no API condition `[API · pb]`.
- Navigation Compose 2.8.0+ cross-fades screens by default and supports custom pop transitions
  `[API · pbcompose]`. Material3 1.3.0+, on Android 14+ ("on U+"): `SearchBar` and `ModalBottomSheet` animate
  automatically; drawers as opt-in, when `drawerState` is passed `[API · pbcompose, m3rel]`. The navigable pane
  scaffolds (adaptive 1.1.0+) animate pane changes `[API · adrel, listdetail]`.
- Design rule: every screen, sheet, drawer and pane must be leavable by the back gesture; no custom back buttons
  beyond the top app bar's navigation icon `[Inferred]`. Intercepting back at the root disables back-to-home
  `[API · pbcompose]`.

## Foldable postures
- Postures: folded, open flat, half opened — **tabletop** (horizontal fold) or **book** (vertical fold)
  `[API · fold]`. APIs: `FoldingFeature` (`State.FLAT`, `HALF_OPENED`; `occlusionType`), and in Compose
  `currentWindowAdaptiveInfoV2().windowPosture` → `Posture.isTabletop`, `hingeList` of `HingeInfo` `[API · fold, adapt-api]`.
- Keep controls and text off the fold; don't let dialogs or menus cover it; split content top/bottom in tabletop,
  left/right in book `[Guideline · fold]`. In tabletop, `NavigationSuiteScaffold` switches to a bar `[API · src]`.
- Unfolded landscape suits two panes with a rail; folded suits one column with a bar; preserve state across fold
  changes `[Guideline · fold]`. Rear display and dual-screen modes exist (`WindowAreaController`) `[API · foldmodes]`.

## Need → structure
| Need | Compact (< 600) | Medium (600–839) | Expanded (840+) |
|---|---|---|---|
| A few (3–5) equal top-level destinations | `ShortNavigationBar` (vertical items) or `NavigationBar`, via `NavigationSuiteScaffold` | Short bar with horizontal items, or collapsed `WideNavigationRail` | Collapsed or expanded `WideNavigationRail` (`NavigationRail`) |
| Many destinations (6+) | Bar with the main 3–5 plus a `ModalWideNavigationRail` (or modal drawer) from a menu icon `[Inferred]` | `ModalWideNavigationRail` from the rail's menu button | Expanded `WideNavigationRail` (up to 7 in a rail), or `PermanentNavigationDrawer` |
| Browse a list and open one item | `NavigableListDetailPaneScaffold`: list, then detail full screen; back returns | Same, one pane at a time | List and detail side by side |
| Main view with supporting content | `NavigableSupportingPaneScaffold`: supporting below or in a `ModalBottomSheet` | 50/50 panes | 70/30 panes |
| A short self-contained task | `ModalBottomSheet` or full-screen dialog `[Unchecked]` | `Dialog` or sheet | `Dialog` or supporting pane |
| A decision that interrupts | `AlertDialog` | `AlertDialog` | `AlertDialog` |
| Settings | List of categories (`ListItem`) with a `TopAppBar`; detail pushed | List-detail, one pane | List-detail (categories / preferences), the guide's own example `[Guideline · listdetail]` |
| Search as the main activity | `SearchBar`/`AppBarWithSearch` expanding to `ExpandedFullScreenSearchBar` | Docked results `[Inferred]` | `ExpandedDockedSearchBar`, or results in a list-detail |
| One primary action on a screen | FAB (medium) in `Scaffold`, or a filled button at the content's end | FAB, or FAB in the rail header | FAB in the rail header, or a button in the pane |
Rows tagged by their cells; untagged cells combine `[Guideline · navbar, rail, canon, dialog, fab, suite]` `[Inferred]`.

## Verified SDK 36+ & Adaptive Compose updates (2026-12-16)
- **Full-screen edge-to-edge `Dialog`**: requires **both** `usePlatformDefaultWidth = false` and `decorFitsSystemWindows = false` in `DialogProperties` with `Modifier.fillMaxSize()` `[API · android/skills edge-to-edge]`.
- **Multi-pane Navigation 3**: use `ListDetailSceneStrategy` and `SupportingPaneSceneStrategy` (`adaptive-navigation3`) instead of legacy `ListDetailPaneScaffold`/`SupportingPaneScaffold`; deactivate full-screen mobile detail mode when displaying multi-pane `[API · android/skills adaptive]`.
- **Predictive back (SDK 36+)**: use `androidx.navigationevent` (`NavigationBackHandler`, `rememberNavigationEventState`, `rememberNavigationEventDispatcherOwner` — never bind one state to multiple active handlers) `[API · android/skills navigation-event]`.
- **Edge-to-edge & IME**: on Android 16 (API 36), the edge-to-edge opt-out is disabled. Prefer `Modifier.fitInside(WindowInsetsRulers.Ime.current)` over `imePadding()` (with `android:windowSoftInputMode="adjustResize"` in the manifest), and set `window.isNavigationBarContrastEnforced = false` when a bottom bar extends to the edge `[API · android/skills edge-to-edge]`.
- **Anti-letterboxing (API 36+)**: remove `resizeableActivity="false"`, fixed `screenOrientation`, `minAspectRatio`/`maxAspectRatio`, and runtime `requestedOrientation` `[API · android/skills adaptive]`.
- **Dirty bottom-sheet guard**: when a sheet has unsaved edits, disable gesture/back/outside dismiss via `ModalBottomSheetProperties(shouldDismissOnBackPress = false, shouldDismissOnClickOutside = false)` + `sheetGesturesEnabled = false` and provide an explicit Close/Cancel button that confirms.
- **Secure text fields**: always use non-saveable `remember { TextFieldState() }` for `SecureTextField` / passwords (never `rememberTextFieldState()`, which persists to `Bundle`).

## Not found or unchecked
- `[Unchecked]` Large flexible top app bar heights 120/152: the token names suggest "without / with subtitle" by
  analogy with the medium flexible bar, whose constants say so in source.
- No guide pages for floating/docked toolbar (`components/toolbar` 404) or button groups.
- Search bar placement per size class and the floating vs docked toolbar choice are inferences from API names.
- The drawer guide does not say drawers are discouraged; the replacement reading above is an inference.
