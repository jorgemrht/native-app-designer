# Apple components: controls

> Controls on iPhone, iPad and Mac: what a design may set and what the system owns, for iOS, iPadOS and macOS 27.
> Part 1 of 2. Lists, forms, tables, presentations, toolbars, tab bars, sidebars, materials and the seven
> recurring questions are in [apple-components-presentation.md](apple-components-presentation.md).
> Availability is written as "i" (iOS and iPadOS), "mac" (macOS), "Cat" (Mac Catalyst) and the first version that has
> it. «(not certain)» marks what Apple leaves open; the list is at the end.

## Contents
- Rules that hold for every control
- Buttons: styles, roles, sizes, shapes, glass
- Menus, pull-down and pop-up buttons, context menus
- Pickers, segmented controls, date pickers, colour wells
- Toggles, sliders, steppers
- Text fields, secure fields, search fields, text editors, labels
- Progress, gauges, badges, page controls, charts
- Share link, photo picker, content-unavailable view, tooltips, web views
- SF Symbols in controls
- Mac-only controls
- Keyboards, gestures, iPad pointer, focus, edit menu, boxes
- Not certain: say so when a design depends on it

## Rules that hold for every control

- Buttons: as a general rule, a hit region of at least 44×44 pt on iOS/iPadOS (60×60 pt in visionOS). For macOS pointer
  vs direct-touch target sizes (28×28 default / 20×20 minimum for pointer; 24×24 pt floor for direct touch), see
  [apple-accessibility-writing.md](apple-accessibility-writing.md).
- Standard controls bring interaction states, accessibility and appearance adaptation; a custom button must have a press
  state.
- `tint(_:)` overrides the accent colour and is always respected; each control decides how the tint shows by style,
  platform and context. On macOS `.bordered` does not tint its background, `.borderedProminent` does, and neither tints
  its label.
- On Liquid Glass, colour goes on the background of the one primary action, not on symbols or text, and not on several
  controls. Prefer monochrome bar items over colourful content.
- The system owns: control metrics, padding, corner radii concentric with their bar, glass drawing, pressed/hover/focus
  states, and how a control adapts to its container (List, Form, toolbar, menu).
- A control resembles what it changes: a horizontal slider for what moves sideways, a set of controls in the same arrangement as
  the things they act on. If the thing itself can be moved, turned or resized by hand, that beats a control for it.

## Buttons

`Button` — iOS, iPadOS, macOS (i 13, mac 10.15).

| Aspect | What a design may set | What the system owns |
|---|---|---|
| Content | title, SF Symbol, or both via `Button(_:systemImage:action:)` or a `Label` | which part shows: icon only in toolbars; in menus the symbol leads and the title follows |
| Style | `.automatic`, `.bordered`, `.borderedProminent`, `.borderless`, `.plain`, `.glass`, `.glassProminent`, `.glass(_:)` (tint or `.clear`); macOS only `.link`, `.accessoryBar`, `.accessoryBarAction` | look of each style, states, automatic style per container |
| Role | `.destructive`, `.cancel`, `.close`, `.confirm` | the colour and placement each role gets (destructive red; cancel position in alerts) |
| Size | `controlSize`: `.mini`, `.small`, `.regular` (default), `.large`, `.extraLarge` (i 17) | the metrics; large and extra large are capsules, the smaller sizes rounded rectangles; AppKit has an extra large since macOS 26, SwiftUI's `.extraLarge` equals `.large` outside visionOS |
| Shape | `buttonBorderShape`: `.automatic`, `.capsule`, `.circle` (i 17), `.roundedRectangle(radius:)` — affects `.bordered` and `.borderedProminent` | `.automatic` defers to the system; its effect on glass styles is not certain |
| Colour | `tint` (background of prominent styles) | glass rendering, label contrast |

- Availability: `.bordered` i 15; `.borderedProminent` i 15 / mac 12; `.glass`, `.glassProminent`, `.glass(_:)` i 26 /
  mac 26; `.close` and `.confirm` roles i 26 / mac 26; `.destructive` and `.cancel` from ButtonRole i 15 / mac 12.
- `.close` closes without losing progress (unlike cancel); `.confirm` confirms; both shown in a sheet's toolbar with the
  system's default label.
- Roles: normal, primary (default; Return activates it and can close a sheet or alert), cancel, destructive (system
  red). Never make a destructive button primary.
- One or two prominent buttons per view, one in a toolbar; this skill draws one per screen (`two-primary-actions`).
  Buttons offered as alternatives share one size and one height; only the style marks the preferred one. Start text
  labels with a verb, title case.
- iOS: a button can show an activity indicator and an alternative label ("Checking out…") while an action completes.
- macOS button types: push (can be default, can be tinted; flexible-height only for tall content; trailing ellipsis if
  it opens another view), square/gradient (symbols only, inside or just under the view it acts on, such as add and
  remove under a table; no introductory label, never in the window frame), image button (about 10 px padding, label
  below).
- macOS help button: one per window, in the lower corner opposite a dialog's buttons and level with them; with no such
  buttons, or in Settings, either lower corner. It opens the topic for what is on screen; no text beside it, never in a
  toolbar or status bar.
- Toolbar key actions (Done, Submit) take the prominent style: one only, trailing side. The SwiftUI route is
  `.confirmationAction` placement or `.glassProminent`.

## Menus, pull-down and pop-up buttons, context menus

`Menu` — i 14, mac 11.
- Styles: `.automatic`, `.button` (i 16 / mac 13; on macOS shows an arrow). Deprecated: `.borderlessButton`,
  `.borderedButton` and their types.
- `primaryAction:` makes a tap run an action and a long press or the indicator open the menu. Items may carry a subtitle
  (two `Text`s, only inside menus).
- Item labels: verb or verb phrase, title case, no articles, ellipsis when more input follows; dimmed when unavailable
  (the menu stays openable).
- Icons for the commonest actions, key features, places, devices, visual operations (rotate) and people's own folders
  and documents; none when no symbol clearly means it. Within a group, all items or none.
- Order: important and frequent first. Group with separators, and keep what belongs together in one group even if one
  item is rarely used. A long, scrolling menu only for what people add themselves (bookmarks, history); split any other.
- Submenu: when a term repeats in more than two items (Sort by), with that term as its title; one level deep, about five
  items at most; it opens even if all its items are unavailable. Never indent items instead.
- Something shown or hidden is one item whose words change (Show Map / Hide Map), with a verb when it could be read as a
  state (Turn HDR On); list both only when seeing both helps. With several attributes checked, offer one item that
  clears them all (Plain).
- iOS/iPadOS layouts: large (a list; default); medium (a row of 3, symbol + short label, on top) for three important
  actions people repeat; small (a row of 4 symbols on top) only for a set such as bold, italic, underline, whose symbols
  need no words. The API is UIKit's `preferredElementSize`; a SwiftUI equivalent is not certain.
- A design may change: labels, symbols, order, grouping, roles (destructive is red), toggled checkmarks. The system
  draws the menu, its material, position and scrolling.

Pull-down button (a `Menu` in SwiftUI): commands related to the button's action; at least three items (for one or two,
buttons or a switch); a menu title only if it adds meaning; don't hide all of a view's actions in one; destructive item
in red. Not in tvOS or watchOS. When the item cannot be undone, confirm with an `alert` with Cancel; when it can, with
nothing. [This skill's rule] The platform's own confirmation, an action sheet on iPhone and a popover on iPad, is not an
error in an existing app.

Pop-up button (`Picker` with `.menu`): a flat list of mutually exclusive options; shows the current choice; useful
default; for actions, multiple selection or submenus use a pull-down instead.
- Its label or its own text lets people guess the options without opening it. For rare cases, a last Custom… item rather
  than more controls on the screen.
- iPad: in a sheet or a popover, a row with a few options opens a pop-up in place, not another screen behind a chevron.

Context menu — `contextMenu(menuItems:preview:)` i 16 / mac 13, not watchOS.
- iOS shows a preview beside the menu (shape via `contentShape(.contextMenuPreview, …)`); macOS shows no preview. For
  selectable lists use `contextMenu(forSelectionType:menu:primaryAction:)`.
- Few items, about three groups at most, one submenu level; hide unavailable items (macOS may dim Cut/Copy/Paste); no
  keyboard shortcuts shown; every item also available in the main interface; destructive items last and marked
  destructive (iOS, iPadOS, visionOS). Title only when it clarifies. Not both a context menu and an edit menu on one
  item.
- If some items of a kind have one, all of them do, everywhere in the app. The frequent items go nearest the finger or
  pointer, so the order may flip when it opens upwards. iPad: on empty space it can offer to create something there.

## Pickers, segmented controls, date pickers, colour wells

`Picker` — i 13, mac 10.15; its look depends on the context (in an iOS List: label, value, chevron).

| `PickerStyle` | Platforms | Use |
|---|---|---|
| `.automatic` | all | by context |
| `.menu` | i 14, mac 11 | pop-up button: a flat list of exclusive options when they need not all be in view; on the Mac, from about five, instead of radio buttons |
| `.segmented` | i 13, mac 10.15 | 2–5 options; nouns in title case |
| `.inline` | i 14, mac 11 | options listed in place |
| `.wheel` | iOS only | medium-to-long lists |
| `.navigationLink` | iOS only (i 16) | many options; in navigation stacks prefer `.menu` |
| `.palette` | i 17, mac 14 | symbol rows in menus; elsewhere renders segmented; scrolls on iOS past six options; `paletteSelectionEffect` |
| `.radioGroup` | macOS only | radio buttons |
| `.tabs` | i 27, mac 27 | looks segmented on iOS but announced as tabs; distinct tab look on macOS |

- Picker for medium-to-long lists, pull-down for short ones, list/table for very large sets; logically ordered values;
  show in context (bottom of window or popover).
- Segmented control: no more than about 5–7 segments wide, about 5 on iPhone; equal widths; text or images, not mixed;
  noun labels, title case; never mix actions and selection; iOS uses it for closely related subviews, a tab bar for
  separate sections; macOS allows multi-select, momentary variant, per-segment tooltips and fits toolbars and
  inspectors. Segments with symbols may carry a short label below each, and the control an introductory text; segments
  with words need neither. Not watchOS. SwiftUI: `.segmented`.

`DatePicker` — i 13, mac 10.15. Styles: `.automatic`, `.compact` (button that opens a calendar), `.graphical` (calendar
or clock), `.wheel` (iOS only), `.field` and `.stepperField` (macOS only; prefer `stepperField`). Components: `.date`,
`.hourAndMinute`; ranges.
- Modes: date, time, date and time, countdown (max 23 h 59 min; not in inline or compact). Minute interval must divide
  60 (e.g. 15). Compact, for tight spaces, shows the value in the accent colour and opens an editor that a tap outside
  confirms: draw no OK button. macOS: textual style for little space and exact dates; graphical to browse days, pick a
  range or show a clock face.

Colour well: SwiftUI `ColorPicker` (i 14, mac 11; `supportsOpacity` default true) opens the system colour picker; prefer
it to one of your own. macOS: the active well is highlighted, and colours drag from one well to another. Not tvOS or
watchOS.

## Toggles, sliders, steppers

`Toggle` — i 13, mac 10.15. `.automatic` is `.switch` on iOS, `.checkbox` on macOS, `.button` inside toolbars, a
checkmark inside a `Menu`. `.button` (i 15 / mac 12) fills with the tint when on. `.checkbox` macOS only.
- iOS: use the switch only in a list row; change its green only if needed (e.g. accent colour). Outside lists, a button
  whose symbol says what it does and whose background fills when on (a filter in a toolbar), with no label explaining
  it. For two to four that belong together and are the screen's content, the whole tile that looks on or off, with a
  small round button at its corner and the word On or Off (`.onoff`, a `Toggle` with its own `ToggleStyle`), as
  `design-judgement.md` says; never a small switch in the corner of a card. [This skill's rule]
- macOS, all of them in the window body, never in a toolbar or status bar:

| Choice | Control |
|---|---|
| One setting, on or off | checkbox |
| Several that can be on together | checkboxes, never for options that exclude each other |
| One of two to five | radio buttons |
| One of more than about five | pop-up button |
| A setting to stress, or one that governs a group | switch |

- macOS: settings that depend on another are checkboxes indented under it, their leading edges aligned; the parent shows
  a dash when its children differ. In a grouped form, a regular switch for the main setting and mini switches for the
  rows under it; don't turn existing checkboxes into switches. When a group's relation is not obvious, a label on the
  baseline of its first checkbox. Radio buttons in a row are spaced equally, by the longest label.

`Slider` — i 13, mac 10.15, not tvOS; ticks (`SliderTick`, i/mac 26). A design may customise track colour, thumb image
and tint, and min/max icons if they add value; minimum leading or at the bottom. iOS: not for volume, which has the
system's volume view (`MPVolumeView`): a slider whose track and thumb may be restyled and a button for the output, which goes
away when there is only one. Where the output sets its own volume (a car), its name takes the slider's place: draw both.
- With a wide range, or when the exact value matters, a text field beside it, and a stepper if useful.
- macOS: linear for a range with two ends, circular when the value repeats or has no end (an angle). Show the result
  while it moves; introduce it with a label ending in a colon; label at least both ends, more when the scale is uneven;
  a tooltip with the value.

`Stepper` — i 13, mac 10.15, not tvOS. Shows no value: put the value next to it. Alone only for changes of a few taps;
when the value can change a lot, pair it with a field to type in. macOS: Shift-click for a bigger step. Not watchOS.

## Text fields, secure fields, search fields, text editors, labels

`TextField` — i 13, mac 10.15. Styles: `.automatic`, `.plain`, `.bordered` (i/mac 27, shape from
`textInputBorderShape(_:)`, i/mac 27). Deprecated: `.roundedBorder` (replace with `.bordered` + `.roundedRectangle`),
`.squareBorder`.
- In a Form, iOS uses the prompt or label as placeholder; macOS puts the label at the leading edge.
- For short text; a placeholder plus a separate label; secure field for passwords; width that suggests the amount of
  text; vertical stacks of consistent widths; tab order that follows them; an email is checked on leaving the field, a
  new user name or password before leaving it; right keyboard type.
- A slip with one obvious reading is put right in view, so that the person can change it, instead of being refused.
- The leading end holds the image that says what the field is for; the trailing end, what it offers (bookmarks, reveal).
  iPhone and iPad: once there is text, the Clear button goes there too; draw it in the filled state.
- Decide what happens to text longer than the field: clipped (the default), wrapped, or cut at the start, middle or end;
  on the Mac, a tooltip can show it whole.

`SecureField`: dots, hidden in screenshots, no copy, Caps Lock indicator; in an iOS Form the label is not shown.

Search — `searchable(text:placement:prompt:)` i 16 / mac 13; placements `.automatic`, `.navigationBarDrawer` (iOS only),
`.sidebar`, `.toolbar` (trailing on iPad and Mac; on iPhone draw it in the bottom toolbar, or as a button in the top
one), `.toolbarPrincipal`; the system may not honour a placement.
- iOS: as a tab (search landing page) or as a button tab that focuses at once; in a toolbar, bottom if there is room,
  else top; inline above a list. iPadOS/macOS: trailing toolbar, top of the sidebar to filter it, or a sidebar/tab item.
  Scope bar for categories, tokens for common terms.

`TextEditor` — i 14, mac 11, not tvOS or watchOS; styled through font, foreground, alignment, line spacing; attributed
editing shows system formatting controls. Text views: leading alignment, label colour, Dynamic Type.

Text people may need elsewhere can be selected and copied, in a text view or a label: an error's message, a serial
number, an address, an IP, a code (`textSelection(.enabled)`). Say so in the screen's notes.

`Label` / `Text` — styles `.automatic`, `.iconOnly`, `.titleOnly`, `.titleAndIcon`; toolbars on iOS and macOS default to
icon only. Spacing: `labelIconToTitleSpacing` (i/mac 26), `labelReservedIconWidth`. Label colours: label, secondary,
tertiary (unavailable), quaternary (watermark).

## Progress, gauges, badges, page controls, charts

`ProgressView` — i 14, mac 11; determinate, indeterminate, timer. Styles `.automatic`, `.linear`, `.circular` (outside
macOS may appear indeterminate).
- Prefer determinate, report honestly, keep it moving; bar may switch indeterminate→determinate, never circular→bar;
  Cancel (or Pause + Cancel) and confirm before losing progress; iOS refresh control hidden until pulled, title only if
  it adds value. watchOS tint changeable. macOS: a spinner, with no label, for background work or tight places (inside a
  field, beside a button).

`Gauge` — i 16, mac 13, not tvOS. Styles: `.automatic`, `.circular`, `.accessoryCircular`, `.accessoryCircularCapacity`,
`.linear`, `.linearCapacity`, `.accessoryLinear`, `.accessoryLinearCapacity`; circular takes a gradient tint. macOS
level indicator: capacity, rating, relevance; default green, which may change at the levels that matter; continuous for
wide ranges, separate segments (each full or empty) for small ones.
- Label the current value and both ends briefly: VoiceOver reads them, also where the style shows only some.

`badge(_:)` — i 16, mac 13, not tvOS/watchOS: list rows, tab bars, toolbar items, menus; nil hides it; keep it short.
Tab badge: red oval with white number or "!", for critical information only. Badge colour is system-drawn; it takes no
colour parameter.

Page control — SwiftUI `PageTabViewStyle` (`TabView` `.page`), not macOS. Only for sibling pages in order, never for
levels or an unordered set. Centred at bottom; about 10 dots at most, beyond that a grid or a list that goes straight to
any; custom indicator images allowed (at most two different images, don't colour them).
- iOS background: automatic when the dots are not the main navigation, prominent when they are, minimal when they only
  say where you are (then no scrubbing).
- A scroll view that moves page by page shows this control and no scroll indicator on that axis; paging by whole screens
  keeps a little of the previous one (a line, part of a row) in view.

Charts — Swift Charts, i 16 / mac 13: `BarMark`, `LineMark`, `PointMark`, `AreaMark`, `RuleMark`, `RectangleMark`,
`SectorMark` (i 17 / mac 14), vectorised plots, `Chart3D` (i/mac 26). Title and summary; accessible labels with real
values; never colour alone.
- Mark: bars to compare, for parts of a whole and for amounts that add up over a period (steps in a day); a line for
  change over time, with points on top when single values matter too; points to relate two properties and see outliers
  and groups.
- Axis: fixed when its minimum and maximum mean something (battery, 0 to 100 %); dynamic when values vary widely, so
  that the marks fill the plot. Bars start at zero; a line need not, when zero would flatten the differences (heart
  rate).

## Share link, photo picker, content-unavailable view, tooltips, web views

- `ShareLink` — i 16, mac 13, not tvOS: system label by default (`DefaultShareLinkLabel`), custom title or `Label`
  allowed; `subject:`, `message:`, `SharePreview`. It opens the system share sheet (activity view on iOS/iPadOS: sheet
  or popover by device; app actions first; system tasks cannot be reordered).
- `PhotosPicker` — i 16, mac 13: single or multiple selection, `maxSelectionCount`, filters. It has no visual styles;
  the picker UI is the system's.
- `ContentUnavailableView` — i 17, mac 14: empty list, no results, network error; `.search`, `.search(text:)`, label +
  description + actions. A design sets symbol, title, description, actions; the layout is the system's.
- Tooltips — `help(_:)` i 16 / mac 13: a help tag on macOS and visionOS, an accessibility hint elsewhere. Describe the
  action, start with a verb, 60–75 characters at most, sentence case, no end punctuation. The text may change with the
  control's state.

- Web view — `WebView` (WebKit), i/mac 26, not tvOS or watchOS: for a short visit inside the app, never a browser of
  your own. If people can follow links, draw Back and Forward: they don't come by default.

## SF Symbols in controls

- Rendering modes: monochrome, hierarchical, palette, multicolor (`SymbolRenderingMode`); variable colour for change,
  not depth; gradients from SF Symbols 7. Nine weights × three scales.
- Variants: outline, fill, slash, enclosed. The view that shows a symbol decides between outline and fill: tab bars
  prefer fill, toolbars outline; swipe actions get `.fill` automatically. A design may force `symbolVariant(_:)`;
  variants accumulate.
- Toolbar items: system symbols without borders (no circled variants); standard Back and Close symbols, never text
  "Back"/"Close".
- Animations: appear, disappear, bounce, scale, pulse, variable colour, replace / magic replace, wiggle, breathe,
  rotate, draw on/off (SF Symbols 7). Not in app icons or logos.

## Mac-only controls

| Control | Platforms | SwiftUI? |
|---|---|---|
| Combo box | macOS only | No; AppKit `NSComboBox`. A field that also lists the likeliest values, for when people may type their own (which is not added to the list). Starts with a useful value; label ending in a colon; no option wider than the field |
| Token field | macOS only | No; AppKit `NSTokenField`. A comma makes the token; add Return. A context menu on each token; a short delay before suggestions. A token is one object: selected whole, dragged to reorder it or move it to another field |
| Path control | macOS only | No; AppKit `NSPathControl`; standard (whole path) or pop-up; in the window's body, never in a toolbar or status bar |
| Rating indicator | macOS only | Whole symbols only, stars by default; editable inline in a list. On iPhone and iPad a star rating is a product component |
| Image well | macOS only | No; AppKit `NSImageView`. An image people replace by dragging, pasting or Delete; Copy and Paste in the Edit menu; back to a default image if one is required |
| Radio group | macOS | `.radioGroup` picker style |
| Checkbox | macOS | `.checkbox` toggle style |
| Level indicator | macOS | `Gauge` |
| Help, square, image buttons | macOS | AppKit bezel styles; no SwiftUI style |

## Keyboards, gestures, iPad pointer, focus, edit menu, boxes

**Virtual keyboard** (not macOS)
- One keyboard type per kind of content, and a content type so the system suggests: `keyboardType(_:)`,
  `textContentType(_:)`. Name both for every field, and the Return key (`submitLabel(_:)`) when it does something
  specific, such as Search.
- Which one: text, default; email, letters with @ and full stop; web address, letters with full stop, / and .com; web
  search, letters with full stop and Go; whole number or code, number pad; amount, decimal pad; telephone, phone pad
  (`+*#`); numbers with signs, numbers and punctuation. The pads have no Return key: the way on is a button on the
  screen.
- Use the keyboard layout guide so that what matters stays visible while it is open. Here that includes the form's main
  action, right above it [This skill's rule].
- Controls of your own above the keyboard (`ToolbarItemPlacement.keyboard`): only for the task in hand; a standard
  toolbar takes Liquid Glass by itself. An input view that replaces the keyboard needs an obvious benefit and the
  standard key sound.
- An app that offers a keyboard for the whole system: an obvious key to change keyboard, no copy of the Globe or
  Dictation keys the system may put below it, instructions in the app and not in the keyboard. It never appears in
  secure or phone fields.

**Hardware keyboard** (any device but the watch)
- Give a standard shortcut another meaning only when its own makes no sense in the app (⌘I for Get Info where no text is
  styled). Own shortcuts only for the most frequent commands: Command first, Shift to complement a related one, Option
  rarely; avoid Control. Never add a modifier to a known one for something unrelated: ⇧⌘Z is always redo. Written in the
  order Control, Option, Shift, Command.
- Write a key's upper character as itself, without Shift: ⌘?, not ⇧⌘/. With a second modifier beside Command use only
  letters: other characters move or need Option on some keyboards.
- The ones people expect: ⌘N new, ⌘O open, ⌘S save, ⌘W close, ⌘P print, ⌘F find, ⌘Z / ⇧⌘Z undo and redo, ⌘, settings,
  Esc or ⌘. cancel, ⌥⌘T toolbar, ⌥⌘I inspector, ⌃⌘F full screen.
- Taken too: ⌘ with A select all, C copy, X cut, V paste, B I U styles, T fonts, E find the selection, G next match (⇧⌘G
  previous), J scroll to the selection, H hide, M minimise, Q quit, ? help, : and ; spelling, { | } alignment, + and −
  size, ` next window; ⇧⌘ with A deselect, C colours, P page setup, S duplicate, V paste as, W close file, 3 and 4
  screenshots; ⌥⌘F search field. ⌘Space and ⌘Tab belong to the system.
- While dragging, Command moves the items as a group and Shift keeps the proportion when resizing; an arrow key moves
  the selection by the smallest step.
- On iPad a held modifier does the same with a finger as with the pointer: ⌘ opens a link or item in another tab or window,
  ⇧ extends the selection, ⌥ while dragging copies.
- Support Full Keyboard Access. On iPad, arrow-key navigation is for content (lists, fields, sidebar), not for buttons
  and switches, which Full Keyboard Access reaches.

**Gestures**
- Standard gestures keep their meaning; a familiar one never does something only this app does. More than one way to do
  everything; a shortcut gesture supplements the visible control (Back stays beside the edge swipe).
- What each one means: tap activates or selects; swipe reveals, dismisses or scrolls; drag moves; touch and hold shows
  more; double tap zooms in or out; pinch magnifies; a two-finger turn rotates.
- While a gesture is under way, show what it will do and how far it has to go (the row uncovers its action, the sheet
  follows the finger), so that the result is known before letting go.
- A control or gesture of your own behaves like the system's:
  - A press survives a small slip outside the control, and sliding back onto it takes it up again.
  - A drag starts after about 10 pt, which also decides its direction; the thing moves from the point touched, without
    jumping to centre on the finger. Past the end it gives with growing resistance instead of stopping dead.
  - A flick lands where its speed would carry it, not at the stop nearest to where the finger let go.
  - A double tap makes every single tap on the same thing wait about half a second: not on what must answer at once.
- Outside a game, tilting or shaking the device never moves or controls the interface.
- A custom gesture only for a frequent, special task: discoverable, easy, distinct, never the only way, never over a
  system edge gesture. Say when a gesture is not available, so that the app does not look frozen.
- iOS and iPadOS reserve three-finger swipe (undo, redo), three-finger pinch (copy, paste), shake (undo) and, on iPad,
  four-finger swipe (switch apps).
- Mac with touch: a second input, never the only one; same layout and control size, larger hit areas; touch and hold
  opens the context menu.

**Pointer on iPad** (the Mac's is in [apple-structures-mac.md](apple-structures-mac.md))
- It adds to touch. Standard controls bring their effect; for a custom one: highlight for controls grouped in glass, lift
  for a lone glass control or a small opaque one, hover for large elements (in a table row tint only, no scale or shadow).
- Hit areas of adjacent custom bar buttons touch, so that the highlight does not blink. No instructions attached to the
  pointer; values (a size, X and Y) are fine. Dragging over a custom grid selects several.
- What hides by itself (bars, playback controls) comes back when the pointer moves over it.

**Focus** (iPad, Mac, TV; not iPhone or watch)
- Use the system's effect: a ring on text and search fields, a highlighted row in lists and collections (accent when
  focused, grey when not). Never move focus by yourself, except when the focused item disappears under a keyboard or
  remote. iPad: Tab moves between groups in reading order, arrows inside one; choose each group's first item.
- A picture that fills its cell (a photo grid) shows focus with a ring that follows its corners, not a row highlight; no
  badge covers the ring and no parent cuts it.

**Edit menu** (not TV or watch)
- The system's own (Copy, Paste, Look Up…), opened its own way: a compact row that expands on iPhone and by touch on
  iPad, a vertical menu with iPad's keyboard or pointer; with commands of your own, draw both. Add few commands, short
  verbs, next to the related system ones; hide or dim what does not apply; no duplicate buttons for the same commands.
  It asks for no confirmation: support undo. Let people select and copy content text, not control labels.
- Paste only when the person asks (this menu, ⌘V, a system paste button): an app that reads the clipboard by itself makes the
  system step in with a notice.

**Box** (`GroupBox`; not TV or watch)
- Small next to what contains it, never a box inside a box: use padding and alignment. Optional title, a short phrase in
  sentence case with no end punctuation, except a colon in a Mac settings pane (above the box on the Mac); iPhone and
  iPad fill it with the secondary and tertiary backgrounds.

## Not certain: say so when a design depends on it

- The SwiftUI equivalent of the iOS small and medium menu layouts.
- Whether `buttonBorderShape` affects `.glass` and `.glassProminent`.
