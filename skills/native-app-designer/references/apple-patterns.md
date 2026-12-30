# Apple patterns, part 1: entry, accounts, privacy, navigation, data, feedback

> How each part of an app behaves on iPhone, iPad and Mac, for iOS, iPadOS and macOS 27.
> Part 1 of 2: launch, onboarding, accounts, account deletion, permissions and privacy, notifications, navigation,
> list and detail, search, forms, settings, modality, confirmations and undo, feedback and haptics, loading, empty
> states, errors. Part 2, [apple-patterns-2.md](apple-patterns-2.md): purchases, ratings, sharing, photos, maps, Apple
> Pay, help, editing, files, charts, widgets / Live Activities / controls, full screen, printing and the App Store's
> rules. [apple-technologies.md](apple-technologies.md): CarPlay, games, AR, home, health, Wallet, NFC, Pencil and others. Component detail stays in apple-structures.md,
> apple-components-presentation.md, apple-components-controls.md; writing in apple-accessibility-writing.md.
> Availability is written as "i" (iOS and iPadOS), "mac" (macOS) and the first version that has it. «(required by the
> store)» marks what App Review rejects; «(not certain)» marks what Apple leaves open.

## Contents

- How to read a pattern · P1 Launching · P2 Onboarding · P3 Signing in and up · P4 Account deletion
- P5 Permissions and privacy · P6 Notifications · P7 Main navigation · P8 List and detail · P9 Searching
- P10 Entering data · P11 Settings · P12 Modality and sheets · P13 Confirmations and undo · P14 Feedback
- P15 Loading · P16 Empty states · P17 Errors and offline · Not certain: say so when a design depends on it

## How to read a pattern

**Use** the native form and when · **Build with** API and system services · **Rules** · **States** · **iPad and Mac** ·
**Mistakes** (each points at a rule above it) · **Ask**.

## P1. Launching and the launch screen

- **Use.** A launch screen on iOS, iPadOS and tvOS (macOS and watchOS need none), nearly identical to the first screen,
  replaced as soon as the app is ready. A splash screen, if wanted, belongs at the start of onboarding, or right after
  launching in an app without it, only as long as it takes to read at a glance; never in the launch screen.
- **Build with.** The launch screen set up in Xcode (`UILaunchScreen`): system bars or one colour, no view of your own;
  state restoration so the app reopens where people left it.
- **Rules.** Launch instantly: the first screen is there in about 400 ms, with placeholders where data is still coming,
  and can already be used; restore the previous state, down to scroll position and window placement. Launch screen: no
  text (it is never localized), no logos or branding unless fixed in the first screen, match orientation and appearance;
  a first screen that starts as a solid colour gets a launch screen of that colour only. An app that must download
  resources on first launch discloses the size and asks first (required by the store). No alert at launch: show cached
  or placeholder data and a quiet label.
- **States.** Cold launch; restored state; first launch; first launch offline; download needed before use.
- **iPad and Mac.** iPad: launch in the device's current orientation; a landscape-only UI works in both landscape
  directions. Mac: no launch screen; restore windows in the same state and place.
- **Mistakes.** A logo or tagline on the launch screen (no branding, no text); a splash shown on every launch; an
  alert or permission prompt at launch.
- **Ask.** What is the first screen, so the launch screen can copy it? Does anything need downloading before the first
  use, and how big is it?

## P2. Onboarding

- **Use.** Only when the app cannot be learnt by using it: fast, fun, optional, after launch. Prefer context-specific
  tips (TipKit, part 2 P7) to one up-front flow.
- **Build with.** Ordinary screens in the app's structure; `TipView` / `popoverTip` for in-context teaching.
- **Rules.** Teach by doing; keep a required flow brief; make a tutorial optional, never re-shown after a skip, and
  findable later (help, account or settings); teach the app, not the device; postpone non-essential setup with good
  defaults; no licence text in onboarding (the App Store shows it; a study's informed consent is the exception); no
  large download blocking it. Ask for a permission here only if the app cannot work without it; otherwise when the
  feature is first used. Let people experience the app before asking for a rating or a purchase. A subscription app may
  show its value and a clear summary of terms during onboarding.
- **States.** First run; skipped; completed; reopened from help or settings; interrupted and resumed.
- **iPad and Mac.** The same.
- **Mistakes.** A carousel of feature slides before any use (prefer tips, teach by doing); a permission wall on the
  first screen for a feature people have not reached; a rating prompt in onboarding.
- **Ask.** Can people learn this by using it? What must happen before the app works (account, permission, content)?
  Where does the tutorial live after a skip?

## P3. Signing in, signing up, and using the app without an account

- **Use.** No account unless the core needs one; browse first, sign in at the moment of value (for commerce, after the
  purchase, on the confirmation page). If an account is required: Sign in with Apple, or a passkey when Sign in with
  Apple is not offered; passwords only with two-factor and AutoFill.
- **Where.** A sheet that can be closed when it is asked for at a feature; the first screen, with no way out, only when
  nothing works without an account.
- **Build with.** `SignInWithAppleButton` (i 14, mac 11) — labels Sign in / Sign up / Continue with Apple; styles white,
  white outline, black. Passkeys: `ASAuthorizationController` with a platform public-key credential request; sign-up
  through `ASAuthorizationAccountCreationProvider` (26); needs an associated domain with `webcredentials`; the system
  sheet lists the device's credentials and can include passwords and Sign in with Apple in one request;
  AutoFill-assisted requests on a field typed `username`. Password AutoFill: associated domains plus content types
  `username`, `password`, `newPassword`, `oneTimeCode` on the fields; Face ID / Touch ID guards the stored credentials.
  Re-authentication: LocalAuthentication (`LAContext`, `LARight`, SwiftUI `LocalAuthenticationView`).
- **Rules.**
  - Explain why an account is needed and its benefits, above the choices, in the sign-in view; delay sign-in as long as
    possible.
  - Optional data is asked for later, where it brings something, and refusing locks nothing. An app that keeps people
    signed in to sensitive content may ask for Face ID or Touch ID on opening.
  - Name the method ("Sign In with Face ID", not "Sign In"); mention only methods the device has; no in-app setting to
    opt into biometrics; never call app authentication a "passcode".
  - Sign in with Apple: no password asked; no personal email asked when a relay address was shared; say whether extra
    data is required or optional; welcome people straight after, with the name and the address or relay received; show
    "Using Sign in with Apple" in account settings; offer linking to an existing account.
  - **Sign in with Apple button**: no smaller than other sign-in buttons, visible without scrolling; minimum 140 × 30
    pt, margin 1/10 of its height; corner radius may match the app's buttons. Style by ground: black on white or light;
    white on dark; white with outline only on a light ground where plain white wouldn't stand out, never on dark or
    saturated colour.
  - Drawn by hand (App Review looks at it): one of the three titles, black or white only, title at 43% of the height (19
    pt in 44, 24 in 56), at least 8% of the width free after it, Apple's logo file as tall as the button, never cropped
    or redrawn. Logo alone: Apple's logo-only artwork in a 1:1 button, square, rounded or round; never the bare logo as
    a button.
  - **Several providers**: titled buttons stacked, same width, height and radius, never squeezed side by side; or one
    row of equal logo-only buttons. 50 pt high, 44 at least, like the screen's other large buttons [This skill's rule].
  - Password requirements go in a native grouped `Section` footer, not in floating web-style pills.
  - Primary login through a third-party or social service: also offer an equivalent service that limits data to name
    and email, lets the email stay private and does not track for ads; exemptions include the company's own account
    system, education or enterprise accounts, government ID, and clients of a specific third-party service
    (required by the store). Sign in with Apple is taken to qualify, though 4.8 does not name it (not certain).
  - No login without significant account features; no personal data required unless core or legal; offer access
    without a social login unless the app is about that network (required by the store). Asking for name and email
    is allowed only if optional and nothing depends on it (required by the store).
  - **Passkey sign-up**: the system's sheet comes first, filled in with an email or phone and, only if needed, the name;
    no password. Draw your own form too, for when it is closed or the device cannot create a passkey. It warns whoever
    already has an account through Sign in with Apple. Credentials the device already holds are offered on opening the
    app.
  - After signing in with a password, the system can add a passkey by itself, with only a notification: no screen
    promoting it, and the password still works.
  - Codes: a button that opens the system's password manager to set them up, better than SMS; six digits (eight
    possible) that change every 30 seconds, in one field.
  - Give App Review a demo account or an approved demo mode (required by the store).
  - Never prefill a password field; avoid custom authentication schemes.
  - **Bottom thumb-zone CTA placement:** On auth, password-recovery, and short single-step screens, anchor the primary
    CTA (`Continue`, `Send Reset Link`, `Create Account`) and the secondary account-switch link at the **bottom thumb
    zone** (`.safeAreaInset(edge: .bottom)`, rising cleanly above the keyboard) — never leave the primary button
    floating in the upper third above a blank half-screen. Keep *Sign Out* in Profile/Settings (never mid-screen beside
    a primary CTA on Home).
- **States.** Signed out browsing; credential sheet shown; sheet dismissed; no credential on device (an error: offer
  registration); wrong password; two-factor code; biometrics unavailable or not enrolled; signed in;
  extra required data pending; account linked.
- **iPad and Mac.** The same rules on iOS, iPadOS, macOS; Sign in with Apple
  minimum size holds on iOS, macOS and the web. Mac: don't assume who is signed in (fast user
  switching).
- **Mistakes.** A sign-in wall before any value (delay sign-in); a Sign in with Apple button smaller than
  Google's; asking for a password or real email after Sign in with Apple; a Face ID toggle in app settings; a custom
  PIN screen instead of system authentication.
- **Ask.** What works without an account, and which action first needs one? Which methods will the backend accept, and
  is there a website sharing the accounts (associated domain)? Which extra data is legally required? What needs
  re-authentication?

## P4. Account management and deletion

- **Use.** An account area in settings with the sign-in method, the list of passkeys (add one, revoke one), subscription
  summary and a clearly reachable delete-account action.
- **Build with.** Ordinary screens; Sign in with Apple token revocation on deletion (REST API "Revoke tokens");
  `AppStore.showManageSubscriptions` for subscriptions (part 2 P1).
- **Rules.** Accounts created in the app can be deleted in the app (required by the store); delete, not just
  deactivate. If deletion cannot happen in the app, a direct, easy-to-find link to the web page
  that does it (not buried in the privacy policy). Same length and difficulty in the app and on
  the web; optional scheduled deletion alongside immediate deletion; say when it completes and notify when done;
  explain that Apple keeps billing a subscription until it is cancelled, and how to cancel or ask for a refund, even if
  the subscription was not bought in the app; describe what the law obliges you to keep. Revoke
  social-network credentials from inside the app (required by the store). Privacy policy linked in the app, saying
  how to revoke consent and request deletion (required by the store).
- **States.** Confirm deletion; re-authenticate; scheduled (with date); in progress; done and signed out;
  failed; legal retention explained.
- **iPad and Mac.** The same.
- **Mistakes.** "Deactivate" as the only option; deletion only by email or support ticket; a web flow longer than the
  app's; silence about the running subscription.
- **Ask.** What is deleted, what must legally be kept, and for how long? Immediate, scheduled, or both? Where does the
  web deletion page live?

## P5. Permission requests and privacy

- **Use.** The system's permission alert, asked when people first use the feature; a system picker or button that needs
  no full access wherever one exists. (required by the store)
- **Build with.** Purpose strings in Info.plist (shown in the alert between the app name and the buttons).
  Out-of-process pickers: `PhotosPicker` (part 2 P4), the share sheet (required by the store). `ContactAccessButton` (i
  18, Catalyst 18; no macOS): grows a limited contacts grant from the app's own search field; hidden when access is
  full, prompts when denied; `contactAccessPicker` for a picker without search. `LocationButton` (i 15, Catalyst 15,
  watchOS 8; no macOS): one-time authorization like Allow Once, first tap confirms, later taps do not. Tracking:
  `ATTrackingManager` `requestTrackingAuthorization` with `NSUserTrackingUsageDescription` (i 14, mac 11).
- **Rules.**
  - Ask only for what a feature needs, only when it clearly needs it; not at launch unless the app cannot work without
    it (a navigation app and location).
  - Purpose string: brief, complete, specific sentence, sentence case, active voice, ending in a period; it must
    describe the use clearly and completely (required by the store). Good: "The app records during the night to detect
    snoring sounds." Bad: "Turn on microphone access."
  - The system alert, to place in the flow: title, your purpose string, buttons. Location adds a small map with Precise
    and stacks Allow Once, Allow While Using App, Don't Allow; contacts puts Don't Allow and Allow side by side.
  - Do on the device what can be done there. Motion data too needs a reason and a benefit people notice.
  - Pre-alert screen (optional): one button only, titled like "Continue" or "Next", never "Allow"; no Close, Cancel
    or other exit, unless a legal consent requires it.
  - Tracking: the system alert before any tracking data; no incentive, no imitation of the alert, no image of it, no
    arrows or annotations pointing at it — rejection; explicit permission through ATT
    (required by the store). A legally required consent screen before or after the ATT alert is allowed.
  - Never manipulate, trick or force consent; offer an alternative when refused (type an address if location is
    declined) (required by the store). Paid functionality never depends on granting data access
    (required by the store). No feature, content or reward may require enabling notifications, location or
    tracking (required by the store). Location only when relevant, with its purpose explained (required by the store).
  - Location button: may change title (system set, e.g. "Current Location", "Share My Current Location"), filled or
    outlined glyph, background and foreground colour, corner radius; nothing else; text must fit at all accessibility
    sizes and languages; a button the system finds illegible stops granting location.
  - Disclose sharing with third parties, including third-party AI, and get explicit permission (required by the store).
- **States.** Not asked; pre-alert shown; system alert; granted; Allow Once / one-time; limited (photos, contacts);
  approximate location (Precise off); denied; changed later in Settings.
- **iPad and Mac.** iPad as iPhone. Mac: no `LocationButton`, no `ContactAccessButton`; sandboxing is required on the
  Mac App Store; sign outside it with Developer ID.
- **Mistakes.** Asking for photos, contacts or location at launch; a pre-alert with "Allow" and "Not now"; "Microphone
  access is needed for a better experience" (vague, passive); a dead end after denial; a reward for allowing tracking.
- **Ask.** Which action triggers each permission? Can a picker or button replace it? What works when it is refused, and
  what does the screen say then? Is any data tracked or shared with third parties (or third-party AI)?

## P6. Notifications

- **Use.** Ask in context, after people see why (a reminder app: after the first task is scheduled), or use
  provisional authorization to send quiet trial notifications without asking first.
- **Build with.** `UNUserNotificationCenter.requestAuthorization(options:)` with `.alert`, `.sound`, `.badge`; add
  `.provisional` for trial delivery: Notification Center only, with Keep / Turn Off buttons; status `.provisional`
  until people decide; with provisional, asking at first launch is acceptable. Interruption
  levels via `UNNotificationInterruptionLevel`; Critical needs an entitlement.
- **Rules.**
  - Permission before any notification; notifications never required for the app to work
    (required by the store).
  - Interruption levels, one for each event: Passive, to read whenever (a recommendation); Active, the default, good to
    know on arrival (a score); neither breaks a Focus, which delays the alert, not the notification. Time Sensitive,
    affects the person now or within an hour (a delivery at the door, account security): breaks Focus and scheduled
    delivery, not the silent switch; never marketing. Critical, health and safety only, breaks everything, the silent
    switch too; entitlement. Passive only joins the list, without lighting the screen or sounding. The system itself
    lets people turn Time Sensitive off: don't draw that.
  - Marketing only after explicit opt-in shown in the app's UI, with an opt-out in the app (required by the store); an
    in-app settings screen to change notification choices.
  - Content: short title-case title (or none, so the app name shows), sentence-case body, no app name or icon, no
    sensitive data, a generic placeholder for hidden previews ("New comment"); one notification per thing; no
    instructions to do something in the app; errors go in alerts, never notifications. The text also makes sense read
    aloud, with no screen.
  - Actions: up to four, short, title-case, saying the result, no app name, not "Open app"; non-destructive preferred, a
    destructive one only with enough context; each with a symbol, on the trailing side of the title. One may take typed
    text (`UNTextInputNotificationAction`).
  - An image that tells something, and a relevance for each, so that the scheduled summary features the right one.
    Expanded, a notification may have an interface of its own (iPhone, iPad, Mac).
  - A tap opens the thing itself, not the app's first screen. Messages and calls between people show the sender's
    picture and name in place of the icon, with no interruption level: people decide who passes their Focus.
  - Sound: the system's, or a short and distinctive one; never the only carrier. The app can't add its own vibration.
  - Never a notification for the same news as a Live Activity (part 2 P11).
  - Badge: only the count of unread notifications, kept up to date, never the only signal, never imitated in the UI.
    Setting it to zero clears the app's notifications from Notification Center.
  - App in the foreground: show the new data quietly (a badge, a row), not an alert. Delivery isn't guaranteed: what
    matters is also in the app.
- **States.** Not asked; provisional; authorized; denied; alerts off but Notification Center on; Focus or scheduled
  summary; previews hidden; marketing opted in / out.
- **iPad and Mac.** The same on iOS, iPadOS and macOS.
- **Mistakes.** The prompt on first launch with no context; Time Sensitive for promotions; repeated reminders for the
  same thing; a custom red dot that mimics a badge; personal data in the preview.
- **Ask.** Which events notify, and at which interruption level? Which are marketing? Where does each tap land? When
  is the first good moment to ask, or is provisional better?

## P7. Main navigation

- **Use.** Choose the structure from the need: tab bar for a few equal top-level areas, navigation stack inside each,
  sidebar / split view on iPad and Mac. Rules and sizes are in [apple-structures.md](apple-structures.md) and
  [apple-components-presentation.md](apple-components-presentation.md).
- **Build with.** `TabView` with `Tab` and badges; `.sidebarAdaptable` with `TabSection` for an iPad sidebar.
  `NavigationStack` with `NavigationLink(value:)` and `navigationDestination(for:)`; a path binding supports deep links
  and state restoration. `NavigationSplitView` for list beside detail (see apple-structures.md).
- **Rules (pattern level).** If search is important, give it a primary place: a search tab (Photos, Apple TV) or the
  bottom toolbar (Notes). Modal views are for tasks, not for navigating.
  Keep state when people switch away; restore it when they return.
- **States.** Each area's own stack; deep link or notification entry; restored after relaunch; badges.
- **iPad and Mac.** See apple-structures.md and apple-structures-mac.md (sidebar, split view, menu bar, windows).
- **Mistakes.** Actions in the tab bar; a sheet used as a second navigation level (modality rule).
- **Ask.** What are the top-level areas, and are they equal? Is search a destination or a filter? Does each area keep
  its own stack?

## P8. List and detail

- **Use.** A list that drills into a detail on iPhone; a split view (list beside detail) on iPad and Mac. Component
  rules in [apple-components-presentation.md](apple-components-presentation.md).
- **Build with.** `List` (single or multiple selection); `NavigationLink` inside a `NavigationStack`; `swipeActions` (i
  15, mac 12; a full swipe runs the first action); `refreshable(action:)` (i 15, mac 12) gives a List the standard
  pull-to-refresh on iOS and iPadOS with a progress indicator while it runs; `ContentUnavailableView` for no items
  (P16).
- **Rules.** Data that only needs showing, not analysing, goes in a list or table people can scroll, search and sort,
  not a chart. Don't confirm common, undoable deletions. Where the order
  means something, let people reorder, even if they can't add or delete. Status
  belongs near the items it describes, as Mail's toolbar count. **Leading selection circles
  belong strictly in `EditMode` (`EditButton` / *Select*)**, never in normal browsing state (except a dedicated
  single-purpose checklist app, and never mixed with status pills). For filtering a list on iOS, use a toolbar filter
  `Menu` (`line.3.horizontal.decrease`) or a `Picker(.segmented)` for 2–4 scopes rather than Android-style chip rows.
- **States.** Loading; empty; refreshing; error with cached items; item removed (undoable); editing / selecting.
- **iPad and Mac.** Split view and multiple selection; drag between panes and apps (part 2 P8). See apple-structures.md.
- **Mistakes.** An alert on every swipe-delete; a chart where a sortable list was needed; permanent leading selection
  circles or Android `FilterChip` strips on normal iOS list rows.
- **Ask.** What does the empty list offer? Which row actions exist, and their non-swipe route? Is deletion undoable?

## P9. Searching

- **Use.** A search field; one place that finds everything, plus local filtering where sections are clearly distinct
  (Music filters the current view).
- **Build with.** `searchable`, `searchSuggestions(_:)`, scopes and tokens (search-field rules in
  apple-components-controls.md); `ContentUnavailableView.search` for no results; Core Spotlight to index
  content for system search.
- **Rules.** Primary position if search matters (tab or bottom toolbar); always show the current scope (placeholder,
  scope bar, title); recent searches before typing, suggestions while typing, tokens among them; results from the first
  letters, refined as people type, most relevant first and grouped by kind; the scope starts wide and is narrowed, its
  bar beside the results; think of privacy before showing history and let people clear it; offer find-in-page for
  documents; make content searchable in Spotlight; prefer the system open and save views, which search the whole system.
- **States.** Idle; focused with recents; typing with suggestions; typing with results; searching; results; no results;
  error; history cleared.
- **iPad and Mac.** The same on all platforms; Spotlight on iOS, iPadOS, macOS.
- **Mistakes.** A search per tab with different behaviour; history shown with no way to clear it; no scope cue.
- **Ask.** Is search the heart of the app or a filter of one list? Recents, suggestions, scopes? Should content appear
  in Spotlight?

## P10. Entering data and forms

- **Use.** Ask for as little as possible; take it from the system or a permission; offer choices (picker, menu) over
  typing.
- **Build with.** `Form`, `TextField`, `SecureField`, `Picker`, `DatePicker`, number formatters; content types for
  AutoFill (`username`, `password`, `newPassword`, `oneTimeCode`); field rules in
  apple-components-controls.md.
- **Rules.** Say what is needed (label "Email", placeholder "user@domain"); sensible prefilled defaults; secure field
  for sensitive data; never prefill a password; support paste and drag and drop; validate as people enter values and
  report problems at once (an email on leaving the field, a new password while it is typed), never only on submit; make
  Next or Continue available only once required data is in. Data personal to the person only when core or legal
  (required by the store). Error text next to the field, as an instruction (apple-accessibility-writing.md). **The
  form's main action** (Save, Connect, Continue) is a prominent button at the bottom, right above the keyboard
  (`safeAreaInset(edge: .bottom)`), in a pushed screen and in a sheet, and only there [This skill's rule].
- **Numbers** in the person's own format: decimals, percentage, currency.
- **Questionnaires.** Say how many questions and how long before starting; one per screen, progress in view, any
  explanation slightly smaller than the question, a clear end. Several short ones beat a long one.
- **States.** Empty; focused; filled; autofilled; invalid with message; disabled Continue; submitting; submitted;
  keyboard open; largest text.
- **iPad and Mac.** Mac (and iPhone / iPad apps on a Mac): an expansion tooltip shows truncated field content. Hardware
  keyboards: tab order and Return.
- **Mistakes.** Typing what a picker could choose; errors shown only on submit; a Continue that fails instead of being
  unavailable; asking for data the system already has (location, calendar).
- **Ask.** For each field: what it holds, required or optional, which keyboard and AutoFill type, when validated?
  Which fields can come from the system?

## P11. Settings

- **Use.** Few settings, good defaults; task options in the screen they affect (show / hide, sort, filter); general,
  rarely changed options in an in-app settings area; only the rarest in the system Settings app, with a button that
  opens it.
- **Build with.** iOS: an ordinary screen with `Form`. Mac: the SwiftUI `Settings` scene.
- **Rules.** Don't ask in settings what can be detected (Dark Mode, a controller); don't duplicate system-wide settings
  (accessibility, scrolling, authentication methods); Command-Comma opens settings with a keyboard. Notification choices
  editable in the app; account deletion reachable (P4); a sign-up entry and subscription management for subscription
  apps.
- **Following the person.** Settings go to their other devices, except what belongs to one device (downloads, a layout).
- **States.** Defaults; changed; a setting that needs a permission; reset.
- **iPad and Mac.** Mac: a Settings item in the App menu, never a settings button in a window toolbar; document
  options under File; a non-customizable toolbar of panes that shows the active one; title "<App> Settings" or the
  pane's name; minimize and zoom buttons dimmed; reopen on the last pane.
- **Mistakes.** A dark-mode or text-size switch that copies the system; sort and filter buried in settings; a Mac
  settings window with a customizable toolbar.
- **Ask.** Which options are really needed, and which belong to the task screen or the system? Is anything here
  already decided by the system?

## P12. Modality and sheets

- **Use.** A modal only for a clear benefit: critical information, a choice about a recent action, a short scoped task,
  or immersive / complex work (full-screen).
- **Build with.** `sheet`, which becomes a full-screen cover in vertically compact sizes; `presentationDetents` (i 16,
  mac 13; default `.large`); `fullScreenCover` (i 14, no macOS); `presentationDragIndicator`, `alert`,
  `confirmationDialog` (API detail in apple-components-presentation.md).
- **Rules.** Simple, short, one path through any sub-views, no app-within-an-app; an obvious way out (top toolbar button
  or swipe down on iOS); name the task in the title; confirm before closing loses content (an action sheet if it also
  offers Save; an alert if the only choice is to discard); one modal at a time, never two alerts. Sheet buttons: Close
  or Cancel alone goes trailing (this skill's rule); with Done, Cancel leading and Done trailing, except in a form,
  whose main action goes at the bottom (P10) (drawn by iOS 27 as icon-only ✕ and ✓, see apple-structures.md › Sheet);
  Done always paired with Cancel or Back; never Cancel, Done and Back together; multi-step: Cancel then Back leading,
  Done trailing (inactive until final). iPhone: medium detent for progressive disclosure, full height for composing; a
  grabber on resizable sheets; swipe to dismiss, confirming if there are unsaved changes.
- **States.** Presented; medium / large detent; editing with unsaved changes; dismiss attempted; saving; done.
- **iPad and Mac.** iPad: prefer page or form sheet styles. Mac: a sheet is a card on its parent
  window, which dims; reasonable default size, resizable when useful; other windows stay usable; a panel instead of a
  sheet for repeated input-and-observe (find and replace); a separate window or full screen for long tasks; dismiss
  buttons sit in the content, not a top bar.
- **Mistakes.** A sheet that opens another sheet; Done alone; a deep navigation hierarchy inside a sheet; swipe that
  discards a draft silently.
- **Ask.** Is this a short self-contained task (sheet), part of the main path (push), or immersive (full screen)? What
  happens to unsaved input on dismiss?

## P13. Confirmations, destructive actions and undo

- **Use.** Undo for common destructive actions; **an alert with Cancel for a destructive action that cannot be undone**
  (deleting an account, a profile, keys); an action sheet (`confirmationDialog`) only to choose between two or more
  actions, never with a single red button.
- **Build with.** `UndoManager` (all platforms; named actions give "Undo Typing"-style titles);
  `confirmationDialog` (includes Cancel by default); `alert`.
- **Rules.**
  - Warn only for unexpected, irreversible data loss, not when loss is the expected result (Finder trash).
  - Alert: up to three buttons; titles one or two words, verbs ("Delete", "Erase"); "OK" only in purely informational
    alerts, never Yes / No; always "Cancel" for cancelling (except when the action is itself a cancellation); default
    button trailing or top, Cancel leading or bottom; destructive style only for a destructive action the person did not
    deliberately choose (what this skill draws: apple-components-presentation.md, question 4); a destructive alert gets
    Cancel, never as the default, and may have no default at all; no alert that scrolls.
  - Action sheet: destructive choices at the top in destructive style, Cancel at the bottom where the system draws one
    (the 27 balloon draws none); short title; message only if needed; don't let it scroll; use it, not a menu, for
    choices about an action.
  - Undo: predictable and visible (scroll to the restored item); many levels, back at least to when the document was
    opened or saved; batch undo, or Revert, where it helps; dedicated buttons only when needed, with the system symbols,
    in a toolbar; don't redefine shake or the three-finger swipe; iOS undo alert titles "Undo <Name>".
- **States.** Confirm; cancelled; done; undo available; undone; redo available; cannot undo (server).
- **iPad and Mac.** iPad: keyboard shortcuts and three-finger swipe for undo. Mac: Undo and Redo at
  the top of the Edit menu, Command-Z and Shift-Command-Z; alerts may have a suppression checkbox, a Help button and
  the app icon; caution symbol only for unexpected data loss.
- **Mistakes.** "Are you sure?" on every delete; "OK" on a destructive confirmation; a destructive button as default;
  a custom undo banner presented as a system pattern (Apple has none).
- **Ask.** Can the action be undone, on the device and on the server? How long? Which deletions are uncommon and final?

- **Undoing something that is not destructive** (marking as done, archiving, moving). Apple has no pattern for a
  temporary «Undo» affordance after an action, and treats destructive and other actions alike. People undo in the
  system's ways: the Edit menu and ⌘Z on a Mac, keyboard shortcuts on an iPad, a three-finger swipe or a shake on an
  iPhone. Undo and redo buttons only when needed, with the system's symbols, in a toolbar; show the result of an undo
  or a redo. So, in a design: register the action with `UndoManager` so the system's ways
  work; make the inverse action available where the item now is (the same control toggles back; a section of
  what was done today with the same swipe); and never draw a banner or a snackbar for it, which is Android's
  pattern.

## P14. Feedback and haptics

- **Use.** Match the delivery to the significance: status passively, near the item; an interruption only for possible
  data loss or critical, actionable information.
- **Build with.** `sensoryFeedback(_:trigger:)` (i 17, mac 14); standard controls
  (toggles, sliders, pickers) play system haptics by default; iPhone patterns: notification (success, warning, error),
  impact (light, medium, heavy, rigid, soft), selection.
- **Rules.** Feedback reaches people by more than one channel (colour, text, sound, haptics); confirm only significant
  completions (an Apple Pay payment); say why a command can't run. Haptics: system patterns only for the meaning Apple
  gives them; consistent; complementing visuals; sparing; short for discrete events; optional; not disturbing camera,
  gyroscope or microphone. Meanings: notification, how a task ended; impact, two things meet, from light to heavy by
  size, rigid or soft by material; selection, a value changing. Strength matches the animation. The Apple Pay sheet
  shows its own progress.
- **States.** Idle; in progress; succeeded; failed with reason; warned.
- **iPad and Mac.** Haptics are felt on iPhone and Apple Watch; on iPad only with Apple Pencil Pro and some trackpads;
  on Mac with a Force Touch trackpad, during drags and force clicks (alignment, level change, generic); on Apple TV with
  a game controller. There, a haptic never counts as one of the ways a result is told.
- **Mistakes.** A success alert after every save; colour as the only signal; the error haptic for a neutral event.
- **Ask.** Which events deserve confirmation, and which only fail visibly?

## P15. Loading

- **Use.** Show something at once (placeholders replaced as content arrives); let people do other things; determinate
  progress when the duration is known.
- **Build with.** `ProgressView` (component rules in apple-components-controls.md); `refreshable` for pull to refresh;
  Background Assets for large downloads.
- **Rules.** Never a blank screen while loading; something useful to look at during a long wait (tips, new features);
  say what is being done, not "Loading", and how long; the indicator in the same place on every screen; if it stalls,
  say what happens and what can be done; the app refreshes by itself, pulling is an extra; what the first use needs
  comes inside the installation, under its own progress (Background Assets, essential); the rest follows behind or on
  demand, and is removed when no longer needed. If something is still missing, the wait shows progress and Cancel, and a
  failure has its own state; tips fit the wait, so that they neither run out nor repeat. Widgets: show content fast
  without hiding stale data behind placeholders.
- **States.** Placeholder; partial; determinate progress; indeterminate; refreshing; cancelled; failed (P17).
- **iPad and Mac.** The same.
- **Mistakes.** A full-screen spinner over content that could show from cache; no estimate on a long task.
- **Ask.** Is the duration known? Can it be cancelled? What is shown from cache meanwhile?

## P16. Empty states

- **Use.** The system's content-unavailable view wherever content cannot be shown — a list without items, a search
  with no results, a network error.
- **Build with.** `ContentUnavailableView` (i 17, mac 14) is the **mandatory default** for every empty or full-screen
  error state unless the person explicitly asks for another layout:
  `ContentUnavailableView { Label("…", systemImage: "…") } description: { Text("…") } actions: { Button("…") { … }.buttonStyle(.borderedProminent) }`.
  Vertically centered, bare 48–52 pt SF Symbol (never wrapped in a colored square badge), bold title, secondary
  description, and recovery action; hides any unrelated bottom dock. `.search` built in.
  Its button may repeat the bar's create button: here that is the way in, not a duplicate.
- **Rules.** Apple has no pattern of its own for empty states. A blank screen for creating offers two or three starting
  points (a template, an example, something of the person's), not only an empty page. Writing rules for blank screens —
  next steps with a button or link — are in apple-accessibility-writing.md.
- **States.** First use (nothing yet); filtered to nothing; search with no results; cleared by the person; unavailable
  (offline, no permission).
- **iPad and Mac.** Same view on all platforms.
- **Mistakes.** One generic empty message for every cause; an empty screen with no next action.
- **Ask.** For each list: first use, filtered, no results, cleared — what does each say and offer?

## P17. Errors and offline

- **Use.** The error next to its cause; an alert only for critical, actionable problems; a quiet indicator for
  connectivity.
- **Build with.** `ContentUnavailableView` for a screen a network error leaves empty; cached data in
  a `List` with `refreshable` to try again; `alert(_:item:actions:message:)`
  and `confirmationDialog(_:item:titleVisibility:actions:message:)` (OS 27 `Binding<T?>`) for critical actionable
  errors; `AsyncImage(url:)` uses standard HTTP caching automatically on OS 27 (`AsyncImage(request:)` +
  `.asyncImageURLSession(_:)` for custom cache policy); a reachability API for the quiet indicator.
- **Rules.** No alert at launch for a problem like no network: cached or placeholder data plus a non-intrusive label. No
  alert that only informs; Mail shows a server problem as an indicator people can open. Alert titles say what happened,
  never "Error" or a code, two lines at most. Errors are never sent as notifications. Say why a command can't be done.
  Apple Pay: specific, field-level errors in the payment sheet ("Zip code doesn't match city"), up to 128 characters.
- **States.** Offline with cache; offline without; recoverable (retry); not recoverable; session expired; partial
  failure; reconnected.
- **iPad and Mac.** Mac alerts may carry a Help button.
- **Mistakes.** "Oops, something went wrong"; a blocking alert on launch for no network; errors only in a toast-like
  overlay the platform lacks.
- **Ask.** What works offline? Which writes are queued? What does each error let the person do next?

## Not certain: say so when a design depends on it

- Whether `SignInWithAppleButton` has its own minimum size beyond 140 × 30 pt.
- Empty states and errors have no Apple pattern of their own: design them with the skill's rules.
