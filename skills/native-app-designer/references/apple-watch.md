# Apple Watch: structures, components, foundations, system surfaces and patterns

> What an Apple Watch app is made of. Floor: watchOS 27, SwiftUI; names and versions are those of watchOS 27.3. Liquid
> Glass arrived in watchOS 26, so it is baseline. Companions: [apple-patterns-2.md](apple-patterns-2.md) and
> `apple-accessibility-writing.md`. «(not certain)» marks what is open: never state it as fact.

## Contents
- What a watch app is
- Structures and navigation: hardware inputs, Always On
- Components: what a design may change
- Type, colour, materials, layout: sizes, icon, haptics
- Complications, widgets, Smart Stack, controls
- Live Activities and notifications
- Patterns and store rules
- Accessibility and writing
- What does not exist on watchOS
- Availability
- Not certain: say so when a design depends on it

## What a watch app is

- Glances and short actions: under a minute each. People often use complications, notifications and Siri more than the
  app itself, so design those first, not last.
- One screen, one job, one or two gestures; shallow hierarchy; content the app can anticipate.
- Never shrink the iPhone app. Pick the few things worth raising the wrist for.

## Structures and navigation

| Need | Structure |
|---|---|
| One thing and its actions | A single non-scrolling view, primary action full width or `.primaryAction` for Double Tap |
| A few equal views of one thing (metrics, pages) | `TabView` + `.tabViewStyle(.verticalPage)`: the Digital Crown pages, the system draws the page indicator |
| A list and a detail | `NavigationStack` + `List` + `NavigationLink`; keep the depth small |
| Sources with a most relevant one to open on | `NavigationSplitView`: list or detail full screen; open on the most relevant detail; several detail pages go in a vertical `TabView` |
| A short task | `sheet` (full screen), only when it needs its own title or content; for information or choices an `alert` or a `confirmationDialog`. The top leading corner dismisses it: a symbol, never text that reads as a title |
| A running workout | Pages side by side: controls, metrics, media (the system Workout app's arrangement) |

- Vertical paging between sibling details works only when detail views do not scroll. Give each page one purpose and one screen
  height; if one must be longer, it goes after the fixed ones.
- Toolbar buttons sit in the top corners (`.topBarLeading`, `.topBarTrailing`) or along the bottom (`.bottomBar`); the
  system moves the time and title to make room. A `.primaryAction` item in a scrolling view hides until scrolled up:
  use it for an important action that is not the app's main one.
- `containerBackground(_:for: .navigation)` or `.tabView` colours a screen or a page.
- No tab bar, sidebar, inspector, menu, edit menu, box or status bar (see the last sections).

### Hardware inputs

| Input | Design with it | Never |
|---|---|---|
| Digital Crown | Scrolls lists, pages vertical tabs, inspects a value (`digitalCrownRotation`), with visible feedback at the speed of the turn, a touch equivalent, and the default haptic detents unless they fight the animation; in a list whose rows differ a lot in height, even detents instead of one per row. Never so fast that a value cannot be picked | Respond to Crown presses: the system's |
| Double Tap | One primary action on a non-scrolling view: `handGestureShortcut(.primaryAction)`. Also works in a Smart Stack widget or Live Activity; on a notification it runs the first non-destructive action | A primary action on a list, scroll view or vertical tabs; the only way to do something. Hardware: Series 9 and Ultra 2 or later |
| Action button (Ultra) | Person assigns it: a workout, waypoint or dive; offer an App Shortcut with a verb label of at most three words. A further press does one logical secondary step (mark a segment), not a stop: that is on screen. Action + side button pauses, except in a dive | An action that only opens the app; own instructions on how to assign it |
| Touch | Tap, swipe, drag; `swipeActions` on rows | Gestures that fight the system's edge swipe |

### Always On

- Wrist down, the system dims and keeps showing the app while it is frontmost (usually two minutes; people choose, up
  to an hour) or runs a background session.
- Design a dimmed state for every main screen: same layout, secondary content dimmed, large colour areas and row
  backgrounds removed, motion brought gently to rest. Controls keep their place with a dimmed, unavailable look, never
  removed: a tap wakes the screen. Read `\.isLuminanceReduced`.
- Low update rate: `TimelineView`, no seconds or animation the cadence cannot keep, and only what matters changes (the
  score, not each play).
- Always hide money and health data with `.privacySensitive()`; other personal data may stay. Live workout metrics are
  welcome.

## Components: what a design may change

Always standard SwiftUI. The system owns shapes, materials, the time, the page indicator and focus.

| Component | A design may change | The system owns / rule |
|---|---|---|
| `Button` | Label, symbol, tint, `.bordered` / `.borderedProminent` / `.glass` / `.glassProminent`, role | Capsule inline; full width for primary actions; same height in a stack. In a row at most three symbol buttons or two text ones, text pairs only if the screen does not scroll |
| `List` | Rows, `Section`, `.listStyle(.carousel / .elliptical)`, `listItemTint`, `listRowBackground`, `swipeActions`, `refreshable` | Keep it short, offer "more" |
| `Picker` / `DatePicker` | Wheel style, or `.navigationLink` for long lists | Crown-driven |
| `Toggle`, `Slider`, `Stepper` | Label, tint, range | Their drawing. A slider has a button at each side, minus and plus unless other symbols say it better |
| `TextField`, `SecureField`, `TextFieldLink` | Prompt, content type | Input is the system's (keyboard on the larger screens, dictation, Scribble, or a nearby iPhone); the content type can be set, the keyboard cannot. Ask for as little text as possible |
| `Gauge`, `ProgressView` | Range, tint, labels, `.accessoryCircular`, `.accessoryCircularCapacity` | Gauge drawing |
| `alert`, `confirmationDialog` | Title, message, buttons, roles | At most four buttons in an action sheet, Cancel included; its Cancel is in the upper leading corner, not at the end of the stack |
| `ContentUnavailableView` | Symbol, title, description, one action | Layout |
| `Text` with a date, a time or a countdown | Format | It shortens to fit and updates by itself, in complications too: never draw a counter of your own |
| `Chart` (Swift Charts) | Data, marks, colours | Read at a glance, no complex interaction; the detail and the other periods are for the iPhone |
| `Map` | Region, up to five annotations | Treat it as a still picture: whole on screen without scrolling, close on its points, a tap opens Maps. Whether SwiftUI's `Map` can be panned there: (not certain), so nothing depends on it |
| `VideoPlayer`, `NowPlayingView`, `ShareLink`, `PhotosPicker`, `SignInWithAppleButton` | Content and labels | Standard drawing |

## Type, colour, materials, layout

### Type

- SF Compact; NY allowed; complications use SF Compact Rounded. Default 16 pt, minimum 12 pt.
- Text styles only, except a workout's main figure, which is a size of its own that still scales; Dynamic Type's default depends on the case: Small (38 mm), Large (40, 41, 42 mm), xLarge (44, 45,
  49 mm); at 46 mm it is not certain.

| Style (points) | Large (default 40–42 mm) | AX3 |
|---|---|---|
| Large Title / Title 1 / Title 2 / Title 3 | 36 / 34 / 28 / 19 | 46 / 44 / 36 / 26 |
| Headline, Body | 16 | 23 |
| Caption 1 / Caption 2 / Footnote 1 / Footnote 2 | 15 / 14 / 13 / 12 | 20 / 19 / 18 / 17 |

### Colour

- Always dark: no light appearance to design. Black is the background.
- Roles: labels, placeholder, link, plain backgrounds, fills and separator are the ones watchOS draws; every
  other role (accent and status families, grouped backgrounds, opaque separator, overlays) takes its **dark** value.
  Never copy iOS light values or invent watch ones.
- Background colour carries information or a sense of place, not decoration; no full-screen colour on screens that
  stay up (workout, audio).
- Tinted watch faces recolour complications and widgets with the wearer's colour, sometimes inverted: never rely on
  colour alone.

### Materials

- Toolbar buttons get Liquid Glass; inline buttons get a material. Full-screen modals keep
  their default material background.
- No glass on content; a custom `glassEffect` is an exception, as on the other platforms.

### Layout and sizes

- Full width, one column, scroll vertically. No more than two or three controls side by side.
- Controls 44x44 pt by default, never under 28x28 pt.
- Art: one autoscaling PDF drawn for 40 mm at @2x; the system enlarges it to 106 % on 41 mm, 110 % on 44 and 119 % on 45 and
  49. Paint its background in instead of leaving it transparent, except in complications and template icons.
- Rotate to show another person (a code, a photo) is a WatchKit flag, `WKApplication.isAutorotating`; it
  may be deprecated (not certain).

Screens of the models that run watchOS 27 (points = pixels / 2):

| Case | Points | Models |
|---|---|---|
| 40 mm | 162x197 | SE 3 (smallest: design here) |
| 41 mm | 176x215 | Series 9 |
| 42 mm | 187x223 | Series 10, 11, 12 |
| 44 mm | 184x224 | SE 3 |
| 45 mm | 198x242 | Series 9 |
| 46 mm | 208x248 | Series 10, 11, 12 |
| 49 mm | 205x251 | Ultra 2 |
| 49 mm | 211x257 | Ultra 3, 4 (largest) |

### Icon and haptics

- Icon: square layers, 1088x1088 px, the system masks a circle; layered Icon Composer file or flat bitmap; centre the
  content; no black background.
- Haptics carry meaning when nobody is looking: `sensoryFeedback`, or `WKHapticType`. Notification: something out of the ordinary
  needs attention. Up and down: a value crossed an important threshold. Success, failure; retry when it failed but can be
  tried again. Start and stop: what the person starts and stops, such as a timer. Click: fixed steps, few and never
  overlapping. Directions have their own: turn left, turn right, next step of the route. There are two depth prompts for use
  under water.

## Complications, widgets, Smart Stack, controls

WidgetKit, not ClockKit.

| Family | Watch face | Smart Stack |
|---|---|---|
| `accessoryCircular` | yes | yes |
| `accessoryRectangular` | yes | yes |
| `accessoryCorner` | yes | no |
| `accessoryInline` (one tap target) | yes | no |

- Support every family you can; without useful data, show an image that opens the app. Each complication deep-links to
  what it shows. Prefer changing data to a static launcher. Several of one family when the app has several data (swim, bike,
  run).
- Design full colour and accented (`widgetRenderingMode`, `widgetAccentable`): accented content takes the face's
  colour. A picture that looks bad in grey needs its own accented version. Line widths 2 pt or more. Placeholders for each
  family. Redact private data.
- Updates are a daily budget: never design a live second-by-second complication from timeline entries. Decide when each datum
  appears: a meeting one hour before, a forecast at its hour.
- Rectangular is the one for a small chart: strong colour for the data, grey for lines and labels.
- Gauges: closed for a share of a whole, open for an arbitrary range, segmented for fast change. `widgetLabel` adds the
  curved text.
- Smart Stack: black by default, a background colour that means something is welcome; give relevance (place, time,
  workout) with RelevanceKit; `RelevanceConfiguration`.
- Smart Stack widget sizes in points (also Live Activities): 40 mm 152x69.5, 41 165x72.5, 42 176x72.5, 44 173x76.5,
  45 184x80.5, 46 194x80.5, 49 198x81.5 (Ultra 3, 4) or 191x81.5 (Ultra 1, 2).
- Complication sizes are in the table below. The corner's text is under the 12 pt minimum on purpose: it is the system's own.
- Sharing a watch face with the app's complications: show its preview, say which watches it fits, and offer another face
  instead of an error when it does not. The system itself prompts whoever lacks the app to install it: don't draw that.
- Controls (`ControlWidgetButton`, `ControlWidgetToggle`) exist from watchOS 26, but the design guidance still lists them as
  unsupported on the watch and where the system offers them is (not certain): build no design on them.

Complications in points; text is SF Compact Rounded, Medium (Semibold in the corner). Images are cut to a circle, except the
rectangular ones, which get 4 pt corners. There are no figures for the 42 mm (Series 10 on) and 46 mm cases: say so.

| Piece | 40 mm | 41 mm | 44 mm | 45, 49 mm |
|---|---|---|---|---|
| Circular: text | 12 | 12.5 | 13 | 14.5 |
| Circular: image / in a closed gauge / in an open one | 42 / 27 / 11 | 44.5 / 28.5 / 11.5 | 47 / 31 / 12 | 50 / 32 / 13 |
| Corner: text | 10 | 10.5 | 11 | 12 |
| Corner: image alone / with gauge or text | 32 / 20 | 34 / 21 | 36 / 22 | 38 / 24 |
| Rectangular: text | 16.5 | 17.5 | 18 | 19.5 |
| Rectangular: image with title | 150x47 | 159x50 | 171x54 | 178.5x56 |
| Rectangular: image without title | 162x69 | 171.5x73 | 184x78 | 193x82 |
| Extra-large circular: text / image | 34.5 / 120 | 36.5 / 127 | 36.5 / 132 | 41 / 143 |

## Live Activities and notifications

### Live Activities

- They start on iPhone and appear at the top of the paired watch's Smart Stack; by default the compact leading and
  trailing views. The watch SDK has no ActivityKit: a watch app cannot start one.
- Draw a custom watch layout with `supplementalActivityFamilies([.small])` in the iOS widget extension (iOS 18). It may
  hold a button or toggle, but it is also what CarPlay shows, where they are inactive: leave them out if likely seen
  while driving.
- A tap opens the watch app, or a screen offering to open the iPhone app. After ending it stays in the Stack up to four
  hours unless a dismissal time is set.

### Notifications

- **Short look** on wrist raise: title and app; nothing sensitive, never the only place for critical information.
  **Long look**: scrollable; the system owns the sash and the Dismiss button; you design the content, sash and
  background colour, and up to four actions, most used non-destructive first (Double Tap). The background is transparent by
  default; white at 18 % matches the system's own. With a photo at the top, the blurred sash.
- Always a static interface; prefer a dynamic one too (`WKNotificationScene`).
- With an iPhone companion, default looks and its action categories come across, and so do the iPhone's notification settings:
  no screen for them on the watch.

## Patterns and store rules

| Pattern | Rule |
|---|---|
| Kind of app | Decide first and write it in `REQUIREMENTS.md`: **watch-only**; **independent** (works without the iPhone, install either); **dependent** (needs the iOS app; Xcode's default with a companion). Recommend independent |
| Data | Independent: fetch on the watch (CloudKit or your server); Watch Connectivity only as a help, never the source |
| Sign in | First choice no account (or CloudKit); then Sign in with Apple (its button is the system's dark grey, not black, and says only «Sign in»); then your own form, drawn with AutoFill first (iCloud Keychain brings names, passwords and settings), with `textContentType` and short placeholders. An independent app with accounts must allow creating one and signing in on the watch |
| Permissions | Ask on the watch, when first needed, not sending people to the iPhone |
| Onboarding | None or one screen |
| Lists | Short and most relevant first |
| Search | A tap on the field covers the screen with the system's text input, and Cancel or Search returns: draw the field and the results, not the typing |
| Subscriptions | The same required information as on the phone, in a sheet with Close; what it gives on the watch and what only on other devices; one button per plan with its price, period and saving, or a list with one button whose title follows the choice |
| Settings | Few and essential, at the end of the main view or in a More menu: the watch's own Settings app takes none from an app. Bulk setup on the iPhone only if the app still works without it |
| Confirmations | Only for what cannot be undone: `alert`, destructive role, Cancel; `confirmationDialog` only with two or more choices |
| Workouts | Workout session (`HKWorkoutSession`, `HKLiveWorkoutBuilder`): large metrics, high contrast, clear active look, easy pause and end with feedback, End away from the metrics page and always drawn, with the paused state at least (a workout that cannot be ended is not designed), summary at the end; the main figure takes most of the width, twice the size of the others; a session that lasted only a few seconds is discarded or asked about. No heart rate or GPS (water): say what is still recorded. In water the screen is locked and touch does nothing: a swim is paused and resumed by pressing the Digital Crown and the side button together, and holding the Crown unlocks the screen: say both on screen. Activity rings: always the three, on black, untouched, for Move, Exercise and Stand only ([apple-patterns-2.md](apple-patterns-2.md) › P19) |
| Audio | Short clips while the app is open; long audio continues with the wrist down. Long audio plays only through Bluetooth headphones: the system connects those already chosen or near and otherwise shows its own picker, which can be dismissed or fail, so draw the screen with nothing connected. Offer the system Now Playing page (`NowPlayingView`): alone on a screen that does not scroll, it takes only the app's tint, and it may show another app's audio or the iPhone's. Export audio as HE-AAC at 64 kbps |
| Video | Clips of 30 s at most, inline or on their own; a poster image that shows the content and does not look like a control. Export at 208x260 px for full screen or 320x180 px for 16:9: H.264 High Profile, 160 kbps, up to 30 frames per second, sound in HE-AAC at 64 kbps |
| Wallet pass | It appears on the watch even without a watch app, with fewer fields and cropped images: logo and key field on top, main field or strip image in the middle, secondary fields below (none on a coupon). Nothing essential in what is dropped, and no phone-only words such as «slide» |
| Empty | `ContentUnavailableView` with one action; never a blank screen |
| Loading | Content at once: cached data with its age. Avoid loading indicators; for a second or two one is better than a blank screen. For anything longer, no endless spinner: say that a notification will come when it is done |
| Error and offline | Say what happened and offer retry; keep the last data; queue the action if it can be sent later |

Store: account creation needs in-app deletion; a third-party login as primary needs an equivalent private
option (with exceptions); no display advertising in watch apps, widgets or notifications.

## Accessibility and writing

- VoiceOver labels on every symbol-only control, gauge and complication; grouped values read as one sentence.
  `accessibilityQuickAction` offers the main action to AssistiveTouch-style quick actions (its gesture behaviour (not
  certain)).
- Text enlargement: at least 140 % on watchOS (200 % elsewhere). Test at AX3 on 40 mm: stack,
  wrap and scroll, never truncate a value.
- Contrast, Reduce Motion and colour-independence as in `apple-accessibility-writing.md`; Crown, Double Tap and
  swipes are never the only way.
- Writing: a title of a word or two, button labels of one or two words (verb first), one sentence of body; numbers with
  units; nothing that needs "Please". Test the longest language on 40 mm.

## What does not exist on watchOS

Unavailable: `Menu`, `contextMenu` (deprecated in watchOS 7; do not design one), `popover`,
`inspector`, `Table`, `DisclosureGroup`, `TextEditor`, `ColorPicker`, drag and drop, hover, keyboard shortcuts,
pinch and rotate gestures, `tabViewBottomAccessory`, `.sidebarAdaptable` and `.tabBarOnly` tab styles, ActivityKit.
Also no light appearance and no bottom tab bar: tabs are pages. No Game Center screens: they appear on the iPhone.

## Availability

The floor is watchOS 27, so nothing below is ruled out; the version says what a lower-target project would lose.

| Symbol | watchOS |
|---|---|
| `List`, `NavigationLink`, `ScrollView`, `Button`, `Picker`, `Toggle`, `Slider`, `TextField`, `SecureField`, `Form`, `Section` | 6 |
| `TabView`, `Gauge`, `ProgressView`, `Label`, `Link`, `SignInWithAppleButton`, `.elliptical` list, `WKNotificationScene`, `fullScreenCover`, `VideoPlayer`, `NowPlayingView` | 7 |
| `TimelineView`, `alert` (current forms), `confirmationDialog`, `swipeActions`, `refreshable`, `searchable`, `isLuminanceReduced`, `privacySensitive` | 8 |
| `NavigationStack`, `NavigationSplitView`, `Stepper`, `TextFieldLink`, `ShareLink`, `PhotosPicker`, `Chart`, `digitalCrownAccessory`, accessory widget families, `widgetLabel`, `accessibilityQuickAction` | 9 |
| `.verticalPage`, `DatePicker`, `ContentUnavailableView`, `topBarLeading` / `topBarTrailing` / `bottomBar`, `containerBackground`, `sensoryFeedback`, `Map` | 10 |
| `handGestureShortcut`, `.zoom` navigation transition, `workoutPreview` | 11 |
| `glassEffect`, `.glass`, `.glassProminent`, control widgets, `RelevanceConfiguration` | 26 |
| `swipeActions` outside a `List` (`swipeActionsContainer`), reordering with `reorderable` / `reorderContainer` | 27 |

## Not certain: say so when a design depends on it

- Which current models have Always On and Double Tap (SE 3 in particular), and which watches can install watchOS 27.
- Dynamic Type default at 46 mm.
- Where controls appear on the watch; the number of the widget update budget.
