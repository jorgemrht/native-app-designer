# Availability: what a minimum OS rules out

Compare every symbol a design names with `docs/design/REQUIREMENTS.md` › Technical requirements › Minimum OS. A symbol
whose first version is newer than that minimum needs its fallback named twice: in the design, on the screen that uses
it, and in the hand-off. The fallback is the "Below that version" cell. It names the nearest older native component, or
says the system draws the earlier look and there is nothing to design. It is never a custom re-creation of the newer
component. A minimum equal to the current version (iOS, iPadOS and macOS 27; Compose Material3 1.5.0) rules nothing out.
The skill's floors are iOS, iPadOS, macOS, tvOS and watchOS 27 and Android 13 (API 33): nothing older is designed for. A project that keeps a
lower target gets, in its requirements, the fallback of each piece the design uses that is newer than that target. Compose components ship with the app's library version, not with the
OS: an Android minimum API level never rules a Compose component in or out. Only the library version the app adopts does
that. Only platform features depend on the API level.

The versions are those of Xcode 27.3, Compose Material3 1.5.0 and Material3 Adaptive 1.3.0. A "Below that version" cell
is advice. **(not certain)** marks what is not confirmed: say so when a design depends on it.

## Contents
- Apple: structure and navigation; toolbars; presentation; controls; lists and collections; materials and effects;
  text, symbols and the rest; deprecations
- Android: Compose Material3 components; adaptive library; platform features
- Not certain: say so when a design depends on it

## Apple

Versions are first versions; "—" means the platform does not have it. Rows run newest first; the last rows of a table
group the long-standing ones.

### Structure and navigation
| Symbol | iOS | iPadOS | macOS | Below that version |
|---|---|---|---|---|
| `ArrangementView` (iPhone Duo) | 27.1 | 27.1 | 27.1 | `NavigationSplitView` columns, which collapse by size class |
| `toolbarVerticalCompressionBehavior(_:)` | 27.1 | 27.1 | 27.1 | The system draws the earlier look; nothing to design |
| `tabViewBottomAccessory(content:)` | 26 | 26 | — | No accessory: put the control in the tab's content |
| `tabBarMinimizeBehavior(_:)` | 26 | 26 | 26 | The system draws the earlier look (the bar stays); nothing to design |
| `toolbarMinimizationBehavior(_:for:)` | 27 | 27 | 27 | The navigation bar stays; nothing to design. Only the `navigationBar` placement is supported; a tab bar built into the top bar minimises with it; scroll behaviours are iPhone and iPad only |
| `searchToolbarBehavior(_:)` | 26 | 26 | 26 | On iPhone it lets the search field of the bottom toolbar look like a button while inactive; without it the field stays a field |
| `TabRole.prominent` | 27 | 27 | 27 | Makes one tab stand out, and only one; with none, a `.search` tab may get it. Below 27 no tab is prominent: nothing to design |
| `presentationPlacement(_:)` (`.automatic`, `.center`, `.leading`, `.trailing`) | 27 | 27 | 27 | For sheets only: on the leading or trailing edge the sheet leaves the main content behind it in view. Below 27 the sheet is where the system puts it; an `inspector` is the earlier way to keep content visible beside a panel |
| `Tab`, `TabSection`, `TabRole.search`, `tabViewCustomization(_:)` | 18 | 18 | 15 | `TabView` with `tabItem` items; search as `searchable` in the toolbar, not a tab |
| `TabViewStyle.sidebarAdaptable`, `.tabBarOnly` | 18 | 18 | 15 | iPhone: `TabView`. iPad and Mac: a `NavigationSplitView` sidebar instead of a convertible tab bar |
| `TabViewStyle.grouped` | — | — | 15 | Default Mac `TabView` style |
| `UtilityWindow` | — | — | 15 | `Window` (macOS 13) |
| `inspector(isPresented:content:)`, `inspectorColumnWidth(min:ideal:max:)` | 17 | 17 | 14 | Compact: `sheet`. Regular: a trailing column of `NavigationSplitView` or a `popover` |
| `windowResizability(_:)` | 17 | 17 | 13 | The system's default resizing; nothing to design |
| `Window`, `MenuBarExtra` | — | — | 13 | `WindowGroup`; AppKit `NSStatusItem` for a menu bar extra (not certain) |
| `NavigationStack`, `NavigationSplitView`, `NavigationSplitViewStyle`, `navigationSplitViewColumnWidth`, `navigationDestination(for:destination:)` | 16 | 16 | 13 | `NavigationView` (deprecated, see below) |
| Long-standing: `TabView` 13/13/10.15; `TabViewStyle.page` 14/14/—; `WindowGroup`, `DocumentGroup`, `commands(content:)` 14/14/11; `Settings`, `windowToolbarStyle(_:)` —/—/11; `HSplitView` —/—/10.15 | ≤ 16 | ≤ 16 | ≤ 13 | — |

### Toolbars
| Symbol | iOS | iPadOS | macOS | Below that version |
|---|---|---|---|---|
| `ToolbarItemPlacement.topBarPinnedTrailing` | 27 | 27 | — | `topBarTrailing`; the item may overflow while search is active |
| `ToolbarOverflowMenu` | 27 | 27 | — | Automatic overflow; on iPhone a `Menu` labelled with `ellipsis` holding the rest |
| `visibilityPriority(_:)` | 27 | 27 | 26.1 | Overflow order is the system's; order the items by importance |
| `ToolbarSpacer`, `sharedBackgroundVisibility(_:)` | 26 | 26 | 26 | `ToolbarItemGroup` grouping; the system draws the earlier look |
| `ToolbarItemPlacement.largeTitle`, `.subtitle` | 26 | 26 | — | `navigationTitle` with large display mode; no subtitle |
| `navigationSubtitle(_:)` | 26 | 26 | 13 (Catalyst 16) | iOS/iPadOS: no subtitle; put the text in the content |
| `toolbarBackgroundVisibility(_:for:)` | 18 | 18 | 15 | `toolbarBackground(_:for:)` (16/13) |
| `toolbarTitleDisplayMode(_:)`, `toolbar(removing:)` | 17 | 17 | 14 | `navigationBarTitleDisplayMode` (not certain); keep the sidebar toggle |
| Long-standing: `toolbarTitleMenu`, `toolbarRole`, `toolbarBackground` 16/16/13; `ToolbarItemPlacement`, `ToolbarItemGroup`, `toolbar(id:content:)` 14/14/11; `.topBarLeading` (back-deployed before iOS 17), `.bottomBar` 14/14/— | ≤ 16 | ≤ 16 | ≤ 13 | — |

### Presentation
| Symbol | iOS | iPadOS | macOS | Below that version |
|---|---|---|---|---|
| `ContainerBackgroundPlacement.navigation` | 18 | 18 | — | The system background of the column; nothing to design |
| `presentationSizing(_:)` | 18 | 18 | 15 | The default sheet size; `presentationDetents` on iPhone |
| `ContentUnavailableView` | 17 | 17 | 14 | No system empty-state view: a plain `Label` and `Text` message in the content |
| `containerBackground(_:for:)` | 17 | 17 | 14 | The system background; nothing to design |
| `presentationBackground`, `presentationBackgroundInteraction`, `presentationCompactAdaptation` | 16.4 | 16.4 | 13.3 | The system sheet background; a modal sheet; the system's compact adaptation |
| `presentationDetents`, `presentationDragIndicator` | 16 | 16 | 13 | A full-height `sheet` only |
| `alert(_:isPresented:actions:message:)`, `confirmationDialog(…)` | 16 | 16 | 13 | The older `alert`/`actionSheet` modifiers (not certain); same anatomy |
| `ShareLink` | 16 | 16 | 13 | UIKit `UIActivityViewController`, AppKit `NSSharingServicePicker` (not certain) |
| `PhotosPicker` | 16 | 16 | 13 (no Catalyst) | `PHPickerViewController` (not certain) |
| `help(_:)`, `contextMenu(menuItems:preview:)`, `contextMenu(forSelectionType:menu:primaryAction:)` | 16 | 16 | 13 | `contextMenu` without preview (not certain); no tooltip |
| Long-standing: `interactiveDismissDisabled` 15/15/12; `fullScreenCover` 14/14/—; `sheet`, `popover` 13/13/10.15 | ≤ 15 | ≤ 15 | ≤ 12 | — |

### Controls
| Symbol | iOS | iPadOS | macOS | Below that version |
|---|---|---|---|---|
| `PickerStyle.tabs` | 27 | 27 | 27 | `.segmented` |
| `TextFieldStyle.bordered`, `textInputBorderShape(_:)` | 27 | 27 | 27 | `.roundedBorder` (13/13/10.15, availability ends 27.3) |
| `PrimitiveButtonStyle.glass`, `.glassProminent` | 26 | 26 | 26 | `.bordered`, `.borderedProminent` |
| `ButtonRole.close`, `.confirm` | 26 | 26 | 26 | `.cancel` role; a Done button in `.confirmationAction` |
| `SliderTick` | 26 | 26 | 26 | `Slider` without ticks |
| `labelIconToTitleSpacing(_:)` | 26 | 26 | 26 | The system spacing; nothing to design |
| `Chart3D` | 26 | 26 | 26 | A 2D `Chart` |
| `PickerStyle.palette`, `paletteSelectionEffect(_:)` | 17 | 17 | 14 | `.segmented`, or `.menu` inside a menu |
| `ButtonBorderShape.circle` | 17 | 17 | 14 | `.capsule` (not certain) |
| `ControlSize.extraLarge` | 17 | 17 | 14 | `.large` (it resolves to `.large` outside visionOS anyway) |
| `SectorMark` | 17 | 17 | 14 | `BarMark` (not certain) |
| `Gauge` | 16 | 16 | 13 | `ProgressView` |
| `PickerStyle.navigationLink` | 16 | 16 | — | `.menu` or `.inline` |
| `searchable(text:placement:prompt:)` (this overload), `searchSuggestions(_:)` | 16 | 16 | 13 | The iOS 15 `searchable` overloads (not certain); no suggestions |
| `badge(_:)` | 16 | 16 | 13 | No badge; show the count in the row text |
| `Chart` (Swift Charts) | 16 | 16 | 13 | No system chart: a `List` of values |
| Long-standing: `.borderedProminent`, `tint(_:)`, `SearchFieldPlacement` 15/15/12; `ToggleStyle.button` 15/15/12 (no Catalyst); `Menu`, `ColorPicker`, `Label`, `ProgressView`, `TextEditor` 14/14/11; `Button`, `Picker`, `DatePicker`, `Toggle`, `Slider`, `Stepper`, `TextField`, `SecureField` 13/13/10.15 | ≤ 15 | ≤ 15 | ≤ 12 | — |

### Lists and collections
| Symbol | iOS | iPadOS | macOS | Below that version |
|---|---|---|---|---|
| `Table` | 16 | 16 | 12 | iOS 15: a `List` showing the first column's essentials |
| `FormStyle.columns` | 16 | 16 | 13 | The default `Form` |
| `scrollContentBackground(_:)` | 16 | 16 | 13 | The style's system background; nothing to design |
| `listRowSeparatorTint`, `listSectionSeparator` | 15 | 15 | 13 | The style's separators; nothing to design |
| `swipeActions(edge:allowsFullSwipe:content:)` | 15 | 15 | 12 | `onDelete` swipe-to-delete and a `contextMenu` (not certain) |
| Long-standing: `ListStyle.insetGrouped` 14/14/—; `ListStyle.sidebar` 14/14/10.15; `ListStyle.bordered` —/—/12; `LazyVGrid`, `OutlineGroup`, `DisclosureGroup` 14/14/11; `List`, `Form` 13/13/10.15 | ≤ 14 | ≤ 14 | ≤ 12 | — |

### Materials and effects (Liquid Glass among them)
| Symbol | iOS | iPadOS | macOS | Below that version |
|---|---|---|---|---|
| `glassEffect(_:in:)`, `Glass`, `GlassEffectContainer` | 26 | 26 | 26 | The system draws the earlier look; standard bars and controls draw no glass; nothing to design |
| `backgroundExtensionEffect()` | 26 | 26 | 26 | Content stops at the sidebar; nothing to design |
| `safeAreaBar(edge:alignment:spacing:content:)` | 26 | 26 | 26 | `safeAreaInset(edge:)` (not certain); no scroll edge effect |
| `ScrollEdgeEffectStyle`, `scrollEdgeEffectStyle(_:for:)` | 26 | 26 | 26 | The earlier bar backgrounds; nothing to design |
| `ConcentricRectangle` | 26 | 26 | 26 | `RoundedRectangle` (not certain) |
| `UIDesignRequiresCompatibility` (Info.plist) | 26 | 26 | 26 | Ignored when the app is built for iOS, iPadOS or macOS 27 or later: the earlier look cannot be kept |
| Long-standing: `Material` 15/15/12; `accessibilityReduceTransparency` 13/13/10.15 | ≤ 15 | ≤ 15 | ≤ 12 | — |

### Text, symbols and the rest
| Symbol | iOS | iPadOS | macOS | Below that version |
|---|---|---|---|---|
| `symbolEffect(_:options:value:)` | 17 | 17 | 14 | A static symbol; nothing to design |
| `Spring` | 17 | 17 | 14 | `Animation.spring(response:dampingFraction:)` (not certain) |
| `Font.Width` | 16 | 16 | 13 | The standard width |
| `UIMenu.preferredElementSize` (UIKit) | 16 | 16 | — | Large menu layout (the list) |
| Long-standing: `DynamicTypeSize`, `symbolVariant(_:)`, `SymbolRenderingMode` 15/15/12 | ≤ 15 | ≤ 15 | ≤ 12 | — |
| `Font.TextStyle.extraLargeTitle` | 13 | 13 | — | visionOS style; don't use it on iPhone or Mac |
| `NSTokenField`, `NSBrowser` (AppKit) | — | — | no version given | — |

### Deprecations ending in 27.3
`NavigationView` (13/13/10.15 to 27.3), `FileDocument` (14/14/11 to 27.3) and `TextFieldStyle.roundedBorder`
(13/13/10.15 to 27.3) close their availability at 27.3 (Xcode 27.3 SDK). Design for the replacements:
`NavigationStack`/`NavigationSplitView`, the `DocumentGroup` `init(allowCreating:editor:makeDocument:)` family, and
`.bordered` + `textInputBorderShape`. Below 27, use the replacements where they exist (16+ for navigation); otherwise
use the deprecated one.

## Android

### Compose Material3 components
Stable releases: 1.3.0, 1.4.0, 1.5.0. The Expressive APIs existed in the 1.4
alphas behind `@ExperimentalMaterial3ExpressiveApi` and need no opt-in from 1.5.0 (1.5.0-alpha23). "Below that version"
names the composable an app on an older Material3 uses instead.

| Component | First stable in | Below that version |
|---|---|---|
| `AppBarWithSearch` | 1.5.0, still experimental | `TopAppBar` with a search action opening `SearchBar` |
| `LoadingIndicator`, `ContainedLoadingIndicator` | 1.5.0, still experimental | `CircularProgressIndicator` |
| `MaterialShapes` | 1.5.0, still experimental | The `Shapes` scale |
| `MediumFlexibleTopAppBar`, `TwoRowsTopAppBar` | 1.5.0 | `MediumTopAppBar` |
| `LargeFlexibleTopAppBar` | 1.5.0 (from 1.5.0-alpha23) | `LargeTopAppBar` |
| `FlexibleBottomAppBar` (docked toolbar) | 1.5.0 (from 1.5.0-alpha23) | `BottomAppBar` |
| `HorizontalFloatingToolbar` | 1.5.0 | `BottomAppBar` |
| `ShortNavigationBar` | 1.5.0 (experimental from 1.4.0-alpha16) | `NavigationBar` |
| `WideNavigationRail` | 1.5.0 | `NavigationRail` |
| `ModalWideNavigationRail` | 1.5.0 (experimental from 1.4.0-alpha01) | `ModalNavigationDrawer` |
| `ButtonGroup` | 1.5.0 | A `Row` of buttons; `SingleChoiceSegmentedButtonRow` for a connected group |
| `ToggleButton` and its filled, tonal, elevated, outlined variants | 1.5.0 | `IconToggleButton`, or `FilterChip` for a labelled toggle |
| `SplitButton` (`SplitButtonLayout` deprecated in 1.5.0-alpha25) | 1.5.0 | A `Button` beside an `IconButton` that opens a `DropdownMenu` |
| `FloatingActionButtonMenu`, FAB sizes | 1.5.0 (from 1.5.0-alpha19) | One `FloatingActionButton`/`LargeFloatingActionButton`; other actions in the top app bar |
| Button sizes XS–XL; icon-button sizes, widths, shape morph | 1.5.0 | The default 40dp `Button` and `IconButton` |
| `LinearWavyProgressIndicator`, `CircularWavyProgressIndicator` | 1.5.0 | `LinearProgressIndicator`, `CircularProgressIndicator` |
| `MaterialExpressiveTheme`, `expressiveLightColorScheme()` | 1.5.0 | `MaterialTheme`, `lightColorScheme()` |
| Expressive and segmented `ListItem` | 1.5.0 | `ListItem` |
| Expressive menus (`DropdownMenuGroup`, `DropdownMenuPopup`) | 1.5.0 | `DropdownMenu` |
| `TextFieldLabelPosition` (`Inside`, `Cutout`; `Attached` is deprecated) | 1.4.0 | The default floating label |
| `VibrantTimePickerDialog` | 1.5.0 | `TimePickerDialog` |
| `VerticalSlider` | 1.5.0 (experimental from 1.4.0-alpha06) | `Slider` |
| `material3-ripple` artifact, inset focus rings (opt-in) | 1.5.0 | The system draws the earlier ripple; nothing to design |
| Multi-browse and uncontained carousels | 1.3.0 experimental; stable 1.5.0 | `LazyRow` |
| `MotionScheme` (components use it) | 1.4.0 | The system draws the earlier motion; nothing to design |
| `SearchBar`, `ExpandedFullScreenSearchBar`, `ExpandedDockedSearchBar`, `SearchBarState` | 1.4.0; `SearchBarState` stable 1.5.0 | The earlier `SearchBar`/`DockedSearchBar` overloads |
| `SecureTextField`, `OutlinedSecureTextField` | 1.4.0 | `TextField` with a password visual transformation |
| `TimePickerDialog` | 1.4.0 | `AlertDialog` holding a `TimePicker` |
| `HorizontalCenteredHeroCarousel` | 1.4.0 | `HorizontalMultiBrowseCarousel` |
| `PullToRefreshBox` | 1.3.0 | The earlier pull-to-refresh API (not certain) |
| Predictive back in `ModalBottomSheet`, `SearchBar`; drawers opt-in | 1.3.0, on Android 14+ | No predictive animation; nothing to design |
| `PrimaryTabRow`/`SecondaryTabRow`; `HorizontalDivider`/`VerticalDivider` | before 1.3.0 (1.2.0) | — |
| `VerticalFloatingToolbar`, `ToggleFloatingActionButton`, medium and large extended FABs, emphasized type styles | Stable in 1.5.0; first version (not certain) | — |

### Adaptive library (`material3-adaptive`)
Stable releases: 1.0.0, 1.1.0, 1.2.0, 1.3.0.

| Component | First stable in | Below that version |
|---|---|---|
| `currentWindowAdaptiveInfoV2()` (V1 deprecated) | 1.3.0 | `currentWindowAdaptiveInfo()` |
| Reflow and levitate pane strategies; large and extra-large width classes | 1.2.0 | Hide the extra pane; treat ≥ 840dp as expanded |
| `NavigableListDetailPaneScaffold`, `NavigableSupportingPaneScaffold`; pane expansion by drag | 1.1.0 | `ListDetailPaneScaffold`/`SupportingPaneScaffold` with fixed split |
| `ListDetailPaneScaffold`, `SupportingPaneScaffold` | 1.0.0 | A single pane by window size class |
| `NavigationSuiteScaffold` | Material3 1.3.0 (released with it) | `NavigationBar`/`NavigationRail` chosen by size class |

### Platform features
| Platform feature | API level | Below that level |
|---|---|---|
| Large screens ignore orientation, aspect-ratio and resizability locks (sw ≥ 600dp; games and user opt-in excepted; opt-out ends at target 37) | target 36 (Android 16) | Locks hold; letterboxing |
| Predictive back system animations by default for apps targeting it | target 36 on Android 16+ | Opt-in apps: on by default from Android 15; Android 13–14 only behind a developer option |
| Edge-to-edge enforced (opt-out removed when targeting 36) | target 35 on Android 15+ | `enableEdgeToEdge()` gives the same layout on earlier versions; design edge-to-edge anyway |
| Per-app language | 33 (Android 13) | AppCompat 1.6.0+ backport down to 32 and lower |
| Notification runtime permission | 33 (Android 13) | Apps targeting ≤ 32: the system prompts when the first channel is created |
| Themed (monochrome) icons | 33 (Android 13) | The normal icon; Android 16 QPR 2 themes icons automatically |
| Photo picker | 30 (Android 11) with Google System Updates | Backport through Google Play services for 19–29 (and Android Go 11–12); otherwise `ACTION_OPEN_DOCUMENT` |
| Splash screen API | Android 12 (API 31) | `core-splashscreen` brings it to API 23+ |
| Dynamic colour | Android 12 (API 31) | The brand `ColorScheme` |

## Not certain: say so when a design depends on it

- Whether stable 1.5.0 ships `SplitButton` or only `SplitButtonLayout`: the component looks the same either way.
- `toolbarMinimizeBehavior` does not exist: the API is `toolbarMinimizationBehavior(_:for:)`, in the structure and
  navigation table above.
- `ReservedRegion` (`GeometryProxy.reservedRegions(kind:options:layoutDirectionBehavior:)`, `.occlusion` and `.division`
  kinds for hinges/camera cutouts): **iOS 27.1+**. The first version of
  `accessibilityShowBorders` is (not certain): Xcode 27.3's SwiftUI does not declare it.
- The first version of these, which the other files name: `ButtonBorderShape.capsule`, `PrimitiveButtonStyle.bordered`,
  `ListStyle.inset`/`.grouped`/`.plain`, `TabViewStyle` cases beyond those above, `WindowStyle`,
  `windowToolbarLabelStyle` and the other scene modifiers, `InspectorCommands`,
  `ToolbarItemPlacement.title`/`.principal`/semantic placements, `PresentationDetent` cases, `GaugeStyle` cases,
  `DatePickerStyle` cases, `Animation.smooth`/`snappy`/`bouncy`, `Font.Design`, `rect(corners:isUniform:)`, `searchable`
  iOS 15 overloads, `safeAreaInset`, `PHPickerViewController`, `UIActivityViewController`, `NSComboBox`,
  `NSPathControl`, `NSImageView`, `NSStatusItem`.
- The minimum SDK of each Material3 version, and what changed in releases older than 1.1.0.
