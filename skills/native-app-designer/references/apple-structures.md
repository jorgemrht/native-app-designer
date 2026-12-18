# Apple app structures: iPhone, iPad, Mac

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-12-01 by a second reader and corrected at the sources.
> Mac-only structures (windows and scenes, the menu bar, panels, the settings window, menu bar extras, outline and
> column views, Mac split-view and toolbar specifics) are in `apple-structures-mac.md`.
> Versions: the HIG pages carry no OS number; their change logs run to 2026-10-28. The SwiftUI pages describe the
> 27 SDKs; some mark APIs deprecated "to 27.3", one release past Xcode 27.3 / iOS and macOS SDK 27.2, the
> current release when these pages were read.

## Contents
- Choosing: the need → structure table
- Liquid Glass and what it changes about structure
- Size classes, iPad windows
- iPhone Duo
- Navigation stack
- Tab bar (TabView) and the iPad tab bar that becomes a sidebar
- Split view (two and three columns) and how it collapses
- Sidebar
- Inspector
- Toolbars and where items go
- Modality: sheets, popovers, alerts, action sheets, full-screen covers
- Content structures: lists, tables, collections
- Where search goes
- Full screen, settings, iPad windows and menu bar
- Outdated lore to avoid
- Not found or unchecked

## Sources

| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| hig-split | HIG Split views | https://developer.apple.com/design/human-interface-guidelines/split-views | 2025-06-09 | 2026-11-30 |
| hig-sidebars | HIG Sidebars | https://developer.apple.com/design/human-interface-guidelines/sidebars | 2026-06-08 | 2026-11-30 |
| hig-tabbars | HIG Tab bars | https://developer.apple.com/design/human-interface-guidelines/tab-bars | 2026-06-08 | 2026-11-30 |
| hig-tabviews | HIG Tab views | https://developer.apple.com/design/human-interface-guidelines/tab-views | 2023-06-05 | 2026-11-30 |
| hig-toolbars | HIG Toolbars | https://developer.apple.com/design/human-interface-guidelines/toolbars | 2025-12-16 | 2026-11-30 |
| hig-layout | HIG Layout | https://developer.apple.com/design/human-interface-guidelines/layout | 2026-09-09 | 2026-11-30 |
| hig-windows | HIG Windows | https://developer.apple.com/design/human-interface-guidelines/windows | 2025-06-09 | 2026-11-30 |
| hig-sheets | HIG Sheets | https://developer.apple.com/design/human-interface-guidelines/sheets | 2026-03-24 | 2026-11-30 |
| hig-popovers | HIG Popovers | https://developer.apple.com/design/human-interface-guidelines/popovers | no log | 2026-11-30 |
| hig-modality | HIG Modality | https://developer.apple.com/design/human-interface-guidelines/modality | 2023-12-05 | 2026-11-30 |
| hig-alerts | HIG Alerts | https://developer.apple.com/design/human-interface-guidelines/alerts | 2024-02-02 | 2026-11-30 |
| hig-actionsheets | HIG Action sheets | https://developer.apple.com/design/human-interface-guidelines/action-sheets | no log | 2026-11-30 |
| hig-lists | HIG Lists and tables | https://developer.apple.com/design/human-interface-guidelines/lists-and-tables | 2023-06-21 | 2026-11-30 |
| hig-collections | HIG Collections | https://developer.apple.com/design/human-interface-guidelines/collections | no log | 2026-11-30 |
| hig-searchfields | HIG Search fields | https://developer.apple.com/design/human-interface-guidelines/search-fields | 2026-06-08 | 2026-11-30 |
| hig-searching | HIG Searching | https://developer.apple.com/design/human-interface-guidelines/searching | 2026-06-08 | 2026-11-30 |
| hig-multitasking | HIG Multitasking | https://developer.apple.com/design/human-interface-guidelines/multitasking | 2025-06-09 | 2026-11-30 |
| hig-fullscreen | HIG Going full screen | https://developer.apple.com/design/human-interface-guidelines/going-full-screen | 2025-06-09 | 2026-11-30 |
| hig-settings | HIG Settings | https://developer.apple.com/design/human-interface-guidelines/settings | 2024-06-10 | 2026-11-30 |
| hig-materials | HIG Materials | https://developer.apple.com/design/human-interface-guidelines/materials | 2025-09-09 | 2026-11-30 |
| hig-scroll | HIG Scroll views | https://developer.apple.com/design/human-interface-guidelines/scroll-views | 2026-06-08 | 2026-11-30 |
| hig-menubar | HIG The menu bar | https://developer.apple.com/design/human-interface-guidelines/the-menu-bar | 2025-06-09 | 2026-11-30 |
| hig-ios / hig-ipados / hig-macos | HIG Designing for iOS / iPadOS / macOS | https://developer.apple.com/design/human-interface-guidelines/designing-for-ios (…-ipados, …-macos) | macOS 2026-10-28; others no log | 2026-11-30 |
| hig-duo | HIG Designing for iPhone Duo | https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo | new 2026-09-09 | 2026-12-01 (whole) |
| hig-navsearch | HIG Navigation and search (index) | https://developer.apple.com/design/human-interface-guidelines/navigation-and-search | lists path controls, search fields, sidebars, tab bars, token fields | 2026-11-30 |
| liquid-glass | Adopting Liquid Glass | https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass | no date | 2026-11-30 |
| api-stack | NavigationStack | https://developer.apple.com/documentation/swiftui/navigationstack | iOS 16+, macOS 13+ | 2026-11-30 |
| api-navview | NavigationView | https://developer.apple.com/documentation/swiftui/navigationview | deprecated, listed "13.0–27.3" | 2026-11-30 |
| api-nsv | NavigationSplitView | https://developer.apple.com/documentation/swiftui/navigationsplitview | iOS 16+, macOS 13+ | 2026-11-30 |
| api-nsvstyle | NavigationSplitViewStyle | https://developer.apple.com/documentation/swiftui/navigationsplitviewstyle | iOS 16+ | 2026-11-30 |
| api-nsvvis | NavigationSplitViewVisibility | https://developer.apple.com/documentation/swiftui/navigationsplitviewvisibility | iOS 16+ | 2026-11-30 |
| api-nsvwidth | navigationSplitViewColumnWidth(min:ideal:max:) | https://developer.apple.com/documentation/swiftui/view/navigationsplitviewcolumnwidth(min:ideal:max:) | iOS 16+ | 2026-11-30 |
| api-tabview | TabView | https://developer.apple.com/documentation/swiftui/tabview | iOS 13+ | 2026-11-30 |
| api-tab | Tab | https://developer.apple.com/documentation/swiftui/tab | iOS 18+, macOS 15+ | 2026-11-30 |
| api-tabviewstyle | TabViewStyle | https://developer.apple.com/documentation/swiftui/tabviewstyle | iOS 14+ | 2026-11-30 |
| api-sidebaradaptable | TabViewStyle.sidebarAdaptable | https://developer.apple.com/documentation/swiftui/tabviewstyle/sidebaradaptable | iOS 18+, macOS 15+ | 2026-11-30 |
| api-minimize | tabBarMinimizeBehavior(_:) | https://developer.apple.com/documentation/swiftui/view/tabbarminimizebehavior(_:) | 26+ | 2026-11-30 |
| api-accessory | tabViewBottomAccessory(content:) | https://developer.apple.com/documentation/swiftui/view/tabviewbottomaccessory(content:) | iOS/iPadOS 26+ | 2026-11-30 |
| api-inspector | inspector(isPresented:content:) | https://developer.apple.com/documentation/swiftui/view/inspector(ispresented:content:) | iOS 17+, macOS 14+ | 2026-11-30 |
| api-inspectorwidth | inspectorColumnWidth(min:ideal:max:) | https://developer.apple.com/documentation/swiftui/view/inspectorcolumnwidth(min:ideal:max:) | iOS 17+, macOS 14+ | 2026-11-30 |
| api-toolbars | Toolbars (collection) | https://developer.apple.com/documentation/swiftui/toolbars | current | 2026-11-30 |
| api-tbplacement | ToolbarItemPlacement | https://developer.apple.com/documentation/swiftui/toolbaritemplacement | iOS 14+ | 2026-11-30 |
| api-sheet | sheet(isPresented:onDismiss:content:) | https://developer.apple.com/documentation/swiftui/view/sheet(ispresented:ondismiss:content:) | iOS 13+ | 2026-11-30 |
| api-detents | presentationDetents(_:) / PresentationDetent | https://developer.apple.com/documentation/swiftui/view/presentationdetents(_:) · https://developer.apple.com/documentation/swiftui/presentationdetent | iOS 16+ | 2026-11-30 |
| api-sizing | presentationSizing(_:) | https://developer.apple.com/documentation/swiftui/view/presentationsizing(_:) | iOS 18+, macOS 15+ | 2026-11-30 |
| api-popover | popover(isPresented:attachmentAnchor:arrowEdge:content:) | https://developer.apple.com/documentation/swiftui/view/popover(ispresented:attachmentanchor:arrowedge:content:) | iOS 13+ | 2026-11-30 |
| api-search | SearchFieldPlacement | https://developer.apple.com/documentation/swiftui/searchfieldplacement | iOS 15+ | 2026-11-30 |
| api-liststyle | ListStyle | https://developer.apple.com/documentation/swiftui/liststyle | iOS 13+ | 2026-11-30 |
| api-table | Table | https://developer.apple.com/documentation/swiftui/table | iOS 16+, macOS 12+ | 2026-11-30 |
| api-bgext | backgroundExtensionEffect() | https://developer.apple.com/documentation/swiftui/view/backgroundextensioneffect() | 26+ | 2026-11-30 |
| api-windowgroup | WindowGroup | https://developer.apple.com/documentation/swiftui/windowgroup | iOS 14+, macOS 11+ | 2026-11-30 |
| api-docgroup / api-filedoc / api-commands / hig-panels | DocumentGroup, FileDocument, commands(content:), HIG Panels | as in `apple-structures-mac.md` › Sources | see that file | 2026-11-30 |
| plist | UIDesignRequiresCompatibility (Info.plist) | https://developer.apple.com/documentation/bundleresources/information-property-list/uidesignrequirescompatibility.md | iOS, iPadOS, macOS 26+ | 2026-12-01 |
| api-minimizecases | TabBarMinimizeBehavior | https://developer.apple.com/documentation/swiftui/tabbarminimizebehavior.md | 26+ | 2026-12-01 |
| api-toolbarmin | toolbarMinimizationBehavior(_:for:) | https://developer.apple.com/documentation/swiftui/view/toolbarminimizationbehavior(_:for:).md | iOS, iPadOS, macOS 27+ | 2026-12-01 |
| api-lazyvgrid | LazyVGrid | https://developer.apple.com/documentation/swiftui/lazyvgrid.md | iOS 14+, macOS 11+ | 2026-12-01 |
| avail | Availability table | `availability.md` (this folder): first versions copied from each symbol's page | — | 2026-12-01 |

Re-read on 2026-12-01: hig-windows, hig-tabbars, hig-toolbars, hig-sheets, hig-menubar, hig-duo, `api-toolbars`.

## Need → structure

Each cell names the structure, then the SwiftUI root. "Split view" = `NavigationSplitView`; "tab bar" = `TabView`.
Mac cells are expanded in `apple-structures-mac.md`. All rows [Inferred] from the sections cited, except where a
cell names its own key.

| Need | iPhone | iPad | Mac |
|---|---|---|---|
| A few equal top-level areas | Tab bar at the bottom, one `NavigationStack` per tab [Guideline · hig-tabbars] | Tab bar near the top (`.tabBarOnly` or `.sidebarAdaptable`) [Guideline · hig-tabbars] | Sidebar in a split view (`sidebarAdaptable` always shows a sidebar on macOS [API · api-sidebaradaptable]); a toolbar segmented control only for 2–3 views of the same content [Inferred] |
| Many top-level areas or a hierarchy | Tab bar with `TabSection`s (secondary tabs fall into the bar, so keep them few), or a list that drills down in a stack [API · api-tabview] | `TabView` + `.sidebarAdaptable` + `TabSection`, people can customise; or a split view with a sidebar [Guideline · hig-tabbars, hig-sidebars] | Split view: sidebar with sections and disclosure (max two levels), content list, detail [Guideline · hig-sidebars] |
| Browse a collection and open one item | List or grid → push the item in a `NavigationStack` | Two-column split view (list + detail), selection highlighted [Guideline · hig-split] | Two- or three-column split view; table as the content column when items have attributes |
| A canvas or main view with something on each side | Canvas full screen; tools in toolbars; the inspector becomes a sheet (`inspector` adapts in compact width [API · api-inspector]) | Split view sidebar + canvas detail + `inspector` trailing column [API · liquid-glass] | Same: `NavigationSplitView` + `.inspector`; never custom floating panels [API · liquid-glass] |
| Document editing | `DocumentGroup` (system document browser, then the editor) [API · api-docgroup] | `DocumentGroup`; documents can open in separate windows | `DocumentGroup`: one window per document, File menu commands [API · api-docgroup] |
| A short self-contained task | Sheet with Cancel (leading) and Done (trailing); medium detent if progressive [Guideline · hig-sheets] | Sheet with page or form sizing [Guideline · hig-sheets] | Sheet on the parent window, or a separate window for longer tasks [Guideline · hig-sheets] |
| Settings | System Settings app for rare options; in-app settings screen for general ones; task options inside the task [Guideline · hig-settings] | Same; iPad menu bar `App > Settings` opens the app's page in iPadOS Settings [Guideline · hig-menubar] | `Settings` scene: window opened by App menu > Settings… (⌘,) with a toolbar of panes [Guideline · hig-settings] |
| A utility that lives in the menu bar | Not available: a widget, Live Activity or control is the nearest system surface [Inferred] | Not available ("Menu bar extras: Not available" on iPad [Guideline · hig-menubar]) | `MenuBarExtra`, showing a menu (window style only if a menu is too simple) [Guideline · hig-menubar] |
| Search as the main activity | Tab with the search role (trailing, separate) or search in the bottom toolbar [Guideline · hig-searchfields] | Search as a tab or sidebar item for discovery, or trailing toolbar field [Guideline · hig-searchfields] | Trailing toolbar search field; a sidebar item for a discovery area [Guideline · hig-searchfields] |
| A secondary list next to its detail inside one area | Push | Content column of a three-column split view | Same, or a table/outline view in the content column |
| Rich media to view without distraction | Full-screen cover (`fullScreenCover`) [Guideline · hig-modality] | Full-screen cover; hide bars contextually [Guideline · hig-fullscreen] | System full screen (⌃⌘F) [Guideline · hig-fullscreen] |

## Liquid Glass: what it changes about structure

- Version: Liquid Glass and every API named in this section (`glassEffect`, `safeAreaBar`, `backgroundExtensionEffect`,
  `ToolbarSpacer`, `ConcentricRectangle`, `tabBarMinimizeBehavior`) arrived in OS 26 and are baseline on the 27+ floor
  [API · avail].
- OS 27 additions & gotchas: `TabRole.prominent` (one prominent tab), `Tab.hidden(_:)` (move selection away before hiding
  or `TabView` can crash), `defaultTabBarPlacement(.sidebar)` and `\.isTabViewSidebarAvailable` (read inside `TabView`),
  `toolbarMinimizationBehavior(_:for:)` (minimises the navigation bar on scroll; its one supported placement is
  `.navigationBar`; scroll behaviours on iPhone and iPad only; see availability.md) paired with
  `toolbarMinimizationSafeAreaAdjustment(_:for:)`, `toolbarTitleAlignment` (27.2), `ReservedRegion` /
  `contentMargins(for: .container)` / `toolbarVerticalCompressionBehavior(_:)` (27.1 for iPhone Duo),
  `visibilityPriority(_:)` (`.automatic`, `.low`, `.high`, plus relative `ToolbarItemVisibilityPriority(higherThan:)` /
  `(lowerThan:)`), `.contentMarginsRemoved(_:)` for flush toolbar items (avatars), `ToolbarPlacement.statusBar` with
  `.toolbarVisibility(.hidden, for: .statusBar)` (replacing `statusBarHidden(_:)`), `ForEach`/`EmptyView` as
  `ToolbarContent`, `presentationPlacement(_:)` and `navigationTransition(.crossFade)` (iOS/iPadOS sheets; control
  settings reset inside sheets/popovers; `dismissalConfirmationDialog` is for windows, not sheets — use
  `interactiveDismissDisabled` + Cancel `confirmationDialog`). [API · Xcode 27.3 SDK]
- Resizability & iPhone Duo safe-area rules: a launch screen (`UILaunchScreen` / `INFOPLIST_KEY_UILaunchScreen_Generation`)
  is mandatory in iOS 27 (omitting it triggers `ITMS-90870`); horizontal safe-area insets on iPhone Duo can be
  **asymmetric and persistent even in portrait** and can change without a window size change — never assume
  `left == right`, never gate insets on orientation/idiom checks, never use bare `.ignoresSafeArea()` on content, and
  never hardcode bar heights (`44/49/83/88 pt`) or read `UIScreen.main`. [API · Xcode 27.3 SDK]
- Controls and navigation (tab bars, sidebars, toolbars) form a functional layer of Liquid Glass floating above the
  content layer [Guideline · hig-materials]. Do not use Liquid Glass in the content layer, except the transient
  glass of a slider or toggle while it is touched [Guideline · hig-materials].
- Standard bars, sheets, popovers and controls adopt it automatically; reduce custom backgrounds on split views, tab
  bars and toolbars (named: `NavigationStack`, `NavigationSplitView`, `titleBar` window style, `toolbar`) and let the
  system draw them [API · liquid-glass].
- Two variants: regular (blurs, adjusts luminosity; most system components, anything text-heavy like alerts,
  sidebars, popovers) and clear (highly translucent, only over media); over bright content under clear glass add a
  dark dimming layer of 35 % opacity [Guideline · hig-materials].
- Scroll edge effect: separates floating bars from content scrolling beneath them; system bars apply it by default;
  styles automatic (preferred), soft, hard; only where a scroll view is behind floating UI; one per view, and in
  split views one per pane, consistent in height [Guideline · hig-scroll]. Custom bars get it through
  `safeAreaBar(edge:alignment:spacing:content:)` [API · liquid-glass]. Instead of a solid colour under controls,
  use the scroll edge effect [Guideline · hig-layout].
- Background extension: full-bleed content extends under sidebars, toolbars and tab bars; where a sidebar or
  inspector would cover a hero image, `backgroundExtensionEffect()` mirrors and blurs it underneath. Typical use: a
  view in the detail column of a split view, a single instance [API · api-bgext] [Guideline · hig-sidebars].
- Groups: toolbar items sharing a background form a group; separate groups with `ToolbarSpacer`; don't mix text
  and icons within one shared background [API · liquid-glass].
- Shapes: controls, sheets, popovers and windows are concentric with the hardware's corners; use
  `ConcentricRectangle` for custom shapes [API · liquid-glass]. Lists, tables and forms have larger row height and
  padding; section headers are title-style, no longer all caps [API · liquid-glass].
- Sheets: larger corner radius; half sheets are inset from the display edges; at full height they turn more opaque
  [API · liquid-glass]. Action sheets originate from the control that triggered them and let people interact with
  the rest of the UI [API · liquid-glass].
- Tab bar can minimise on scroll (`tabBarMinimizeBehavior(.onScrollDown)`); search tab separated at the trailing end
  via `Tab(role: .search)` [API · liquid-glass].
- No opt-out on the current SDK: `UIDesignRequiresCompatibility` kept the earlier look only temporarily, and "the
  system ignores this key" when building for iOS, iPadOS or macOS 27 or later [API · plist]. Design for Liquid Glass.
- Colour: avoid tinting bar items in a colour similar to the content behind; prefer the default monochrome bars
  over colourful content [Guideline · hig-tabbars, hig-toolbars].

## Size classes, iPad windows

- Two size classes per axis, compact and regular; the system sets them from device, window configuration and
  multitasking; decide layout by size class, never by device type or orientation [Guideline · hig-layout].
- Keep functionality the same when size classes change; you may show more or less of it, e.g. switch tab bar →
  sidebar in larger spaces or expose items otherwise in overflow [Guideline · hig-layout].
- iPad windows: full screen (app switcher) or windowed (freely resizable, several on screen, system remembers size
  and place) — the person picks in settings; apps get no indication of the configuration [Guideline · hig-windows,
  hig-multitasking]. Windows resize fluidly down to a minimum size, not between preset sizes [API · liquid-glass].
- Windowed iPad apps show window controls at the leading edge of the toolbar: move leading toolbar buttons inward
  [Guideline · hig-windows]. Windows must "adapt fluidly to different sizes"; offering content in a new window is a
  "consider", not a rule (the page's one "must support multiple windows" sits in a tip on Quick Look previews)
  [Guideline · hig-windows].
- iPhone Duo has its own section, next.
- From iOS 27 an iPhone app's scene resizes: the system ignores `UIRequiresFullScreen` «and resizes the scene anyway»,
  safe-area insets can be asymmetric and can change while the app runs, and nothing may be laid out from the
  screen's size, the orientation or the device idiom [API · Apple's Xcode skill `app-resizability`, exported with
  Xcode 27.3, read 2026-12-01]. For a design: no screen is drawn for one fixed size.
- The HIG's Layout page has no table of size classes or screen sizes per device (read 2026-12-01: prose and tvOS
  grids only; its change log still lists the devices whose specifications were added). Device sizes here come
  from Xcode's simulators (`assets/data/apple-devices.json`); size classes per pose are stated only where a page
  states them [API · hig-layout].

## iPhone Duo

The foldable iPhone: an outer display used closed, an inner display used open. Everything here is the HIG page
«Designing for iPhone Duo» (new 2026-09-09; read whole 2026-12-01) [Guideline · hig-duo] unless marked. The page
gives no point sizes: the outer display's measures are in `assets/data/apple-measures.json` (measured in the
simulator); the inner display's are not measured.

**One app that resizes, never two layouts.**
- Outer display: compact width, «wider and shorter than the display on other iPhone devices». Inner display:
  regular width. Standard components adapt by themselves.
- «Supporting the device's various poses doesn't mean designing a custom layout for each one»: the layout expands
  into the space. «Don't reinvent your app when it resizes»; «favor small adjustments over rearrangement»; «Avoid
  extreme layout changes as people fold the device. Move only what's necessary to keep elements visible and easy to
  tap.»
- «Keep functionality and the state of elements the same between displays.» The inner display may show one more
  level of the hierarchy (Mail: the list or a message when closed, both side by side when open). The page says
  nothing about scroll position or selection: keeping the person's place across the fold is this skill's rule
  [Inferred].
- Layout margins and safe-area insets only: «steer clear of fixed widths or anything tied to a specific display».
  In a grid, «prefer an even number of columns so content divides cleanly».

**What the system reserves** (`ReservedRegion`, named by the page; not dated in [availability.md](availability.md))

| Region | Present | What a design does |
|---|---|---|
| Outer camera | Always: in a corner, «vertically aligned with controls on the side»; it «expands into the Dynamic Island for Live Activities» | Nothing sits there |
| Inner camera | «Only present when the camera is active»: «the UI moves aside» | Nothing is pinned to that spot |
| Fold | Conditional: partly open, it «divides the inner display into multiple usable regions, excluding the region at the center» | Alerts, context menus and sheets «automatically move to account for the fold»; split views match their columns to the two halves; no control and no line of text crosses the centre |

**Bars move to the side.**
- On the outer display, and on the inner display in landscape, «toolbars, tab bars, and navigation controls that
  are typically at the top and bottom of the display move to the side»: from top to bottom, the Dynamic Island, the
  status bar, the toolbar with its navigation buttons, the tab bar. «The exception is the inner display in
  portrait», which keeps horizontal bars.
- So «the space for content is asymmetrical»: account for it. With two apps in Split View each places its controls
  along its outer edge; the side does not flip in right-to-left languages.
- Order: «Reserve the top of the vertical axis for primary navigation controls, like Back or Close, followed by
  prominent actions, like Done»; the rest keep their groups. «Items overflow from bottom to top by default»; a
  visibility priority per item changes which stay (`visibilityPriority(_:)`, 27 [API · avail]). «Preserve frequently
  used actions first.»
- **«Labels that include text stay in a horizontal bar, so prefer a symbol wherever one works.»** Keep text buttons
  to a minimum, and give every item both a title and a symbol.
- Group related items (`ToolbarItemGroup`) and never space them by hand. Use the system's overflow menu
  (`ToolbarOverflowMenu`, 27) and keep the ellipsis symbol for it.
- When the tab bar and the toolbar compete for the side: a navigation-focused screen moves toolbar items into the
  overflow menu «so the tab bar and primary destinations remain accessible»; a task-oriented screen minimises the
  tab bar «to preserve the toolbar actions» (`toolbarVerticalCompressionBehavior(_:)`, 27.1 [API · avail]).
- «In general, don't override the default bar placement.» A screen that needs no bars may use the full width.

**Two panes.**
- A split view «expands on the inner display and collapses to a single pane on the outer display». Fully open, the
  leading pane is narrower than the trailing one; partly folded, the two are the same width. The leading pane's
  controls sit at the top of that pane; the trailing pane's go on the vertical bar at the trailing edge.
- `ArrangementView` (27.1 [API · avail]) holds a primary and a secondary view. *Split* divides side by side when
  wider than tall and one above the other when taller; *overlay* gives each a side when partly folded and otherwise
  puts the primary over the secondary. «Consider an arrangement view when your layout already resembles one»; «Keep
  navigation outside of arrangement views.»
- The page does not mention sidebars, popovers or inspectors: on this device they are unchecked.

**In a design for it:** show the closed and the open device for every root screen; name which items of each bar
are symbols (text stays horizontal and takes the room); say what the inner display adds, never what it changes; and
write in the screen's tips that bar placement, the fold and the cameras are the system's.

## Navigation stack

- **When**: drill-down hierarchy on iPhone; the stack inside each tab and inside split-view columns [Inferred from
  api-stack, api-nsv].
- **Parts**: root view (cannot be removed), pushed views, Back button and swipe-back supplied by the system; title
  in the top toolbar (navigation bar) [API · api-stack] [Guideline · hig-toolbars].
- **SwiftUI**: `NavigationStack` + `navigationDestination(for:)`; a `path` binding for deep links and restoration
  [API · api-stack]. `NavigationView` is deprecated (doc lists it to 27.3) [API · api-navview].
- **Design may change**: title and its display mode (large title that collapses to inline on scroll on iOS
  [Guideline · hig-toolbars]; `toolbarTitleDisplayMode`), title menu (`toolbarTitleMenu`), toolbar items, bar
  visibility [API · api-toolbars]. **System owns**: the Back button (standard symbol, no "Back" text), push/pop
  transition, the bar's glass [Guideline · hig-toolbars].
- **Modal tasks**: a modal flow may contain a single path through subviews, never an app-within-the-app
  [Guideline · hig-modality].

## Tab bar and the adaptable sidebar

- **When**: navigation between top-level sections, preserving each section's navigation state; never for actions
  (that's a toolbar) [Guideline · hig-tabbars].
- **iPhone** (iOS 26+): floats at the bottom on Liquid Glass; can minimise on scroll and carry an accessory such as
  a mini player (`tabViewBottomAccessory`, above the bar, inline when minimised) [Guideline · hig-tabbars] [API ·
  api-accessory]; minimise values `automatic`, `never`, `onScrollDown`, `onScrollUp`; minimising "is supported for
  tab bars on only iPhone" [API · api-minimizecases].
- **iPad**: near the top of the screen, fixed (`.tabBarOnly`) or with a button that turns it into a sidebar
  (`.sidebarAdaptable`) [Guideline · hig-tabbars]. Tab bar and toolbar can share the same top band [Guideline ·
  hig-toolbars]. A sidebar without the tab bar option is a `NavigationSplitView` [Guideline · hig-tabbars].
- **`.sidebarAdaptable` per platform**: iPadOS top tab bar that adapts into a sidebar; iOS bottom tab bar; macOS and
  tvOS always a sidebar; visionOS ornament plus sidebar for sections [API · api-sidebaradaptable]. It responds to
  rotation and window resizing automatically [Guideline · hig-sidebars].
- **Tab sections** (`TabSection`): in the iPad sidebar and tab bar; on iOS and iPad compact width the secondary tabs
  go into the tab bar without section headers — limit them so all fit [API · api-tabview].
- **Counts**: no fixed maximum on iPhone; use as few as needed and avoid overflow (when tabs don't fit, the trailing
  one becomes a More tab) [Guideline · hig-tabbars]. Customisable iPad tab bar: default list of five or fewer
  [Guideline · hig-tabbars].
- **Rules**: keep the bar visible in every section (a modal may cover it); never disable or hide tabs — explain an
  empty section; labels, single words; filled SF Symbols; badges only for critical information [Guideline ·
  hig-tabbars]. Icons above labels in compact, side by side in regular [Guideline · hig-tabbars].
- **Search tab**: `Tab(role: .search)`; the system separates it at the trailing end [API · liquid-glass].
- **Design may change**: tabs, labels, symbols, badges, sections, customisation (`tabViewCustomization`, people drag
  tabs from sidebar to bar, hide, reorder; macOS gives reordering only), minimise behaviour, accessory [API ·
  api-tabview]. **System owns**: position, glass, the sidebar toggle, the More tab, compact/regular label layout
  [Guideline · hig-tabbars].
- **Not a tab bar**: the HIG "tab view" (`NSTabView`-style tabbed control on top of a pane, max six tabs) is
  macOS-only; on iPhone/iPad use a segmented control instead [Guideline · hig-tabviews].

## Split view

- **When**: show several levels of the hierarchy at once — sidebar → content → detail; rarely, panes that
  supplement a main view (Keynote's navigator, notes, inspector around the canvas) [Guideline · hig-split].
- **iPhone**: prefer it only in regular width; compact collapses it [Guideline · hig-split].
- **iPad**: two vertical panes (Mail) or three (Keynote); design for narrow, compact and intermediate widths so the
  panes stay navigable [Guideline · hig-split]. Columns reflow fluidly as windows resize [API · liquid-glass].
- **Collapse**: on iPhone, iPad Slide Over and other narrow sizes all columns collapse into one stack showing the
  last column with useful content; list rows with links get disclosure chevrons; visibility settings are ignored
  while collapsed; `preferredCompactColumn` chooses which column is on top [API · api-nsv].
- **Rules**: persistently highlight the selection in each pane that leads to the detail; consider drag and drop
  between panes [Guideline · hig-split].
- **SwiftUI**: `NavigationSplitView(sidebar:detail:)` or `(sidebar:content:detail:)`; a `NavigationStack` may live
  in a column [API · api-nsv].
- **Column visibility** (`NavigationSplitViewVisibility`): `automatic`, `all`, `doubleColumn` (content + detail of
  three, sidebar + detail of two), `detailOnly`; some platforms ignore options — macOS always shows the content
  column [API · api-nsvvis].
- **Styles**: `automatic`; `balanced` (detail shrinks to make room for leading columns); `prominentDetail` (detail
  keeps its size as leading columns show/hide) [API · api-nsvstyle].
- **Widths**: `navigationSplitViewColumnWidth(_:)` fixed or `(min:ideal:max:)` per column; the system honours them
  as best it can; only some platforms let people resize columns [API · api-nsvwidth]. Apple publishes no default
  column widths [Inferred: none on any fetched page].
- **Design may change**: number of columns, initial visibility, style, preferred widths, the sidebar toggle
  (`toolbar(removing: .sidebarToggle)`), content under the sidebar via background extension [API · api-nsv,
  api-bgext]. **System owns**: the sidebar's glass/material, collapse behaviour, divider, toggle placement, reflow
  animation [API · liquid-glass].

## Sidebar

- **When**: navigate areas or top-level collections; needs a lot of space. iOS/iPad: consider a tab bar first and
  let it convert to a sidebar [Guideline · hig-sidebars].
- **Rules**: no more than two levels of hierarchy (deeper → add a content column); disclosure controls for lots of
  content; succinct group titles; SF Symbols; icons default to the accent colour (Mac: the person's system accent),
  fixed colours sparingly; let people customise contents; let people hide it but don't hide it by default; iPad
  hides it with the edge swipe [Guideline · hig-sidebars].
- **Floats on Liquid Glass**: extend rich content beneath it by horizontal scrolling or background extension
  [Guideline · hig-sidebars].
- **SwiftUI**: first column of `NavigationSplitView`, or `.sidebarAdaptable` tab view; `List` with `.sidebar` list
  style [Guideline · hig-sidebars]. Mac sizing and placement rules: see `apple-structures-mac.md`.

## Inspector

- A trailing pane showing details of the current selection and updating as it changes [Guideline · hig-panels]. Apple's recommended way to build sidebar + content + inspector layouts across platforms is
  `NavigationSplitView` + `inspector` [API · liquid-glass]. There is no HIG page named Inspectors [Inferred: absent
  from the HIG index fetched].
- **SwiftUI**: `inspector(isPresented:content:)`: trailing column in regular width, adapts to a sheet in compact
  width; trailing-column state is restored by the system; `InspectorCommands` adds the standard commands and
  shortcut [API · api-inspector]. Available iOS/iPadOS 17+, macOS 14+ [API · api-inspector].
- **Width**: `inspectorColumnWidth(_:)` or `(min:ideal:max:)`; below `min` it collapses if allowed; on macOS `ideal`
  is the width restored by double-clicking the divider; only some platforms allow flexible widths [API ·
  api-inspectorwidth].
- The button that opens an inspector belongs on the trailing edge of the toolbar [Guideline · hig-toolbars].

## Toolbars and where items go

- **Content**: the title, navigation controls (Back/Forward, search), and actions [Guideline · hig-toolbars].
- **Three locations** [Guideline · hig-toolbars]:
  - Leading: Back, sidebar show/hide, then the title, then an optional document menu (Duplicate, Rename, Move,
    Export). Not customisable.
  - Centre: common controls; the title if not leading. On iPad and Mac customisable, and collapses into the
    system overflow menu as the window shrinks.
  - Trailing: important always-visible items, inspector buttons, optional search field, the More menu, and the one
    primary action (Done/Submit, `.prominent` style). Visible at all sizes.
- **Rules**: avoid overcrowding; define what moves to overflow; never add an overflow menu by hand (system adds it
  on iPad and Mac); a More menu only if needed; at most three groups; group by function and frequency; put
  navigation and Done/Close/Save in their own groups; separate text-labelled buttons with fixed space; prefer
  borderless SF Symbols over text (except Edit-like actions); one primary action [Guideline · hig-toolbars].
- **Titles**: useful per window; never the app name; under 15 characters; may be empty if redundant
  [Guideline · hig-toolbars].
- **Back and Close**: standard symbols, no "Back"/"Close" text [Guideline · hig-toolbars].
- **iPhone**: only the most important items in the main area, the rest in a More menu; large title collapses on
  scroll [Guideline · hig-toolbars]. Bars may sit top and bottom (`bottomBar`) [API · api-tbplacement].
- **SwiftUI placements**: semantic `automatic`, `principal`, `status`, `primaryAction`, `secondaryAction`,
  `confirmationAction`, `cancellationAction`, `destructiveAction`, `navigation`; explicit `topBarLeading`,
  `topBarTrailing`, `topBarPinnedTrailing` (iOS 27), `bottomBar`, `keyboard`, `accessoryBar(id:)`; title areas
  `title`, `subtitle` and `largeTitle` (iOS 26), `largeSubtitle`; deprecated `navigationBarLeading`/
  `navigationBarTrailing` [API · api-tbplacement, avail]. Overflow is automatic on iOS, iPadOS and macOS [API ·
  api-tbplacement].
- **Other API a design may use**: `ToolbarItemGroup`, `ToolbarSpacer` (26), `toolbar(id:)` for customisable toolbars,
  `toolbarRole`, `toolbarTitleMenu`, `toolbarOverflowMenu` (iOS 27), `visibilityPriority` (iOS 27, macOS 26.1),
  `toolbarVisibility`, `toolbarBackgroundVisibility`, `toolbarBackground`, `toolbarColorScheme`,
  `toolbarForegroundStyle`, `toolbar(removing:)` [API · api-toolbars, avail]. `toolbarMinimizationBehavior` (27)
  minimises the navigation bar on scroll, the one supported placement [API · api-toolbarmin].
- **System owns**: the glass background, concentric item shapes, hover/selection states, overflow menu, Back
  button, window controls on iPad [Guideline · hig-toolbars, hig-windows]. Custom backgrounds and tints are
  discouraged though available [Guideline · hig-toolbars].
- **Hide toolbars** contextually for distraction-free viewing, with a reliable way back [Guideline · hig-toolbars].

## Modality

- **General**: modal only with a clear benefit; short and simple; title that names the task; obvious dismissal
  (top toolbar button or swipe down on iPhone/iPad; on Mac a button in the content); confirm before losing
  content; one modal at a time (an alert may sit above, never two alerts) [Guideline · hig-modality].
- **Sheet** — scoped task tied to the current context [Guideline · hig-sheets]:
  - iPhone/iPad can be modal or nonmodal (Notes' format sheet) [Guideline · hig-sheets].
  - Buttons: single view → Cancel leading, Done trailing; multi-step → Cancel leading on the first step, Back leading
    on later steps, Done trailing and inactive until the final step; Done always paired with Cancel or Back; never
    Back + Cancel + Done together [Guideline · hig-sheets].
  - How iOS 27 draws them: `Button(role: .close)` (or `.cancel`) and `Button(role: .confirm)` in the sheet's toolbar
    are icon-only Liquid Glass buttons (✕ leading, ✓ trailing), with the word as their accessibility label. In the
    page: `.ios-bar-btn.icon` with `data-icon="close"` / `data-icon="check"` and `data-t-attr="aria-label:…"`; a text
    bar button is reported as `ios-bar-text-button`.
  - Detents: large (full height, default) and medium (about half; inactive in compact height); custom `fraction`,
    `height`, `custom`; only medium = cannot expand [Guideline · hig-sheets] [API · api-detents]. Include a grabber
    in resizable sheets; support swipe to dismiss, with an action sheet to confirm unsaved changes [Guideline ·
    hig-sheets].
  - iPad: prefer page or form sizing (`presentationSizing(.page / .form)`) [Guideline · hig-sheets] [API ·
    api-sizing]. In compact height (iPhone landscape) a sheet becomes a full-screen cover unless
    `presentationCompactAdaptation` says otherwise [API · api-sheet].
  - Only one sheet from the main interface at a time [Guideline · hig-sheets]. For long or complex flows use a
    full-screen modal (iOS/iPadOS) or a new window / full screen (Mac) [Guideline · hig-sheets].
- **Popover** — small, transient amount of information or functionality next to its source [Guideline ·
  hig-popovers]: arrow points at the source; closes on outside tap; save work on auto-close; one at a time, never
  cascaded; nothing on top but an alert; never for warnings; avoid in compact views [Guideline · hig-popovers]. On
  iPhone a popover adapts into a sheet [API · api-popover].
- **Alert** — critical information needed now: title, optional message, up to three buttons, optional text field
  on iOS/iPadOS/Mac; no alerts at launch or for undoable actions; default button trailing or top, Cancel leading or
  bottom; destructive style only for unintended destruction [Guideline · hig-alerts]. SwiftUI
  `alert(_:isPresented:actions:message:)` [Unchecked here: read in `apple-components-presentation.md`, ui:alert].
- **Action sheet** — choices about an action the person started; SwiftUI `confirmationDialog` (Cancel included by
  default); destructive buttons at the top, Cancel at the bottom; never scrolling; use instead of a menu for
  clarifying choices [Guideline · hig-actionsheets]. Anchored to its source control [API · liquid-glass].
- **Full-screen cover** (`fullScreenCover`) — media, camera, multistep editing [Guideline · hig-modality,
  hig-fullscreen].
- **Design may change**: content, detents, sizing, grabber, dismissal blocking (`interactiveDismissDisabled`),
  compact adaptation [API · api-sheet, api-detents, api-sizing]. **System owns**: sheet corner radius, inset, glass
  and opacity change, alert layout and appearance [API · liquid-glass]. Remove custom backgrounds from sheets and
  popovers [API · liquid-glass].

## Content structures

- **List / table** — text, hierarchy navigation, options; iOS Settings is a hierarchy of lists [Guideline ·
  hig-lists]. Navigating tables persistently highlight the selected row; option lists flash then check [Guideline ·
  hig-lists]. iOS/iPadOS: edit mode before selecting; disclosure indicator to drill in, info button only for more
  info; no index alongside trailing accessories [Guideline · hig-lists]. Styles (`ListStyle`): `automatic`,
  `plain`, `grouped`, `insetGrouped`, `inset`, `sidebar`, `bordered` (+ alternating rows), `elliptical`,
  `carousel` [API · api-liststyle].
- **Table** (`Table`, multi-column, sortable, selectable, column customisation, hierarchical rows): regular width
  (iPad, iPhone Duo inner, Mac) shows headers and all columns; compact width shows only the first column without
  headers — design that column to carry the essentials [API · api-table].
- **Collection** — image-based content in a row or grid; prefer standard row or grid layouts, a table for text;
  avoid changing the layout while people interact [Guideline · hig-collections]. SwiftUI realisation: `LazyVGrid`
  in a `ScrollView` for a large scrolling grid (iOS 14, macOS 11) [API · api-lazyvgrid]; the page prefers `Grid`
  unless profiling shows the eager grid is slow [API · api-lazyvgrid]. `LazyHGrid` [Unchecked: page not read].
- Mac-only: outline views and column views → `apple-structures-mac.md`.

## Where search goes

- Give search a primary position when it matters; one place to search everything, local filters where sections
  differ; show the current scope [Guideline · hig-searching].
- **iPhone**: (1) a tab — standard tab style opens a landing page for discovery; button appearance focuses the field
  at once and returns to the previous tab; (2) a toolbar — bottom if there's room (Settings, Mail, Notes), top as a
  button when bottom content must stay clear or there's no bottom toolbar; (3) inline above the list it filters,
  can pin to the top toolbar on scroll [Guideline · hig-searchfields].
- **iPad and Mac**: trailing side of the toolbar for most apps, especially split views; top of the sidebar to filter
  the sidebar (Settings); a sidebar item or tab for a discovery area (Music, TV); in compact iPad windows put search
  above the content-list column [Guideline · hig-searchfields]. Focus the field on arrival in a dedicated area,
  except on iPad with only the virtual keyboard [Guideline · hig-searchfields].
- Scope bars and tokens refine search [Guideline · hig-searchfields].
- **SwiftUI**: `searchable(text:placement:prompt:)` with `SearchFieldPlacement` `automatic`, `toolbar`,
  `toolbarPrincipal`, `sidebar`, `navigationBarDrawer(displayMode:)`; SwiftUI may not honour the request
  [API · api-search]; `Tab(role: .search)` [API · liquid-glass]; `searchSuggestions` [Guideline · hig-searching].

## Full screen, settings, iPad menu bar

- Full-screen mode for games, media and in-depth tasks; don't resize the window programmatically; keep essential
  controls reachable; let people reveal the Dock (iPad, Mac) and choose when to exit [Guideline · hig-fullscreen].
  iPhone/iPad: the Home indicator hides; defer system gestures only to prevent accidental exits [Guideline ·
  hig-fullscreen].
- Settings: sensible defaults, few settings, general ones in-app, task options in the task, rarely changed ones in
  the system Settings app with a button to open it; never duplicate system-wide settings [Guideline · hig-settings].
- iPad menu bar: hidden until the pointer reaches the top or a swipe down; centred; no Apple menu, no menu bar
  extras; window controls appear in it when full screen; every function must also be reachable in the UI; tabs as
  View menu items with shortcuts [Guideline · hig-menubar]. The page names no iPadOS version; its iPadOS guidance
  dates from 2025-06-09, the iPadOS 26 release [Inferred]. SwiftUI `commands` [API · api-commands].

## Outdated lore to avoid

Each line: what the lore says → what the current source says.

- "Use `NavigationView`." → Deprecated (doc lists it to 27.3); use `NavigationStack` or `NavigationSplitView`
  [API · api-navview, api-stack, api-nsv].
- "iPhone tab bars hold at most five tabs." → The page gives no iPhone maximum; it says use few, avoid the More
  overflow; "five or fewer" now applies to the default list of a customisable iPad tab bar [Guideline · hig-tabbars].
- "On iPad the tab bar sits at the bottom." → Near the top, optionally converting to a sidebar [Guideline ·
  hig-tabbars].
- "Choose either a tab bar or a sidebar." → One adaptable tab view provides both [Guideline · hig-sidebars].
- "Give bars a brand colour background." → Reduce custom bar backgrounds; the content informs the bar; use a scroll
  edge effect for separation [Guideline · hig-toolbars] [API · liquid-glass].
- "Put a solid or translucent strip under floating controls." → Use the scroll edge effect instead [Guideline ·
  hig-layout].
- "Back button reads 'Back' / Close button reads 'Close'." → Standard symbols, no text [Guideline · hig-toolbars].
- "Search goes in a bar under the large title on iPhone." → Bottom toolbar if room, a search-role tab, top toolbar
  as a button, or inline [Guideline · hig-searchfields].
- "Action sheets rise from the bottom edge and block the screen." → They originate from their control and leave the
  rest interactive [API · liquid-glass].
- "iPad multitasking means fixed Split View / Slide Over widths." → Windows resize fluidly to any size down to a
  minimum; plan for narrow, compact and intermediate widths [API · liquid-glass] [Guideline · hig-split].
- "Lay out by device or orientation." → By size class [Guideline · hig-layout].
- "iPad has no menu bar." → It has one (2025-06-09) [Guideline · hig-menubar].
- "Section headers are uppercase." → Title-style capitalisation [API · liquid-glass].
- "Liquid Glass on cards and backgrounds." → Never in the content layer [Guideline · hig-materials].
- "Hide the sidebar by default for focus." → Avoid; keep it discoverable [Guideline · hig-sidebars].
- "Add your own ••• overflow menu." → The system adds overflow; on iPhone Duo move custom overflow items into the
  system menu [Guideline · hig-toolbars, hig-duo].
- "`navigationBarLeading` / `navigationBarTrailing`." → Deprecated; use `topBarLeading` / `topBarTrailing` or
  semantic placements [API · api-tbplacement].
- "iPhone bars are always top and bottom." → On iPhone Duo they move to a vertical side bar [Guideline · hig-duo].
- "A popover works on iPhone." → It adapts into a sheet [API · api-popover] and the HIG says avoid popovers in
  compact views [Guideline · hig-popovers].
- "Sheets fill the iPad screen or use any size." → Prefer page or form sizing [Guideline · hig-sheets].
- "`FileDocument` for document apps." → The doc lists it to 27.3 (deprecated) and `DocumentGroup` gained
  `init(allowCreating:editor:makeDocument:)`; 27.3 is one release past the 27.2 SDK [API · api-filedoc,
  api-docgroup] [Unchecked: replacement protocol page not fetched].
- Mac-specific lore → `apple-structures-mac.md`.

## Not found or unchecked

- No HIG page publishes default widths for sidebars, content columns or inspectors, nor tab bar or toolbar heights
  on iPhone/iPad (only tvOS tab bar 68 pt and Mac menu bar 24 pt) [Inferred: absent from all fetched pages].
- Per-platform availability of each `ListStyle` (the page lists them without platforms) [Unchecked].
- `LazyHGrid` and `Grid` pages [Unchecked].
- The new document protocol behind `DocumentGroup(allowCreating:editor:makeDocument:)` [Unchecked].
- 27.3 deprecations (NavigationView, FileDocument) are documented for an SDK newer than the 27.2 one
  [API · api-navview, api-filedoc].
