# Apple components: lists, presentations and bars

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-12-01 by a second reader and corrected at the sources.
> Part 2 of 2. Buttons, menus, pickers, fields and other controls are in
> [apple-components-controls.md](apple-components-controls.md). Pages are dated © 2026. Machine at fetch: Xcode 27.3
> (27B52), macOS 27.0.1. Availability as "i" (iOS and iPadOS), "mac" (macOS), "Cat" (Mac Catalyst).

## Contents
- Lists, rows, sections, swipe actions, disclosure groups
- Tables and forms
- Alerts and confirmation dialogs
- Sheets, detents, full-screen covers, popovers, inspectors
- Toolbars: items, placements, title, title menu, spacers, overflow, backgrounds
- Tab bars and tab items
- Sidebars and split views
- Materials and colour on bars
- Seven questions, answered
- Not found or unchecked

## Sources

| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| lists | HIG Lists and tables | https://developer.apple.com/design/human-interface-guidelines/lists-and-tables | 2023-06-21 | 2026-11-30 |
| disclosure | HIG Disclosure controls | https://developer.apple.com/design/human-interface-guidelines/disclosure-controls | no change log | 2026-11-30 |
| alerts | HIG Alerts | https://developer.apple.com/design/human-interface-guidelines/alerts | 2024-02-02 | 2026-11-30 |
| action-sheets | HIG Action sheets | https://developer.apple.com/design/human-interface-guidelines/action-sheets | no change log | 2026-11-30 |
| sheets | HIG Sheets | https://developer.apple.com/design/human-interface-guidelines/sheets | 2026-03-24 button placement | 2026-11-30 |
| popovers | HIG Popovers | https://developer.apple.com/design/human-interface-guidelines/popovers | no change log | 2026-11-30 |
| modality | HIG Modality | https://developer.apple.com/design/human-interface-guidelines/modality | 2023-12-05 | 2026-11-30 |
| toolbars | HIG Toolbars | https://developer.apple.com/design/human-interface-guidelines/toolbars | 2025-12-16 Liquid Glass | 2026-11-30 |
| tab-bars | HIG Tab bars | https://developer.apple.com/design/human-interface-guidelines/tab-bars | 2026-06-08 terminology | 2026-11-30 |
| sidebars | HIG Sidebars | https://developer.apple.com/design/human-interface-guidelines/sidebars | 2026-06-08 icon colours | 2026-11-30 |
| split-views | HIG Split views | https://developer.apple.com/design/human-interface-guidelines/split-views | 2025-06-09 | 2026-11-30 |
| materials | HIG Materials | https://developer.apple.com/design/human-interface-guidelines/materials | 2025-09-09 Liquid Glass | 2026-11-30 |
| color | HIG Color | https://developer.apple.com/design/human-interface-guidelines/color | 2025-12-16 Liquid Glass | 2026-11-30 |
| ui:List | List, ListStyle, listRowBackground, listRowSeparatorTint, listSectionSeparator, Section, swipeActions | https://developer.apple.com/documentation/swiftui/list | i 13 / mac 10.15 | 2026-11-30 |
| ui:scb | scrollContentBackground(_:) | https://developer.apple.com/documentation/swiftui/view/scrollcontentbackground(_:) | i 16 / mac 13 | 2026-11-30 |
| ui:Table | Table | https://developer.apple.com/documentation/swiftui/table | i 16 / mac 12 | 2026-11-30 |
| ui:Form | Form, FormStyle | https://developer.apple.com/documentation/swiftui/formstyle | i 16 / mac 13 | 2026-11-30 |
| ui:Disclosure | DisclosureGroup, OutlineGroup | https://developer.apple.com/documentation/swiftui/disclosuregroup | i 14 / mac 11 | 2026-11-30 |
| ui:alert | alert(_:isPresented:actions:message:), confirmationDialog(…) | https://developer.apple.com/documentation/swiftui/view/confirmationdialog(_:ispresented:titlevisibility:actions:message:) | i 16 / mac 13 | 2026-11-30 |
| ui:sheet | sheet, fullScreenCover, presentationDetents, PresentationDetent, presentationBackground, presentationBackgroundInteraction, presentationDragIndicator, presentationCompactAdaptation, presentationSizing, interactiveDismissDisabled, dismiss | https://developer.apple.com/documentation/swiftui/view/presentationdetents(_:) | detents i 16 / mac 13; background i 16.4 / mac 13.3 | 2026-11-30 |
| ui:popover | popover(isPresented:attachmentAnchor:arrowEdge:content:) | https://developer.apple.com/documentation/swiftui/view/popover(ispresented:attachmentanchor:arrowedge:content:) | i 13 / mac 10.15 | 2026-11-30 |
| ui:inspector | inspector(isPresented:content:), inspectorColumnWidth | https://developer.apple.com/documentation/swiftui/view/inspector(ispresented:content:) | i 17 / mac 14 | 2026-11-30 |
| ui:Toolbar | ToolbarItem, ToolbarItemGroup, ToolbarItemPlacement, ToolbarSpacer, toolbar(id:content:), toolbar(removing:), toolbarRole, sharedBackgroundVisibility, visibilityPriority, ToolbarOverflowMenu | https://developer.apple.com/documentation/swiftui/toolbaritemplacement | i 14 / mac 11; spacer 26; overflow 27 | 2026-11-30 |
| ui:titleMenu | toolbarTitleMenu(content:) | https://developer.apple.com/documentation/swiftui/view/toolbartitlemenu(content:) | i 16 / mac 13 | 2026-11-30 |
| ui:barBg | toolbarBackground(_:for:), toolbarBackgroundVisibility(_:for:), ToolbarPlacement | https://developer.apple.com/documentation/swiftui/view/toolbarbackgroundvisibility(_:for:) | i 16–18 / mac 13–15 | 2026-11-30 |
| ui:container | containerBackground(_:for:), ContainerBackgroundPlacement | https://developer.apple.com/documentation/swiftui/containerbackgroundplacement/navigation | i 17 / mac 14; `.navigation` i 18 | 2026-11-30 |
| ui:Split | NavigationSplitView, navigationSplitViewColumnWidth, backgroundExtensionEffect | https://developer.apple.com/documentation/swiftui/navigationsplitview | i 16 / mac 13; effect 26 | 2026-11-30 |
| ui:Tab | TabView, Tab, TabViewStyle, tabBarMinimizeBehavior, tabViewBottomAccessory | https://developer.apple.com/documentation/swiftui/tabviewstyle | i 18 / mac 15 for Tab | 2026-11-30 |
| ui:title | navigationTitle, navigationSubtitle | https://developer.apple.com/documentation/swiftui/view/navigationsubtitle(_:) | subtitle i 26 / mac 13 | 2026-11-30 |
| ui:sizing | PresentationSizing | https://developer.apple.com/documentation/swiftui/presentationsizing.md | i 18 / mac 15 | 2026-12-01 |
| ui:minimize | TabBarMinimizeBehavior | https://developer.apple.com/documentation/swiftui/tabbarminimizebehavior.md | i 26 / mac 26 | 2026-12-01 |
| ui:tbmin | toolbarMinimizationBehavior(_:for:) | https://developer.apple.com/documentation/swiftui/view/toolbarminimizationbehavior(_:for:).md | i 27 / mac 27 | 2026-12-01 |
| avail | Availability table | `availability.md` (this folder): first versions copied from each symbol's page | — | 2026-12-01 |

Re-read on 2026-12-01: sheets, toolbars, tab-bars, color.

## Lists, rows, sections, swipe actions, disclosure groups

`List` — i 13, mac 10.15. SwiftUI picks the style by platform and container; `listStyle(_:)` overrides. Multi-select on iOS needs edit mode; Mac and iPad with a pointer don't. [API · ui:List]

| `ListStyle` | Platforms |
|---|---|
| `.automatic` | all |
| `.plain` | all |
| `.grouped` | iOS, iPadOS (not macOS) |
| `.insetGrouped` | iOS, iPadOS (not macOS) |
| `.inset`, `.inset(alternatesRowBackgrounds:)` | i 14, mac 11 |
| `.sidebar` | i 14, mac 10.15 |
| `.bordered`, `.bordered(alternatesRowBackgrounds:)` | macOS 12 only |
[API · ui:List]

| Part | A design may change | The system owns |
|---|---|---|
| Row background | `listRowBackground(_:)` (any view) [API · ui:List] | selection highlight, row insets of the style [Inferred] |
| List background | `scrollContentBackground(.hidden)` then a background of your own; on macOS 15+ it also toggles the seamless window look [API · ui:scb] | default grouped/system background colours [Guideline · color] |
| Separators | `listRowSeparatorTint`, `listSectionSeparator` — preferences only: "The list style is the final arbiter" [API · ui:List] | which edges show (the top is often omitted) |
| Sections | header, footer, `isExpanded:` collapsing (a `.sidebar` header shows a disclosure) [API · ui:List] | header typography and spacing per style [Inferred] |
| Swipe actions | `swipeActions(edge:allowsFullSwipe:)`; order, `tint`, `.destructive` role (red) [API · ui:List] | `.fill` symbol variant, full-swipe runs the first action, removes the synthesised Delete [API · ui:List] |

- HIG: text suits rows; persistent highlight for navigation, brief highlight + checkmark for options; info button reveals details only, a disclosure indicator navigates; no index next to trailing accessories. macOS: sortable columns, resizable columns, alternating rows, outline view for hierarchy. [Guideline · lists]
- Grouped lists use the grouped background colours (`systemGroupedBackground` and its secondary/tertiary). [Guideline · color]
- `DisclosureGroup` / `OutlineGroup` — i 14, mac 11, not tvOS or watchOS. Triangle (leading, points down when open) with a descriptive label; disclosure button: at most one per view. [API · ui:Disclosure] [Guideline · disclosure]

## Tables and forms

`Table` — i 16, mac 12. In compact width it hides headers and every column after the first; only macOS scrolls horizontally; styles `.automatic`, `.inset`, `.bordered` (macOS). [API · ui:Table]

`Form` — "grouped lists on iOS, and as aligned vertical stacks on macOS". `FormStyle`: `.automatic`, `.grouped` (scrolling sections, labels leading, controls trailing), `.columns` (trailing-aligned labels beside leading-aligned values, no scrolling). Same backgrounds as List (`scrollContentBackground`, `listRowBackground`). [API · ui:Form] [Inferred]
- macOS forms: labels end with a colon; a mini switch may control a row in a grouped form. [API · ui:Form] [Guideline · toggles]

## Alerts and confirmation dialogs

`alert(_:isPresented:actions:message:)` — i 16, mac 13. Every action dismisses; no actions → system adds "OK"; no default Cancel unless a `.cancel` button is given; the system may reorder buttons by role; on iOS only `Text` labels; message is plain text. [API · ui:alert]
- HIG: title, optional message, up to three buttons; title at most two lines; button titles one or two words, verbs, title case; "Cancel" always for cancelling; default button trailing or top, Cancel leading or bottom; never make Cancel the default; Esc or Command-Period cancels on iOS, iPadOS, macOS, visionOS. A text field is allowed (iOS, iPadOS, macOS, visionOS); macOS adds icon, accessory view, suppression checkbox, help button. Avoid alerts at launch and for undoable actions. [Guideline · alerts]
- What a design changes: title, message, button titles and roles. Everything else (layout, material, order) is the system's. [Inferred from alerts, ui:alert]

`confirmationDialog(_:isPresented:titleVisibility:actions:message:)` — i 16, mac 13 (action sheet on iOS). Includes a standard dismiss action by default; a `.cancel` button replaces it; in regular width on iOS it is a popover dismissed by tapping outside, with no dismiss button. [API · ui:alert]
- HIG: for choices that follow an intentional action; single-line title; message only if needed; destructive buttons at the top in destructive style; Cancel at the bottom; never scrolls. Not supported in visionOS. [Guideline · action-sheets]

## Sheets, detents, full-screen covers, popovers, inspectors

`sheet(isPresented:onDismiss:content:)` — i 13, mac 10.15. In vertically compact contexts (iPhone landscape) it becomes a full-screen cover unless `presentationCompactAdaptation` says otherwise. [API · ui:sheet]
- Detents: `.large` (default), `.medium` (about half; inactive in compact height), `.fraction`, `.height`, `.custom`. More than one detent → people drag to resize; `presentationDragIndicator` shows the grabber. The detents page says nothing about iPad or macOS. [API · ui:sheet]
- `presentationBackground(_:)` (i 16.4, mac 13.3) fills the whole sheet and allows translucency, except "macOS sheets are always opaque". `presentationBackgroundInteraction` enables the content behind up to a detent. `presentationSizing` (i 18, mac 15): `.automatic`, `.form` ("slightly less wide than `.page`"), `.page` (about a page of paper), `.fitted` (the content's ideal size), and the modifiers `.fitted(horizontal:vertical:)` and `.sticky(horizontal:vertical:)` (grows, never shrinks). [API · ui:sheet, ui:sizing]
- HIG iOS/iPadOS: Cancel (or Close) on the leading edge of the top toolbar, Done on the trailing edge; never Done alone; never Cancel, Done and Back together; support swiping down to dismiss and confirm with an action sheet when there are unsaved changes; grabber on resizable sheets; iPad prefers page or form sheet styles. [Guideline · sheets]
- HIG macOS: a card over the dimmed parent window, sized for its content, buttons in the content; people can use other windows meanwhile; use a panel for repeated input. One sheet at a time. [Guideline · sheets]

`fullScreenCover(isPresented:onDismiss:content:)` — i 14, not macOS. No dismissal gesture is documented; dismiss through the binding or `dismiss`. [API · ui:sheet] For media, camera, multistep editing. [Guideline · modality]

`popover(isPresented:attachmentAnchor:arrowEdge:content:)` — i 13, mac 10.15, not tvOS or watchOS. On iPhone it becomes a sheet (full-screen cover when vertically compact) unless adapted; arrow edge respected from iOS 18.1 and always on macOS. [API · ui:popover]
- HIG: small amount of content; closes on a tap or click outside or on choosing an item; Close/Cancel/Done only when it adds clarity; save work on automatic close; one at a time, nothing on top except an alert; never for warnings; avoid in compact width. macOS popovers can detach into a panel. [Guideline · popovers]

`inspector(isPresented:content:)` — i 17, mac 14. A trailing column in regular width, a sheet in compact width; `inspectorColumnWidth(min:ideal:max:)` is a request SwiftUI may override; on macOS double-clicking the divider uses `ideal`. No page documents changing its background or how it is dismissed beyond its binding. [API · ui:inspector]

`interactiveDismissDisabled(_:)` blocks dragging a sheet down and tapping/clicking outside a popover; it makes a macOS popover nontransient; programmatic dismissal still works. `dismiss` closes a sheet or popover, pops a stack, and closes a window if called from a window's root. [API · ui:sheet]

## Toolbars: items, placements, title, title menu, spacers, overflow, backgrounds

HIG anatomy: leading edge (back, sidebar toggle, title, document menu; not customisable), centre (common controls, or the title; customisable on iPadOS and macOS; collapses into the overflow menu first), trailing edge (important items, inspector buttons, search, More menu, primary action; always visible). At most about three groups; title under 15 characters; never the app name as title. [Guideline · toolbars]
- Prefer symbols over text except actions like Edit; system symbols without borders; standard Back and Close symbols, never text "Back"/"Close"; keep text-labelled actions apart from symbol actions with fixed space; one prominent primary action, trailing. [Guideline · toolbars]
- "Reduce the use of toolbar backgrounds and tinted controls": let the content colour the bar and use a scroll edge effect (`ScrollEdgeEffectStyle`). Standard items have radii concentric with the bar. [Guideline · toolbars]
- macOS: the toolbar is in the window frame, items have no bezel, and every toolbar item is also a menu-bar command. [Guideline · toolbars]

| `ToolbarItemPlacement` | Where |
|---|---|
| `.automatic` | macOS: current section, leading to trailing; iPadOS: centre if the bar is customisable, else trailing; iOS: trailing |
| `.principal` | centre of the macOS toolbar and of the iOS/iPadOS navigation bar; overrides `navigationTitle`; not watchOS |
| `.navigation` | leading; macOS before the inline title |
| `.primaryAction` | macOS leading; iOS/iPadOS trailing |
| `.secondaryAction` (i 16, mac 13) | frequent but not required; the customisable items on iPadOS |
| `.status` | centre on macOS; centre of the bottom toolbar on iOS/iPadOS |
| `.confirmationAction` | macOS sheet: trailing-most, accent background; iOS: the primary-action spot |
| `.cancellationAction` | macOS sheet: before confirmation; iOS: leading |
| `.destructiveAction` | macOS sheet: leading, cautionary look; iOS: trailing |
| `.topBarLeading`, `.topBarTrailing` | iOS only (not macOS) |
| `.topBarPinnedTrailing` (i 27, visionOS 27) | trailing; **never moves to the overflow menu** regardless of bar width |
| `.bottomBar` | iOS only (not macOS) |
| `.keyboard` | above the iOS keyboard; macOS Touch Bar |
| `.title`, `.largeTitle`, `.largeSubtitle`, `.subtitle` | iOS/iPadOS only (title i 14; others i 26) |
| deprecated `.navigationBarLeading`/`.navigationBarTrailing` | use `topBar…` |
[API · ui:Toolbar]

- `ToolbarSpacer` (i 26, mac 26): fixed or flexible space, user-customisable. `sharedBackgroundVisibility(.hidden)` (i/mac 26) takes an item out of its group's shared glass. `toolbar(removing:)` removes `.sidebarToggle`, `.search`, `.title`. `toolbarRole`: `.automatic`, `.browser` (leading title on iPadOS), `.editor`, `.navigationStack`. `navigationSubtitle` i 26 / mac 13. On iOS 27, top bar actions are circular icon-only Liquid Glass controls (`.ios-bar-btn.icon` with SF Symbol + `accessibilityLabel`); never put text status pills in `.topBarLeading`/`.topBarTrailing`. [API · ui:Toolbar, ui:title]
- SDK 27 interaction & presentation additions: `.swipeActionsContainer()` enables `.swipeActions(edge:allowsFullSwipe:content:onPresentationChanged:)` outside `List`; `.reorderable()` + `.reorderContainer(for:)` enables drag-to-reorder on any container (`LazyVStack`, `LazyVGrid`, `List`); `alert(_:item:actions:message:)` and `confirmationDialog(_:item:titleVisibility:actions:message:)` bind directly to `Binding<T?>`; prefer `.alternatingRowBackgrounds()` over soft-deprecated `ListStyle` alternating initializers. [API · Xcode 27.3 SDK]
- Customisation: `toolbar(id:content:)`; only iPadOS 16+ and macOS let people customise; on iPadOS only `.secondaryAction` items. [API · ui:Toolbar]

## Tab bars and tab items

- `TabView` + `Tab` (i 18, mac 15). `TabViewStyle`: `.sidebarAdaptable` (iPhone bottom bar; iPad top bar convertible to a sidebar; macOS always a sidebar), `.tabBarOnly`, `.page` (not macOS). `TabSection` groups tabs in the sidebar. `tabBarMinimizeBehavior` (i 26; `.automatic`, `.never`, `.onScrollDown`, `.onScrollUp`; minimising "is supported for tab bars on only iPhone"), `tabViewBottomAccessory` (i 26). [API · ui:Tab, ui:minimize]
- HIG: navigation only, never actions; always visible except under a modal; single-word labels; filled SF Symbols (icon above label in compact, beside in regular); never hide or disable tabs; avoid overflow (the trailing tab becomes More); iPad customisable default of five or fewer; a search tab may sit at the trailing end; badges only for critical information. iOS tab bar floats on Liquid Glass (iOS 26+ [API · avail]). Not watchOS. [Guideline · tab-bars]

## Sidebars and split views

- `NavigationSplitView` (i 16, mac 13): two or three columns; collapses to a stack on iPhone and narrow iPad windows; adds the `.sidebarToggle` item on some platforms; `navigationSplitViewColumnWidth` is a request. Sidebar rows: a `List` with `.sidebar` style, `Label` rows. [API · ui:Split, ui:List]
- HIG: sidebars float on Liquid Glass on iOS, iPadOS and macOS; extend rich content beneath them with a scroll or `backgroundExtensionEffect()`; at most two levels of hierarchy; SF Symbols for rows; icons use the accent colour by default (on macOS the user's accent colour replaces yours, except fixed-colour icons); don't hide by default; macOS row height and glyph size follow the user's small/medium/large sidebar setting; nothing critical at the bottom. Prefer a tab bar first on iPadOS. [Guideline · sidebars, color]
- macOS split views: vertical, horizontal or both; thin 1-pt divider preferred; sensible min/max pane sizes; several ways to reveal hidden panes. [Guideline · split-views]

## Materials and colour on bars

- Liquid Glass (iOS, iPadOS, macOS 26+ [API · avail]) is the functional layer (bars, sidebars, controls); never in the content layer, except a slider or toggle while it is being used. Variants: regular (most system components, sidebars, alerts, popovers) and clear (over media; add a 35% dark dimming layer over bright content). Custom glass: `glassEffect(_:in:)` sparingly. [Guideline · materials] [API · ui:glass]
- Bars and tab bars switch between light and dark glass by the content behind them; their symbols and text are monochrome by default; sidebars are more opaque. Colour sparingly, on the background of the primary action. [Guideline · color]
- Standard materials (ultraThin, thin, regular, thick on iOS) belong to the content layer; use vibrant label colours on them. [Guideline · materials]
- `toolbarBackground(_:for:)` is a request the bar may not fulfil; `toolbarBackgroundVisibility` (i 18, mac 15) `.automatic` lets navigation and tab bar backgrounds depend on scroll position; placements `.navigationBar`, `.tabBar`, `.bottomBar`, `.windowToolbar`… "Not all bars support all types of customizations." [API · ui:barBg]

## Seven questions, answered

**1. A title with a menu in the toolbar's centre.** `toolbarTitleMenu(content:)` lists availability on iOS 16, macOS 13 and more, but its page describes behaviour only "In iOS and iPadOS": tapping the navigation title opens the menu. [API · ui:titleMenu] On iPhone the inline title sits in the centre; on iPad the centre placement depends on the toolbar role (`.browser` and `.editor` lead-align it). [API · ui:Toolbar] [Inferred] On macOS the HIG puts the title and a document menu on the leading edge, with the title in the centre only if it is not leading. [Guideline · toolbars] A menu in the centre on every platform is `ToolbarItem(placement: .principal)` holding a `Menu`; it replaces the title. [API · ui:Toolbar] [Inferred] How `toolbarTitleMenu` renders on macOS is not documented. [Unchecked]

**2. Text label beside or instead of a toolbar symbol.** Toolbars on iOS and macOS show a `Label` as icon only by default; `.labelStyle(.titleAndIcon)` shows both and `.titleOnly` shows text. [API · ui:Label] The HIG prefers symbols, allows text for actions symbols don't express (Edit), and wants text-labelled items kept in their own group with fixed space. [Guideline · toolbars] On macOS people can also customise a `toolbar(id:)` toolbar. [API · ui:Toolbar] Whether macOS people can switch the toolbar to icon and text was not documented on the pages read. [Unchecked]

**3. Sidebar and inspector backgrounds.** The HIG says sidebars float in the Liquid Glass layer on iOS, iPadOS and macOS, more opaque than bars, and asks for content to extend beneath them instead of recolouring them. [Guideline · sidebars, color] On iOS and iPadOS 18+, `containerBackground(_:for: .navigation)` sets a column's background, and `.navigationSplitView` sets the colour behind the columns. [API · ui:container] `.navigation` lists no macOS availability. [API · ui:container] On macOS the documented lever is `scrollContentBackground`, which controls the seamless window look of a `List` or `Form` (macOS 15+). [API · ui:scb] No page documents a way to change an inspector's background. So a design does not make the sidebar or inspector match the content on macOS; it draws them as system glass. [Inferred]

**4. Destructive actions.** Distinguish them with the destructive role: red in menus, context menus, swipe actions, alerts and dialogs. Never make them the primary button. [Guideline · buttons] [API · ui:List] Don't alert for common, undoable deletions; alert for uncommon destructive actions that can't be undone. [Guideline · alerts] A destructive alert needs a Cancel. A deliberately chosen action (Empty Trash) is not styled destructive in its confirming alert. [Guideline · alerts] Confirm destructive pull-down items with an action sheet on iOS or a popover on iPadOS. [Guideline · pull-down] Before losing content when a modal closes, ask for confirmation. [Guideline · modality, sheets]

**5. Ways to dismiss.**

| Presentation | Button and role | Gesture or pointer | Escape |
|---|---|---|---|
| Sheet, iOS/iPadOS | Cancel or Close leading (`.cancel` / `.close`), Done trailing (`.confirm`) | swipe down; confirm unsaved changes | [Unchecked] |
| Sheet, macOS | buttons in the content (`.cancellationAction`, `.confirmationAction`) | none documented | [Unchecked] |
| Popover | Close/Cancel/Done only when it clarifies | tap or click outside; choosing an item | [Unchecked] |
| Inspector | its binding / toolbar button | not documented | [Unchecked] |
| Alert | Cancel (`.cancel`); every action dismisses | iOS: going Home | Esc or Command-Period on iOS, iPadOS, macOS, visionOS [Guideline · alerts] |
| Confirmation dialog | system Cancel by default | outside tap when shown as an iPad popover | [Unchecked] |
| Full-screen cover (iOS) | a button you provide | none documented | [Unchecked] |
[Guideline · sheets, popovers, alerts] [API · ui:alert, ui:sheet, ui:inspector]

What a design must always give: "an obvious way to dismiss a modal view". On iOS, iPadOS and watchOS that is a top-toolbar button or a swipe down. On macOS and tvOS it is a button in the main content. [Guideline · modality] A sheet with Done must also have Cancel or Back. [Guideline · sheets] A full-screen cover documents no gesture, so it needs a button. [Inferred from ui:sheet]

**6. How many toolbar items before overflow.** No guideline gives a number of items. It says: avoid overcrowding, at most about three groups, and a title under 15 characters. [Guideline · toolbars] On macOS and iPadOS the system adds an overflow menu by itself when items no longer fit, and centre items collapse first. Don't add an overflow menu manually or design one that overflows by default. [Guideline · toolbars] On iOS, prioritise and put the rest in a More menu. [Guideline · toolbars] In the API, items that don't fit "may" go to an overflow menu on iOS, iPadOS and macOS. `visibilityPriority` (iOS 27, macOS 26.1) orders what leaves first. `ToolbarOverflowMenu` (iOS 27, not macOS) always overflows. [API · ui:Toolbar] Tab bars turn the trailing tab into More when tabs don't fit. [Guideline · tab-bars]

**7. Custom colour or background in lists, forms and tab bars.**
- Lists and forms: a design may set the row background (`listRowBackground`), hide and replace the list background (`scrollContentBackground(.hidden)`), request a separator tint (the style decides), and tint swipe actions. [API · ui:List, ui:scb]
- Tab bars: the selected item takes the accent colour or tint. [Guideline · color] `toolbarBackground(for: .tabBar)` and `toolbarBackgroundVisibility` are requests a bar may not honour. [API · ui:barBg] The glass, its light/dark adaptation, the monochrome unselected items and the red badge are the system's. [Guideline · color, tab-bars] Tab-bar background, fonts and item tints are listed as customisable only for tvOS. [Guideline · tab-bars]

## Not found or unchecked

- [Unchecked] macOS rendering of `toolbarTitleMenu`.
- [Unchecked] Escape-key dismissal of sheets, popovers, inspectors and confirmation dialogs (only alerts are documented).
- [Unchecked] How an inspector is dismissed besides its binding, and whether its background can change.
- [Unchecked] Detent behaviour on iPad and macOS (the page is silent).
- [Unchecked] Whether macOS people can switch toolbar display to icon-and-text.
- `toolbarMinimizeBehavior` returned 404 because the API is named `toolbarMinimizationBehavior(_:for:)` (i/mac 27): it minimises the navigation bar on scroll, its one supported placement, and an integrated top tab bar with it. [API · ui:tbmin]
- [Unchecked] Member pages not read: `listRowSeparator`, `listSectionSeparatorTint`, `TabRole`, `bottomOrnament`, `accessoryBar`, the grouped and vertical-page tab styles, `PresentationAdaptation` values.
