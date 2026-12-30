# Apple components: lists, presentations and bars

> Lists, forms, alerts, sheets, toolbars, tab bars and sidebars on iPhone, iPad and Mac, for iOS, iPadOS and macOS 27.
> Part 2 of 2. Buttons, menus, pickers, fields and other controls are in
> [apple-components-controls.md](apple-components-controls.md). Availability is written as "i"
> (iOS and iPadOS), "mac" (macOS), "Cat" (Mac Catalyst) and the first version that has it. «(not certain)» marks what
> Apple leaves open; the list is at the end.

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
- Not certain: say so when a design depends on it

## Lists, rows, sections, swipe actions, disclosure groups

`List` — i 13, mac 10.15. SwiftUI picks the style by platform and container; `listStyle(_:)` overrides. Selecting
several rows on iPhone and iPad goes through Select or Edit: draw that button and the editing state. On the Mac rows are
selected directly. A pointer drag over a grid on iPad also selects, as an addition, never the only way.

| `ListStyle` | Platforms |
|---|---|
| `.automatic` | all |
| `.plain` | all |
| `.grouped` | iOS, iPadOS (not macOS) |
| `.insetGrouped` | iOS, iPadOS (not macOS) |
| `.inset`, `.inset(alternatesRowBackgrounds:)` | i 14, mac 11 |
| `.sidebar` | i 14, mac 10.15 |
| `.bordered`, `.bordered(alternatesRowBackgrounds:)` | macOS 12 only |

| Part | A design may change | The system owns |
|---|---|---|
| Row background | `listRowBackground(_:)` (any view) | selection highlight, row insets of the style |
| List background | `scrollContentBackground(.hidden)` then a background of your own; on macOS 15+ it also toggles the seamless window look | default grouped/system background colours |
| Separators | `listRowSeparatorTint`, `listSectionSeparator` — preferences only: the list style has the last word | which edges show (the top is often omitted) |
| Sections | header, footer, `isExpanded:` collapsing (a `.sidebar` header shows a disclosure) | header typography and spacing per style |
| Swipe actions | `swipeActions(edge:allowsFullSwipe:)`; order, `tint`, `.destructive` role (red) | `.fill` symbol variant, full-swipe runs the first action, removes the synthesised Delete |

- Text suits rows; persistent highlight for navigation, brief highlight + checkmark for options; info button reveals
  details only, a disclosure indicator navigates; no index next to trailing accessories. macOS: sortable columns,
  resizable columns, alternating rows, outline view for hierarchy.
- Long text does not go whole in a row: the row carries the title and the detail has the text. Where rows may differ
  only at the end (file names, addresses, identifiers), cut in the middle, so that both ends show, on every platform.
- Column headings are nouns or short noun phrases, title case, no end punctuation. A single-column list with no heading
  takes a title or a section header that says what it holds.
- Grouped lists use the grouped background colours (`systemGroupedBackground` and its secondary/tertiary).
- `DisclosureGroup` / `OutlineGroup` — i 14, mac 11, not tvOS or watchOS. Triangle (leading, points down when open) with
  a descriptive label. What people use most stays in view; only the advanced part goes behind it. macOS disclosure
  button: beside the one control it extends (as in the Save panel), down when closed and up when open; at most one per
  view.

## Tables and forms

`Table` — i 16, mac 12. In compact width it hides headers and every column after the first; only macOS scrolls
horizontally; styles `.automatic`, `.inset`, `.bordered` (macOS).

`Form` — grouped lists on iOS, aligned vertical stacks on macOS. `FormStyle`: `.automatic`, `.grouped` (scrolling
sections, labels leading, controls trailing), `.columns` (trailing-aligned labels beside leading-aligned values, no
scrolling). Same backgrounds as List (`scrollContentBackground`, `listRowBackground`).
- macOS forms: labels end with a colon; a mini switch may control a row in a grouped form.

## Alerts and confirmation dialogs

**Where the buttons go** (leading and trailing swap in right-to-left languages)

| Piece | iPhone, iPad | Mac | Apple TV | Apple Watch |
|---|---|---|---|---|
| Alert, buttons in a row | Cancel leading; default or likeliest trailing | the same | Cancel first, with the focus | the same as iPhone |
| Alert, buttons stacked | default or likeliest on top, Cancel at the bottom | the same | the same | the same |
| Alert, one button | Done, or OK if it only informs; never Cancel | the same | the same | the same |
| Confirmation dialog | destructive first, in red, then the others; no Cancel drawn, a tap outside closes it | destructive first, Cancel last | destructive first, Cancel last | Cancel in the top leading corner; four buttons at most with it |
| Sheet, no fields | ✕ alone: trailing. With Done: Cancel leading, Done trailing [This skill's rule for ✕ alone] | at the bottom of the content: Cancel, then the confirming one at the trailing end; a destructive one apart, leading | a button in the content | the system's, top leading corner; a symbol, never words that read as a title |
| Sheet with fields | ✕ trailing; the main action at the bottom of the form [This skill's rule] | as above | as above | as above |
| Sheet in several steps | first: Cancel leading; later ones: Back leading. Done trailing, inactive until the last step | as above, with Back | as above | as above |
| Full-screen cover | a closing button of your own, placed as in a sheet | none | a button in the content | as a sheet |
| Help button | none | lower corner opposite the other buttons, level with them | none | none |

A row whose titles no longer fit, or at the largest text sizes, becomes a stack: the default goes on top and Cancel to
the bottom, so the drawn order is turned round, not just stacked.

`alert(_:isPresented:actions:message:)` — i 16, mac 13. Every action dismisses; no actions → system adds "OK"; no
default Cancel unless a `.cancel` button is given; the system may reorder buttons by role; on iOS only `Text` labels;
message is plain text.
- Title, optional message, up to three buttons; title at most two lines; button titles one or two words, verbs, title
  case; "Cancel" always for cancelling; default button trailing or top, Cancel leading or bottom; never make Cancel the
  default; Esc or Command-Period cancels on iOS, iPadOS, macOS, visionOS. A text field is allowed (iOS, iPadOS, macOS,
  visionOS); macOS adds icon, accessory view, suppression checkbox, help button. Avoid alerts at launch and for undoable
  actions.
- **Mac alert**: 260 pt wide, app icon 64 pt. When title and message take one line each, icon and text are centred; if
  either wraps, both go to the leading edge. Buttons side by side, 110 pt each, when both titles fit, the default at the
  trailing end; otherwise stacked, the default first. A destructive button takes no Return key.
- What a design changes: title, message, button titles and roles. Everything else (layout, material, order) is the
  system's.

`confirmationDialog(_:isPresented:titleVisibility:actions:message:)` — i 16, mac 13 (action sheet on iOS). Includes a
standard dismiss action by default; a `.cancel` button replaces it; in regular width on iOS it is a popover dismissed by
tapping outside, with no dismiss button. On iOS and iPadOS 27.2, on iPhone too it is a glass balloon with an arrow to
its button, 240 pt wide (288 on iPad), text at the leading edge, no Cancel and no dimming; when a choice can lose data,
add the `.cancel` action in the code all the same. `alert` is 320 pt, centred, with leading text and capsules side by
side.
- **How they really look**, alert, dialog and menu alike, in light and in dark: regular glass (never the `.clear`
  variant) that lets the screen show through blurred, never a solid or near-black box; words and symbols in the label's
  colour (black in light, white in dark), never the app's; a destructive button in the system's red on the same grey.
  Only the alert's default action (`.keyboardShortcut(.defaultAction)`) is filled with the accent.
- **The default action's words are always white**, also over a light accent: white on lime can't be read, and no API
  changes it. With a light accent in either appearance, leave the default action out (both buttons grey) or give
  `AccentColor` a deeper value. Audit: `alert-default-unreadable`.
- **Set the product's colour in the `AccentColor` asset**, not with `.tint` on the root view: the tint leaks into the
  alert, paints its words and clashes with the default action's fill.
- Only with two or more actions to choose from; a single one is an `alert` (above). For choices that follow an
  intentional action; single-line title; message only if needed; destructive buttons at the top in destructive style;
  Cancel at the bottom; never scrolls. Not supported in visionOS.

## Sheets, detents, full-screen covers, popovers, inspectors

`sheet(isPresented:onDismiss:content:)` — i 13, mac 10.15. In vertically compact contexts (iPhone landscape) it becomes
a full-screen cover unless `presentationCompactAdaptation` says otherwise.
- Detents: `.large` (default), `.medium` (about half; inactive in compact height), `.fraction`, `.height`, `.custom`.
  More than one detent → people drag to resize; `presentationDragIndicator` shows the grabber. How detents behave on
  iPad and macOS: (not certain).
- `presentationBackground(_:)` (i 16.4, mac 13.3) fills the whole sheet and allows translucency, except on macOS, where
  sheets are always opaque. `presentationBackgroundInteraction` enables the content behind up to a detent.
  `presentationSizing` (i 18, mac 15): `.automatic`, `.form` (slightly less wide than `.page`), `.page` (about a page of
  paper), `.fitted` (the content's ideal size), and the modifiers `.fitted(horizontal:vertical:)` and
  `.sticky(horizontal:vertical:)` (grows, never shrinks).
- iOS/iPadOS: with two buttons, Cancel (or Close) on the leading edge of the top toolbar, Done on the trailing edge;
  never Done alone; never Cancel, Done and Back together; support swiping down to dismiss and confirm unsaved changes
  with an action sheet; grabber on resizable sheets; iPad prefers page or form sheet styles. When the only choice is to
  discard, use an alert; Save / Discard stays an action sheet. [This skill's rule]
- **Where the closing button goes**: when it is the only button in the bar, at the **trailing** edge, where the thumb
  reaches it (`ToolbarItem(placement: .topBarTrailing) { Button(role: .close) }`, or `.cancel` when it drops something).
  With a confirming ✓ at the trailing edge, ✕ goes leading and the two are never on one side. If the bar has another
  action (Edit), that one goes leading and closing stays trailing. This is a default chosen for reach: the platform's
  own place for a lone Cancel or Close is the leading edge, and an app that has it there is not wrong. iPhone and iPad.
  [This skill's rule]
- **A sheet with fields**: ✕ (Cancel) alone in the bar, so trailing, and the main action (Save, Connect) as a prominent
  button at the bottom, right above the keyboard, never repeated as a ✓ in the bar. Done at the top trailing edge stays
  for sheets without fields (options, filters, a selection). iPhone and iPad; on the Mac the buttons already close the
  sheet's content. [This skill's rule]
- macOS: a card over the dimmed parent window, sized for its content, buttons in the content; people can use other
  windows meanwhile; use a panel for repeated input. One sheet at a time.

`fullScreenCover(isPresented:onDismiss:content:)` — i 14, not macOS. It has no dismissal gesture; dismiss through the
binding or `dismiss`. For media, camera, multistep editing.

`popover(isPresented:attachmentAnchor:arrowEdge:content:)` — i 13, mac 10.15, not tvOS or watchOS. On iPhone it becomes
a sheet (full-screen cover when vertically compact) unless adapted; arrow edge respected from iOS 18.1 and always on
macOS.
- Its arrow points at the control that opened it; it covers neither that control nor content people need meanwhile, and
  is only as big as what it holds. With one open, a single tap on another bar button closes it and opens the other.
- Small amount of content; closes on a tap or click outside, or on choosing an item when only one can be chosen (with
  several, it stays open until people close it or tap outside); Close/Cancel/Done only when it adds clarity;
  save work on automatic close; one at a time, nothing on top except an alert; never for warnings; avoid in compact
  width. macOS popovers can detach into a panel.

`inspector(isPresented:content:)` — i 17, mac 14. A trailing column in regular width, a sheet in compact width;
`inspectorColumnWidth(min:ideal:max:)` is a request SwiftUI may override; on macOS double-clicking the divider uses
`ideal`. It closes through its binding; there is no known way to change its background (not certain).

`interactiveDismissDisabled(_:)` blocks dragging a sheet down and tapping/clicking outside a popover; it makes a macOS
popover nontransient; programmatic dismissal still works. `dismiss` closes a sheet or popover, pops a stack, and closes
a window if called from a window's root.

**Presentations the system already has.** Name them in the notes and draw only the button that opens them and what comes back:

| Need | Name |
|---|---|
| Open, export or move a file | `fileImporter`, `fileExporter`, `fileMover`; the panel's button and message may be reworded (`fileDialogConfirmationLabel`, `fileDialogMessage`) |
| Look at a file without opening it | `quickLookPreview` |
| Pick photos, contacts, apps to limit | `photosPicker`, `contactAccessPicker`, `familyActivityPicker` |
| Translate a text | `translationPresentation` |
| Subscription, refund, offer code | `manageSubscriptionsSheet`, `refundRequestSheet`, `offerCodeRedemption` |
| Subscribe to Apple Music; recommend another app | `musicSubscriptionOffer`; `appStoreOverlay` |

- Closing a window with something unsaved asks through `dismissalConfirmationDialog`. A «don't ask again» checkbox in a dialog
  (`dialogSuppressionToggle`) shows only on the Mac.
- In a sheet with detents, say whether a swipe over its content first enlarges the sheet or scrolls
  (`presentationContentInteraction`).

## Toolbars: items, placements, title, title menu, spacers, overflow, backgrounds

Anatomy: leading edge (back, sidebar toggle, title, document menu; not customisable), centre (common controls, or the
title; customisable on iPadOS and macOS; collapses into the overflow menu first), trailing edge (important items,
inspector buttons, search, More menu, primary action; always visible). At most about three groups; title under 15
characters; never the app name as title.
- Prefer symbols over text except actions like Edit; system symbols without borders; standard Back and Close symbols,
  never text "Back"/"Close"; keep text-labelled actions apart from symbol actions with fixed space; one prominent
  primary action, trailing.
- A toolbar button that is on (a filter applied) keeps its symbol and the system fills its background with the tint.
  Draw that state: it is a selection, not a second primary action.
- Few toolbar backgrounds and tinted controls: let the content colour the bar and use a scroll edge effect
  (`ScrollEdgeEffectStyle`). Standard items have radii concentric with the bar.
- macOS: the toolbar is in the window frame, items have no bezel, and every toolbar item is also a menu-bar command.

| `ToolbarItemPlacement` | Where |
|---|---|
| `.automatic` | macOS: current section, leading to trailing; iPadOS: centre if the bar is customisable, else trailing; iOS: trailing |
| `.principal` | centre of the macOS toolbar and of the iOS/iPadOS navigation bar; overrides `navigationTitle`; not watchOS |
| `.navigation` | leading; macOS before the inline title |
| `.primaryAction` | macOS leading; iOS/iPadOS trailing |
| `.secondaryAction` (i 16, mac 13) | frequent but not required; the customisable items on iPadOS |
| `.status` | centre on macOS; centre of the bottom toolbar on iOS/iPadOS |
| `.confirmationAction` | macOS sheet: trailing-most, accent background; iOS: the primary-action spot |
| `.cancellationAction` | macOS sheet: before confirmation; iOS: leading, so only beside a confirming action |
| `.destructiveAction` | macOS sheet: leading, cautionary look; iOS: trailing |
| `.topBarLeading`, `.topBarTrailing` | iOS only (not macOS) |
| `.topBarPinnedTrailing` (i 27, visionOS 27) | trailing; **never moves to the overflow menu** regardless of bar width |
| `.bottomBar` | iOS only (not macOS) |
| `.keyboard` | above the iOS keyboard; macOS Touch Bar |
| `.title`, `.largeTitle`, `.largeSubtitle`, `.subtitle` | iOS/iPadOS only (title i 14; others i 26) |
| deprecated `.navigationBarLeading`/`.navigationBarTrailing` | use `topBar…` |

- `ToolbarSpacer` (i 26, mac 26): fixed or flexible space, user-customisable. `sharedBackgroundVisibility(.hidden)`
  (i/mac 26) takes an item out of its group's shared glass. `toolbar(removing:)` removes `.sidebarToggle`, `.search`,
  `.title`. `toolbarRole`: `.automatic`, `.browser` (leading title on iPadOS), `.editor`, `.navigationStack`.
  `navigationSubtitle` i 26 / mac 13. On iOS 27 draw top bar actions as circular icon-only Liquid Glass controls
  (`.ios-bar-btn.icon` with SF Symbol + `accessibilityLabel`) and no text status pills in the bar. Edit, Select and a
  value that informs stay in words, because no symbol says them well
- SDK 27 interaction & presentation additions: `.swipeActionsContainer()` enables
  `.swipeActions(edge:allowsFullSwipe:content:onPresentationChanged:)` outside `List`; `.reorderable()` +
  `.reorderContainer(for:)` enables drag-to-reorder on any container (`LazyVStack`, `LazyVGrid`, `List`);
  `alert(_:item:actions:message:)` and `confirmationDialog(_:item:titleVisibility:actions:message:)` bind directly to
  `Binding<T?>`; prefer `.alternatingRowBackgrounds()` over soft-deprecated `ListStyle` alternating initializers.
- Customisation: `toolbar(id:content:)`; only iPadOS 16+ and macOS let people customise; on iPadOS only
  `.secondaryAction` items.

## Tab bars and tab items

- `TabView` + `Tab` (i 18, mac 15). `TabViewStyle`: `.sidebarAdaptable` (iPhone bottom bar; iPad top bar convertible to
  a sidebar; macOS always a sidebar), `.tabBarOnly`, `.page` (not macOS). `TabSection` groups tabs in the sidebar.
  `tabBarMinimizeBehavior` (i 26; `.automatic`, `.never`, `.onScrollDown`, `.onScrollUp`; minimising works only on
  iPhone), `tabViewBottomAccessory` (i 26).
- Navigation only, never actions; always visible except under a modal; single-word labels; filled SF Symbols (icon above
  label in compact, beside in regular); never hide or disable tabs; avoid overflow (the trailing tab becomes More); iPad
  customisable default of five or fewer; a search tab may sit at the trailing end; badges only for critical information.
  iOS tab bar floats on Liquid Glass (iOS 26+). Not watchOS.

## Sidebars and split views

- `NavigationSplitView` (i 16, mac 13): two or three columns; collapses to a stack on iPhone and narrow iPad windows;
  adds the `.sidebarToggle` item on some platforms; `navigationSplitViewColumnWidth` is a request. Sidebar rows: a
  `List` with `.sidebar` style, `Label` rows.
- A sidebar is a full-height column against the window's edge, in the system's own glass, never a floating card; extend
  rich content beneath it with a scroll or `backgroundExtensionEffect()`; at most two levels of hierarchy; SF Symbols
  for rows; icons use the accent colour by default (on macOS the user's accent colour replaces yours, except
  fixed-colour icons); macOS row height and glyph size follow the user's small/medium/large sidebar setting; nothing
  critical at the bottom. Prefer a tab bar first on iPadOS.
- **iPad**: opens with the sidebar shown in landscape and hidden in portrait, the detail across the whole window; draw
  both. The system's toggle is at the leading end of the detail's bar while hidden, at the trailing end of the sidebar's
  own bar while shown. The sidebar pushes the detail: a full-height column against the edge, 320 pt, which people drag
  up to 400; title centred in its bar, not large; rows 52 pt, the selected one a capsule. What sits in the sidebar's bar
  (an Add button) goes away with it, so an action people always need is also in the detail.
- **Mac**: opens with the sidebar shown, a full-height column with the toggle inside it, at its trailing end; rows 32
  pt.
- macOS split views: vertical, horizontal or both; thin 1-pt divider preferred; sensible min/max pane sizes; several
  ways to reveal hidden panes.

## Materials and colour on bars

- Liquid Glass (iOS, iPadOS, macOS 26+) is the functional layer (bars, sidebars, controls); never in the content layer,
  except a slider or toggle while it is being used. Variants: regular (most system components, sidebars, alerts,
  popovers) and clear (over media; add a 35% dark dimming layer over bright content). Custom glass: `glassEffect(_:in:)`
  sparingly.
- Bars and tab bars switch between light and dark glass by the content behind them; their symbols and text are
  monochrome by default; sidebars are more opaque. Colour sparingly, on the background of the primary action.
- Standard materials (ultraThin, thin, regular, thick on iOS) belong to the content layer; use vibrant label colours on
  them.
- `toolbarBackground(_:for:)` is a request the bar may not fulfil; `toolbarBackgroundVisibility` (i 18, mac 15)
  `.automatic` lets navigation and tab bar backgrounds depend on scroll position; placements `.navigationBar`,
  `.tabBar`, `.bottomBar`, `.windowToolbar`… Not every bar supports every customisation.

## Seven questions, answered

**1. A title with a menu in the toolbar's centre.** `toolbarTitleMenu(content:)` exists from iOS 16 and macOS 13; on iOS
and iPadOS, tapping the navigation title opens the menu. On iPhone the inline title sits in the centre; on iPad the
centre placement depends on the toolbar role (`.browser` and `.editor` lead-align it). On macOS the title and a document
menu go on the leading edge, with the title in the centre only if it is not leading. A menu in the centre on every
platform is `ToolbarItem(placement: .principal)` holding a `Menu`; it replaces the title. How `toolbarTitleMenu` renders
on macOS: (not certain).

**2. Text label beside or instead of a toolbar symbol.** Toolbars on iOS and macOS show a `Label` as icon only by
default; `.labelStyle(.titleAndIcon)` shows both and `.titleOnly` shows text. Prefer symbols, use text for actions
symbols don't express (Edit), and keep text-labelled items in their own group with fixed space. On macOS people can also
customise a `toolbar(id:)` toolbar. Whether people can switch a macOS toolbar to icon and text: (not certain).

**3. Sidebar and inspector backgrounds.** A sidebar's ground is the system's glass on iOS, iPadOS and macOS, more opaque
than the bars'; extend content beneath them instead of recolouring them. On iOS and iPadOS 18+,
`containerBackground(_:for: .navigation)` sets a column's background, and `.navigationSplitView` sets the colour behind
the columns. `.navigation` is not available on macOS. There the lever is `scrollContentBackground`, which controls the
seamless window look of a `List` or `Form` (macOS 15+). There is no known way to change an inspector's background (not
certain). So a design does not make the sidebar or inspector match the content on macOS; it draws them as system glass.

**4. Destructive actions.** Distinguish them with the destructive role: red in menus, context menus, swipe actions,
alerts and dialogs. Never make them the primary button. In a destructive alert draw **no default button**: neither the
destructive one, which takes no Return key, nor Cancel. Don't alert for common, undoable deletions; alert for uncommon
destructive actions that can't be undone. A destructive alert needs a Cancel. **Red in the alert:** the `.destructive`
role is there to warn of a loss the person may not have meant (Delete, in an alert about closing). When they have just
chosen that very action (Empty Trash), the platform leaves the button plain; this skill still draws it red by default,
and a plain one, noted on the screen, is not an error. [This skill's rule] **Which one:** one destructive action and a
way back (delete, erase, discard, sign out) is an `alert` with Cancel, on every Apple platform, also when it starts in a
menu, a row or a sheet; `confirmationDialog` is only for choosing between two or more real actions (Delete Draft / Save
Draft). A balloon with a single red button is a mistake: it reads as a menu and shows no way back. This holds after a
destructive menu item too. [This skill's rule] Before losing content when a modal closes, ask for confirmation.

**5. Ways to dismiss.**

| Presentation | Button and role | Gesture or pointer | Escape |
|---|---|---|---|
| Sheet, iOS/iPadOS | Close or Cancel alone: trailing (`.close` / `.cancel`); with Done: Cancel leading, Done trailing (`.confirm`); with fields, the main action at the bottom | swipe down; confirm unsaved changes | (not certain) |
| Sheet, macOS | buttons in the content (`.cancellationAction`, `.confirmationAction`) | none | (not certain) |
| Popover | Close/Cancel/Done only when it clarifies | tap or click outside; choosing an item, when only one can be chosen | (not certain) |
| Inspector | its binding / toolbar button | (not certain) | (not certain) |
| Alert | Cancel (`.cancel`); every action dismisses | iOS: going Home | Esc or Command-Period on iOS, iPadOS, macOS, visionOS |
| Confirmation dialog | a standard dismiss action by default; none is drawn when it is a balloon (iPhone and iPad, 27.2) | outside tap | (not certain) |
| Full-screen cover (iOS) | a button you provide | none | (not certain) |

What a design must always give: an obvious way to dismiss a modal view. On iOS, iPadOS and watchOS that is a top-toolbar
button or a swipe down. On macOS and tvOS it is a button in the main content. A sheet with Done must also have Cancel or
Back. A full-screen cover has no gesture, so it needs a button.

**6. How many toolbar items before overflow.** There is no set number of items: avoid overcrowding, at most about three
groups, and a title under 15 characters. On macOS and iPadOS the system adds an overflow menu by itself when items no
longer fit, and centre items collapse first. Don't add an overflow menu manually or design one that overflows by
default. On iOS, prioritise and put the rest in a More menu. In the API, items that don't fit may go to an overflow menu
on iOS, iPadOS and macOS. `visibilityPriority` (iOS 27, macOS 26.1) orders what leaves first. `ToolbarOverflowMenu` (iOS
27, not macOS) always overflows. Tab bars turn the trailing tab into More when tabs don't fit.

**7. Custom colour or background in lists, forms and tab bars.**
- Lists and forms: a design may set the row background (`listRowBackground`), hide and replace the list background
  (`scrollContentBackground(.hidden)`), request a separator tint (the style decides), and tint swipe actions.
- Tab bars: the selected item takes the accent colour or tint. `toolbarBackground(for: .tabBar)` and
  `toolbarBackgroundVisibility` are requests a bar may not honour. The glass, its light/dark adaptation, the monochrome
  unselected items and the red badge are the system's. Tab-bar background, fonts and item tints are customisable only on
  tvOS.

## Not certain: say so when a design depends on it

- How `toolbarTitleMenu` looks on macOS, and whether people can switch a Mac toolbar to icon and text.
- Escape-key dismissal of sheets, popovers, inspectors and confirmation dialogs (it is certain only for alerts).
- How an inspector is dismissed besides its binding, and whether its background can change.
- How detents behave on iPad and macOS.
- `toolbarMinimizationBehavior(_:for:)` (i/mac 27, not `toolbarMinimizeBehavior`) minimises the navigation bar on
  scroll, its one supported placement, and an integrated top tab bar with it.
