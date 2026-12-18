# Availability: what a minimum OS rules out

Compare every symbol a design names with `docs/design/REQUIREMENTS.md` › Technical requirements › Minimum OS. A symbol whose
first version is newer than that minimum needs its fallback named twice: in the design, on the screen that uses it,
and in the hand-off. The fallback is the "Below that version" cell. It names the nearest older native component, or
says the system draws the earlier look and there is nothing to design. It is never a custom re-creation of the newer
component. A minimum equal to the current version (iOS, iPadOS and macOS 27; Compose Material3 1.5.0) rules nothing
out. The skill's floors are iOS, iPadOS and macOS 27 and Android 13 (API 33): nothing older is designed for, so on
Apple platforms only what arrived in 27 can be ruled out. Compose components ship with the app's library version, not with the OS: an Android minimum API level never
rules a Compose component in or out. Only the library version the app adopts does that. Only platform features
depend on the API level.

> Read 2026-12-01 (UTC). On this machine: Xcode 27.3; iOS, iPadOS and macOS 27 are current. Status: written from the pages on that date; two rows corrected by the Apple and Android reviewers the same day.
> Each Apple version was copied from the `availability` metadata of the symbol's `.md` page, fetched today with
> WebFetch. Fetching subagents of this session read the pages and returned the metadata verbatim. The Android rows
> come from the release notes and platform pages, read the same way. WebFetch passes the notes through a summarising
> model, so a quoted phrase may be paraphrased.
> Tags: [API · key] = read on that page today; [Inferred] = derived, not stated; [Unchecked] = not read.
> The tag covers the version cells. A "Below that version" cell is advice: it is [Inferred] unless the page says so.

## Contents
- Sources
- Apple: structure and navigation; toolbars; presentation; controls; lists and collections; materials and effects;
  text, symbols and the rest; deprecations
- Android: Compose Material3 components; adaptive library; platform features
- Contradictions with the other reference files
- Not checked

## Sources
| Key | URL | Read |
|---|---|---|
| swiftui | https://developer.apple.com/documentation/swiftui/ + the symbol path + `.md`, one page per row | 2026-12-01 |
| charts | https://developer.apple.com/documentation/charts/ + symbol + `.md` (chart, chart3d, sectormark) | 2026-12-01 |
| photosui | https://developer.apple.com/documentation/photosui/photospicker.md | 2026-12-01 |
| uikit | https://developer.apple.com/documentation/uikit/uimenu/preferredelementsize.md | 2026-12-01 |
| appkit | https://developer.apple.com/documentation/appkit/nstokenfield.md, …/nsbrowser.md | 2026-12-01 |
| plist | https://developer.apple.com/documentation/bundleresources/information-property-list/uidesignrequirescompatibility.md | 2026-12-01 |
| m3rel | https://developer.android.com/jetpack/androidx/releases/compose-material3.md.txt | 2026-12-01 |
| adrel | https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive.md.txt | 2026-12-01 |
| pb | https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture.md.txt | 2026-12-01 |
| a16 | https://developer.android.com/about/versions/16/behavior-changes-16.md.txt | 2026-12-01 |
| photo | https://developer.android.com/training/data-storage/shared/photopicker (the `.md.txt` form returned 404) | 2026-12-01 |
| lang | https://developer.android.com/guide/topics/resources/app-languages.md.txt | 2026-12-01 |
| e2e | https://developer.android.com/develop/ui/views/layout/edge-to-edge.md.txt | 2026-12-01 |
| splash | https://developer.android.com/develop/ui/views/launch/splash-screen.md.txt | 2026-12-01 |
| dyn | https://developer.android.com/develop/ui/views/theming/dynamic-colors.md.txt | 2026-12-01 |
| icon | https://developer.android.com/develop/ui/views/launch/icon_design_adaptive.md.txt | 2026-12-01 |
| notif | https://developer.android.com/develop/ui/views/notifications/notification-permission.md.txt | 2026-12-01 |

## Apple

Versions are first versions; "—" means the platform is absent from the page's array. Rows run newest first. The
grouped rows at the end of each table were each verified on their own page.

### Structure and navigation
| Symbol | iOS | iPadOS | macOS | Below that version | tag |
|---|---|---|---|---|---|
| `ArrangementView` (iPhone Duo) | 27.1 | 27.1 | 27.1 | `NavigationSplitView` columns, which collapse by size class | [API · swiftui] |
| `toolbarVerticalCompressionBehavior(_:)` | 27.1 | 27.1 | 27.1 | The system draws the earlier look; nothing to design | [API · swiftui] |
| `tabViewBottomAccessory(content:)` | 26 | 26 | — | No accessory: put the control in the tab's content | [API · swiftui] |
| `tabBarMinimizeBehavior(_:)` | 26 | 26 | 26 | The system draws the earlier look (the bar stays); nothing to design | [API · swiftui] |
| `toolbarMinimizationBehavior(_:for:)` | 27 | 27 | 27 | The navigation bar stays; nothing to design. «The supported placement is navigationBar»; «an integrated top tab bar will also minimize»; scroll behaviours are iPhone and iPad only | [API · page and Xcode 27.3's SwiftUI interface, read 2026-12-01] |
| `searchToolbarBehavior(_:)` | 26 | 26 | 26 | «On iPhone, the search field in the bottom toolbar can be configured to appear as a button-like control when inactive»; without it the field stays a field | [API · page and Xcode 27.3's SwiftUI interface, read 2026-12-01] |
| `TabRole.prominent` | 27 | 27 | 27 | «Provides prominent visual treatment to one of the tabs»; «Only one tab can receive the prominent treatment»; with none, a `.search` tab may get it. Below 27 no tab is prominent: nothing to design | [API · page and Xcode 27.3's SwiftUI interface, read 2026-12-01] |
| `presentationPlacement(_:)` (`.automatic`, `.center`, `.leading`, `.trailing`) | 27 | 27 | 27 | «Only sheet presentations respect this placement»: a sheet on the leading or trailing edge «to maximize the visibility of the primary content behind» it. Below 27 the sheet is where the system puts it; an `inspector` is the earlier way to keep content visible beside a panel | [API · page and Xcode 27.3's SwiftUI interface, read 2026-12-01; the interface marks `.leading` unavailable on macOS] |
| `Tab`, `TabSection`, `TabRole.search`, `tabViewCustomization(_:)` | 18 | 18 | 15 | `TabView` with `tabItem` items; search as `searchable` in the toolbar, not a tab | [API · swiftui] |
| `TabViewStyle.sidebarAdaptable`, `.tabBarOnly` | 18 | 18 | 15 | iPhone: `TabView`. iPad and Mac: a `NavigationSplitView` sidebar instead of a convertible tab bar | [API · swiftui] |
| `TabViewStyle.grouped` | — | — | 15 | Default Mac `TabView` style | [API · swiftui] |
| `UtilityWindow` | — | — | 15 | `Window` (macOS 13) | [API · swiftui] |
| `inspector(isPresented:content:)`, `inspectorColumnWidth(min:ideal:max:)` | 17 | 17 | 14 | Compact: `sheet`. Regular: a trailing column of `NavigationSplitView` or a `popover` | [API · swiftui] |
| `windowResizability(_:)` | 17 | 17 | 13 | The system's default resizing; nothing to design | [API · swiftui] |
| `Window`, `MenuBarExtra` | — | — | 13 | `WindowGroup`; AppKit `NSStatusItem` for a menu bar extra [Unchecked page] | [API · swiftui] |
| `NavigationStack`, `NavigationSplitView`, `NavigationSplitViewStyle`, `navigationSplitViewColumnWidth`, `navigationDestination(for:destination:)` | 16 | 16 | 13 | `NavigationView` (deprecated, see below) | [API · swiftui] |
| Long-standing: `TabView` 13/13/10.15; `TabViewStyle.page` 14/14/—; `WindowGroup`, `DocumentGroup`, `commands(content:)` 14/14/11; `Settings`, `windowToolbarStyle(_:)` —/—/11; `HSplitView` —/—/10.15 | ≤ 16 | ≤ 16 | ≤ 13 | — | [API · swiftui] |

### Toolbars
| Symbol | iOS | iPadOS | macOS | Below that version | tag |
|---|---|---|---|---|---|
| `ToolbarItemPlacement.topBarPinnedTrailing` | 27 | 27 | — | `topBarTrailing`; the item may overflow while search is active | [API · swiftui] |
| `ToolbarOverflowMenu` | 27 | 27 | — | Automatic overflow; on iPhone a `Menu` labelled with `ellipsis` holding the rest | [API · swiftui] |
| `visibilityPriority(_:)` | 27 | 27 | 26.1 | Overflow order is the system's; order the items by importance | [API · swiftui] |
| `ToolbarSpacer`, `sharedBackgroundVisibility(_:)` | 26 | 26 | 26 | `ToolbarItemGroup` grouping; the system draws the earlier look | [API · swiftui] |
| `ToolbarItemPlacement.largeTitle`, `.subtitle` | 26 | 26 | — | `navigationTitle` with large display mode; no subtitle | [API · swiftui] |
| `navigationSubtitle(_:)` | 26 | 26 | 13 | iOS/iPadOS: no subtitle; put the text in the content | [API · swiftui] (Catalyst 16) |
| `toolbarBackgroundVisibility(_:for:)` | 18 | 18 | 15 | `toolbarBackground(_:for:)` (16/13) | [API · swiftui] |
| `toolbarTitleDisplayMode(_:)`, `toolbar(removing:)` | 17 | 17 | 14 | `navigationBarTitleDisplayMode` [Unchecked page]; keep the sidebar toggle | [API · swiftui] |
| Long-standing: `toolbarTitleMenu`, `toolbarRole`, `toolbarBackground` 16/16/13; `ToolbarItemPlacement`, `ToolbarItemGroup`, `toolbar(id:content:)` 14/14/11; `.topBarLeading` (back-deployed before iOS 17), `.bottomBar` 14/14/— | ≤ 16 | ≤ 16 | ≤ 13 | — | [API · swiftui] |

### Presentation
| Symbol | iOS | iPadOS | macOS | Below that version | tag |
|---|---|---|---|---|---|
| `ContainerBackgroundPlacement.navigation` | 18 | 18 | — | The system background of the column; nothing to design | [API · swiftui] |
| `presentationSizing(_:)` | 18 | 18 | 15 | The default sheet size; `presentationDetents` on iPhone | [API · swiftui] |
| `ContentUnavailableView` | 17 | 17 | 14 | No system empty-state view: a plain `Label` and `Text` message in the content | [API · swiftui] |
| `containerBackground(_:for:)` | 17 | 17 | 14 | The system background; nothing to design | [API · swiftui] |
| `presentationBackground`, `presentationBackgroundInteraction`, `presentationCompactAdaptation` | 16.4 | 16.4 | 13.3 | The system sheet background; a modal sheet; the system's compact adaptation | [API · swiftui] |
| `presentationDetents`, `presentationDragIndicator` | 16 | 16 | 13 | A full-height `sheet` only | [API · swiftui] |
| `alert(_:isPresented:actions:message:)`, `confirmationDialog(…)` | 16 | 16 | 13 | The older `alert`/`actionSheet` modifiers [Unchecked pages]; same anatomy | [API · swiftui] |
| `ShareLink` | 16 | 16 | 13 | UIKit `UIActivityViewController`, AppKit `NSSharingServicePicker` [Unchecked pages] | [API · swiftui] |
| `PhotosPicker` | 16 | 16 | 13 | `PHPickerViewController` [Unchecked page] | [API · photosui] (Catalyst "-") |
| `help(_:)`, `contextMenu(menuItems:preview:)`, `contextMenu(forSelectionType:menu:primaryAction:)` | 16 | 16 | 13 | `contextMenu` without preview [Unchecked page]; no tooltip | [API · swiftui] |
| Long-standing: `interactiveDismissDisabled` 15/15/12; `fullScreenCover` 14/14/—; `sheet`, `popover` 13/13/10.15 | ≤ 15 | ≤ 15 | ≤ 12 | — | [API · swiftui] |

### Controls
| Symbol | iOS | iPadOS | macOS | Below that version | tag |
|---|---|---|---|---|---|
| `PickerStyle.tabs` | 27 | 27 | 27 | `.segmented` | [API · swiftui] |
| `TextFieldStyle.bordered`, `textInputBorderShape(_:)` | 27 | 27 | 27 | `.roundedBorder` (13/13/10.15, availability ends 27.3) | [API · swiftui] |
| `PrimitiveButtonStyle.glass`, `.glassProminent` | 26 | 26 | 26 | `.bordered`, `.borderedProminent` | [API · swiftui] |
| `ButtonRole.close`, `.confirm` | 26 | 26 | 26 | `.cancel` role; a Done button in `.confirmationAction` | [API · swiftui] |
| `SliderTick` | 26 | 26 | 26 | `Slider` without ticks | [API · swiftui] |
| `labelIconToTitleSpacing(_:)` | 26 | 26 | 26 | The system spacing; nothing to design | [API · swiftui] |
| `Chart3D` | 26 | 26 | 26 | A 2D `Chart` | [API · charts] |
| `PickerStyle.palette`, `paletteSelectionEffect(_:)` | 17 | 17 | 14 | `.segmented`, or `.menu` inside a menu | [API · swiftui] |
| `ButtonBorderShape.circle` | 17 | 17 | 14 | `.capsule` [Unchecked page] | [API · swiftui] |
| `ControlSize.extraLarge` | 17 | 17 | 14 | `.large` (it resolves to `.large` outside visionOS anyway) | [API · swiftui] |
| `SectorMark` | 17 | 17 | 14 | `BarMark` [Unchecked page] | [API · charts] |
| `Gauge` | 16 | 16 | 13 | `ProgressView` | [API · swiftui] |
| `PickerStyle.navigationLink` | 16 | 16 | — | `.menu` or `.inline` | [API · swiftui] |
| `searchable(text:placement:prompt:)` (this overload), `searchSuggestions(_:)` | 16 | 16 | 13 | The iOS 15 `searchable` overloads [Unchecked]; no suggestions | [API · swiftui] |
| `badge(_:)` | 16 | 16 | 13 | No badge; show the count in the row text | [API · swiftui] |
| `Chart` (Swift Charts) | 16 | 16 | 13 | No system chart: a `List` of values | [API · charts] |
| Long-standing: `.borderedProminent`, `tint(_:)`, `SearchFieldPlacement` 15/15/12; `ToggleStyle.button` 15/15/12 (no Catalyst); `Menu`, `ColorPicker`, `Label`, `ProgressView`, `TextEditor` 14/14/11; `Button`, `Picker`, `DatePicker`, `Toggle`, `Slider`, `Stepper`, `TextField`, `SecureField` 13/13/10.15 | ≤ 15 | ≤ 15 | ≤ 12 | — | [API · swiftui] |

### Lists and collections
| Symbol | iOS | iPadOS | macOS | Below that version | tag |
|---|---|---|---|---|---|
| `Table` | 16 | 16 | 12 | iOS 15: a `List` showing the first column's essentials | [API · swiftui] |
| `FormStyle.columns` | 16 | 16 | 13 | The default `Form` | [API · swiftui] |
| `scrollContentBackground(_:)` | 16 | 16 | 13 | The style's system background; nothing to design | [API · swiftui] |
| `listRowSeparatorTint`, `listSectionSeparator` | 15 | 15 | 13 | The style's separators; nothing to design | [API · swiftui] |
| `swipeActions(edge:allowsFullSwipe:content:)` | 15 | 15 | 12 | `onDelete` swipe-to-delete and a `contextMenu` [Unchecked page] | [API · swiftui] |
| Long-standing: `ListStyle.insetGrouped` 14/14/—; `ListStyle.sidebar` 14/14/10.15; `ListStyle.bordered` —/—/12; `LazyVGrid`, `OutlineGroup`, `DisclosureGroup` 14/14/11; `List`, `Form` 13/13/10.15 | ≤ 14 | ≤ 14 | ≤ 12 | — | [API · swiftui] |

### Materials and effects (Liquid Glass among them)
| Symbol | iOS | iPadOS | macOS | Below that version | tag |
|---|---|---|---|---|---|
| `glassEffect(_:in:)`, `Glass`, `GlassEffectContainer` | 26 | 26 | 26 | The system draws the earlier look; standard bars and controls draw no glass; nothing to design | [API · swiftui] |
| `backgroundExtensionEffect()` | 26 | 26 | 26 | Content stops at the sidebar; nothing to design | [API · swiftui] |
| `safeAreaBar(edge:alignment:spacing:content:)` | 26 | 26 | 26 | `safeAreaInset(edge:)` [Unchecked page]; no scroll edge effect | [API · swiftui] |
| `ScrollEdgeEffectStyle`, `scrollEdgeEffectStyle(_:for:)` | 26 | 26 | 26 | The earlier bar backgrounds; nothing to design | [API · swiftui] |
| `ConcentricRectangle` | 26 | 26 | 26 | `RoundedRectangle` [Unchecked page] | [API · swiftui] |
| `UIDesignRequiresCompatibility` (Info.plist) | 26 | 26 | 26 | The page: the system ignores it when the app is built for iOS, iPadOS or macOS 27 or later | [API · plist] |
| Long-standing: `Material` 15/15/12; `accessibilityReduceTransparency` 13/13/10.15 | ≤ 15 | ≤ 15 | ≤ 12 | — | [API · swiftui] |

### Text, symbols and the rest
| Symbol | iOS | iPadOS | macOS | Below that version | tag |
|---|---|---|---|---|---|
| `symbolEffect(_:options:value:)` | 17 | 17 | 14 | A static symbol; nothing to design | [API · swiftui] |
| `Spring` | 17 | 17 | 14 | `Animation.spring(response:dampingFraction:)` [Unchecked page] | [API · swiftui] |
| `Font.Width` | 16 | 16 | 13 | The standard width | [API · swiftui] |
| `UIMenu.preferredElementSize` (UIKit) | 16 | 16 | — | Large menu layout (the list) | [API · uikit] |
| Long-standing: `DynamicTypeSize`, `symbolVariant(_:)`, `SymbolRenderingMode` 15/15/12 | ≤ 15 | ≤ 15 | ≤ 12 | — | [API · swiftui] |
| `Font.TextStyle.extraLargeTitle` | 13 (as printed) | 13 | — | visionOS style; don't use it on iPhone or Mac | [API · swiftui] |
| `NSTokenField`, `NSBrowser` (AppKit) | — | — | listed with no version | — | [API · appkit] |

### Deprecations ending in 27.3
`NavigationView` (13/13/10.15 to 27.3), `FileDocument` (14/14/11 to 27.3) and `TextFieldStyle.roundedBorder`
(13/13/10.15 to 27.3) close their availability at 27.3 (Xcode 27.3 SDK). Design for the replacements: `NavigationStack`/`NavigationSplitView`, the `DocumentGroup`
`init(allowCreating:editor:makeDocument:)` family, and `.bordered` + `textInputBorderShape`. Below 27, use the
replacements where they exist (16+ for navigation); otherwise use the deprecated one [API · swiftui] [Inferred].

## Android

### Compose Material3 components
Stable releases [API · m3rel]: 1.3.0 on 2024-09-04, 1.4.0 on 2025-09-24, 1.5.0 on 2026-11-18. The notes show that the
Expressive APIs existed in the 1.4 alphas behind `@ExperimentalMaterial3ExpressiveApi`. They became stable in 1.5.0
("no longer require the @ExperimentalMaterial3ExpressiveApi opt-in", 1.5.0-alpha23). A row that names an alpha and no
stable summary is [Inferred]. "Below that version" names the composable an app on an older Material3 uses instead.

| Component | First stable in | Below that version | tag |
|---|---|---|---|
| `AppBarWithSearch` | 1.5.0, still experimental | `TopAppBar` with a search action opening `SearchBar` | [API · m3rel] |
| `LoadingIndicator`, `ContainedLoadingIndicator` | 1.5.0, still experimental | `CircularProgressIndicator` | [API · m3rel] |
| `MaterialShapes` | 1.5.0, still experimental | The `Shapes` scale | [API · m3rel] |
| `MediumFlexibleTopAppBar`, `TwoRowsTopAppBar` | 1.5.0 | `MediumTopAppBar` | [API · m3rel] |
| `LargeFlexibleTopAppBar` | 1.5.0 | `LargeTopAppBar` | [Inferred] (graduated 1.5.0-alpha23) |
| `FlexibleBottomAppBar` (docked toolbar) | 1.5.0 | `BottomAppBar` | [Inferred] (graduated 1.5.0-alpha23) |
| `HorizontalFloatingToolbar` | 1.5.0 | `BottomAppBar` | [API · m3rel] |
| `ShortNavigationBar` | 1.5.0 | `NavigationBar` | [Inferred] (seen from 1.4.0-alpha16) |
| `WideNavigationRail` | 1.5.0 | `NavigationRail` | [Inferred] |
| `ModalWideNavigationRail` | 1.5.0 | `ModalNavigationDrawer` | [Inferred] (added 1.4.0-alpha01) |
| `ButtonGroup` | 1.5.0 | A `Row` of buttons; `SingleChoiceSegmentedButtonRow` for a connected group | [API · m3rel] |
| `ToggleButton` and its filled, tonal, elevated, outlined variants | 1.5.0 | `IconToggleButton`, or `FilterChip` for a labelled toggle | [API · m3rel] |
| `SplitButton` (`SplitButtonLayout` deprecated in 1.5.0-alpha25) | 1.5.0 | A `Button` beside an `IconButton` that opens a `DropdownMenu` | [API · m3rel] |
| `FloatingActionButtonMenu`, FAB sizes | 1.5.0 | One `FloatingActionButton`/`LargeFloatingActionButton`; other actions in the top app bar | [Inferred] (1.5.0-alpha19 "Graduate FAB and FAB Menu") |
| Button sizes XS–XL; icon-button sizes, widths, shape morph | 1.5.0 | The default 40dp `Button` and `IconButton` | [Inferred] |
| `LinearWavyProgressIndicator`, `CircularWavyProgressIndicator` | 1.5.0 | `LinearProgressIndicator`, `CircularProgressIndicator` | [API · m3rel] |
| `MaterialExpressiveTheme`, `expressiveLightColorScheme()` | 1.5.0 | `MaterialTheme`, `lightColorScheme()` | [API · m3rel] (notes spell them differently) |
| Expressive and segmented `ListItem` | 1.5.0 | `ListItem` | [API · m3rel] |
| Expressive menus (`DropdownMenuGroup`, `DropdownMenuPopup`) | 1.5.0 | `DropdownMenu` | [Inferred] |
| `TextFieldLabelPosition` (`Inside`, `Cutout`; `Attached` is deprecated) | 1.4.0 (the API reference; corrected 2026-12-01) | The default floating label | [API · m3rel] |
| `VibrantTimePickerDialog` | 1.5.0 | `TimePickerDialog` | [API · m3rel] |
| `VerticalSlider` | 1.5.0 | `Slider` | [Inferred] (added 1.4.0-alpha06) |
| `material3-ripple` artifact, inset focus rings (opt-in) | 1.5.0 | The system draws the earlier ripple; nothing to design | [API · m3rel] |
| Multi-browse and uncontained carousels | 1.3.0 experimental; stable 1.5.0 | `LazyRow` | [API · m3rel] |
| `MotionScheme` (components use it) | 1.4.0 | The system draws the earlier motion; nothing to design | [API · m3rel] |
| `SearchBar`, `ExpandedFullScreenSearchBar`, `ExpandedDockedSearchBar`, `SearchBarState` | 1.4.0; `SearchBarState` stable 1.5.0 | The earlier `SearchBar`/`DockedSearchBar` overloads | [API · m3rel] |
| `SecureTextField`, `OutlinedSecureTextField` | 1.4.0 | `TextField` with a password visual transformation | [API · m3rel] |
| `TimePickerDialog` | 1.4.0 | `AlertDialog` holding a `TimePicker` | [API · m3rel] |
| `HorizontalCenteredHeroCarousel` | 1.4.0 | `HorizontalMultiBrowseCarousel` | [API · m3rel] |
| `PullToRefreshBox` | 1.3.0 | [Unchecked] the pre-1.3 API was not read | [API · m3rel] |
| Predictive back in `ModalBottomSheet`, `SearchBar`; drawers opt-in | 1.3.0, on Android 14+ ("on U+") | No predictive animation; nothing to design | [API · m3rel] |
| `PrimaryTabRow`/`SecondaryTabRow`; `HorizontalDivider`/`VerticalDivider` | before 1.3.0 (named in 1.2.0) | — | [API · m3rel] |
| `VerticalFloatingToolbar`, `ToggleFloatingActionButton`, medium and large extended FABs, emphasized type styles | not named in any stable summary | — | [Unchecked] |

### Adaptive library (`material3-adaptive`)
Stable releases [API · adrel]: 1.0.0 on 2024-09-04, 1.1.0 on 2025-03-12, 1.2.0 on 2025-10-22, 1.3.0 on 2026-08-12.

| Component | First stable in | Below that version | tag |
|---|---|---|---|
| `currentWindowAdaptiveInfoV2()` (V1 deprecated) | 1.3.0 | `currentWindowAdaptiveInfo()` | [API · adrel] |
| Reflow and levitate pane strategies; large and extra-large width classes | 1.2.0 | Hide the extra pane; treat ≥ 840dp as expanded | [API · adrel] |
| `NavigableListDetailPaneScaffold`, `NavigableSupportingPaneScaffold`; pane expansion by drag | 1.1.0 | `ListDetailPaneScaffold`/`SupportingPaneScaffold` with fixed split | [API · adrel] |
| `ListDetailPaneScaffold`, `SupportingPaneScaffold` | 1.0.0 | A single pane by window size class | [API · adrel] |
| `NavigationSuiteScaffold` | Material3 1.3.0 (released with it) | `NavigationBar`/`NavigationRail` chosen by size class | [Inferred] |

### Platform features
| Platform feature | API level | Below that level | tag |
|---|---|---|---|
| Large screens ignore orientation, aspect-ratio and resizability locks (sw ≥ 600dp; games and user opt-in excepted; opt-out ends at target 37) | target 36 (Android 16) | Locks hold; letterboxing | [API · a16] |
| Predictive back system animations by default for apps targeting it | target 36 on Android 16+ | Opt-in apps: on by default from Android 15; Android 13–14 only behind a developer option | [API · pb, a16] |
| Edge-to-edge enforced (opt-out removed when targeting 36) | target 35 on Android 15+ | `enableEdgeToEdge()` gives the same layout on earlier versions; design edge-to-edge anyway | [API · e2e] |
| Per-app language | 33 (Android 13) | AppCompat 1.6.0+ backport down to 32 and lower | [API · lang] |
| Notification runtime permission | 33 (Android 13) | Apps targeting ≤ 32: the system prompts when the first channel is created | [API · notif] |
| Themed (monochrome) icons | 33 (Android 13) | The normal icon; Android 16 QPR 2 themes icons automatically | [API · icon] |
| Photo picker | 30 (Android 11) with Google System Updates | Backport through Google Play services for 19–29 (and Android Go 11–12); otherwise `ACTION_OPEN_DOCUMENT` | [API · photo] |
| Splash screen API | Android 12 (API 31 [Inferred]: the page names no level) | `core-splashscreen` brings it to API 23+ | [API · splash] |
| Dynamic colour | Android 12 (API 31 [Inferred]) | The brand `ColorScheme`; the page states no fallback | [API · dyn] |

## Contradictions with the other reference files
The ones found while writing this file were settled at their sources on 2026-12-01, in the files concerned:
`UIDesignRequiresCompatibility` (ignored when building for version 27, so the earlier look cannot be kept),
`TimePickerDialog` (Material3 1.4.0), predictive back in sheets and search (Material3 1.3.0, on Android 14 and
later), `supportLargeAndXLargeWidth` (a parameter of `currentWindowAdaptiveInfo`, adaptive 1.2.0, deprecated in
1.3.0) and the floating-toolbar and wavy-progress names. One is still open: whether stable 1.5.0 ships `SplitButton`
or only `SplitButtonLayout`; the component looks the same either way `[Unchecked]`.

## Not checked
- `toolbarMinimizeBehavior` does not exist: the API is `toolbarMinimizationBehavior(_:for:)`, in the toolbars table above.
  Checked on 2026-12-01 against Xcode 27.3's SwiftUI interface, which declares only the second; Apple's own
  exported Xcode skill `swiftui-whats-new-27` writes the first, and is wrong on the name.
- `ReservedRegion` (`GeometryProxy.reservedRegions(kind:options:layoutDirectionBehavior:)`, `.occlusion` and `.division` kinds for hinges/camera cutouts): **iOS 27.1+** (verified in Xcode 27.3 SDK `SwiftUICore` on 2026-12-16). `accessibilityShowBorders` (a lead from a third party, not found in Xcode 27.3's SwiftUI interface) is not dated here.
- Not fetched, though the files name them: `ButtonBorderShape.capsule`, `PrimitiveButtonStyle.bordered`,
  `ListStyle.inset`/`.grouped`/`.plain`, `TabViewStyle` cases beyond those above, `WindowStyle`, `windowToolbarLabelStyle`
  and the other scene modifiers, `InspectorCommands`, `ToolbarItemPlacement.title`/`.principal`/semantic placements,
  `PresentationDetent` cases, `GaugeStyle` cases, `DatePickerStyle` cases,
  `Animation.smooth`/`snappy`/`bouncy`, `Font.Design`, `rect(corners:isUniform:)`, `searchable` iOS 15 overloads,
  `safeAreaInset`, `PHPickerViewController`, `UIActivityViewController`, `NSComboBox`, `NSPathControl`, `NSImageView`,
  `NSStatusItem` [Unchecked].
- Compose: the minimum SDK of each Material3 version; the last 74k characters of the compose-material3 and adaptive
  release pages (releases older than 1.1.0); whether the pane scaffolds are still experimental in adaptive 1.3.0;
  the API file names against the notes' names [Unchecked].
- The API levels of the splash screen and dynamic colour (the pages say only "Android 12") [Inferred: 31].
