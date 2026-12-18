# Apple patterns, part 1: entry, accounts, privacy, navigation, data, feedback

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-11-30 by a second reader and corrected at the sources on 2026-12-01.
> Part 1 of 2: launch, onboarding, accounts, account deletion, permissions and privacy, notifications, navigation,
> list and detail, search, forms, settings, modality, confirmations and undo, feedback and haptics, loading, empty
> states, errors. Part 2, [apple-patterns-2.md](apple-patterns-2.md): purchases, ratings, sharing, photos, maps, Apple
> Pay, help, editing, files, charts, widgets / Live Activities / controls, full screen, printing and the App Store
> guidelines digest. Component detail stays in apple-structures.md,
> apple-components-presentation.md, apple-components-controls.md; writing in apple-accessibility-writing.md.
> Machine at fetch: Xcode 27.3 (27B52), macOS 27.0.1. Every **Ask** line is [Inferred].

## Contents

- How to read a pattern · P1 Launching · P2 Onboarding · P3 Signing in and up · P4 Account deletion
- P5 Permissions and privacy · P6 Notifications · P7 Main navigation · P8 List and detail · P9 Searching
- P10 Entering data · P11 Settings · P12 Modality and sheets · P13 Confirmations and undo · P14 Feedback
- P15 Loading · P16 Empty states · P17 Errors and offline · Not found or unchecked

## Sources

| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| patterns | HIG Patterns index (25 pages) | https://developer.apple.com/design/human-interface-guidelines/patterns | no change log | 2026-11-30 |
| launching | HIG Launching | https://developer.apple.com/design/human-interface-guidelines/launching | 2024-06-10 splash screen | 2026-11-30 |
| onboarding | HIG Onboarding | https://developer.apple.com/design/human-interface-guidelines/onboarding | 2024-06-10 | 2026-11-30 |
| accounts | HIG Managing accounts | https://developer.apple.com/design/human-interface-guidelines/managing-accounts | no change log | 2026-11-30 |
| siwa | HIG Sign in with Apple | https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple | 2022-09-14 | 2026-11-30 |
| privacy | HIG Privacy | https://developer.apple.com/design/human-interface-guidelines/privacy | 2023-06-21 | 2026-11-30 |
| mgmt-notif | HIG Managing notifications | https://developer.apple.com/design/human-interface-guidelines/managing-notifications | no change log | 2026-11-30 |
| notifications | HIG Notifications | https://developer.apple.com/design/human-interface-guidelines/notifications | 2023-10-24 | 2026-11-30 |
| searching | HIG Searching | https://developer.apple.com/design/human-interface-guidelines/searching | 2026-06-08 terminology | 2026-11-30 |
| entering-data | HIG Entering data | https://developer.apple.com/design/human-interface-guidelines/entering-data | 2023-06-21 | 2026-11-30 |
| settings | HIG Settings | https://developer.apple.com/design/human-interface-guidelines/settings | 2024-06-10 | 2026-11-30 |
| modality | HIG Modality | https://developer.apple.com/design/human-interface-guidelines/modality | 2023-12-05 | 2026-11-30 |
| sheets | HIG Sheets | https://developer.apple.com/design/human-interface-guidelines/sheets | 2026-03-24 button placement | 2026-11-30 |
| alerts | HIG Alerts | https://developer.apple.com/design/human-interface-guidelines/alerts | 2024-02-02 | 2026-11-30 |
| action-sheets | HIG Action sheets | https://developer.apple.com/design/human-interface-guidelines/action-sheets | no change log | 2026-11-30 |
| undo | HIG Undo and redo | https://developer.apple.com/design/human-interface-guidelines/undo-and-redo | no change log | 2026-11-30 |
| feedback | HIG Feedback | https://developer.apple.com/design/human-interface-guidelines/feedback | no change log | 2026-11-30 |
| haptics | HIG Playing haptics | https://developer.apple.com/design/human-interface-guidelines/playing-haptics | 2024-05-07 | 2026-11-30 |
| loading | HIG Loading | https://developer.apple.com/design/human-interface-guidelines/loading | 2025-06-09 | 2026-11-30 |
| asrg | App Review Guidelines | https://developer.apple.com/app-store/review/guidelines/ | Last Updated 2026-10-16 | 2026-11-30 |
| api:siwa | SignInWithAppleButton | https://developer.apple.com/documentation/authenticationservices/signinwithapplebutton | i 14 / mac 11 | 2026-11-30 |
| api:passkeys | Supporting passkeys | https://developer.apple.com/documentation/authenticationservices/supporting-passkeys | article | 2026-11-30 |
| api:autofill | Password AutoFill | https://developer.apple.com/documentation/security/password-autofill | article | 2026-11-30 |
| api:tct | textContentType(_:) (SwiftUI, macOS overload) | https://developer.apple.com/documentation/swiftui/view/textcontenttype(_:) | mac 11 | 2026-11-30 |
| api:la | LocalAuthentication, LocalAuthenticationView | https://developer.apple.com/documentation/localauthentication | framework | 2026-11-30 |
| api:att | App Tracking Transparency | https://developer.apple.com/documentation/apptrackingtransparency | i 14 / mac 11 | 2026-11-30 |
| api:contacts | ContactAccessButton | https://developer.apple.com/documentation/contactsui/contactaccessbutton | i 18 / Catalyst 18, no macOS | 2026-11-30 |
| api:locbutton | LocationButton | https://developer.apple.com/documentation/corelocationui/locationbutton | i 15 / iPadOS 15 / Catalyst 15 / watchOS 8, no macOS | 2026-12-01 |
| api:notif-auth | Asking permission to use notifications | https://developer.apple.com/documentation/usernotifications/asking-permission-to-use-notifications | article | 2026-11-30 |
| api:cuv | ContentUnavailableView | https://developer.apple.com/documentation/swiftui/contentunavailableview | i 17 / mac 14 | 2026-11-30 |
| api:sensory | sensoryFeedback(_:trigger:) | https://developer.apple.com/documentation/swiftui/view/sensoryfeedback(_:trigger:) | i 17 / mac 14 | 2026-11-30 |
| api:refresh | refreshable(action:) | https://developer.apple.com/documentation/swiftui/view/refreshable(action:) | i 15 / mac 12 | 2026-11-30 |
| api:undo | UndoManager | https://developer.apple.com/documentation/foundation/undomanager | i 3 / mac 10.0 | 2026-11-30 |
| api:tabview | TabView | https://developer.apple.com/documentation/swiftui/tabview | i 13 / mac 10.15 | 2026-12-01 |
| api:navstack | NavigationStack | https://developer.apple.com/documentation/swiftui/navigationstack | i 16 / mac 13 | 2026-12-01 |
| api:list | List | https://developer.apple.com/documentation/swiftui/list | i 13 / mac 10.15 | 2026-12-01 |
| api:swipe | swipeActions(edge:allowsFullSwipe:content:) | https://developer.apple.com/documentation/swiftui/view/swipeactions(edge:allowsfullswipe:content:) | i 15 / mac 12 | 2026-12-01 |
| api:sheet | sheet(isPresented:onDismiss:content:) | https://developer.apple.com/documentation/swiftui/view/sheet(ispresented:ondismiss:content:) | i 13 / mac 10.15 | 2026-12-01 |
| api:detents | presentationDetents(_:) | https://developer.apple.com/documentation/swiftui/view/presentationdetents(_:) | i 16 / mac 13 | 2026-12-01 |
| api:fullscreen | fullScreenCover(item:onDismiss:content:) | https://developer.apple.com/documentation/swiftui/view/fullscreencover(item:ondismiss:content:) | i 14, no macOS | 2026-12-01 |
| iap, charting, applepay, widgets | see part 2 | — | — | 2026-11-30 |

## How to read a pattern

**Use** the native form and when · **Build with** API and system services · **Rules** tagged, with the guideline
number · **States** · **iPad and Mac** · **Mistakes** (each points at a rule above it) · **Ask** [Inferred].

## P1. Launching and the launch screen

- **Use.** A launch screen on iOS and iPadOS only (macOS, visionOS, watchOS need none), nearly identical to the first
  screen, replaced as soon as the app is ready. A splash screen, if wanted, belongs at the start of onboarding, not in
  the launch screen. [Guideline · launching]
- **Build with.** The launch screen set up in Xcode ("Specifying your app's launch screen", linked from the page);
  state restoration so the app reopens where people left it. [Guideline · launching]
- **Rules.** Launch instantly; restore the previous state, down to scroll position and window placement
  [Guideline · launching]. Launch screen: no text (it is never localized), no logos or branding unless fixed in the
  first screen, match orientation and appearance; a first screen that starts as a solid colour gets a launch screen of
  that colour only [Guideline · launching]. An app that must download resources on first launch discloses the size
  and asks first [Required · asrg 4.2.3(ii)]. No alert at launch: show cached or placeholder data and a quiet label
  [Guideline · alerts].
- **States.** Cold launch; restored state; first launch; first launch offline; download needed before use.
- **iPad and Mac.** iPad: launch in the device's current orientation; a landscape-only UI works in both landscape
  directions [Guideline · launching]. Mac: no launch screen; restore windows in the same state and place
  [Guideline · launching].
- **Mistakes.** A logo or tagline on the launch screen (no branding, no text); a splash shown on every launch; an
  alert or permission prompt at launch.
- **Ask.** What is the first screen, so the launch screen can copy it? Does anything need downloading before the first
  use, and how big is it?

## P2. Onboarding

- **Use.** Only when the app cannot be learnt by using it: fast, fun, optional, after launch. Prefer context-specific
  tips (TipKit, part 2 P7) to one up-front flow. [Guideline · onboarding]
- **Build with.** Ordinary screens in the app's structure; `TipView` / `popoverTip` for in-context teaching.
  [Guideline · onboarding] [API · api:tipkit, part 2]
- **Rules.** Teach by doing; keep a required flow brief; make a tutorial optional, never re-shown after a skip, and
  findable later (help, account or settings); teach the app, not the device; postpone non-essential setup with good
  defaults; no licence text in onboarding (the App Store shows it); no large download blocking it. Ask for a
  permission here only if the app cannot work without it; otherwise when the feature is first used. Let people
  experience the app before asking for a rating or a purchase. [Guideline · onboarding] A subscription app may show
  its value and a clear summary of terms during onboarding [Guideline · iap, part 2].
- **States.** First run; skipped; completed; reopened from help or settings; interrupted and resumed.
- **iPad and Mac.** No platform considerations on the page [Guideline · onboarding].
- **Mistakes.** A carousel of feature slides before any use (prefer tips, teach by doing); a permission wall on the
  first screen for a feature people have not reached; a rating prompt in onboarding.
- **Ask.** Can people learn this by using it? What must happen before the app works (account, permission, content)?
  Where does the tutorial live after a skip?

## P3. Signing in, signing up, and using the app without an account

- **Use.** No account unless the core needs one; browse first, sign in at the moment of value (for commerce, after the
  purchase, on the confirmation page). If an account is required: Sign in with Apple, or a passkey when Sign in with
  Apple is not offered; passwords only with two-factor and AutoFill. [Guideline · accounts, siwa, privacy]
- **Build with.** `SignInWithAppleButton` (i 14, mac 11) — labels Sign in / Sign up / Continue with Apple; styles
  white, white outline, black [API · api:siwa] [Guideline · siwa]. Passkeys: `ASAuthorizationController` with a
  platform public-key credential request; needs an associated domain with `webcredentials`; the system sheet lists the
  device's credentials and can include passwords and Sign in with Apple in one request; AutoFill-assisted requests on a
  field typed `username` [API · api:passkeys]. Password AutoFill: associated domains plus content types `username`,
  `password`, `newPassword`, `oneTimeCode` on the fields; Face ID / Touch ID guards the stored credentials
  [API · api:autofill]. Re-authentication: LocalAuthentication (`LAContext`, `LARight`, SwiftUI
  `LocalAuthenticationView`) [API · api:la].
- **Rules.**
  - Explain why an account is needed and its benefits in the sign-in view; delay sign-in as long as possible
    [Guideline · accounts, siwa].
  - Name the method ("Sign In with Face ID", not "Sign In"); mention only methods the device has; no in-app setting to
    opt into biometrics; never call app authentication a "passcode" [Guideline · accounts].
  - Sign in with Apple: no password asked; no personal email asked when a relay address was shared; say whether extra
    data is required or optional; welcome people straight after; show "Using Sign in with Apple" in account settings;
    offer linking to an existing account [Guideline · siwa].
  - Sign in with Apple button: no smaller than other sign-in buttons, visible without scrolling; minimum 140 × 30 pt,
    margin 1/10 of its height; corner radius may match the app's buttons; custom buttons keep the three titles, black
    or white only, Apple's logo art; App Review evaluates custom buttons [Guideline · siwa]. Stack federated sign-in
    buttons full-width (`≥ 50 pt` height, matched pill/capsule radius) rather than cramping them side by side; place
    password requirements in a native grouped `Section` footer rather than floating web-style pills.
  - Primary login through a third-party or social service: also offer an equivalent service that limits data to name
    and email, lets the email stay private and does not track for ads; exemptions include the company's own account
    system, education or enterprise accounts, government ID, and clients of a specific third-party service
    [Required · asrg 4.8]. The guideline does not name Sign in with Apple; that it qualifies is [Inferred].
  - No login without significant account features; no personal data required unless core or legal; offer access
    without a social login unless the app is about that network [Required · asrg 5.1.1(v)]. Asking for name and email
    is allowed only if optional and nothing depends on it [Required · asrg 5.1.1(x)].
  - Give App Review a demo account or an approved demo mode [Required · asrg 2.1(a)].
  - Never prefill a password field [Guideline · entering-data]; avoid custom authentication schemes [Guideline · privacy].
  - **Bottom thumb-zone CTA placement:** On auth, password-recovery, and short single-step screens, anchor the primary CTA (`Continue`, `Send Reset Link`, `Create Account`) and the secondary account-switch link at the **bottom thumb zone** (`.safeAreaInset(edge: .bottom)`, rising cleanly above the keyboard) — never leave the primary button floating in the upper third above a blank half-screen. Keep *Sign Out* in Profile/Settings (never mid-screen beside a primary CTA on Home).
- **States.** Signed out browsing; credential sheet shown; sheet dismissed; no credential on device (an error: offer
  registration) [API · api:passkeys]; wrong password; two-factor code; biometrics unavailable or not enrolled; signed in;
  extra required data pending; account linked.
- **iPad and Mac.** The same rules on iOS, iPadOS, macOS, visionOS [Guideline · accounts]; Sign in with Apple
  minimum size holds on iOS, macOS and the web [Guideline · siwa]. Mac: don't assume who is signed in (fast user
  switching) [Guideline · privacy].
- **Mistakes.** A sign-in wall before any value (delay sign-in; 5.1.1(v)); a Sign in with Apple button smaller than
  Google's; asking for a password or real email after Sign in with Apple; a Face ID toggle in app settings; a custom
  PIN screen instead of system authentication.
- **Ask.** What works without an account, and which action first needs one? Which methods will the backend accept, and
  is there a website sharing the accounts (associated domain)? Which extra data is legally required? What needs
  re-authentication?

## P4. Account management and deletion

- **Use.** An account area in settings with the sign-in method, subscription summary and a clearly reachable
  delete-account action. [Guideline · accounts, siwa, iap]
- **Build with.** Ordinary screens; Sign in with Apple token revocation on deletion (REST API "Revoke tokens");
  `AppStore.showManageSubscriptions` for subscriptions (part 2 P1). [Guideline · accounts]
- **Rules.** Accounts created in the app can be deleted in the app [Required · asrg 5.1.1(v)]; delete, not just
  deactivate [Guideline · accounts]. If deletion cannot happen in the app, a direct, easy-to-find link to the web page
  that does it (not buried in the privacy policy) [Guideline · accounts]. Same length and difficulty in the app and on
  the web; optional scheduled deletion alongside immediate deletion; say when it completes and notify when done;
  explain that Apple keeps billing a subscription until it is cancelled, and how to cancel or ask for a refund, even if
  the subscription was not bought in the app; describe what the law obliges you to keep [Guideline · accounts]. Revoke
  social-network credentials from inside the app [Required · asrg 5.1.1(v)]. Privacy policy linked in the app, saying
  how to revoke consent and request deletion [Required · asrg 5.1.1(i)].
- **States.** Confirm deletion; re-authenticate [Inferred]; scheduled (with date); in progress; done and signed out;
  failed; legal retention explained.
- **iPad and Mac.** No platform differences on the page [Guideline · accounts].
- **Mistakes.** "Deactivate" as the only option; deletion only by email or support ticket; a web flow longer than the
  app's; silence about the running subscription.
- **Ask.** What is deleted, what must legally be kept, and for how long? Immediate, scheduled, or both? Where does the
  web deletion page live?

## P5. Permission requests and privacy

- **Use.** The system's permission alert, asked when people first use the feature; a system picker or button that needs
  no full access wherever one exists. [Guideline · privacy] [Required · asrg 5.1.1(iii)]
- **Build with.** Purpose strings in Info.plist (shown in the alert between the app name and the buttons)
  [Guideline · privacy]. Out-of-process pickers: `PhotosPicker` (part 2 P4), the share sheet [Required · asrg
  5.1.1(iii)]. `ContactAccessButton` (i 18, Catalyst 18; no macOS): grows a limited contacts grant from the app's own
  search field; hidden when access is full, prompts when denied; `contactAccessPicker` for a picker without search
  [API · api:contacts]. `LocationButton` (i 15, Catalyst 15, watchOS 8; no macOS): one-time authorization like
  Allow Once, first tap confirms, later taps do not [API · api:locbutton]. Tracking: `ATTrackingManager`
  `requestTrackingAuthorization` with `NSUserTrackingUsageDescription` (i 14, mac 11) [API · api:att].
- **Rules.**
  - Ask only for what a feature needs, only when it clearly needs it; not at launch unless the app cannot work without
    it (a navigation app and location) [Guideline · privacy].
  - Purpose string: brief, complete, specific sentence, sentence case, active voice, ending in a period
    [Guideline · privacy]; it must describe the use clearly and completely [Required · asrg 5.1.1(ii)].
  - Pre-alert screen (optional): one button only, titled like "Continue" or "Next", never "Allow"; no Close, Cancel
    or other exit, unless a legal consent requires it [Guideline · privacy].
  - Tracking: the system alert before any tracking data; no incentive, no imitation of the alert, no image of it, no
    arrows or annotations pointing at it — rejection [Guideline · privacy]; explicit permission through ATT
    [Required · asrg 5.1.2(i)]. A legally required consent screen before or after the ATT alert is allowed
    [Guideline · privacy].
  - Never manipulate, trick or force consent; offer an alternative when refused (type an address if location is
    declined) [Required · asrg 5.1.1(iv)]. Paid functionality never depends on granting data access
    [Required · asrg 5.1.1(ii)]. No feature, content or reward may require enabling notifications, location or
    tracking [Required · asrg 5.1.2(i)]. Location only when relevant, with its purpose explained [Required · asrg 5.1.5].
  - Location button: may change title (system set, e.g. "Current Location", "Share My Current Location"), filled or
    outlined glyph, background and foreground colour, corner radius; nothing else; text must fit at all accessibility
    sizes and languages; a button the system finds illegible stops granting location [Guideline · privacy].
  - Disclose sharing with third parties, including third-party AI, and get explicit permission [Required · asrg 5.1.2(i)].
- **States.** Not asked; pre-alert shown; system alert; granted; Allow Once / one-time; limited (photos, contacts);
  approximate location [Unchecked: inferred from the HIG's alert artwork]; denied; changed later in Settings.
- **iPad and Mac.** iPad as iPhone. Mac: no `LocationButton`, no `ContactAccessButton`; sandboxing is required on the
  Mac App Store; sign outside it with Developer ID [Guideline · privacy] [API · api:locbutton, api:contacts].
- **Mistakes.** Asking for photos, contacts or location at launch; a pre-alert with "Allow" and "Not now"; "Microphone
  access is needed for a better experience" (vague, passive); a dead end after denial; a reward for allowing tracking.
- **Ask.** Which action triggers each permission? Can a picker or button replace it? What works when it is refused, and
  what does the screen say then? Is any data tracked or shared with third parties (or third-party AI)?

## P6. Notifications

- **Use.** Ask in context, after people see why (a reminder app: after the first task is scheduled), or use
  provisional authorization to send quiet trial notifications without asking first. [API · api:notif-auth]
- **Build with.** `UNUserNotificationCenter.requestAuthorization(options:)` with `.alert`, `.sound`, `.badge`; add
  `.provisional` for trial delivery: Notification Center only, with Keep / Turn Off buttons; status `.provisional`
  until people decide; with provisional, asking at first launch is acceptable [API · api:notif-auth]. Interruption
  levels via `UNNotificationInterruptionLevel`; Critical needs an entitlement [Guideline · mgmt-notif].
- **Rules.**
  - Permission before any notification [Guideline · mgmt-notif]; notifications never required for the app to work
    [Required · asrg 4.5.4, 5.1.2(i)].
  - Interruption levels: Passive, Active (default), Time Sensitive (breaks Focus and scheduled delivery; only for
    events now or within an hour; never marketing), Critical (also overrides the Ring/Silent switch; health and safety;
    entitlement) [Guideline · mgmt-notif].
  - Marketing only after explicit opt-in shown in the app's UI, with an opt-out in the app [Required · asrg 4.5.4]
    [Guideline · mgmt-notif]; an in-app settings screen to change notification choices [Guideline · mgmt-notif].
  - Content: short title-case title (or none, so the app name shows), sentence-case body, no app name or icon, no
    sensitive data, a generic placeholder for hidden previews ("New comment"); one notification per thing; no
    instructions to do something in the app; errors go in alerts, never notifications [Guideline · notifications].
  - Actions: up to four, title-case, not "Open app", non-destructive preferred, each with a symbol
    [Guideline · notifications].
  - Badge: only the count of unread notifications, kept up to date, never the only signal, never imitated in the UI
    [Guideline · notifications].
  - App in the foreground: show the new data quietly (a badge, a row), not an alert [Guideline · notifications].
- **States.** Not asked; provisional; authorized; denied; alerts off but Notification Center on; Focus or scheduled
  summary; previews hidden; marketing opted in / out.
- **iPad and Mac.** No additional considerations for iOS, iPadOS or macOS on either page [Guideline · mgmt-notif,
  notifications].
- **Mistakes.** The prompt on first launch with no context; Time Sensitive for promotions; repeated reminders for the
  same thing; a custom red dot that mimics a badge; personal data in the preview.
- **Ask.** Which events notify, and at which interruption level? Which are marketing? Where does each tap land? When
  is the first good moment to ask, or is provisional better?

## P7. Main navigation

- **Use.** Choose the structure from the need: tab bar for a few equal top-level areas, navigation stack inside each,
  sidebar / split view on iPad and Mac. Rules and sizes are in [apple-structures.md](apple-structures.md) and
  [apple-components-presentation.md](apple-components-presentation.md).
- **Build with.** `TabView` with `Tab` and badges; `.sidebarAdaptable` with `TabSection` for an iPad sidebar
  [API · api:tabview]. `NavigationStack` with `NavigationLink(value:)` and `navigationDestination(for:)`; a path
  binding supports deep links and state restoration [API · api:navstack]. `NavigationSplitView` for list beside detail
  [Unchecked: page not re-read here; see apple-structures.md].
- **Rules (pattern level).** If search is important, give it a primary place: a search tab (Photos, Apple TV) or the
  bottom toolbar (Notes) [Guideline · searching]. Modal views are for tasks, not for navigating [Guideline · modality].
  Keep state when people switch away; restore it when they return [Guideline · launching].
- **States.** Each area's own stack; deep link or notification entry; restored after relaunch; badges.
- **iPad and Mac.** See apple-structures.md and apple-structures-mac.md (sidebar, split view, menu bar, windows).
- **Mistakes.** Actions in the tab bar; a sheet used as a second navigation level (modality rule).
- **Ask.** What are the top-level areas, and are they equal? Is search a destination or a filter? Does each area keep
  its own stack?

## P8. List and detail

- **Use.** A list that drills into a detail on iPhone; a split view (list beside detail) on iPad and Mac. Component
  rules in [apple-components-presentation.md](apple-components-presentation.md).
- **Build with.** `List` (single or multiple selection) [API · api:list]; `NavigationLink` inside a `NavigationStack`
  [API · api:navstack]; `swipeActions` (i 15, mac 12; a full swipe runs the first action) [API · api:swipe];
  `refreshable(action:)` (i 15, mac 12) gives a List the
  standard pull-to-refresh on iOS and iPadOS with a progress indicator while it runs [API · api:refresh];
  `ContentUnavailableView` for no items (P16).
- **Rules.** Data that only needs showing, not analysing, goes in a list or table people can scroll, search and sort,
  not a chart [Guideline · charting, part 2]. Don't confirm common, undoable deletions [Guideline · alerts]. Status
  belongs near the items it describes, as Mail's toolbar count [Guideline · feedback]. **Leading selection circles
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
  (Music filters the current view). [Guideline · searching]
- **Build with.** `searchable`, `searchSuggestions(_:)`, scopes and tokens (search-field rules in
  apple-components-controls.md); `ContentUnavailableView.search` for no results [API · api:cuv]; Core Spotlight to index
  content for system search [Guideline · searching].
- **Rules.** Primary position if search matters (tab or bottom toolbar); always show the current scope (placeholder,
  scope bar, title); recent searches before typing, suggestions while typing; think of privacy before showing history
  and let people clear it; offer find-in-page for documents; make content searchable in Spotlight; prefer the system
  open and save views, which search the whole system [Guideline · searching].
- **States.** Idle; focused with recents; typing with suggestions; searching; results; no results; error; history
  cleared.
- **iPad and Mac.** Same guidance on all platforms; Spotlight on iOS, iPadOS, macOS [Guideline · searching].
- **Mistakes.** A search per tab with different behaviour; history shown with no way to clear it; no scope cue.
- **Ask.** Is search the heart of the app or a filter of one list? Recents, suggestions, scopes? Should content appear
  in Spotlight?

## P10. Entering data and forms

- **Use.** Ask for as little as possible; take it from the system or a permission; offer choices (picker, menu) over
  typing. [Guideline · entering-data]
- **Build with.** `Form`, `TextField`, `SecureField`, `Picker`, `DatePicker`, number formatters; content types for
  AutoFill (`username`, `password`, `newPassword`, `oneTimeCode`) [API · api:autofill]; field rules in
  apple-components-controls.md.
- **Rules.** Say what is needed (label "Email", placeholder "user@domain"); sensible prefilled defaults; secure
  field for sensitive data; never prefill a password; support paste and drag and drop; validate as people enter values
  and report problems at once; make Next or Continue available only once required data is in [Guideline ·
  entering-data]. Data personal to the person only when core or legal [Required · asrg 5.1.1(v)]. Error text next to
  the field, as an instruction (apple-accessibility-writing.md).
- **States.** Empty; focused; filled; autofilled; invalid with message; disabled Continue; submitting; submitted;
  keyboard open; largest text.
- **iPad and Mac.** Mac (and iPhone / iPad apps on a Mac): an expansion tooltip shows truncated field content
  [Guideline · entering-data]. Hardware keyboards: tab order and Return [Inferred].
- **Mistakes.** Typing what a picker could choose; errors shown only on submit; a Continue that fails instead of being
  unavailable; asking for data the system already has (location, calendar).
- **Ask.** For each field: what it holds, required or optional, which keyboard and AutoFill type, when validated?
  Which fields can come from the system?

## P11. Settings

- **Use.** Few settings, good defaults; task options in the screen they affect (show / hide, sort, filter); general,
  rarely changed options in an in-app settings area; only the rarest in the system Settings app, with a button that
  opens it. [Guideline · settings]
- **Build with.** iOS: an ordinary screen with `Form` [Inferred]. Mac: the SwiftUI `Settings` scene (linked from the
  page) [Guideline · settings].
- **Rules.** Don't ask in settings what can be detected (Dark Mode, a controller); don't duplicate system-wide settings
  (accessibility, scrolling, authentication methods); Command-Comma opens settings with a keyboard [Guideline ·
  settings]. Notification choices editable in the app [Guideline · mgmt-notif]; account deletion reachable (P4); a
  sign-up entry and subscription management for subscription apps [Guideline · iap].
- **States.** Defaults; changed; a setting that needs a permission; reset.
- **iPad and Mac.** Mac: a Settings item in the App menu, never a settings button in a window toolbar; document
  options under File; a non-customizable toolbar of panes that shows the active one; title "<App> Settings" or the
  pane's name; minimize and zoom buttons dimmed; reopen on the last pane [Guideline · settings].
- **Mistakes.** A dark-mode or text-size switch that copies the system; sort and filter buried in settings; a Mac
  settings window with a customizable toolbar.
- **Ask.** Which options are really needed, and which belong to the task screen or the system? Is anything here
  already decided by the system?

## P12. Modality and sheets

- **Use.** A modal only for a clear benefit: critical information, a choice about a recent action, a short scoped task,
  or immersive / complex work (full-screen). [Guideline · modality]
- **Build with.** `sheet`, which becomes a full-screen cover in vertically compact sizes [API · api:sheet];
  `presentationDetents` (i 16, mac 13; default `.large`) [API · api:detents]; `fullScreenCover` (i 14, no macOS)
  [API · api:fullscreen]; `presentationDragIndicator`, `alert`, `confirmationDialog` [Unchecked: not re-read here;
  API detail in apple-components-presentation.md].
- **Rules.** Simple, short, one path through any sub-views, no app-within-an-app; an obvious way out (top toolbar
  button or swipe down on iOS); name the task in the title; confirm before closing loses content (an action sheet with
  Save on iOS); one modal at a time, never two alerts [Guideline · modality]. Sheet buttons: Cancel or Close leading,
  Done trailing (drawn by iOS 27 as icon-only ✕ and ✓, see apple-structures.md › Sheet); Done always paired with Cancel or Back; never Cancel, Done and Back together; multi-step: Cancel then
  Back leading, Done trailing (inactive until final) [Guideline · sheets]. iPhone: medium detent for progressive
  disclosure, full height for composing; a grabber on resizable sheets; swipe to dismiss, with an action sheet if there
  are unsaved changes [Guideline · sheets].
- **States.** Presented; medium / large detent; editing with unsaved changes; dismiss attempted; saving; done.
- **iPad and Mac.** iPad: prefer page or form sheet styles [Guideline · sheets]. Mac: a sheet is a card on its parent
  window, which dims; reasonable default size, resizable when useful; other windows stay usable; a panel instead of a
  sheet for repeated input-and-observe (find and replace); a separate window or full screen for long tasks; dismiss
  buttons sit in the content, not a top bar [Guideline · sheets, modality].
- **Mistakes.** A sheet that opens another sheet; Done alone; a deep navigation hierarchy inside a sheet; swipe that
  discards a draft silently.
- **Ask.** Is this a short self-contained task (sheet), part of the main path (push), or immersive (full screen)? What
  happens to unsaved input on dismiss?

## P13. Confirmations, destructive actions and undo

- **Use.** Undo for common destructive actions; an alert only for uncommon destructive actions that cannot be undone;
  an action sheet (`confirmationDialog`) for choices about an action the person started. [Guideline · alerts,
  action-sheets, undo]
- **Build with.** `UndoManager` (all platforms; named actions give "Undo Typing"-style titles) [API · api:undo];
  `confirmationDialog` (includes Cancel by default) [Guideline · action-sheets]; `alert`.
- **Rules.**
  - Warn only for unexpected, irreversible data loss, not when loss is the expected result (Finder trash)
    [Guideline · feedback].
  - Alert: up to three buttons; titles one or two words, verbs ("Delete", "Erase"); "OK" only in purely informational
    alerts, never Yes / No; always "Cancel" for cancelling; default button trailing or top, Cancel leading or bottom;
    destructive style only for a destructive action the person did not deliberately choose; a destructive alert gets
    Cancel, never as the default; no alert that scrolls [Guideline · alerts].
  - Action sheet: destructive choices at the top in destructive style, Cancel at the bottom; short title; message only
    if needed; don't let it scroll; use it, not a menu, for choices about an action [Guideline · action-sheets].
  - Undo: predictable and visible (scroll to the restored item); many levels; batch undo where it helps; dedicated
    buttons only when needed, with the system symbols, in a toolbar; don't redefine shake or the three-finger swipe;
    iOS undo alert titles "Undo <Name>" [Guideline · undo].
- **States.** Confirm; cancelled; done; undo available; undone; redo available; cannot undo (server).
- **iPad and Mac.** iPad: keyboard shortcuts and three-finger swipe for undo [Guideline · undo]. Mac: Undo and Redo at
  the top of the Edit menu, Command-Z and Shift-Command-Z; alerts may have a suppression checkbox, a Help button and
  the app icon; caution symbol only for unexpected data loss [Guideline · undo, alerts].
- **Mistakes.** "Are you sure?" on every delete; "OK" on a destructive confirmation; a destructive button as default;
  a custom undo banner presented as a system pattern (no HIG page describes one).
- **Ask.** Can the action be undone, on the device and on the server? How long? Which deletions are uncommon and final?

- **Undoing something that is not destructive** (marking as done, archiving, moving). Read at the source on
  2026-12-01, the HIG's Undo and redo page gives no pattern for a temporary «Undo» affordance after an action and
  draws no line between destructive and other actions; what it does say: «People generally expect to initiate undo
  and redo in system-supported ways» (the Edit menu and ⌘Z on a Mac, keyboard shortcuts on an iPad, a three-finger
  swipe or a shake on an iPhone); «Provide undo and redo buttons only when necessary», and then «use the standard
  system-provided symbols and put the buttons in a toolbar»; «Show the results of an undo or redo»
  [Guideline · undo]. So, in a design [Inferred]: register the action with `UndoManager` so the system's ways
  work; make the inverse action available where the item now is (the same control toggles back; a section of
  what was done today with the same swipe); and never draw a banner or a snackbar for it, which is Android's
  pattern.
## P14. Feedback and haptics

- **Use.** Match the delivery to the significance: status passively, near the item; an interruption only for possible
  data loss or critical, actionable information. [Guideline · feedback]
- **Build with.** `sensoryFeedback(_:trigger:)` (i 17, mac 14, visionOS 26) [API · api:sensory]; standard controls
  (toggles, sliders, pickers) play system haptics by default; iPhone patterns: notification (success, warning, error),
  impact (light, medium, heavy, rigid, soft), selection [Guideline · haptics].
- **Rules.** Feedback reaches people by more than one channel (colour, text, sound, haptics); confirm only significant
  completions (an Apple Pay payment); say why a command can't run [Guideline · feedback]. Haptics: system patterns only
  for their documented meaning; consistent; complementing visuals; sparing; short for discrete events; optional; not
  disturbing camera, gyroscope or microphone [Guideline · haptics]. The Apple Pay sheet shows its own progress
  [Guideline · applepay, part 2].
- **States.** Idle; in progress; succeeded; failed with reason; warned.
- **iPad and Mac.** Mac with Force Touch trackpad: alignment, level change, generic patterns during drags and force
  clicks; Apple Pencil Pro and some trackpads on iPad [Guideline · haptics].
- **Mistakes.** A success alert after every save; colour as the only signal; the error haptic for a neutral event.
- **Ask.** Which events deserve confirmation, and which only fail visibly?

## P15. Loading

- **Use.** Show something at once (placeholders replaced as content arrives); let people do other things; determinate
  progress when the duration is known. [Guideline · loading]
- **Build with.** `ProgressView` (component rules in apple-components-controls.md); `refreshable` for pull to refresh
  [API · api:refresh]; Background Assets for large downloads [Guideline · loading].
- **Rules.** Never a blank screen while loading; something useful to look at during a long wait (tips, new features);
  indicate that content is loading and how long; download large assets in the background after install
  [Guideline · loading]. Widgets: show content fast without hiding stale data behind placeholders
  [Guideline · widgets, part 2].
- **States.** Placeholder; partial; determinate progress; indeterminate; refreshing; cancelled; failed (P17).
- **iPad and Mac.** No additional considerations [Guideline · loading].
- **Mistakes.** A full-screen spinner over content that could show from cache; no estimate on a long task.
- **Ask.** Is the duration known? Can it be cancelled? What is shown from cache meanwhile?

## P16. Empty states

- **Use.** The system's content-unavailable view wherever content cannot be shown — a list without items, a search
  with no results, a network error. [API · api:cuv]
- **Build with.** `ContentUnavailableView` (i 17, mac 14) is the **mandatory default** for every empty or full-screen error state unless the person explicitly asks for another layout: `ContentUnavailableView { Label("…", systemImage: "…") } description: { Text("…") } actions: { Button("…") { … }.buttonStyle(.borderedProminent) }`. Vertically centered, bare 48–52 pt SF Symbol (never wrapped in a colored square badge), bold title, secondary description, and recovery action; hides any unrelated bottom dock. `.search` built in. [API · api:cuv]
- **Rules.** No HIG pattern page covers empty states (none in the Patterns index) [Guideline · patterns]. Writing rules
  for blank screens — next steps with a button or link — are in apple-accessibility-writing.md.
- **States.** First use (nothing yet); filtered to nothing; search with no results; cleared by the person; unavailable
  (offline, no permission).
- **iPad and Mac.** Same view on all platforms [API · api:cuv].
- **Mistakes.** One generic empty message for every cause; an empty screen with no next action.
- **Ask.** For each list: first use, filtered, no results, cleared — what does each say and offer?

## P17. Errors and offline

- **Use.** The error next to its cause; an alert only for critical, actionable problems; a quiet indicator for
  connectivity. [Guideline · alerts, feedback]
- **Build with.** `ContentUnavailableView` for a screen a network error leaves empty [API · api:cuv]; cached data in
  a `List` with `refreshable` to try again [API · api:refresh] [Inferred: as retry]; `alert(_:item:actions:message:)`
  and `confirmationDialog(_:item:titleVisibility:actions:message:)` (OS 27 `Binding<T?>`) for critical actionable
  errors; `AsyncImage(url:)` uses standard HTTP caching automatically on OS 27 (`AsyncImage(request:)` +
  `.asyncImageURLSession(_:)` for custom cache policy); a reachability API for the quiet indicator.
- **Rules.** No alert at launch for a problem like no network: cached or placeholder data plus a non-intrusive label
  [Guideline · alerts]. No alert that only informs; Mail shows a server problem as an indicator people can open
  [Guideline · alerts]. Alert titles say what happened, never "Error" or a code, two lines at most [Guideline · alerts].
  Errors are never sent as notifications [Guideline · notifications]. Say why a command can't be done
  [Guideline · feedback]. Apple Pay: specific, field-level errors in the payment sheet ("Zip code doesn't match city"),
  up to 128 characters [Guideline · applepay, part 2].
- **States.** Offline with cache; offline without; recoverable (retry); not recoverable; session expired; partial
  failure; reconnected.
- **iPad and Mac.** Mac alerts may carry a Help button [Guideline · alerts].
- **Mistakes.** "Oops, something went wrong"; a blocking alert on launch for no network; errors only in a toast-like
  overlay the platform lacks.
- **Ask.** What works offline? Which writes are queued? What does each error let the person do next?

## Not found or unchecked

- [Unchecked] The Info.plist key for the launch screen; the SwiftUI `textContentType` overload for iOS (only the macOS
  overload page was fetched; the UIKit content types are verified in api:autofill).
- [Unchecked] Whether `SignInWithAppleButton` has its own minimum size beyond the HIG's 140 × 30 pt.
- [Unchecked] Precise vs approximate location as a state: inferred from the HIG's alert artwork ("Precise On").
- Not found: an HIG empty-state or error pattern page (none in the 25-page Patterns index).
