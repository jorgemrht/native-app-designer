# Apple patterns, part 2: commerce, sharing, media, content, documents, system surfaces

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-11-30 by a second reader and corrected at the sources on 2026-12-01.
> Part 2 of 2. This file holds: in-app purchase, subscriptions and paywalls; ratings and reviews; sharing and
> collaboration; photos and camera; maps and location; Apple Pay; help and tips; creating and editing content, drafts,
> drag and drop; files and documents; charts; widgets, Live Activities and controls; full screen and multitasking;
> printing and the App Store Review Guidelines digest. Part 1, [apple-patterns.md](apple-patterns.md), holds launch,
> onboarding, accounts, privacy, notifications, navigation, lists, search, forms, settings, modality, confirmations,
> feedback, loading, empty states and errors, and explains the pattern shape.
> Machine at fetch: Xcode 27.3 (27B52), macOS 27.0.1. Every **Ask** line is [Inferred].

## Contents

- P1 In-app purchase, subscriptions and paywalls · P2 Ratings and reviews · P3 Sharing and collaboration
- P4 Photos and camera · P5 Maps and location · P6 Apple Pay · P7 Help and tips
- P8 Creating and editing content, drafts, drag and drop · P9 Files and documents · P10 Charts
- P11 Widgets, Live Activities and controls · P12 Full screen and multitasking · P13 Printing
- App Store Review Guidelines digest · Not found or unchecked

## Sources

| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| iap | HIG Apple In-App Purchase | https://developer.apple.com/design/human-interface-guidelines/apple-in-app-purchase | 2026-09-17 rebranded | 2026-11-30 |
| ratings | HIG Ratings and reviews | https://developer.apple.com/design/human-interface-guidelines/ratings-and-reviews | 2023-09-12 | 2026-11-30 |
| collab | HIG Collaboration and sharing | https://developer.apple.com/design/human-interface-guidelines/collaboration-and-sharing | 2023-12-05 | 2026-11-30 |
| maps | HIG Maps | https://developer.apple.com/design/human-interface-guidelines/maps | 2024-12-18 place cards | 2026-11-30 |
| applepay | HIG Apple Pay | https://developer.apple.com/design/human-interface-guidelines/apple-pay | 2026-06-08 | 2026-11-30 |
| help | HIG Offering help | https://developer.apple.com/design/human-interface-guidelines/offering-help | 2023-12-05 | 2026-11-30 |
| dnd | HIG Drag and drop | https://developer.apple.com/design/human-interface-guidelines/drag-and-drop | 2023-10-24 | 2026-12-01 |
| files | HIG File management | https://developer.apple.com/design/human-interface-guidelines/file-management | 2024-06-10 document launcher | 2026-11-30 |
| charting | HIG Charting data | https://developer.apple.com/design/human-interface-guidelines/charting-data | 2022-09-23 | 2026-11-30 |
| widgets | HIG Widgets | https://developer.apple.com/design/human-interface-guidelines/widgets | 2026-10-13 | 2026-11-30 |
| live | HIG Live Activities | https://developer.apple.com/design/human-interface-guidelines/live-activities | 2026-10-13 | 2026-11-30 |
| controls | HIG Controls | https://developer.apple.com/design/human-interface-guidelines/controls | 2024-06-10 new page | 2026-11-30 |
| fullscreen | HIG Going full screen | https://developer.apple.com/design/human-interface-guidelines/going-full-screen | 2025-06-09 | 2026-12-01 |
| multitasking | HIG Multitasking | https://developer.apple.com/design/human-interface-guidelines/multitasking | 2025-06-09 | 2026-12-01 |
| printing | HIG Printing | https://developer.apple.com/design/human-interface-guidelines/printing | no change log | 2026-12-01 |
| privacy, modality, undo, sheets, onboarding | see part 1 | — | — | 2026-11-30 |
| asrg | App Review Guidelines | https://developer.apple.com/app-store/review/guidelines/ | Last Updated 2026-10-16 | 2026-11-30 |
| api:substore | SubscriptionStoreView | https://developer.apple.com/documentation/storekit/subscriptionstoreview | i 17 / mac 14 | 2026-11-30 |
| api:product | ProductView | https://developer.apple.com/documentation/storekit/productview | i 17 / mac 14 | 2026-11-30 |
| api:store | StoreView | https://developer.apple.com/documentation/storekit/storeview | i 17 / mac 14 | 2026-11-30 |
| api:review | RequestReviewAction | https://developer.apple.com/documentation/storekit/requestreviewaction | i 16 / mac 13 | 2026-11-30 |
| api:share | ShareLink | https://developer.apple.com/documentation/swiftui/sharelink | i 16 / mac 13 | 2026-11-30 |
| api:photos | PhotosPicker | https://developer.apple.com/documentation/photosui/photospicker | i 16 / mac 13 | 2026-11-30 |
| api:tipkit | TipKit | https://developer.apple.com/documentation/tipkit | i 17 / mac 14 | 2026-11-30 |
| api:docgroup | DocumentGroup | https://developer.apple.com/documentation/swiftui/documentgroup | i 14 / mac 11 | 2026-11-30 |
| api:locbutton | LocationButton | https://developer.apple.com/documentation/corelocationui/locationbutton | i 15 / iPadOS 15 / Catalyst 15 / watchOS 8, no macOS | 2026-12-01 |
| api:draggable | draggable(_:) (overload for `Identifiable` items) | https://developer.apple.com/documentation/swiftui/view/draggable(_:) | i 27.3 / mac 27.3 | 2026-12-01 |
| api:fullscreen, api:undo | see part 1 | — | — | 2026-12-01 |

## P1. In-app purchase, subscriptions and paywalls

- **Use.** Digital goods and features through Apple In-App Purchase; physical goods and services through Apple Pay
  (P6) or other payment [Required · asrg 3.1.1, 3.1.3(e)] [Guideline · iap]. Let people try the app first: freemium,
  metered paywall or free trial; prompt at relevant moments (near the free limit) [Guideline · iap].
- **Build with.** `SubscriptionStoreView` (i 17, mac 14): names, descriptions, prices, purchase button; shows Terms and
  Privacy Policy buttons and a Close button by itself; custom marketing content, `containerBackground(for:
  .subscriptionStoreHeader)`, `subscriptionStoreControlStyle` (e.g. picker), `subscriptionStoreControlIcon`,
  `storeButton(_:for:)`, `subscriptionStoreSignInAction`, `subscriptionStorePolicyDestination` [API · api:substore].
  `ProductView` (styles compact, regular, large) and `StoreView` (grid of products; restore with
  `storeButton(.visible, for: .restorePurchases)`) [API · api:product, api:store]. `offerCodeRedemption`,
  `AppStore.showManageSubscriptions`, `beginRefundRequest`, `AppStore.canMakePayments` [Guideline · iap].
- **Rules.**
  - Unlocking features or content requires IAP; no licence keys, QR codes or crypto to unlock; restore mechanism for
    restorable items; purchased credits never expire; loot-box odds disclosed before purchase [Required · asrg 3.1.1].
  - Non-subscription free trial: a Non-Consumable at price tier 0 named "XX-day Trial"; before it starts, state its
    length, what is lost at the end and the later charges [Required · asrg 3.1.1].
  - Subscriptions: at least seven days, ongoing value, on all the person's devices; no extra tasks to get what was
    paid for; no bait-and-switch [Required · asrg 3.1.2(a)]; no accidental double subscriptions [Required · asrg
    3.1.2(b)]; before subscribing, say clearly what the price buys [Required · asrg 3.1.2(c)].
  - Outside the US storefront, no in-app call to action toward other purchase methods, except entitled links
    [Required · asrg 3.1.3, 3.1.1(a)].
  - Sign-up screen holds: subscription name, duration and what each period gives; the localized billing amount; a way
    for existing subscribers to sign in or restore; Terms of Service and Privacy Policy links [Guideline · iap].
  - Introductory price: show it, its duration and the standard price after; free trial: say a payment starts
    automatically at its end [Guideline · iap].
  - Show the total billing price of every item; hide or explain the store when payments are impossible (parental
    restrictions); never modify or imitate the system confirmation sheet; don't push a subscription on a subscriber;
    offer sign-in if it is also sold elsewhere; a sign-up entry in settings [Guideline · iap].
  - Manage: summary with renewal date near Manage Subscription; cancellation always easy to find; retention offers
    allowed; a refund item titled "Refund" or "Request a Refund", reachable without scrolling; no comment on Apple's
    refund policy [Guideline · iap].
- **States.** Products loading; store unavailable (cannot make payments); browsing; purchase sheet; pending
  (Ask to Buy) [Unchecked: not on the pages fetched]; purchased; cancelled by the person; failed; restored; subscribed (upgrade / downgrade
  shown); offer code redeemed; refund requested.
- **iPad and Mac.** Same rules on iOS, iPadOS, macOS (no additional considerations) [Guideline · iap]; the StoreKit
  views run on both [API · api:substore]. Mac App Store apps may host plug-ins unlocked outside the store
  [Required · asrg 3.1.1].
- **Mistakes.** A paywall without restore or sign-in (sign-up screen rule); "only $2.49/month" leading an annual plan
  with the billed total hidden (show the billing amount); a trial without saying it converts; a custom purchase
  confirmation; cancel hidden deep in settings.
- **Ask.** Digital or physical? Which plans, durations and the lead one? Trial, metered or freemium? Where do restore,
  redeem and manage live? Is the subscription also sold on the web (sign-in path)?

## P2. Ratings and reviews

- **Use.** The system rating prompt, requested after demonstrated engagement at a natural pause. [Guideline · ratings]
- **Build with.** `RequestReviewAction` via the `requestReview` environment value (i 16, mac 13) [API · api:review].
- **Rules.** Not on first launch, not in onboarding, not mid-task; a week or two at least between requests
  [Guideline · ratings]. The system shows the prompt at most three times per 365 days per app; it may show nothing, so
  never call it from a button [API · api:review]. Custom review prompts are disallowed [Required · asrg 5.6.1]. A
  persistent "write a review" link (`action=write-review`) may live in settings [API · api:review].
- **States.** Not eligible; requested (shown or not); rated.
- **iPad and Mac.** The prompt exists on iOS, iPadOS and macOS [Guideline · ratings].
- **Mistakes.** "Enjoying the app? Yes / No" before the system prompt; a Rate Us button calling the API.
- **Ask.** Which moment of success earns the request?

## P3. Sharing and collaboration

- **Use.** A Share button in a toolbar that opens the system share sheet (sharing popover on iPad and Mac); after
  collaboration starts, the system Collaboration button beside it. [Guideline · collab]
- **Build with.** `ShareLink` (i 16, mac 13): system-standard label by default, any `Transferable` item, a
  `SharePreview` (optional for URLs and plain strings), subject and message [API · api:share]. CloudKit sharing or
  iCloud Drive; custom collaboration needs universal links; SharedWithYou for Messages highlights [Guideline · collab].
- **Rules.** Customize share options only for the sharing types supported; write short permission summaries ("Only
  invited people can edit"); few, grouped custom options; custom items in the collaboration popover only if essential;
  "Manage Shared File" may be retitled [Guideline · collab]. Prefer the share sheet over full access to protected data
  [Required · asrg 5.1.1(iii)].
- **States.** Nothing to share (hidden or disabled) [Inferred]; share sheet open; shared; collaboration active;
  participant joined or left; permissions changed.
- **iPad and Mac.** iPadOS 16 and macOS 13 use a sharing popover with the same functions [Guideline · collab].
- **Mistakes.** A custom grid of share targets instead of the system sheet; Share hidden in an overflow menu when
  sharing is central.
- **Ask.** What is shared (link, file, text), with which preview? Is it a copy or a live collaboration?

## P4. Photos and camera

- **Use.** The system photo picker to choose existing photos and videos; a full-screen modal for capturing.
  [API · api:photos] [Guideline · modality]
- **Build with.** `PhotosPicker` (i 16, mac 13, watchOS 9): single or multiple selection, filters (`PHPickerFilter`,
  e.g. images without screenshots), selection limits; items load asynchronously and may fail (iCloud offline)
  [API · api:photos]. Camera on a locked device: a control that opens a `LockedCameraCapture` experience (iOS 18)
  [Guideline · controls].
- **Rules.** Prefer the out-of-process picker to full Photos access [Required · asrg 5.1.1(iii)]. If full access is
  requested, the system alert offers Select Photos, Allow Access to All Photos, Don't Allow [Guideline · privacy]. Full
  screen suits photos, video and camera views [Guideline · modality]. Don't require unrelated access (no microphone to
  post photos) [Required · asrg 5.1.1(iv)].
- **States.** Picker open; nothing picked; picked; loading item; load failed; limited library; capture; captured and
  reviewed.
- **iPad and Mac.** `PhotosPicker` on macOS 13 [API · api:photos]. visionOS has no usable back camera; offer import
  instead [Guideline · privacy].
- **Mistakes.** Asking for the whole library to attach one photo; a custom gallery grid of the person's photos.
- **Ask.** Is picking enough, or is in-app capture needed, and why? How many items at once?

## P5. Maps and location

- **Use.** An interactive MapKit map; location asked when the feature needs it, or the location button for one-time
  sharing. [Guideline · maps, privacy]
- **Build with.** MapKit for SwiftUI (`Map`, annotations, overlays, `mapItemDetailSelectionAccessory`,
  `mapFeatureSelectionAccessory`, `mapItemDetailSheet`) [Guideline · maps]; `LocationButton` (P5 of part 1).
- **Rules.** Interactive (zoom, pan); emphasis style default or muted (busy custom content); search and category
  filters for many places; distinct selection styling; cluster overlapping pins; Apple logo and legal link visible
  (about 7 pt padding at the sides, 10 pt above and below; 10 pt above the lowest resting position of a bottom card;
  not shown under 200 × 100 px) [Guideline · maps]. Annotations may take the app's tint and a 2–3 character string or
  image; overlays above roads or above labels; contrast for custom controls [Guideline · maps]. Place cards: styles
  automatic, callout (full or compact), caption, sheet; keep the place visible; a place card outside a map must include
  a map [Guideline · maps]. Location only when relevant, purpose explained, consent first [Required · asrg 5.1.5]; an
  alternative (typed address) when declined [Required · asrg 5.1.1(iv)].
- **States.** No permission; one-time; while using; denied (manual entry); locating; results; selected place; no
  results; offline map.
- **iPad and Mac.** Full callout place cards show as a popover on iPadOS and macOS, a sheet on iOS; set a minimum width
  for small windows [Guideline · maps]. No `LocationButton` on macOS [API · api:locbutton].
- **Mistakes.** A static map image where people expect to pan; a bottom card that hides the legal link; imitating the
  Apple Maps look for an indoor map (make it the app's own).
- **Ask.** Does the feature work once, while in use, or in the background? Does approximate location suffice? What if
  people decline?

## P6. Apple Pay

- **Use.** Physical goods, services, donations and recurring payments for them; never digital goods (P1).
  [Guideline · applepay]
- **Build with.** PassKit payment button and sheet (`PKPaymentButtonType`, `PKPaymentButtonStyle`, `automatic` style;
  SwiftUI `PayWithApplePayButton` [Unchecked]); Apple Pay mark artwork [Guideline · applepay].
- **Rules.**
  - Offer it wherever the device supports it, as the primary (not necessarily sole) option when a card is available;
    not a separate step; never hide or disable the button (explain missing size or colour after the tap)
    [Guideline · applepay].
  - Buttons only from Apple's API; types Buy, Pay, Check Out, Continue, Book, Donate, Subscribe, Reload, Add Money,
    Top Up, Order, Rent, Support, Contribute, Tip, plain Apple Pay, Set Up Apple Pay; styles black, white, white with
    outline; no smaller than other payment buttons; right of or above Add to Cart; corner radius may match; minimum
    100 × 30 pt (plain) or 140 × 30 pt (titled), margins 1/10 of height [Guideline · applepay].
  - No account required before buying (offer it on the confirmation page); collect options before the sheet; coupons
    in the sheet; business name after "Pay"; line items for charges, not products; disclose pending amounts; the sheet
    shows progress; specific errors up to 128 characters; confirmation page after [Guideline · applepay].
  - Recurring: frequency, trial, and billing start as line items [Guideline · applepay]; disclose term, renewal until
    cancelled, what each period gives, charges and how to cancel [Required · asrg 4.9].
- **States.** Not supported (hidden); not set up (Set Up button); sheet; error in a field; authorized; failed;
  cancelled or timed out; confirmed.
- **iPad and Mac.** Same rules on iOS, iPadOS, macOS, visionOS, watchOS and the web [Guideline · applepay].
- **Mistakes.** A custom "Apple Pay" button; the mark used as a button; Apple Pay as a smaller second-step option; an
  extra spinner over the payment sheet.
- **Ask.** What is sold and through which payment provider? Express checkout from the product page? Recurring?

## P7. Help and tips

- **Use.** Help tied to the current task, easy to dismiss; tips for simple, non-obvious features; a tutorial only for
  complex tasks. [Guideline · help]
- **Build with.** TipKit (i 17, mac 14): `Tip`, `TipView` (inline), `popoverTip`, `TipGroup`, rules, events, parameters,
  `displayFrequency`; don't use tips to guide people through the app or to advertise [API · api:tipkit]. Mac and
  visionOS tooltips: `help(_:)` [Guideline · help].
- **Rules.** Popover tip to keep content flowing, inline (annotation or hint) to keep surroundings visible; more than
  three actions is too complex for a tip; one or two sentences, action-oriented, no promotion; eligibility rules and a
  cadence (e.g. once every 24 hours); a filled symbol, not repeated if the tip points at it; a button to settings or
  more information when useful; don't explain standard components; wording fits the device (tap vs click)
  [Guideline · help].
- **States.** Not eligible; shown; dismissed; acted on; invalidated.
- **iPad and Mac.** Tooltips on Mac (including iPhone and iPad apps there): describe only that control, start with a
  verb, don't repeat its name, 60–75 characters at most, sentence case [Guideline · help]. Mac apps have a Help menu
  (see apple-structures-mac.md).
- **Mistakes.** A five-step coach-mark tour on first launch; a tip promoting a subscription.
- **Ask.** Which features would people not find on their own, and when are they ready for each tip?

## P8. Creating and editing content, drafts, drag and drop

- **Use.** Edit in place or in a full-screen modal for complex editing; save automatically; undo instead of
  confirmations. [Guideline · modality, files, undo]
- **Build with.** `UndoManager` [API · api:undo]; `fullScreenCover` for complex editing on iOS [API · api:fullscreen];
  `DocumentGroup` for document files (P9); drag and drop through UIKit's and AppKit's drag-and-drop APIs, with
  `accessibilityDragSourceDescriptors` / `accessibilityDropPointDescriptors` for assistive use [Guideline · dnd];
  SwiftUI `draggable(_:)` (the overload read is iOS and macOS 27.3) [API · api:draggable].
- **Rules.** Avoid explicit saves: save periodically, on close and on app switch; work is preserved unless cancelled
  or deleted [Guideline · files]. Closing an editor that would lose content asks first, with a save option
  [Guideline · modality]. Drag and drop: support it widely; offer menu alternatives; same container moves, another
  copies, between apps always copies; multi-item drags; undo or confirm irreversible drops; drag image after about
  3 points of movement; show valid targets only while over them; animate failed drops back; keep the dropped content
  selected [Guideline · dnd]. Accept paste and drop in fields [Guideline · entering-data].
- **States.** New; editing; autosaved; unsaved (autosave off, Mac); discard confirmation; undo / redo; dragging; drop
  accepted / refused; transferring.
- **iPad and Mac.** iPad: add items to a drag in progress; spring-loaded controls [Guideline · dnd]. Mac: drag to the
  Finder as a file or clipping; drag from inactive windows; count badge; pointer changes; with autosave off, a dot on the
  close button and a save dialog on close; "Edited" in the title removed after saving [Guideline · dnd, files].
- **Mistakes.** A Save button as the only way to keep work; a drag with no destination feedback; drag as the only way
  to move something.
- **Ask.** Autosave or explicit save? Does a draft survive the app closing? What can be dragged in and out?

## P9. Files and documents

- **Use.** A document-based app when people create, open and manage files; the system browsers (Files, Finder, open
  and save panels) over custom ones. [Guideline · files, searching]
- **Build with.** `DocumentGroup` (i 14, mac 11): document browser and multiwindow on iOS, document menus and multiple
  documents on macOS; viewer-only groups; newer initializers `init(allowCreating:editor:makeDocument:)` and
  `init(viewer:makeReadableDocument:)` beside `FileDocument` / `ReferenceFileDocument` [API · api:docgroup];
  `DocumentGroupLaunchScene` for the iOS 18 document launcher; Quick Look; file provider extension [Guideline · files].
- **Rules.** New and Open in menus and shortcuts plus an Add (+) button; a custom browser still shows the whole file
  system; hide extensions by default; Quick Look to preview files the app can't open. Document launcher: title card with
  two app buttons (primary creates), plain background distinct from accessories, accessories that leave name and
  buttons visible, gentle animation [Guideline · files].
- **States.** No documents; browsing; opening; open; saving; conflict [Inferred]; read-only; file missing.
- **iPad and Mac.** iPad: commands in the Command-key shortcut overlay [Guideline · files]. Mac: default file browser
  unless there is strong reason; open panel button may be retitled (Insert); save panel for name, format and place,
  "Untitled" by default; accessory view in Save; Finder Sync for sync status [Guideline · files].
- **Mistakes.** A private file list that hides the system's folders; asking people to press Save.
- **Ask.** Is the content a document people own as a file, or app data? Which formats? Is iCloud sync expected?

## P10. Charts

- **Use.** A chart only to highlight something about the data (trend, state, comparison); otherwise a list or table.
  [Guideline · charting]
- **Build with.** Swift Charts (component rules in apple-components-controls.md) [Guideline · charting].
- **Rules.** Simple, details on demand; accessible labels and elements for every chart; common chart types; teach any
  novel chart; titles, summaries and annotations; size matched to function; consistent across charts; same type and
  colours when several charts show one dataset [Guideline · charting].
- **States.** Loading; empty; one point; normal; selected point; error.
- **iPad and Mac.** No additional considerations [Guideline · charting].
- **Mistakes.** A dashboard of charts that answer no question; colour as the only key.
- **Ask.** Which decision does each chart support? What is the headline sentence above it?

## P11. Widgets, Live Activities and controls (exists; when to consider it)

- **Widgets** — glanceable, timely content and a few actions from the app on the Home Screen, Lock Screen, Mac desktop
  and Notification Center. Consider one when the app has information worth seeing without opening it. One size done
  well beats all sizes; deep link to the right place; text 11 pt or larger; standard margin 16 pt (11 pt tight); update
  animations up to two seconds; realistic gallery preview and placeholder [Guideline · widgets].
- **Live Activities** — track a task or event with a start and an end, up to eight hours (delivery, match, ride), on
  the Lock Screen, Dynamic Island and StandBy, the Mac menu bar (via iPhone Mirroring), Apple Watch and CarPlay. No ads
  or promotions; nothing sensitive; at most one interactive element preferred; end it at once, it stays on the Lock
  Screen up to four hours (15–30 minutes is usually enough); start it when people expect it and let them turn it off
  in the app [Guideline · live].
- **Controls** — a button or toggle in Control Center, on the Lock Screen or the Action button (iOS, iPadOS, macOS).
  Consider one for an action worth doing without opening the app; symbol for each state; brand tint; hide sensitive
  values when locked; require authentication for security actions [Guideline · controls].
- **Ask.** Is there anything worth glancing at, tracking live for hours, or toggling without opening the app?

## P12. Full screen and multitasking

- **Use.** Full screen for games, media and focused tasks on iPhone, iPad and Mac; every app works with multitasking.
  [Guideline · fullscreen, multitasking]
- **Build with.** iOS: `fullScreenCover` [API · api:fullscreen]; `preferredScreenEdgesDeferringSystemGestures` to
  defer the home gesture. Mac: the system full screen (`NSWindow.toggleFullScreen(_:)`), `hideDock` in games. iPad
  windows: UIKit's multitasking guide. [Guideline · fullscreen, multitasking]
- **Rules.** Adjust the layout, never resize the window programmatically; keep essential controls reachable; hide bars
  while content is the focus and bring them back with a tap or swipe; pause and resume on leaving; people choose when
  to exit; except in games, the Dock stays reachable [Guideline · fullscreen]. Pause what needs attention, finish
  started tasks in the background, notify only for important completions [Guideline · multitasking].
- **States.** Windowed; full screen; bars hidden; bars restored; paused after switching away; resumed; task finishing
  in the background; audio interrupted. [Guideline · fullscreen, multitasking]
- **iPad and Mac.** iPad: full-screen or windowed apps (resizable, tiled); apps are not told the configuration, so the
  layout must adapt to any size [Guideline · multitasking]. Mac: the system full-screen mode (respects the camera
  housing), Enter Full Screen button, View menu item and Control-Command-F; no custom window-mode menu
  [Guideline · fullscreen]. iPhone: deferring the home gesture to two swipes only if accidental exits happen
  [Guideline · fullscreen].
- **Mistakes.** Resizing the window in code; leaving full screen by itself when a game or film ends; hidden controls
  with no gesture to restore them; a custom window-mode menu on Mac; a notification for a routine completion.
- **Ask.** Which views earn full screen? What must stay visible there?

## P13. Printing

- **Use.** System print UI when there is something to print (iOS, iPadOS, macOS, visionOS). [Guideline · printing]
- **Build with.** `UIPrintInteractionController` (UIKit) and `NSDocument` printing (AppKit), the page's developer
  links [Guideline · printing]; a SwiftUI print API [Unchecked: the page names none].
- **Rules.** iOS / iPadOS: a toolbar button opening an action sheet that includes Print; remove Print when nothing can
  be printed or no printer exists; system view for ranges, copies, two-sided [Guideline · printing].
- **States.** Nothing to print (Print removed or dimmed); no printer; print options shown; printing; done; failed.
  [Inferred]
- **iPad and Mac.** Mac: Print in the File menu (dimmed when impossible); an optional toolbar button; an app-named
  custom category in the print panel; page setup only for document settings; "Advanced Options" behind disclosure;
  previews of settings; keep settings with the document [Guideline · printing].
- **Mistakes.** Print offered when nothing can be printed; custom range or copies controls instead of the system view;
  a Mac page setup that repeats system options such as orientation or reverse order. [Guideline · printing]
- **Ask.** What is printable, and does it need options the system lacks?

## App Store Review Guidelines digest (Last Updated 2026-10-16)

| Section | Short quote (≤15 words) | What it means for a design |
|---|---|---|
| 2.1(a) | "include demo account info (and turn on your back-end service!)" | Review needs a working demo login or approved demo mode. |
| 2.1(b) | "make sure they are complete, up-to-date, visible to the reviewer and functional" | Every IAP must be reachable in the build. |
| 3.1.1 | "you must use in-app purchase" | Digital unlocks via IAP; restore; non-expiring credits; trial naming rules. |
| 3.1.2 | "the subscription period must last at least seven days" | Ongoing value, all devices, no tasks to unlock, no bait-and-switch; 3.1.2(c) say what the price buys. |
| 3.1.3 | "cannot, within the app, encourage users to use a purchasing method other than" IAP | Exceptions: US storefront, entitlements; 3.1.3(e) physical goods use other payment. |
| 4.2 | "elevate it beyond a repackaged website" | Native features, not a web wrapper; 4.2.3 disclose first-launch downloads. |
| 4.8 | "must also offer as an equivalent option another login service" | Third-party primary login needs a private, minimal, non-tracking alternative. |
| 5.1.1(i) | "a link to their privacy policy" … "within the app in an easily accessible manner" | Privacy policy reachable in the app. |
| 5.1.1(ii) | "Paid functionality must not be dependent on or require a user to grant access" | Consent for data; withdrawable; clear purpose strings. |
| 5.1.1(iii) | "use the out-of-process picker or a share sheet" | Pickers over full access to Photos or Contacts. |
| 5.1.1(iv) | "not attempt to manipulate, trick, or force people to consent" | Alternatives when people decline. |
| 5.1.1(v) | "you must also offer account deletion within the app" | Login only for account features; deletion in the app; revoke social credentials. |
| 5.1.1(vi)–(x) | (x) "the request is optional for the user" | (vii) SafariViewController visible; (ix) regulated fields by legal entities; (x) name and email optional. |
| 5.1.2(i) | "may not require users to enable system functionalities" | No feature or reward gated on notifications, location or tracking; ATT for tracking; disclose third-party AI. |
| 5.1.5 | "only when it is directly relevant to the features and services" | Location with consent and explained purpose. |
| 5.6.1 | "we will disallow custom review prompts" | Only the system rating prompt. |
| 4.5.4, 4.9 | 4.5.4 "must not be required for the app to function" | Push not required, marketing opt-in; Apple Pay recurring disclosures. |

## Not found or unchecked

- [Unchecked] The SwiftUI Apple Pay button name (`PayWithApplePayButton`) and its availability: not fetched; the HIG
  cites PassKit's `PKPaymentButtonType` and `PKPaymentButtonStyle`.
- [Unchecked] Whether `SubscriptionStoreView` shows a restore button without `storeButton`: its page names the Close,
  Terms and Privacy buttons as automatic, and restore only on `StoreView` via `storeButton`.
- [Unchecked] The availability of `DocumentGroup`'s newer initializers (the page lists them without versions) and
  `DocumentGroupLaunchScene`'s availability beyond the HIG's "iOS 18 and iPadOS 18".
- [Unchecked] Ask to Buy as a purchase state: not on the pages fetched.
- Not fetched this round (pointers only): MapKit for SwiftUI symbol pages, Swift Charts, `offerCodeRedemption`,
  `AppStore.showManageSubscriptions` pages (named by the HIG, not opened).
