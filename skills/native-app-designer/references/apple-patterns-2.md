# Apple patterns, part 2: commerce, sharing, media, content, documents, system surfaces

> How each part of an app behaves on iPhone, iPad and Mac, for iOS, iPadOS and macOS 27.
> Part 2 of 2. Part 1, [apple-patterns.md](apple-patterns.md), holds launch to errors and explains the pattern shape. Wallet, App
> Clips, Apple Pay, codes and NFC, workouts, health, CarPlay, games, AR, home, Messages apps, Tap to Pay, Apple Pencil and Camera
> Control are in [apple-technologies.md](apple-technologies.md).
> Availability is written as "i" (iOS and iPadOS), "mac" (macOS) and the first version that has it. «(required by the
> store)» marks what App Review rejects; «(not certain)» marks what Apple leaves open.

## Contents

- P1 In-app purchase, subscriptions and paywalls · P2 Ratings and reviews · P3 Sharing and collaboration
- P4 Photos and camera · P5 Maps and location · P6 Apple Pay · P7 Help and tips
- P8 Creating and editing content, drafts, drag and drop · P9 Files and documents · P10 Charts
- P11 Widgets, Live Activities and controls · P12 Full screen and multitasking · P13 Printing
- P14 Home Screen quick actions, App Shortcuts, snippets, Action button and Siri
- P15 Audio, video, AirPlay and SharePlay · P16 AI and machine learning features · P17 Wallet · P18 App Clips · P19
  Workouts and Activity rings (all three in apple-technologies.md)
- What the App Store rejects · Not certain: say so when a design depends on it

## P1. In-app purchase, subscriptions and paywalls

- **Use.** Digital goods and features through Apple In-App Purchase; physical goods and services through Apple Pay
  (P6) or other payment (required by the store). Let people try the app first: freemium,
  metered paywall or free trial; prompt at relevant moments (near the free limit).
- **Build with.** `SubscriptionStoreView` (i 17, mac 14): names, descriptions, prices, purchase button; shows Terms and
  Privacy Policy buttons and a Close button by itself; custom marketing content, `containerBackground(for:
  .subscriptionStoreHeader)`, `subscriptionStoreControlStyle` (e.g. picker), `subscriptionStoreControlIcon`,
  `storeButton(_:for:)`, `subscriptionStoreSignInAction`, `subscriptionStorePolicyDestination`.
  `ProductView` (styles compact, regular, large) and `StoreView` (grid of products; restore with
  `storeButton(.visible, for: .restorePurchases)`). `offerCodeRedemption`,
  `AppStore.showManageSubscriptions`, `beginRefundRequest`, `AppStore.canMakePayments`.
- **Rules.**
  - Unlocking features or content requires IAP; no licence keys, QR codes or crypto to unlock; restore mechanism for
    restorable items; purchased credits never expire; loot-box odds disclosed before purchase (required by the store).
  - Non-subscription free trial: a Non-Consumable at price tier 0 named "XX-day Trial"; before it starts, state its
    length, what is lost at the end and the later charges (required by the store).
  - Subscriptions: at least seven days, ongoing value, on all the person's devices; no extra tasks to get what was paid
    for; no bait-and-switch (required by the store); no accidental double subscriptions (required by the store); before
    subscribing, say clearly what the price buys (required by the store).
  - Outside the US storefront, no in-app call to action toward other purchase methods, except entitled links
    (required by the store).
  - Sign-up screen holds: subscription name, duration and what each period gives; the localized billing amount; a way
    for existing subscribers to sign in or restore; Terms of Service and Privacy Policy links.
  - Introductory price: show it, its duration and the standard price after; free trial: say a payment starts
    automatically at its end.
  - The billed total is the largest figure of each plan; a monthly equivalent goes smaller, below it. Family Sharing is
    said where the plan is chosen, and a family member is greeted differently from the buyer ("Your family subscription
    includes…").
  - Hide or explain the store when payments are impossible (parental
    restrictions); never modify or imitate the system confirmation sheet; don't push a subscription on a subscriber;
    offer sign-in if it is also sold elsewhere; a sign-up entry in settings.
  - Redeem Code on the paywall, in onboarding or in settings: the screens after it are the system's, and what it unlocks
    opens at once, also for someone who redeemed before the first launch. Custom codes: unaccented letters and digits
    only.
  - Manage, in this order in settings: plan, price and next billing date; Manage Subscription; Restore; Redeem Code.
    Cancellation always easy to find; retention offers allowed; a refund item titled "Refund" or "Request a Refund",
    reachable without scrolling, never hidden behind alternatives; no comment on Apple's refund policy. The help screen
    covers a missing purchase, frequent questions, refund and contact, with recent purchases by image, name and date.
- **States.** Products loading; store unavailable (cannot make payments); browsing; purchase sheet; pending
  (Ask to Buy) (not certain); purchased; cancelled by the person; failed; restored; subscribed (upgrade / downgrade
  shown); offer code redeemed; refund requested.
- **iPad and Mac.** The same. Mac App Store apps may host plug-ins unlocked outside the store
  (required by the store).
- **Mistakes.** A paywall without restore or sign-in (sign-up screen rule); "only $2.49/month" leading an annual plan
  with the billed total hidden (show the billing amount); a trial without saying it converts; a custom purchase
  confirmation; cancel hidden deep in settings.
- **Ask.** Digital or physical? Which plans, durations and the lead one? Trial, metered or freemium? Where do restore,
  redeem and manage live? Is the subscription also sold on the web (sign-in path)?

## P2. Ratings and reviews

- **Use.** The system rating prompt, requested after demonstrated engagement at a natural pause.
- **Build with.** `RequestReviewAction` via the `requestReview` environment value (i 16, mac 13).
- **Rules.** Not on first launch, not in onboarding, not mid-task; a week or two at least between requests. The system
  shows the prompt at most three times per 365 days per app; it may show nothing, so never call it from a button. Custom
  review prompts are disallowed (required by the store). A persistent "write a review" link (`action=write-review`) may
  live in settings.
- **States.** Not eligible; requested (shown or not); rated.
- **Mistakes.** "Enjoying the app? Yes / No" before the system prompt; a Rate Us button calling the API.
- **Ask.** Which moment of success earns the request?

## P3. Sharing and collaboration

- **Use.** A Share button in a toolbar that opens the system share sheet (sharing popover on iPad and Mac); after
  collaboration starts, the system Collaboration button beside it.
- **Build with.** `ShareLink` (i 16, mac 13): system-standard label by default, any `Transferable` item, a
  `SharePreview` (optional for URLs and plain strings), subject and message. CloudKit sharing or
  iCloud Drive; custom collaboration needs universal links; SharedWithYou for Messages highlights.
- **Rules.** Customize share options only for the sharing types supported; write short permission summaries ("Only
  invited people can edit"), a line that opens who may enter, edit or only read, and invite others; few, grouped
  options. The collaboration popover has three parts: people with Messages and FaceTime, your few essential items, and
  the manage button (may be retitled): design only the middle one. Offer a copy too when it is a file. Changes, mentions
  and joins can be posted to the Messages conversation, each opening the exact view.
- **The share sheet's own actions.** A verb or short phrase with a symbol, no app name; don't repeat one the system has,
  or say what is different (Print Transaction); leave out system tasks that make no sense for the item. A share or
  action extension: a couple of steps, nothing modal on top but an alert; long work goes on behind, its state in the
  app. Prefer the share sheet over full access to protected data (required by the store).
- **States.** Nothing to share (hidden or disabled); share sheet open; shared; collaboration active;
  participant joined or left; permissions changed.
- **iPad and Mac.** iPadOS 16 and macOS 13 use a sharing popover with the same functions. Not on Apple TV.
- **Mistakes.** A custom grid of share targets instead of the system sheet; Share hidden in an overflow menu when
  sharing is central.
- **Ask.** What is shared (link, file, text), with which preview? Is it a copy or a live collaboration?

## P4. Photos and camera

- **Use.** The system photo picker to choose existing photos and videos; a full-screen modal for capturing.
- **Build with.** `PhotosPicker` (i 16, mac 13, watchOS 9): single or multiple selection, filters (`PHPickerFilter`,
  e.g. images without screenshots), selection limits; items load asynchronously and may fail (iCloud offline). Camera on
  a locked device: a control that opens a `LockedCameraCapture` experience (iOS 18).
- **Rules.** Prefer the out-of-process picker to full Photos access (required by the store). If full access is
  requested, the system alert offers Select Photos, Allow Access to All Photos, Don't Allow. Full
  screen suits photos, video and camera views. Don't require unrelated access (no microphone to
  post photos) (required by the store).
- **Live Photos.** Tell them from stills by a hint of motion or the system badge, in the same corner of every photo; never
  a play button. Show the download and when it is ready; edits apply to every frame, or offer to convert to a still;
  sharing previews the whole and offers a still. Never show its frames or its sound apart; where it can't play, a still.
- **From a locked device.** The same camera interface as in the app; anything beyond capturing asks to unlock; the app
  explains how to add the control. The physical button: [apple-technologies.md](apple-technologies.md) › Camera Control.
- **Photo-editing extension.** Photos supplies the top toolbar: draw no second one. Show the edited result before leaving;
  Cancel asks only when something was edited; its icon is the app's.
- **States.** Picker open; nothing picked; picked; loading item; load failed; limited library; capture; captured and
  reviewed.
- **iPad and Mac.** `PhotosPicker` on macOS 13.
- **Mistakes.** Asking for the whole library to attach one photo; a custom gallery grid of the person's photos.
- **Ask.** Is picking enough, or is in-app capture needed, and why? How many items at once?

### Scanning a code

Live camera view, its states and a QR of the product's own: [apple-technologies.md](apple-technologies.md) › Scanning a
code.

## P5. Maps and location

- **Use.** An interactive MapKit map; location asked when the feature needs it, or the location button for one-time
  sharing.
- **Build with.** MapKit for SwiftUI (`Map`, annotations, overlays, `mapItemDetailSelectionAccessory`,
  `mapFeatureSelectionAccessory`, `mapItemDetailSheet`); `LocationButton` (P5 of part 1).
- **Rules.** Interactive (zoom, pan); emphasis style default or muted (busy custom content); search and category filters
  for many places; distinct selection styling; cluster overlapping pins; Apple logo and legal link visible (about 7 pt
  padding at the sides, 10 pt above and below; 10 pt above the lowest resting position of a bottom card; not shown under
  200 × 100 px). Annotations may take the app's tint and a 2–3 character string or image. Overlays go above roads, under
  buildings and trees, when the map must still read; above labels only to hide what doesn't matter. Custom controls take
  a thin stroke or light shadow and change between light and dark over satellite. Logo and legal link stay fixed to the
  map, never travelling with a dragged card.
- **Place cards.** Automatic by default; compact callout on a small map with many pins; full callout when the place is
  the content; caption (Open in Apple Maps) when the app already gives the details; sheet. Keep the place visible;
  outside a map, the card must include one. In a list, a pin or the address with a details button announces it.
- **Indoor maps.** The app's own style; a floor picker with short numbers; large areas at every zoom, detail only when
  close; surroundings dimmed if inert; panning limited so that the venue stays on screen; the way in from the nearest
  stop or car park.
- **Permission.** Location only when relevant, purpose explained, consent first (required by the store); an
  alternative (typed address) when declined (required by the store).
- **States.** No permission; one-time; while using; denied (manual entry); locating; results; selected place; no
  results; offline map.
- **iPad and Mac.** Full callout place cards show as a popover on iPadOS and macOS, a sheet on iOS; set a minimum width
  for small windows. No `LocationButton` on macOS.
- **Mistakes.** A static map image where people expect to pan; a bottom card that hides the legal link.
- **Ask.** Does the feature work once, while in use, or in the background? Does approximate location suffice? What if
  people decline?

## P6. Apple Pay

Physical goods, services and donations, never digital ones (P1); not on Apple TV. Button, mark, sheet and states:
[apple-technologies.md](apple-technologies.md) › Apple Pay.

## P7. Help and tips

- **Use.** Help tied to the current task, easy to dismiss; tips for simple, non-obvious features; a tutorial only for
  complex tasks.
- **Build with.** TipKit (i 17, mac 14): `Tip`, `TipView` (inline), `popoverTip`, `TipGroup`, rules, events, parameters,
  `displayFrequency`; don't use tips to guide people through the app or to advertise. Mac
  tooltips: `help(_:)`.
- **Rules.** Popover tip to keep content flowing, inline to keep surroundings visible, with an arrow when it is about
  one element (annotation), without when about none (hint). A new control or an unusual way to hold the device: a short
  animation or a drawing of it in use. More than three actions is too complex for a tip; one or two sentences,
  action-oriented, no promotion; eligibility rules and a cadence (e.g. once every 24 hours); one at a time, in order
  (`TipGroup`), and not on every opening; it ends for good once the feature is used, or after a few showings, and isn't
  repeated on the person's other devices; a filled symbol, not repeated if the tip points at it; a button to settings or
  more information when useful; don't explain standard components; wording fits the device (tap vs click).
- **States.** Not eligible; shown; dismissed; acted on; invalidated.
- **iPad and Mac.** Tooltips on Mac (including iPhone and iPad apps there): describe only that control, start with a
  verb, don't repeat its name, 60–75 characters at most, sentence case. Mac apps have a Help menu
  (see apple-structures-mac.md).
- **Mistakes.** A five-step coach-mark tour on first launch; a tip promoting a subscription.
- **Ask.** Which features would people not find on their own, and when are they ready for each tip?

## P8. Creating and editing content, drafts, drag and drop

- **Use.** Edit in place or in a full-screen modal for complex editing; save automatically; undo instead of
  confirmations.
- **Build with.** `UndoManager`; `fullScreenCover` for complex editing on iOS;
  `DocumentGroup` for document files (P9); drag and drop through UIKit's and AppKit's drag-and-drop APIs, with
  `accessibilityDragSourceDescriptors` / `accessibilityDropPointDescriptors` for assistive use;
  SwiftUI `draggable(_:)` (its newest overload is from iOS and macOS 27.3).
- **Rules.** Avoid explicit saves: save periodically, on close and on app switch; work is preserved unless cancelled or
  deleted. Closing an editor that would lose content asks first, with a save option. Drag and drop: support it widely;
  offer menu alternatives; same container moves, another copies, between apps always copies; multi-item drags; undo or
  confirm irreversible drops; drag image after about 3 points of movement; show valid targets only while over them;
  animate failed drops back; keep the dropped content selected. Accept paste and drop in fields.
- **Automatic edits** (improve, tidy up). Show what changed in the same controls people adjust by hand, each value
  movable afterwards, and one switch that takes the whole edit off and on again.
- **While dragging.** The image is translucent and only one target lights up; the container scrolls by itself near its
  edge; a slow drop leaves a placeholder with progress; one that starts a task says it has begun. Take the richest
  version accepted, and only the part needed; dropped text keeps its own style when both sides support the same ones,
  and otherwise takes that of where it lands. Offer what is dragged in several versions, the richest first (the app's
  own object, then a picture).
- **States.** New; editing; autosaved; unsaved (autosave off, Mac); discard confirmation; undo / redo; dragging; drop
  accepted / refused; transferring.
- **iPad and Mac.** iPhone too can drag from one app to another. iPad: add items to a drag in progress; spring-loaded
  controls. Mac: drag to the Finder as a file or clipping; drag from inactive windows; pointer changes; buttons and
  segments that open under a held item; Option copies, if still held at the drop; the count badge counts only what is
  accepted. With autosave off, a dot on the close button and beside the name in the Window menu, and a save dialog on
  close; "Edited" in the title removed after saving.
- **Mistakes.** A Save button as the only way to keep work; a drag with no destination feedback; drag as the only way
  to move something.
- **Ask.** Autosave or explicit save? Does a draft survive the app closing? What can be dragged in and out?

## P9. Files and documents

- **Use.** A document-based app when people create, open and manage files; the system browsers (Files, Finder, open
  and save panels) over custom ones.
- **Build with.** `DocumentGroup` (i 14, mac 11): document browser and multiwindow on iOS, document menus and multiple
  documents on macOS; viewer-only groups; a model that is a `Document`, or a `ReadableDocument` for viewers, with
  `init(allowCreating:editor:makeDocument:)` and `init(viewer:makeReadableDocument:)` (`FileDocument` is deprecated in
  27.3); `DocumentGroupLaunchScene` for the iOS 18 document launcher; Quick Look; file provider extension.
- **Rules.** Say whether opening edits the original, in place, or brings a copy into the app, and make it visible. The
  document browser is the app's root; elsewhere, the document picker. New and Open in menus and shortcuts plus an Add
  (+) button; a custom browser still shows the whole file system; hide extensions by default, and remember when the
  person shows them; Quick Look to preview files the app can't open. Document launcher: title card with two app buttons
  (the primary creates, the second offers another way, such as a template; from three on, all but the first go into a
  menu, so New goes first), plain background distinct from the accessories, which leave name and buttons visible at
  every size and orientation, gentle animation; the file browser rises from below as a sheet. A file type of its own
  gets a Quick Look preview, a thumbnail and Spotlight data. A file provider extension opens inside a modal with its
  toolbar: add no second one, list only files that fit, let people choose the destination.
- **iCloud.** Never ask which documents to sync; at most one choice, all or nothing, on first opening. When it is off or
  offline, no alert: a quiet note that changes stay on this device. Deleting a document removes it everywhere, so say so
  and confirm (an exception to undo first). Large documents: mark that a newer version exists. A conflict that cannot be
  resolved alone: an unobtrusive notice that tells the versions apart. Search finds iCloud content too. A document that
  takes over a few seconds to update shows it quietly in its row or title. Place and settings follow the person to other
  devices, except what belongs to one device; what can be generated again isn't stored.
- **States.** No documents; browsing; opening; open; saving; conflict; read-only; file missing.
- **iPad and Mac.** iPad: commands in the Command-key shortcut overlay. Mac: default file browser unless there is strong
  reason; open panel with recents, filters and multiple selection, its button retitled if it helps (Insert); save panel
  for name, format and place, "Untitled" by default; accessory view in Save; Finder Sync for sync status: badges,
  context menu items and a toolbar button.
- **Mistakes.** A private file list that hides the system's folders; asking people to press Save.
- **Ask.** Is the content a document people own as a file, or app data? Which formats? Is iCloud sync expected?

## P10. Charts

- **Use.** A chart only to highlight something about the data (trend, state, comparison); otherwise a list or table.
- **Build with.** Swift Charts (component rules in apple-components-controls.md).
- **Rules.** Simple, details on demand; accessible labels and elements for every chart; common chart types; teach any
  novel chart; titles, summaries and annotations; size matched to function; consistent across charts; same type and
  colours when several charts show one dataset. Nothing essential waits for a touch: the headline figures are written.
- **Drawing it.** The data is the heaviest thing; axes and lines quieter, and fewer if values can be read by dragging.
  Axis labels in familiar steps (0, 5, 10), short, with the unit in the title; a long category name goes inside the
  plot. On iPhone the plot takes the width: value axis on the trailing side, leading edge aligned with the text. A thin
  gap between touching colours.
- **Changing it.** A new period or axis animates once and is also said. A keyboard or Switch Control moves along the
  horizontal axis, value by value or by groups when there are many.
- **States.** Loading; empty; one point; normal; selected point; error.
- **Mistakes.** A dashboard of charts that answer no question; colour as the only key.
- **Ask.** Which decision does each chart support? What is the headline sentence above it?

## P11. Widgets, Live Activities and controls (exists; when to consider it)

- **Widgets**: glanceable, timely content and a few actions from the app. Consider one when the app has information
  worth seeing without opening it. One size done well beats all sizes; deep link to the right place; text 11 pt or
  larger; standard margin 16 pt (11 pt tight); update animations up to two seconds.
  - **Background:** the system's by default, light in light and dark in dark. A brand ground is allowed with a version
    for each and if the widget still reads tinted, clear and without ground. The state's colour goes in the symbol, a
    button or one tile, never over the whole widget. On the watch, a Smart Stack widget may use a ground that informs.
    Audit: `widget-background`.
  - **Without colour:** people can make widgets tinted or clear, and StandBy takes the background away. State = symbol +
    word; draw light, dark, clear and tinted before approving. Audit: `widget-no-symbol`.
  - **Not a small app:** the small one says one thing, with at most one button; the medium one, two to four big separate
    targets, each doing one thing. The small one opens a single place wherever it is tapped (`widgetURL`, no `Link`);
    only a `Button` or `Toggle` in it acts by itself. No rows from the app's list with a link and a button side by side.
  - **Its button** is the system's at `.controlSize(.regular)`, 34 pt high, or `.small`, 28 pt: a small widget is 141 to
    170 pt by device (158 on a 393 pt iPhone), so with 16 pt margins a `.large` one (50 pt) takes over a third of the
    height left. The 44 pt rule for a finger is the app's, not the widget's. Audit: `widget-button-size`.
  - **The longest real name fits whole**: it is what the widget is about. Give it two lines and the width, and shorten
    the rest first (the state in one line, a smaller symbol). In columns, leave 12 pt or more between names.
  - Corners inside follow the widget's (`ContainerRelativeShape`). No app icon in it; a small logo at the top trailing
    corner only if it gathers several sources. Text grows with Dynamic Type: at the largest sizes drop the secondary
    content.
  - **States.** Placeholder; content; nothing yet; signed out ("Sign in to view…"); not configured; out of date. It
    refreshes a few times a day, not live: the system counts dates and timers by itself, the rest says when it was
    updated. By the minute, a Live Activity.
  - **Gallery:** realistic preview; one description for all sizes, sentence case, starting with a verb, without "this
    widget". Decide whether the content is chosen by itself or by the person. The app never shows a lookalike inside.
- **Where each size lives**

  | Size | iPhone | iPad | Mac |
  |---|---|---|---|
  | Small | Home Screen, Today View, StandBy, CarPlay | Home Screen, Today View, Lock Screen | desktop, Notification Center |
  | Medium, large | Home Screen, Today View | Home Screen, Today View | desktop, Notification Center |
  | Extra large | no | Home Screen, Today View | desktop, Notification Center |
  | Inline, circular, rectangular | Lock Screen | Lock Screen | no |

- **Widget sizes** (pt, by screen; one figure = square or round)

  | Screen | Small | Medium | Large | Circular | Rectangular | Inline |
  |---|---|---|---|---|---|---|
  | 430 × 932 | 170 | 364 × 170 | 364 × 382 | 76 | 172 × 76 | 257 × 26 |
  | 393 × 852, 390 × 844 | 158 | 338 × 158 | 338 × 354 | 72 | 160 × 72 | 234 × 26 |
  | 375 × 812 | 155 | 329 × 155 | 329 × 345 | 72 | 157 × 72 | 225 × 26 |
  | 375 × 667 | 148 | 321 × 148 | 321 × 324 | 68 | 153 × 68 | 225 × 26 |
  | iPad 820 × 1180, 834 × 1194 | 136 | 300 × 136 | 300 | extra large 628 × 300 | | |
  | iPad 1024 × 1366 | 160 | 356 × 160 | 356 | extra large 748 × 356 | | |

- **On the Lock Screen** widgets are one colour, on the wallpaper: opaque white and greys, never transparent white,
  hierarchy by size and weight. Inline is one line above the clock; circular and rectangular go below. They inform; one
  that only opens the app is no use. Always On keeps them dimmed, like Live Activities and notifications: check contrast
  in grey and hide balances and health data.
- **In StandBy and CarPlay** the small widget is scaled up without ground (two side by side in StandBy): larger text, no
  detailed images, no meaning by colour; at night StandBy turns everything red.
- **Tinted and clear** turn all of it white on iPhone and iPad, so hierarchy can't rest on colour; a full-colour image
  stays only for media (a cover), smaller than the widget.

### Live Activities: every presentation, update and end

- **Use.** A task or event with a start and an end, up to eight hours (delivery, match, ride, timer, recording). Started
  from the iPhone or iPad app. No advertising; nothing sensitive: an innocuous summary, and the app for the rest.
- **Draw all of these.** The system decides which one shows.

  | Presentation | When | Content and size (pt) | Tap · touch and hold |
  |---|---|---|---|
  | Compact | The only one active, on an iPhone with Dynamic Island | Two pieces beside the camera that read as one datum: symbol or figure leading, value trailing. 52 × 37 each on a 393 wide screen, 62 × 37 on 430 | Opens the app on that exact item, the same from both halves · expanded |
  | Minimal | Several active: one attached to the island, another detached, a circle or an oval | One live datum that still says whose it is, never the logo alone. 37 to 45 × 37 | The same |
  | Expanded | On touch and hold, and for a moment on an alerting update | The compact one enlarged, each thing where it was, more detail, up to one or two controls. 371 wide on 393, 408 on 430; 84 to 160 high | Opens the app on that item; a control acts by itself |
  | Lock Screen | iPhone and iPad, at the bottom; on an iPhone without island also a brief banner when it alerts | Laid out like the expanded one, not like a notification. iPhone widths as above; iPad 425, 500 on the 1024 × 1366; 84 to 160 high; margins 14 | Opens the app on that item |
  | StandBy | iPhone charging on its side | Starts as the minimal one; tapped, the Lock Screen one at double size, filling the screen | Shows the large one · then opens the app |
  | Apple Watch | Top of the Smart Stack of the paired watch | The two compact halves by default; better a layout of its own, larger text, one datum more. 152 × 69.5 (40 mm) to 198 × 81.5 (49 mm) | Opens the watch app, or a screen that offers the iPhone's |
  | CarPlay | Dashboard | The compact halves, or the watch's layout. Check 240 × 78, 240 × 100, 170 × 78 | Controls do nothing: leave them out |
  | Mac | Menu bar of the paired Mac | Compact, minimal and expanded, as on the iPhone | Opens the app in iPhone Mirroring |

  Apple TV has none. The iPad has no island: only the Lock Screen form.
- **Ground.** Compact, minimal and expanded are always on opaque black, in light and dark, and can't change: the product
  shows in the colour of its text, symbols and shapes, bold and saturated. When the key line around the island shows,
  tint it like the content. Only the Lock Screen form may take its own ground: by default light in light and dark in
  dark; one of your own needs both versions, contrast also dimmed on Always On, and a check of the dismiss button's
  colour. In StandBy keep the default ground, which melts into the bezel; one of your own fills the screen. Check it
  red, at night.
- **Layout.** Compact pieces are narrow, similar in width, tight against the camera, the same colour and type, with
  short units. In landscape and other narrow places each piece fits a 28 pt circle: abbreviate or draw it, never cut a
  text; a trailing piece left empty disappears. Expanded content wraps close round the camera, leaving no hollow.
  Margins even and concentric with the edge (`ContainerRelativeShape`), corner items included; nothing touches the edge.
  Large text, medium weight or more. A brand mark goes without a container, never the app icon. The height follows the
  moment: draw at least a short and a tall one.
- **Starting.** When people expect it: the order placed, the match begun, the timer set. Also from an App Shortcut or a
  control, so that it can be on the Action button. An off switch for it in the app. Nothing in the app points at the
  island.
- **Updating.** Only when the content changes. What is already there moves or its figure rolls, in two seconds at most,
  with no animation on a dimmed screen. An alerting update lights the screen, sounds and opens the expanded form or the
  banner: list which moments deserve it (the driver has arrived; a goal) and leave the rest silent. Never a push
  notification for the same news. Several events of one kind: one activity that rotates through them, not one each.
- **Controls.** Only what people need without opening the app (pause, stop recording, call the driver); preferably one.
- **Ending.** End it the moment the task ends. It leaves the island and CarPlay at once and stays on the Lock Screen,
  the Mac and the watch up to four hours: set a time in proportion to the task, usually 15 to 30 minutes. **The end is
  drawn too**: a final summary that stands alone (Delivered 14:32, at the door; final score; time and distance), without
  a stopped bar, a countdown at zero or controls that no longer act, and with what is left to do if anything (rate, tip,
  collect), by opening the app.
- **States to draw.** Starting; in progress, short and tall; alerting; not up to date (say since when, stop the
  countdown); cancelled or failed, with the reason; ended.
- **Mistakes.** The Lock Screen's coloured ground carried into the island; compact halves that open different screens; a
  logo as the minimal view; an alert for each step; an activity that vanishes, or stays on its last step, when the task
  is over.

### Controls: Control Center, Lock Screen and Action button

- A button or toggle in Control Center, on the Lock Screen (iOS, iPadOS, macOS) or, on iPhone only, the Action button.
  Consider one for an action worth doing without opening the app.
- Three ways to show: the symbol alone (Lock Screen, small size), so it must explain itself; symbol, title and value
  (larger sizes); symbol and value in the island, when run from the Action button. The hint there is a verb phrase
  ("Hold for…").
- A different symbol for on and off, brand tint while on. States: on; off; in progress, the symbol moving until it
  finishes; locked, with sensitive values hidden. Ask what to act on when it is added; title and value of example for
  the gallery.
- Require authentication for security actions.

**Ask.** Is there anything worth glancing at, tracking live for hours, or toggling without opening the app? For a Live
Activity: what is the one datum, which updates alert, what does its last state say, and how long does it stay?

## P12. Full screen and multitasking

- **Use.** Full screen for games, media and focused tasks on iPhone, iPad and Mac; every app works with multitasking.
- **Build with.** iOS: `fullScreenCover`; `preferredScreenEdgesDeferringSystemGestures` to
  defer the home gesture. Mac: the system full screen (`NSWindow.toggleFullScreen(_:)`), `hideDock` in games. iPad
  windows: UIKit's multitasking.
- **Rules.** Adjust the layout, never resize the window programmatically; keep essential controls reachable; hide bars
  while content is the focus and bring them back with a tap or swipe; pause and resume on leaving; people choose when to
  exit; except in games, the Dock stays reachable. A call or a Picture in Picture video can sit over any corner: nothing
  essential depends on one corner alone. Pause what needs attention, finish started tasks in the background, notify only
  for important completions.
- **States.** Windowed; full screen; bars hidden; paused after switching away; resumed; task finishing behind.
- **iPad and Mac.** iPad: full-screen or windowed apps (resizable, tiled); apps are not told the configuration, so the
  layout must adapt to any size. Mac: the system full-screen mode (respects the camera housing), Enter Full Screen
  button, View menu item and Control-Command-F; no custom window-mode menu. iPhone, iPad: in full screen the Home
  indicator hides by itself and returns on touching the bottom: keep that. iPhone: deferring the home gesture to two
  swipes only if accidental exits happen.
- **Mistakes.** Leaving full screen by itself when a game or film ends; hidden controls with no gesture to restore them;
  a notification for a routine completion.
- **Ask.** Which views earn full screen? What must stay visible there?

## P13. Printing

- **Use.** System print UI when there is something to print (iOS, iPadOS, macOS).
- **Build with.** `UIPrintInteractionController` (UIKit) and `NSDocument` printing (AppKit); a
  SwiftUI print API (not certain).
- **Rules.** iOS / iPadOS: a toolbar button opening an action sheet that includes Print; remove Print when nothing can
  be printed or no printer exists; system view for ranges, copies, two-sided: a sheet on iPhone, a popover from the
  button on iPad; the range shows only with more than one page, two-sided only if the printer can.
- **States.** Nothing to print (Print removed or dimmed); no printer; print options shown; printing; done; failed.
- **iPad and Mac.** Mac: Print in the File menu (dimmed when impossible); an optional toolbar button; an app-named
  custom category in the print panel; page setup only for document settings; "Advanced Options" behind disclosure;
  previews of settings; an option that rules out another shows it; keep settings with the document.
- **Mistakes.** Range or copies controls of your own; a Mac page setup that repeats the system's options.
- **Ask.** What is printable, and does it need options the system lacks?

## P14. Home Screen quick actions, App Shortcuts, snippets, Action button and Siri

- **Use.** Quick actions: the menu of the app's icon on iPhone and iPad (the Mac's counterpart is the Dock menu). App
  Shortcuts: key tasks from Siri, Spotlight, Shortcuts and the Action button, ready from installation; not on Apple TV,
  and on the Mac only the app's actions inside the Shortcuts app. Where an app schema covers the task, prefer it.
  Snippet: the small view that confirms or shows the result of one of those actions; iPhone, iPad and Mac only.
- **Build with.** App Intents: `AppShortcutPhrase`, `SiriTipUIView` for a tip in the app; UIKit's quick actions.
- **Rules.**
  - Quick actions: one at least, four at most; high-value tasks; a title that says the result, a subtitle only for
    context, no app name; an SF Symbol, never an emoji; changes people can predict. The system adds its own.
  - Which answer: a snippet for a result or a confirmation; a Live Activity for what goes on changing; the spoken words,
    always.
  - App Shortcuts: ten at most, most useful first; one optional parameter with familiar values; short phrases that
    include the app's name, with natural variants; a symbol or the item's picture; ask for what is missing, with a
    likely default; the spoken answer holds everything critical. In text: "App Shortcuts" and "Shortcuts" with capitals,
    one "shortcut" without.
  - Snippets: 400 pt tall at most; readable without the dialogue; light and dark. A confirmation has the system's Cancel
    and a primary button named for the action (Order, not OK; unnamed, it says Continue); a result has Done. Only the
    middle is yours: dialogue, ground and buttons are the system's. More detail: a link into the app.
  - Action button (iPhone, Apple Watch; not iPad or Mac): an App Shortcut labelled with a verb, title case, no articles,
    three words at most (Start Egg Timer). Not one that only opens the app. On iPhone it finishes without opening the
    app: a snippet or a Live Activity. The system teaches how to set it: draw no tutorial.
  - Siri: list the few actions people use most and where they do them, in their words. Write what it says only where the
    system's own answer falls short. It must make sense by voice alone, be short, leave out the app's name and
    advertising; a question names the thing (Which soup?), and is open when the options are many; an error says what
    failed. In the app's own text: "Siri", never a pronoun; only the greeting is translated ("Oye Siri", "Dis Siri",
    "Ehi Siri", "E aí Siri"). Never draw something that looks like Siri.
- **States.** Quick actions: default, updated by use. Shortcut: value missing, confirmation, result, failed.
- **Mistakes.** A quick action that only opens the app; two parameters in one phrase; a snippet that repeats
  the dialogue.
- **Ask.** Which one to four tasks would people start without opening the app?

## P15. Audio, video, AirPlay and SharePlay

- **Use.** The system player; a custom one only for commands it lacks, and then it looks and behaves the same. SharePlay
  for things people do together at the same moment; not on the watch. Live channels and programme guides:
  [apple-tv.md](apple-tv.md) › Live TV.
- **Build with.** `VideoPlayer`, `AVPlayerViewController`, `MPVolumeView` (volume and output), Group Activities.
- **Rules.**
  - Video in its original aspect ratio, no bars baked in. By default the system fills the screen, cropping edges, from 2:1
    to 2.40:1, and fits the rest whole. Resume without asking. If loading takes over two seconds: black with a centred
    spinner. Space plays and pauses.
  - A sound that accompanies (effects, a game's ambience) obeys the silent switch, stops in the background and lets
    other apps' audio go on. A sound that is the point (music, a lesson, a call, a recording) plays with the switch on
    and may continue with the screen locked. Two such sounds never mix. Write which kind each sound is, by its name:
    `.ambient` (extra, mixes), `.soloAmbient` (the default: extra, silences others), `.playback` (the point; needed for
    SharePlay and full AirPlay), `.record`, `.playAndRecord` (AirPlay only mirrored). A passing sound lets the others
    resume when it ends.
  - Set your own mix, never the system's volume. A short system sound lasts 30 s at most, one at a time. A game stops
    its own music while another app plays. Closing an iPad's folio mutes the microphone and ends a call: don't start it
    again by yourself.
  - Unplugging headphones pauses; plugging them in moves the sound without a pause. A brief interruption lowers or
    pauses, and media resumes only if it was playing and the interruption allows it; a lasting one from another app
    leaves it paused.
  - Play, pause and skip from the headphones, lock screen or Siri keep their meaning, and one the app lacks does
    nothing; the app answers only while it is the one playing.
  - A custom player keeps what people know from the system's: play in the centre with 10 s skips at its sides, the
    timeline dragged from any point, pinch to fill or fit. Adverts are marked on the timeline. The speed people chose is
    never changed for them. Title, artwork and controls also reach the Lock Screen and Control Center.
  - Titles and images never cover the video. Captions in the same language, subtitles in others, a transcript for long
    pieces, audio description for what is only seen; autoplay can be turned off. The TV app may open the video directly:
    black, then the content, with no splash or resume question; on leaving, the title's page with Resume.
  - AirPlay: playback goes on while people use the rest of the app, leave it or lock the device, and no other inline
    video starts. What starts by itself or loops behind stays on the device. In a custom player, Apple's own symbol at
    the bottom right, with starting, in use and unavailable; the marketing icon is never a button. In text it is a noun:
    "Use AirPlay to listen", not "AirPlay to your speaker".
  - SharePlay: a visible button with the SharePlay symbol. Joining lands on the shared content; a needed sign-in or
    purchase is one view that closes itself, the rest waits. Play and pause are shared, volume and subtitles are each
    person's. Show who changed what; leaving is easy, with a way back. At the end, offer to save or share the result.
    Video continues in Picture in Picture. The invitation has a title, a short summary and an image. "Join SharePlay",
    or a verb on a button ("SharePlay Movie"); never "SharePlayed" or "SharePlaying".
  - Recognising music, and playing Apple Music: [apple-technologies.md](apple-technologies.md) › Music recognition.
- **States.** Loading; playing; paused; interrupted; playing on another device; ended; shared session: waiting, joined,
  left.
- **Ask.** Is sound the point or an extra? Does it continue with the screen locked?

## P16. AI and machine learning features

- **Use.** Where it saves time or adds something specific; when it is not essential, keep a way to do the task without it.
- **Rules: generated content**.
  - Nothing generated where an invented fact does harm (doses, legal or safety advice, dates, facts about people),
    unless it only words checked, current data. Nobody may think a person wrote it: no human name or photo.
  - When people are depicted, ask for their traits instead of guessing. Offer a few versions that are clearly different.
  - Say where AI is used, its limits before the first use, and that it can be wrong. An open prompt comes with varied
    example requests.
  - The wait names the work ("Summarizing key themes from your notes", not "Processing…"), or runs while people do
    something else.
  - Next to the result: Edit, Undo, Retry or Adjust, and a visible sign that a correction took effect. Optional thumbs up
    and down, out of the way.
  - A blocked or poor result says what happened and suggests a request that works. Confirm before anything irreversible,
    such as deleting or buying.
  - Ask before using personal data; say what leaves the device, what is kept, and how to opt out.
- **Rules: suggestions and predictions**.
  - Say why in facts: "Because you've read nonfiction", not "Because you love nonfiction", and no "97% match". Numbers
    only where people expect them (weather, sport, polls); otherwise advice ("This is a good time to buy").
  - Few, different options on one screen, the most likely first and preselected where that helps; if they look alike, a
    few words say what sets each apart. Certainty is told in words. With low confidence, ask or show nothing; what
    appears unasked needs more.
  - Some room for the new; nothing from private activity; a list doesn't reorder while people read it.
  - Corrections use the controls people already know, apply at once and everywhere, and are remembered; offer a short
    list of likely ones. Feedback options state their effect ("Suggest less pop music", not "Dislike"), with words
    beside any icon.
  - Setup that teaches the feature (a scan, a sample): only if it cannot work without it, once, with a goal, progress,
    help when stuck, Cancel, a clear end, and a place to edit or remove the data later.
- **States.** Unavailable (device, network, feature turned off); empty prompt with examples; generating; result; refined;
  blocked; failed.
- **Ask.** What does the screen offer when the model is unavailable? What happens when it is wrong?

## P17. Wallet

Passes, orders and identity: [apple-technologies.md](apple-technologies.md) › Wallet.

## P18. App Clips

[apple-technologies.md](apple-technologies.md) › App Clips.

## P19. Workouts and Activity rings

[apple-technologies.md](apple-technologies.md) › Workouts and Activity rings.

## What the App Store rejects

- Review needs a working demo login, with the back end on, or an approved demo mode.
- Every IAP must be complete, up to date, working and reachable in the build.
- Everything marked «(required by the store)» in P1: digital unlocks, restore, credits, trials, subscriptions.
- No nudging people inside the app toward other purchase methods. Exceptions: US storefront, entitlements; physical
  goods use other payment.
- Native features, not a web wrapper; disclose first-launch downloads.
- Third-party primary login needs a private, minimal, non-tracking alternative.
- Privacy policy linked and easy to reach in the app.
- Consent for data; withdrawable; clear purpose strings; paid functions never depend on granting access.
- Never manipulate, trick or force consent; alternatives when people decline.
- Login only for account features; deletion in the app; revoke social credentials.
- SafariViewController visible; regulated fields by legal entities; name and email optional.
- No feature or reward gated on notifications, location or tracking; ATT for tracking; disclose third-party AI.
- Push not required for the app to work, marketing opt-in; Apple Pay recurring disclosures.

## Not certain: say so when a design depends on it

- Whether `SubscriptionStoreView` shows a restore button without `storeButton`: ask for it explicitly.
- Ask to Buy as a purchase state.
