# Apple components: controls

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-12-01 by a second reader and corrected at the sources.
> Part 1 of 2. Lists, forms, tables, presentations, toolbars, tab bars, sidebars, materials and the seven
> recurring questions are in [apple-components-presentation.md](apple-components-presentation.md).
> Pages are dated © 2026. Machine at fetch: Xcode 27.3 (27B52), macOS 27.0.1. API availability is quoted from each
> page's metadata as "i" (iOS and iPadOS), "mac" (macOS), "Cat" (Mac Catalyst). What could not be fetched is listed
> at the end.

## Contents
- Rules that hold for every control
- Buttons: styles, roles, sizes, shapes, glass
- Menus, pull-down and pop-up buttons, context menus
- Pickers, segmented controls, date pickers, colour wells
- Toggles, sliders, steppers
- Text fields, secure fields, search fields, text editors, labels
- Progress, gauges, badges, page controls, charts
- Share link, photo picker, content-unavailable view, tooltips
- SF Symbols in controls
- Mac-only controls
- Not found or unchecked

## Sources

| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| buttons | HIG Buttons | https://developer.apple.com/design/human-interface-guidelines/buttons | 2025-12-16 Liquid Glass | 2026-11-30 |
| menus | HIG Menus | https://developer.apple.com/design/human-interface-guidelines/menus | 2026-06-08 icons | 2026-11-30 |
| pull-down | HIG Pull-down buttons | https://developer.apple.com/design/human-interface-guidelines/pull-down-buttons | 2022-09-14 | 2026-11-30 |
| pop-up | HIG Pop-up buttons | https://developer.apple.com/design/human-interface-guidelines/pop-up-buttons | 2023-10-24 | 2026-11-30 |
| context-menus | HIG Context menus | https://developer.apple.com/design/human-interface-guidelines/context-menus | 2023-12-05 | 2026-11-30 |
| pickers | HIG Pickers | https://developer.apple.com/design/human-interface-guidelines/pickers | 2023-06-05 | 2026-11-30 |
| toggles | HIG Toggles | https://developer.apple.com/design/human-interface-guidelines/toggles | 2024-03-29 | 2026-11-30 |
| sliders | HIG Sliders | https://developer.apple.com/design/human-interface-guidelines/sliders | 2023-06-21 | 2026-11-30 |
| steppers | HIG Steppers | https://developer.apple.com/design/human-interface-guidelines/steppers | no change log | 2026-11-30 |
| segmented | HIG Segmented controls | https://developer.apple.com/design/human-interface-guidelines/segmented-controls | 2023-06-21 | 2026-11-30 |
| text-fields | HIG Text fields | https://developer.apple.com/design/human-interface-guidelines/text-fields | 2023-06-05 | 2026-11-30 |
| search-fields | HIG Search fields | https://developer.apple.com/design/human-interface-guidelines/search-fields | 2026-06-08 search tab | 2026-11-30 |
| text-views | HIG Text views | https://developer.apple.com/design/human-interface-guidelines/text-views | 2023-06-05 | 2026-11-30 |
| labels | HIG Labels | https://developer.apple.com/design/human-interface-guidelines/labels | 2023-06-05 | 2026-11-30 |
| progress | HIG Progress indicators | https://developer.apple.com/design/human-interface-guidelines/progress-indicators | 2023-09-12 | 2026-11-30 |
| gauges | HIG Gauges | https://developer.apple.com/design/human-interface-guidelines/gauges | 2022-09-23 | 2026-11-30 |
| color-wells | HIG Color wells | https://developer.apple.com/design/human-interface-guidelines/color-wells | no change log | 2026-11-30 |
| mac-only | HIG Combo boxes, Token fields, Path controls, Image wells | https://developer.apple.com/design/human-interface-guidelines/combo-boxes (and token-fields, path-controls, image-wells) | no change logs | 2026-11-30 |
| activity-views | HIG Activity views | https://developer.apple.com/design/human-interface-guidelines/activity-views | no change log | 2026-11-30 |
| page-controls | HIG Page controls | https://developer.apple.com/design/human-interface-guidelines/page-controls | 2023-06-21 | 2026-11-30 |
| charts | HIG Charts | https://developer.apple.com/design/human-interface-guidelines/charts | 2022-09-23 | 2026-11-30 |
| sf-symbols | HIG SF Symbols | https://developer.apple.com/design/human-interface-guidelines/sf-symbols | 2025-07-28 SF Symbols 7 | 2026-11-30 |
| help | HIG Offering help | https://developer.apple.com/design/human-interface-guidelines/offering-help | 2023-12-05 | 2026-11-30 |
| ui:Button | Button, ButtonRole, PrimitiveButtonStyle, ButtonBorderShape | https://developer.apple.com/documentation/swiftui/button (buttonrole, primitivebuttonstyle, buttonbordershape) | i 13 / mac 10.15; roles close, confirm i 26 | 2026-11-30 |
| ui:ControlSize | ControlSize, controlSize(_:) | https://developer.apple.com/documentation/swiftui/controlsize | i 15 / mac 10.15 | 2026-11-30 |
| ui:Menu | Menu, MenuStyle | https://developer.apple.com/documentation/swiftui/menu | i 14 / mac 11 | 2026-11-30 |
| ui:Picker | Picker, PickerStyle | https://developer.apple.com/documentation/swiftui/pickerstyle | i 13 / mac 10.15; `.tabs` i/mac 27 | 2026-11-30 |
| ui:DatePicker | DatePicker, DatePickerStyle | https://developer.apple.com/documentation/swiftui/datepickerstyle | i 13 / mac 10.15 | 2026-11-30 |
| ui:ColorPicker | ColorPicker | https://developer.apple.com/documentation/swiftui/colorpicker | i 14 / mac 11 | 2026-11-30 |
| ui:Toggle | Toggle, ToggleStyle | https://developer.apple.com/documentation/swiftui/togglestyle | i 13 / mac 10.15 | 2026-11-30 |
| ui:Slider | Slider, SliderTick | https://developer.apple.com/documentation/swiftui/slider | i 13 / mac 10.15; ticks 26 | 2026-11-30 |
| ui:Stepper | Stepper | https://developer.apple.com/documentation/swiftui/stepper | i 13 / mac 10.15 | 2026-11-30 |
| ui:TextField | TextField, TextFieldStyle, textInputBorderShape, SecureField, TextEditor | https://developer.apple.com/documentation/swiftui/textfieldstyle | `.bordered` i/mac 27 | 2026-11-30 |
| ui:searchable | searchable(text:placement:prompt:), SearchFieldPlacement | https://developer.apple.com/documentation/swiftui/searchfieldplacement | i 15–16 / mac 12–13 | 2026-11-30 |
| ui:Label | Label, LabelStyle | https://developer.apple.com/documentation/swiftui/labelstyle | i 14 / mac 11 | 2026-11-30 |
| ui:Progress | ProgressView, ProgressViewStyle | https://developer.apple.com/documentation/swiftui/progressviewstyle | i 14 / mac 11 | 2026-11-30 |
| ui:Gauge | Gauge, GaugeStyle | https://developer.apple.com/documentation/swiftui/gaugestyle | i 16 / mac 13 | 2026-11-30 |
| ui:tint | tint(_:) | https://developer.apple.com/documentation/swiftui/view/tint(_:) | i 15 / mac 12 | 2026-11-30 |
| ui:glass | glassEffect(_:in:), Glass | https://developer.apple.com/documentation/swiftui/view/glasseffect(_:in:) | i 26 / mac 26 | 2026-11-30 |
| ui:badge | badge(_:) | https://developer.apple.com/documentation/swiftui/view/badge(_:) | i 16 / mac 13 | 2026-11-30 |
| ui:ShareLink | ShareLink | https://developer.apple.com/documentation/swiftui/sharelink | i 16 / mac 13 | 2026-11-30 |
| ui:PhotosPicker | PhotosPicker (PhotosUI) | https://developer.apple.com/documentation/photosui/photospicker | i 16 / mac 13 | 2026-11-30 |
| ui:CUV | ContentUnavailableView | https://developer.apple.com/documentation/swiftui/contentunavailableview | i 17 / mac 14 | 2026-11-30 |
| ui:help | help(_:) | https://developer.apple.com/documentation/swiftui/view/help(_:) | i 16 / mac 13 | 2026-11-30 |
| ui:contextMenu | contextMenu(menuItems:preview:) | https://developer.apple.com/documentation/swiftui/view/contextmenu(menuitems:preview:) | i 16 / mac 13 | 2026-11-30 |
| ui:symbols | symbolVariant(_:), SymbolRenderingMode | https://developer.apple.com/documentation/swiftui/view/symbolvariant(_:) | i 15 / mac 12 | 2026-11-30 |
| ui:Charts | Swift Charts | https://developer.apple.com/documentation/charts | i 16 / mac 13 | 2026-11-30 |
| color / toolbars / tab-bars | HIG Color, Toolbars, Tab bars | as in `apple-components-presentation.md` › Sources | re-read | 2026-12-01 |
| accessibility | HIG Accessibility | https://developer.apple.com/tutorials/data/design/human-interface-guidelines/accessibility.md | 2025-06-09 | 2026-12-01 |
| avail | Availability table | `availability.md` (this folder): first versions copied from each symbol's page | — | 2026-12-01 |

The buttons page was re-read on 2026-12-01.

## Rules that hold for every control

- Buttons: "as a general rule" a hit region of at least 44×44 pt on iOS/iPadOS (60×60 pt in visionOS) [Guideline · buttons]. For macOS pointer vs direct-touch target sizes (28×28 default / 20×20 minimum for pointer; 24×24 pt floor for direct touch), see [apple-accessibility-writing.md](apple-accessibility-writing.md).
- Standard controls bring interaction states, accessibility and appearance adaptation; a custom button must have a press state. [Guideline · buttons]
- `tint(_:)` overrides the accent colour and is "always respected"; each control decides how the tint shows by style, platform and context. On macOS `.bordered` does not tint its background, `.borderedProminent` does, and neither tints its label. [API · ui:tint]
- On Liquid Glass, colour goes on the background of the one primary action, not on symbols or text, and not on several controls. Prefer monochrome bar items over colourful content. [Guideline · color, buttons]
- The system owns: control metrics, padding, corner radii concentric with their bar, glass drawing, pressed/hover/focus states, and how a control adapts to its container (List, Form, toolbar, menu). [API · ui:Button] [Guideline · toolbars]

## Buttons

`Button` — https://developer.apple.com/documentation/swiftui/button — iOS, iPadOS, macOS (i 13, mac 10.15). [API · ui:Button]

| Aspect | What a design may set | What the system owns |
|---|---|---|
| Content | title, SF Symbol, or both via `Button(_:systemImage:action:)` or a `Label` | which part shows: icon only in toolbars, title + trailing icon in menus [API · ui:Button] |
| Style | `.automatic`, `.bordered`, `.borderedProminent`, `.borderless`, `.plain`, `.glass`, `.glassProminent`, `.glass(_:)` (tint or `.clear`); macOS only `.link`, `.accessoryBar`, `.accessoryBarAction` | look of each style, states, automatic style per container [API · ui:Button] |
| Role | `.destructive`, `.cancel`, `.close`, `.confirm` | the colour and placement each role gets (destructive red; cancel position in alerts) [API · ui:Button] |
| Size | `controlSize`: `.mini`, `.small`, `.regular` (default), `.large`, `.extraLarge` (i 17) | the metrics; `.extraLarge` resolves to `.large` except on visionOS [API · ui:ControlSize] |
| Shape | `buttonBorderShape`: `.automatic`, `.capsule`, `.circle` (i 17), `.roundedRectangle(radius:)` — affects `.bordered` and `.borderedProminent` | `.automatic` defers to the system; the page says nothing about glass styles [API · ui:Button] |
| Colour | `tint` (background of prominent styles) | glass rendering, label contrast [API · ui:tint] |

- Availability: `.bordered` i 15; `.borderedProminent` i 15 / mac 12; `.glass`, `.glassProminent`, `.glass(_:)` i 26 / mac 26; `.close` and `.confirm` roles i 26 / mac 26; `.destructive` and `.cancel` from ButtonRole i 15 / mac 12. [API · ui:Button]
- `.close` closes without losing progress (unlike cancel); `.confirm` confirms; both shown in a sheet's toolbar with the system's default label. [API · ui:Button]
- HIG roles: normal, primary (default; Return activates it and can close a sheet or alert), cancel, destructive (system red). Never make a destructive button primary. [Guideline · buttons]
- One or two prominent buttons per view; distinguish the preferred option by style, not size; start text labels with a verb, title case. [Guideline · buttons]
- iOS: a button can show an activity indicator and an alternative label ("Checking out…") while an action completes. [Guideline · buttons]
- macOS button types: push (can be default, can be tinted; flexible-height only for tall content; trailing ellipsis if it opens another view), square/gradient (symbols only, inside a view, never in the window frame), help (one per window, lower corner), image button (about 10 px padding, label below). [Guideline · buttons]
- Toolbar key actions (Done, Submit) take the prominent style: one only, trailing side. [Guideline · toolbars] The SwiftUI route is `.confirmationAction` placement or `.glassProminent`. [Inferred]

## Menus, pull-down and pop-up buttons, context menus

`Menu` — https://developer.apple.com/documentation/swiftui/menu — i 14, mac 11. [API · ui:Menu]
- Styles: `.automatic`, `.button` (i 16 / mac 13; on macOS shows an arrow). Deprecated: `.borderlessButton`, `.borderedButton` and their types (deprecation range shown up to 27.3). [API · ui:Menu]
- `primaryAction:` makes a tap run an action and a long press or the indicator open the menu. Items may carry a subtitle (two `Text`s, only inside menus). [API · ui:Menu]
- Item labels: verb or verb phrase, title case, no articles, ellipsis when more input follows; dimmed when unavailable (the menu stays openable). [Guideline · menus]
- Icons on menu items sparingly: all items in a group or none. Group with separators; submenus one level deep, about five items at most. [Guideline · menus]
- iOS/iPadOS layouts: small (row of 4 symbol-only items on top), medium (row of 3 symbol + short label), large (list; default). Developer API cited is UIKit `preferredElementSize`; a SwiftUI equivalent was not checked. [Guideline · menus]
- A design may change: labels, symbols, order, grouping, roles (destructive is red), toggled checkmarks. The system draws the menu, its material, position and scrolling. [Inferred from menus, ui:Menu]

Pull-down button (a `Menu` in SwiftUI; HIG links `MenuPickerStyle`): commands related to the button's action; at least three items; don't hide all of a view's actions in one; destructive item in red and confirmed (action sheet on iOS, popover on iPadOS). Not in tvOS or watchOS. [Guideline · pull-down]

Pop-up button (`Picker` with `.menu`): a flat list of mutually exclusive options; shows the current choice; useful default; for actions, multiple selection or submenus use a pull-down instead. [Guideline · pop-up]

Context menu — `contextMenu(menuItems:preview:)` i 16 / mac 13, not watchOS. [API · ui:contextMenu]
- iOS shows a preview beside the menu (shape via `contentShape(.contextMenuPreview, …)`); macOS shows no preview. For selectable lists use `contextMenu(forSelectionType:menu:primaryAction:)`. [API · ui:contextMenu]
- Few items, about three groups at most, one submenu level; hide unavailable items (macOS may dim Cut/Copy/Paste); no keyboard shortcuts shown; every item also available in the main interface; destructive items last and marked destructive (iOS, iPadOS, visionOS). Title only when it clarifies. Not both a context menu and an edit menu on one item. [Guideline · context-menus]

## Pickers, segmented controls, date pickers, colour wells

`Picker` — https://developer.apple.com/documentation/swiftui/picker — i 13, mac 10.15; look "depends on the context" (in an iOS List: label, value, chevron). [API · ui:Picker]

| `PickerStyle` | Platforms | Use |
|---|---|---|
| `.automatic` | all | by context |
| `.menu` | i 14, mac 11 | more than five options; pop-up button |
| `.segmented` | i 13, mac 10.15 | 2–5 options; sentence case, no end punctuation |
| `.inline` | i 14, mac 11 | options listed in place |
| `.wheel` | iOS only | medium-to-long lists |
| `.navigationLink` | iOS only (i 16) | many options; in navigation stacks prefer `.menu` |
| `.palette` | i 17, mac 14 | symbol rows in menus; elsewhere renders segmented; scrolls on iOS past six options; `paletteSelectionEffect` |
| `.radioGroup` | macOS only | radio buttons |
| `.tabs` | i 27, mac 27 | looks segmented on iOS but announced as tabs; distinct tab look on macOS |
[API · ui:Picker]

- HIG: picker for medium-to-long lists, pull-down for short ones, list/table for very large sets; logically ordered values; show in context (bottom of window or popover). [Guideline · pickers]
- Segmented control: no more than about 5–7 segments wide, about 5 on iPhone; equal widths; text or images, not mixed; noun labels, title case; never mix actions and selection; iOS uses it for closely related subviews, a tab bar for separate sections; macOS allows multi-select, momentary variant, per-segment tooltips and fits toolbars and inspectors. Not watchOS. SwiftUI: `.segmented`. [Guideline · segmented]

`DatePicker` — i 13, mac 10.15. Styles: `.automatic`, `.compact` (button that opens a calendar), `.graphical` (calendar or clock), `.wheel` (iOS only), `.field` and `.stepperField` (macOS only; prefer `stepperField`). Components: `.date`, `.hourAndMinute`; ranges. [API · ui:DatePicker]
- HIG modes: date, time, date and time, countdown (max 23 h 59 min; not in inline or compact). Minute interval must divide 60 (e.g. 15). Compact shows the value in the accent colour. macOS styles named textual and graphical. [Guideline · pickers]

Colour well: SwiftUI `ColorPicker` (i 14, mac 11; `supportsOpacity` default true) opens the system colour picker. HIG links only UIKit/AppKit; prefer the system picker. Not tvOS or watchOS. [API · ui:ColorPicker] [Guideline · color-wells]

## Toggles, sliders, steppers

`Toggle` — i 13, mac 10.15. `.automatic` is `.switch` on iOS, `.checkbox` on macOS, `.button` inside toolbars, a checkmark inside a `Menu`. `.button` (i 15 / mac 12) fills with the tint when on. `.checkbox` macOS only. [API · ui:Toggle]
- iOS: use the switch only in a list row; change its green only if needed (e.g. accent colour). Outside lists, a button that toggles. [Guideline · toggles]
- macOS: switch, checkbox and radio buttons in the window body, never in a toolbar or status bar; checkbox has a mixed state; radio groups of 2–5; mini switch in a grouped form row. [Guideline · toggles]

`Slider` — i 13, mac 10.15, not tvOS; ticks (`SliderTick`, i/mac 26). HIG: a design may customise track colour, thumb image and tint, and min/max icons "if it adds value"; minimum leading or at the bottom. iOS: not for volume. macOS: linear (with or without ticks) and circular. [API · ui:Slider] [Guideline · sliders]

`Stepper` — i 13, mac 10.15, not tvOS. Shows no value: put the value next to it. HIG links no SwiftUI API, only UIKit/AppKit. macOS: Shift-click for a bigger step. Not watchOS. [API · ui:Stepper] [Guideline · steppers]

## Text fields, secure fields, search fields, text editors, labels

`TextField` — i 13, mac 10.15. Styles: `.automatic`, `.plain`, `.bordered` (i/mac 27, shape from `textInputBorderShape(_:)`, i/mac 27). Deprecated: `.roundedBorder` (range up to 27.3; replace with `.bordered` + `.roundedRectangle`), `.squareBorder`. [API · ui:TextField]
- In a Form, iOS uses the prompt or label as placeholder; macOS puts the label at the leading edge. [API · ui:TextField]
- HIG: for short text; a placeholder plus a separate label; secure field for passwords; vertical stacks of consistent widths; right keyboard type; iOS Clear button at the trailing end, images or buttons at either end. [Guideline · text-fields]

`SecureField`: dots, hidden in screenshots, no copy, Caps Lock indicator; in an iOS Form the label is not shown. [API · ui:TextField]

Search — `searchable(text:placement:prompt:)` i 16 / mac 13; placements `.automatic`, `.navigationBarDrawer` (iOS only), `.sidebar`, `.toolbar` (iPadOS and macOS trailing; iOS below the bar), `.toolbarPrincipal`; the system "might not be able to fulfill" a placement. [API · ui:searchable]
- iOS: as a tab (search landing page) or as a button tab that focuses at once; in a toolbar, bottom if there is room, else top; inline above a list. iPadOS/macOS: trailing toolbar, top of the sidebar to filter it, or a sidebar/tab item. Scope bar for categories, tokens for common terms. [Guideline · search-fields]

`TextEditor` — i 14, mac 11, not tvOS or watchOS; styled through font, foreground, alignment, line spacing; attributed editing shows system formatting controls. HIG text views: leading alignment, label colour, Dynamic Type, selectable useful text. [API · ui:TextField] [Guideline · text-views]

`Label` / `Text` — styles `.automatic`, `.iconOnly`, `.titleOnly`, `.titleAndIcon`; toolbars on iOS and macOS default to icon only. Spacing: `labelIconToTitleSpacing` (i/mac 26 [API · avail]), `labelReservedIconWidth`. HIG label colours: label, secondary, tertiary (unavailable), quaternary (watermark). [API · ui:Label] [Guideline · labels]

## Progress, gauges, badges, page controls, charts

`ProgressView` — i 14, mac 11; determinate, indeterminate, timer. Styles `.automatic`, `.linear`, `.circular` (outside macOS may appear indeterminate). [API · ui:Progress]
- HIG: prefer determinate, report honestly, keep it moving; bar may switch indeterminate→determinate, never circular→bar; Cancel (or Pause + Cancel) and confirm before losing progress; iOS refresh control hidden until pulled, title only if it adds value. watchOS tint changeable. [Guideline · progress]

`Gauge` — i 16, mac 13, not tvOS. Styles: `.automatic`, `.circular`, `.accessoryCircular`, `.accessoryCircularCapacity`, `.linear`, `.linearCapacity`, `.accessoryLinear`, `.accessoryLinearCapacity`; circular takes a gradient tint. macOS level indicator: capacity, rating, relevance; default green. [API · ui:Gauge] [Guideline · gauges]

`badge(_:)` — i 16, mac 13, not tvOS/watchOS: list rows, tab bars, toolbar items, menus; nil hides it; keep it short. HIG tab badge: red oval with white number or "!", for critical information only. Badge colour is system-drawn; no colour parameter was documented on the page read. [API · ui:badge] [Guideline · tab-bars]

Page control — SwiftUI `PageTabViewStyle` (`TabView` `.page`), not macOS. Centred at bottom; over about 10 dots hard to count; custom indicator images allowed (at most two different images, don't colour them); iOS background styles automatic, prominent, minimal. [Guideline · page-controls]

Charts — Swift Charts, i 16 / mac 13: `BarMark`, `LineMark`, `PointMark`, `AreaMark`, `RuleMark`, `RectangleMark`, `SectorMark` (i 17 / mac 14), vectorised plots, `Chart3D` (i/mac 26) [API · avail]. HIG: bar for comparisons, line for trends, point for outliers; title and summary; fixed or dynamic axes; accessible labels with real values; never colour alone. [API · ui:Charts] [Guideline · charts]

## Share link, photo picker, content-unavailable view, tooltips

- `ShareLink` — i 16, mac 13, not tvOS: system label by default (`DefaultShareLinkLabel`), custom title or `Label` allowed; `subject:`, `message:`, `SharePreview`. It opens the system share sheet (activity view on iOS/iPadOS: sheet or popover by device; app actions first; system tasks cannot be reordered). [API · ui:ShareLink] [Guideline · activity-views]
- `PhotosPicker` — i 16, mac 13: single or multiple selection, `maxSelectionCount`, filters. The page documents no visual styles; the picker UI is the system's. [API · ui:PhotosPicker]
- `ContentUnavailableView` — i 17, mac 14: empty list, no results, network error; `.search`, `.search(text:)`, label + description + actions. A design sets symbol, title, description, actions; the layout is the system's. [API · ui:CUV]
- Tooltips — `help(_:)` i 16 / mac 13: a help tag on macOS and visionOS, an accessibility hint elsewhere. HIG: describe the action, start with a verb, 60–75 characters at most, sentence case, no end punctuation. [API · ui:help] [Guideline · help]

## SF Symbols in controls

- Rendering modes: monochrome, hierarchical, palette, multicolor (`SymbolRenderingMode`); variable colour for change, not depth; gradients from SF Symbols 7. Nine weights × three scales. [Guideline · sf-symbols] [API · ui:symbols]
- Variants: outline, fill, slash, enclosed. "The view that displays a symbol determines" outline or fill: tab bars prefer fill, toolbars outline; swipe actions get `.fill` automatically. A design may force `symbolVariant(_:)`; variants accumulate. [Guideline · sf-symbols] [API · ui:symbols]
- Toolbar items: system symbols without borders (no circled variants); standard Back and Close symbols, never text "Back"/"Close". [Guideline · toolbars]
- Animations: appear, disappear, bounce, scale, pulse, variable colour, replace / magic replace, wiggle, breathe, rotate, draw on/off (SF Symbols 7). Not in app icons or logos. [Guideline · sf-symbols]

## Mac-only controls

| Control | Platforms | SwiftUI? |
|---|---|---|
| Combo box | macOS only | No; AppKit `NSComboBox` [Guideline · mac-only] |
| Token field | macOS only | No; AppKit `NSTokenField` [Guideline · mac-only] |
| Path control | macOS only | No; AppKit `NSPathControl` [Guideline · mac-only] |
| Image well | macOS only | No; AppKit `NSImageView` [Guideline · mac-only] |
| Radio group | macOS | `.radioGroup` picker style [API · ui:Picker] |
| Checkbox | macOS | `.checkbox` toggle style [API · ui:Toggle] |
| Level indicator | macOS | HIG links `Gauge` [Guideline · gauges] |
| Help, square, image buttons | macOS | AppKit bezel styles; no SwiftUI style named [Guideline · buttons] |

## Not found or unchecked

- [Unchecked] SwiftUI equivalent of the iOS small/medium menu layouts (the HIG links UIKit `preferredElementSize`).
- [Unchecked] Whether `buttonBorderShape` affects `.glass` and `.glassProminent`.
- [Unchecked] Member pages not read: `ButtonRole.destructive`/`.cancel` detail, `MenuStyle.borderedButton`, `TextFieldStyle.squareBorder`, `Glass.regular`/`.identity`/`.tint`, `PopUpButtonPickerStyle`, slider tick initialisers.
- [Unchecked] Deprecation ranges ending "27.3" (`MenuStyle.borderlessButton`, `TextFieldStyle.roundedBorder`) are shown as the pages give them.
- No SwiftUI API is linked by the HIG for steppers, colour wells or activity views; SwiftUI's `Stepper`, `ColorPicker` and `ShareLink` exist. [API · ui:Stepper, ui:ColorPicker, ui:ShareLink]
