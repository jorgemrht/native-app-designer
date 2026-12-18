# Android patterns: the native form of each common need

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-11-30 by a second reader and corrected at the sources on 2026-12-01.

**Scope and versions.** Phones (compact) first, with what changes on medium (600–840 dp) and expanded (840–1200 dp)
windows. Components are Compose Material3 **1.5.0** (2026-11-18); their sizes, stability and what a design may change
are in `android-components.md`, their tokens in `android-foundations.md`; accessibility, quality IDs and writing are in
`android-accessibility-writing.md`; P14–P27 are in `android-patterns-2.md`. Play currently requires new apps and updates to target **API 36** (from
2026-08-31; extension to 2026-11-01) `[Required · pol-tapi]`. No Android design-guide or Compose page read here shows a
change-log date; Play policy pages show only effective dates. Pages marked * in the table were read through a fetch
agent (WebFetch underneath), not directly.

**Tags.** **[Required]** Play policy · **[Guideline]** Android design guide or developer guidance · **[API]** documented
behaviour · **[Inferred]** my reading · **[Unchecked]** not confirmed at a source. Core app quality IDs are
`CAQ:<ID>`; adaptive app quality IDs are `AAQ<tier>:<ID>`. Every **Ask** line is [Inferred].

## Contents
- Structure, by window size (read first)
- P1 Splash screen and launch · P2 Onboarding · P3 Sign in, sign up, guest use · P4 Account management and deletion
- P5 Permissions · P6 Notifications · P7 Main navigation and back · P8 List and detail · P9 Search
- P10 Forms and text input · P11 Settings · P12 Sheets and dialogs · P13 Confirmations, destructive actions, undo
- P14 to P27 (feedback, loading, empty, errors and offline, purchases, review, sharing, photos, location, Google Pay,
  help, editing and drafts, charts, widgets) continue in `android-patterns-2.md`
- Not found or unchecked

## Sources
| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| dg-onb | Onboarding (design guide) | https://developer.android.com/design/ui/mobile/guides/patterns/onboarding | no date | 2026-11-30 |
| dg-pk | User authentication with passkeys | https://developer.android.com/design/ui/mobile/guides/patterns/passkeys | no date | 2026-11-30 |
| dg-notif | Notifications (design guide) | https://developer.android.com/design/ui/mobile/guides/home-screen/notifications | no date | 2026-11-30 |
| dg-set | Settings (design guide) | https://developer.android.com/design/ui/mobile/guides/patterns/settings | no date | 2026-11-30 |
| dg-pb | Predictive back design | https://developer.android.com/design/ui/mobile/guides/patterns/predictive-back | no date | 2026-11-30 |
| dg-nav | Layouts and navigation patterns | https://developer.android.com/design/ui/mobile/guides/layout-and-content/layout-and-nav-patterns | no date | 2026-11-30 |
| dg-adapt | Adapt layouts | https://developer.android.com/design/ui/mobile/guides/layout-and-content/adapt-layout | no date | 2026-11-30 |
| dg-common | Common layouts | https://developer.android.com/design/ui/mobile/guides/layout-and-content/common-layouts | no date | 2026-11-30 |
| dg-ios | Translate iOS designs to Android | https://developer.android.com/design/ui/mobile/guides/foundations/translate-designs | no date | 2026-12-01 |
| dg-e2e* | Edge-to-edge design | https://developer.android.com/design/ui/mobile/guides/layout-and-content/edge-to-edge | no date | 2026-11-30 |
| wsc | Use window size classes | https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes | no date | 2026-11-30 |
| canon | Canonical layouts (Compose) | https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts | no date | 2026-11-30 |
| navsuite | Build adaptive navigation | https://developer.android.com/develop/ui/compose/layouts/adaptive/build-adaptive-navigation | no date | 2026-11-30 |
| navp | Principles of navigation | https://developer.android.com/guide/navigation/principles | no date | 2026-11-30 |
| navg* | Navigation guide; Navigation and Navigation 3 releases | https://developer.android.com/guide/navigation · https://developer.android.com/jetpack/androidx/releases/navigation · https://developer.android.com/jetpack/androidx/releases/navigation3 | Navigation 2.10.2 (2026-09-23, maintenance mode); Navigation 3 1.2.2 (2026-11-18) | 2026-11-30 |
| pbdev | Add support for the predictive back gesture | https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture | no date | 2026-12-01 |
| pbcompose | Add predictive back animations (Compose) | https://developer.android.com/develop/ui/compose/system/predictive-back-setup | no date | 2026-12-01 |
| swipe | `SwipeToDismissBox` (API reference) | https://developer.android.com/reference/kotlin/androidx/compose/material3/SwipeToDismissBox.composable | `material3` | 2026-12-01 |
| applang | Per-app language preferences | https://developer.android.com/guide/topics/resources/app-languages | Android 13; AppCompat ≥ 1.6.0 | 2026-12-01 |
| caq | Core app quality | https://developer.android.com/docs/quality-guidelines/core-app-quality | no date | 2026-11-30 |
| aaq | Adaptive app quality, tiers 3, 2, 1 | https://developer.android.com/docs/quality-guidelines/adaptive-app-quality (/tier-3, /tier-2, /tier-1) | archive: Tier 2 of 2026-04-07 superseded | 2026-11-30 |
| cm | Credential Manager | https://developer.android.com/identity/sign-in/credential-manager | `androidx.credentials` 1.6.0-beta03 in the page | 2026-11-30 |
| pkdev | Passkeys (identity) | https://developer.android.com/identity/passkeys | no date | 2026-11-30 |
| siwg | Sign in with Google (Credential Manager) | https://developer.android.com/identity/sign-in/credential-manager-siwg | no date | 2026-11-30 |
| perm | Request runtime permissions | https://developer.android.com/training/permissions/requesting | no date | 2026-11-30 |
| notifperm | Notification runtime permission | https://developer.android.com/develop/ui/views/notifications/notification-permission | no date | 2026-11-30 |
| splash | Splash screens | https://developer.android.com/develop/ui/views/launch/splash-screen | `core-splashscreen` 1.2.0 | 2026-11-30 |
| offline | Build an offline-first app | https://developer.android.com/topic/architecture/data-layer/offline-first | no date | 2026-11-30 |
| share | Send simple data to other apps | https://developer.android.com/training/sharing/send | no date | 2026-11-30 |
| picker | Photo picker | https://developer.android.com/training/data-storage/shared/photo-picker | `androidx.activity` ≥ 1.7.0 | 2026-11-30 |
| partial* | Partial photo and video access (Android 14) | https://developer.android.com/about/versions/14/changes/partial-photo-video-access | Android 14 | 2026-11-30 |
| loc* | Location permissions; Location button | https://developer.android.com/develop/sensors-and-location/location/permissions · https://developer.android.com/guide/topics/permissions/private-alternatives/location-button | Android 17 (API 37) | 2026-11-30 |
| text* | Autofill; user input; keyboard animations; insets | https://developer.android.com/develop/ui/compose/text/autofill · /text/user-input · /system/keyboard-animations · /system/insets | Compose 1.13 deprecations | 2026-11-30 |
| comp* | Compose components: snackbar, dialog, bottom sheets, pull to refresh, search bar, tooltip, progress | https://developer.android.com/develop/ui/compose/components/ (snackbar, dialog, bottom-sheets, pull-to-refresh, search-bar, tooltip, progress) | no date | 2026-11-30 |
| sem* | Compose accessibility: semantics | https://developer.android.com/develop/ui/compose/accessibility/semantics | no date | 2026-11-30 |
| pol-ud* | Play policy: User Data (incl. Account Deletion Requirement) | https://support.google.com/googleplay/android-developer/answer/10144311 | no date | 2026-11-30 |
| pol-perm* | Play policy: Permissions and APIs that access sensitive information; preview of 2027 changes | https://support.google.com/googleplay/android-developer/answer/16558241 · https://support.google.com/googleplay/android-developer/answer/16909972 | effective 2027-01-27, 2027-04-14, 2027-08-25 items | 2026-11-30 |
| pol-tapi* | Play target API level requirements | https://support.google.com/googleplay/android-developer/answer/11926878 | API 36 from 2026-08-31 | 2026-11-30 |

## Structure, by window size
| Width class | Breakpoint | Panes | Primary navigation |
|---|---|---|---|
| Compact | < 600 dp (99.96 % of phones in portrait) | one | navigation bar (3–5 destinations) or modal drawer |
| Medium | 600–840 dp (tablets portrait, unfolded inner displays portrait) | one or two | rail, or horizontal items |
| Expanded | 840–1200 dp (tablets landscape) | two (list-detail, supporting pane) | rail (expandable), or permanent drawer |
| Large / extra-large | 1200–1600 / ≥ 1600 dp | multiple | as expanded |
Sources: breakpoints `[API · wsc]`; panes `[Guideline · dg-adapt]`; navigation `[Guideline · dg-nav, navsuite]`.
- Height classes: compact < 480 dp (phones in landscape), medium 480–900, expanded ≥ 900; with a medium width and
  compact height "two pane layouts are not practical" `[API · wsc]`.
- Size classes come from the window, not the device, and change while the app runs (rotation, folding, split screen,
  desktop windows); never write device ("isTablet") logic `[API · wsc]`.
- Design expanded first for a phone app that exists, then decide medium `[Guideline · wsc]`. Never lock to portrait
  `[Guideline · dg-adapt]`: for apps targeting API 36, on screens at least 600dp wide, the system ignores the lock and
  the app fills the window (`android-structures.md`, from the Android 16 behaviour changes); `AAQ3:Config_Changes`, `CAQ:Fullscreen_Display`.
- Max widths everywhere: buttons, text fields and bottom sheets never stretch full width on large screens
  `[Guideline · dg-adapt]`, `AAQ2:UI_Secondary_Elements`. A bottom sheet may become a side sheet `[Guideline · dg-adapt]`.
- Android draws app bars with titles start-aligned, an Up arrow on child screens, icons (not "Cancel"/"Done" text) to
  dismiss, and fewer dividers and no chevrons in lists `[Guideline · dg-ios]`. Phone frames: 412 dp, also test 360 dp;
  16 dp margins on small screens; 8 dp grid for components, 4 dp for type and icons `[Guideline · dg-ios]`.
- Edge to edge: content and backgrounds run under the system bars, text and buttons are inset; no tap or drag targets
  in gesture insets `[Guideline · dg-e2e, dg-pb]`. Enforced on Android 15+ once the app targets SDK 35 `[API · text]`.

## P1. Splash screen and launch
- **Use.** The system splash (Android 12+) on cold and warm starts, never on hot starts: window background colour,
  centred app icon, then the app `[API · splash]`. No splash screen of the app's own: one made for Android 11 or
  lower migrates to the `SplashScreen` library `[API · splash]`.
- **Build with.** `SplashScreen` compat library `androidx.core:core-splashscreen:1.2.0` (from API 23),
  `installSplashScreen()`, `setKeepOnScreenCondition` for a short local load
  (https://developer.android.com/develop/ui/views/launch/splash-screen) `[API · splash]`.
- **Rules.** Icon with background 240×240 dp inside a 160 dp circle; without background 288×288 dp inside 192 dp;
  branded image 200×80 dp, but "the design guidelines recommend against using a branding image"; one opaque background
  colour, light and dark; animated icon ≤ 1,000 ms on phones, start delay ≤ 166 ms `[API · splash]`. App visible or
  progress shown within 2 s, `CAQ:App_Startup_Time` `[Guideline · caq]`.
- **States.** Cold start, warm start, returning (state restored, `CAQ:State_Preservation`), slow start (looping icon).
- **Larger windows.** Same system splash; nothing for a design to change [Inferred].
- **Mistakes.** A custom splash Activity (migrate to the library) `[API · splash]`; a logo or slogan screen; a spinner
  after the splash ("no additional spinners are needed") `[API · splash]`.
- **Ask.** What is the first screen (the fixed start destination, P7)? Must anything load before it can show?

## P2. Onboarding
- **Use.** Contextual, just-in-time onboarding by default; a welcome walkthrough only when registration gates all
  content or a preview is impossible `[Guideline · dg-onb]`. First ask whether a walkthrough is needed at all; motion
  cues or in-context tooltips often do it `[Guideline · dg-onb]`.
- **Build with.** Rich tooltips (`TooltipBox`), dialogs and sheets for feature discovery; steppers, pagers or progress
  indicators for progress `[Guideline · dg-onb]`.
- **Rules.** Show value before asking for an account or a permission; a walkthrough always has "a clear and persistent
  option to skip or login immediately"; let people skip and resume, and say what happens to progress; collect only
  critical data; break long setup into steps, but not one input per screen; prime each permission at its moment of
  need `[Guideline · dg-onb]`. In-app disclosure before collecting personal data outside expectations
  `[Required · pol-ud]`.
- **States.** First run, skipped (where it lives later), resumed mid-way, offline first run, permission denied in setup.
- **Larger windows.** Containment and a maximum width for forms and blocks; buttons and inputs never stretch across
  the screen `[Guideline · dg-onb]`.
- **Mistakes.** Static slides instead of a preview of real content; progress shown as decoration (a changing
  illustration); a bulk permission request at start; a long scrolling form `[Guideline · dg-onb]`.
- **Ask.** What must happen before first use, and what can wait until the feature is used? What would a preview show?

## P3. Sign in, sign up and guest use
- **Use.** Credential Manager's system bottom sheet (passkeys, saved passwords, Sign in with Google in one list) plus
  a persistent "Sign in with Google" button, because the sheet is dismissible, hides accounts needing
  re-authentication and does not appear without a Google Account `[API · siwg]`. Passkeys as the default way to sign
  up, with a way to sign up without one `[Guideline · dg-pk]`.
- **Build with.** `CredentialManager` (`androidx.credentials`; passkeys need Android 9, API 28; passwords and Sign in
  with Google from API 19) https://developer.android.com/identity/sign-in/credential-manager; Digital Asset Links
  with the website; Restore Credentials for new devices `[API · cm, pkdev]`. Passkey icon from Google's Material
  Symbols, filled `[Guideline · dg-pk]`.
- **Rules.** "Don't display a separate button or link to trigger each" sign-in method; don't list all sign-up options
  together as the default; show passkey benefits before creating one; button "Create a passkey"; confirm creation;
  write "Sign in", not "Log in" `[Guideline · dg-pk]`. Offer passkey creation after password sign-in, at password
  reset and in account settings `[Guideline · dg-pk]`. Recovery ("Forgot password") easy to find; state password
  requirements in the field's native `supportingText` (never floating web-style pills); never prefill a password; mask
  sensitive input `[Guideline · dg-onb]`. When displaying persistent federated sign-in buttons alongside Credential
  Manager, stack them full-width (`≥ 48 dp` height, official brand mark) rather than squeezing them side by side. On
  auth, recovery, and short single-step screens, anchor the primary CTA (`Continue`, `Send Reset Link`, `Create
  Account`) and account-switch link at the **bottom thumb zone** (`Scaffold` `bottomBar` / `imePadding()`) rather than
  leaving it floating in the upper half above empty space; keep *Sign Out* inside Profile/Settings, never mid-screen
  beside a primary home CTA.
  `CAQ:Credential_Manager`,
  `CAQ:Autofill_Hints`, `CAQ:App_Logins_Restoration`, `CAQ:Biometric_Authentication` (for financial or sensitive data)
  `[Guideline · caq]`.
- **Guest use.** No Android page covers a guest mode; the onboarding guide only asks whether content can be reached
  before registering `[Guideline · dg-onb]`. [Inferred] Let the app work without an account where it can, and ask at the
  first feature that needs one.
- **States.** Sheet shown, dismissed (button remains), no credential (`NoCredentialException`), passkey declined, wrong
  password, recovery, account selector with several accounts or providers, signed in silently `[API · cm]`.
- **Larger windows.** Form at a maximum width; the system sheet is drawn by the system [Inferred].
- **Mistakes.** A wall of provider buttons; a network call before the sheet appears ("don't introduce unexpected wait
  times") `[API · cm]`; terms other than "Create a passkey", "Sign in", "delete" `[Guideline · dg-pk]`.
- **Ask.** Does the core need an account? Which methods will the backend accept? Is there a website to link
  (asset links)? What does a guest keep after signing up?

## P4. Account management and deletion
- **Use.** An Account screen with the sign-in methods, a passkeys section and a discoverable delete path [Inferred from
  `dg-pk`, `pol-ud`]; Settings avoids account management `[Guideline · dg-set]`.
- **Build with.** Ordinary list screens (P11); passkey list shows the password manager's name and icon, creation and
  last-use dates, and "delete" `[Guideline · dg-pk, cm]`.
- **Rules.** An app that creates accounts must offer deletion "from within your app and outside of your app", the
  outside one a web resource linked in Play Console; deletion removes the associated data; deactivating or freezing
  "does not qualify"; say what is retained and why `[Required · pol-ud]`. Keep settings reachable when signed out if
  combined with Account `[Guideline · dg-set]`. Settings should avoid account management, which belongs elsewhere
  `[Guideline · dg-set]`. Don't highlight the device a passkey was made on `[Guideline · dg-pk]`.
- **States.** Re-authentication, confirm (P13), deleting, scheduled, failed, done and signed out.
- **Larger windows.** List-detail: account sections as the list, each section as the detail `[Guideline · dg-set]`.
- **Mistakes.** Delete only by email or support; "deactivate" offered as deletion `[Required · pol-ud]`.
- **Ask.** What is deleted, what is kept by law, how long? Immediate or grace period? Where is the web deletion page?

## P5. Permissions
- **Use.** Ask in context, when the person starts the feature; first ask whether a permission is needed at all: the
  photo picker, the location button and system intents avoid one `[Guideline · perm]`.
- **Build with.** System dialogs via `ActivityResultContracts.RequestPermission` (dialog not customisable);
  `shouldShowRequestPermissionRationale()` decides whether to show the app's own rationale
  (https://developer.android.com/training/permissions/requesting) `[API · perm]`. `LocationButton`
  (`androidx.core.locationbutton`, Compose experimental) `[API · loc]`; photo picker (P21).
- **Rules.** "Don't block the user"; a rationale always has a cancel or "no thanks"; degrade gracefully, be specific
  about what is unavailable, no full-screen warnings; no nagging and no link to system settings to change their mind;
  denying "more than once" is a permanent denial; one-time grants ("Only this time") for location, microphone, camera
  (Android 11) `[Guideline · perm]`. `CAQ:Runtime_Permissions`, `CAQ:Permission_Rationale`, `CAQ:Graceful_Degradation`,
  `CAQ:Minimize_Permissions` `[Guideline · caq]`. Prominent in-app disclosure immediately before the runtime request where collection is
  unexpected (for example background), with an affirmative consent action; leaving the screen is not consent
  `[Required · pol-ud]`. Minimum scope: coarse before fine, foreground before background; background location needs a
  declaration and core justification `[Required · pol-perm]`. From 2027-01-27, apps targeting API 37+ "must use the
  Android location button for one-time or infrequent location requests"; contacts through the Contact Picker unless
  broad access is core `[Required · pol-perm]`. Photos: `READ_MEDIA_IMAGES`/`VIDEO` only if system pickers cannot serve
  core use, with a declaration `[Required · pol-perm]`. Partial access (Android 14): show what was granted and offer a
  control to select more `[API · partial]`.
- **States.** Not asked, rationale shown, granted, one-time, partial (photos), approximate, denied, permanently denied,
  revoked while running (process restarts), auto-reset after months unused `[API · perm]`.
- **Larger windows.** Same system dialog; the rationale is a dialog or inline card, not a full screen [Inferred].
- **Mistakes.** Asking at launch; a pre-prompt that cannot be dismissed; blocking the app after a refusal; asking for
  fine location when coarse works `[Guideline · perm]`, `[Required · pol-perm]`.
- **Ask.** Which action triggers each permission? What works without it? Can a picker or the location button replace it?

## P6. Notifications
- **Use.** Brief, timely information while the app is not in use; one channel per kind `[Guideline · dg-notif]`.
- **Build with.** `NotificationCompat` templates: standard, big text, big picture, progress, media, messaging
  (`MessagingStyle`), call (`CallStyle`); channels with importance HIGH, DEFAULT, LOW, MIN; categories; groups
  (https://developer.android.com/design/ui/mobile/guides/home-screen/notifications) `[Guideline · dg-notif]`.
  `POST_NOTIFICATIONS` (Android 13, API 33): off by default for new installs `[API · notifperm]`.
- **Rules.** Ask after the person knows the app and from their action (bell, follow, order); a dismissible contextual
  rationale first; don't show the system dialog if they dismissed it `[Guideline · dg-notif, notifperm]`. Title
  ≤ 30 characters, no app name; text ≤ 40 characters; up to three actions; no action that repeats tapping the body;
  tapping opens the related screen; large icon circular for people, square otherwise, never branding; set lock-screen
  visibility public, private or secret `[Guideline · dg-notif]`. Never: ads for another product ("strictly prohibited"
  by Play), before first open, re-engagement without value, rating requests, sync, self-recoverable errors, holiday
  greetings `[Guideline · dg-notif]`. `CAQ:Notification_Quality`, `CAQ:Conversation_Quality`. Offer notification options
  in settings `[Guideline · dg-notif]`.
- **States.** Not asked, granted, denied, channel off, grouped, stale (cancel it), ongoing (foreground service, with a
  stop action).
- **Larger windows.** The system owns the shade [Inferred].
- **Mistakes.** One channel for everything; urgent importance on low-value content; app name in the title.
- **Ask.** Which events notify and how urgent is each? Which channels? Where does each tap land? First good moment?

## P7. Main navigation and back
- **Use.** Compact: `NavigationBar` with 3–5 top-level destinations; a modal drawer for more, though less ideal;
  medium and expanded: navigation rail, never the bottom bar on large screens; tabs and the bottom app bar as
  secondary navigation `[Guideline · dg-nav]`. Primary navigation stays on parent screens `[Guideline · dg-ios]`.
- **Build with.** `NavigationSuiteScaffold` (`material3-adaptive-navigation-suite`): bar when width or height is
  compact or in tabletop posture, rail otherwise; can be set to a drawer on expanded
  (https://developer.android.com/develop/ui/compose/layouts/adaptive/build-adaptive-navigation) `[API · navsuite]`.
  Navigation library: the guide says "use Navigation Compose" for Compose apps, while Navigation Compose's release page
  says it is "in maintenance mode" and Navigation 3 is stable at 1.2.2 `[API · navg]`. Back: system back plus
  `BackHandler` / `PredictiveBackHandler` (`activity-compose` ≥ 1.8.0) `[API · pbdev]`.
- **Rules.** A fixed start destination, the last screen before leaving; Up never exits the app and is absent on the
  start destination; Up and Back are identical inside the task; a deep link builds a realistic back stack
  `[Guideline · navp]`. Predictive back "is enabled by default"; an app opts out with
  `android:enableOnBackInvokedCallback="false"`, app-wide or per activity. On Android 15+ the back-to-home,
  cross-activity and cross-task animations show for apps "that have opted in to the predictive back gesture", which pbcompose words as
  apps migrated to the supported back APIs (AndroidX Activity ≥ 1.6.0); a callback enabled for business logic or
  logging stops them `[API · pbdev, pbcompose]`. Opted in = migrated and not opted out `[Inferred]`. In-app custom back previews: scale to 90 %, 8 dp margins, fade through at 35 % `[Guideline · dg-pb]`.
  `CAQ:Back_Button_Nav` (no on-screen back prompts of the app's own), `CAQ:Back_Gesture_Nav`. Settings after all other
  drawer items except Help & Feedback, never named "Options" or "Preferences" `[Guideline · dg-set]`.
- **States.** Selected destination, badges, each destination's stack, deep-link entry, restored after process death.
- **Larger windows.** Rail on medium and expanded, expanding into a panel on larger sizes; a cover screen may use a
  rail too `[Guideline · dg-nav]`, `AAQ2:Responsive_adaptive_layouts`.
- **Mistakes.** iOS's "More" tab; a back button drawn in the app bar on top-level screens; the same bottom bar on a
  tablet `[Guideline · dg-ios, dg-nav]`; touch targets under gesture insets `[Guideline · dg-pb]`.
- **Ask.** What are the 3–5 equal top-level areas? Which is the start destination? Navigation 3 or Navigation Compose
  (the engineers' decision, on these two sources)?

## P8. List and detail
- **Use.** A list of items that open a detail; compact shows one pane, back returns to the list `[API · canon]`.
- **Build with.** `LazyColumn` of `ListItem`; `NavigableListDetailPaneScaffold`, or with Navigation 3 its
  `ListDetailSceneStrategy` ([android-structures.md](android-structures.md) › Canonical layouts); `ListDetailPaneScaffold` with `rememberListDetailPaneScaffoldNavigator`
  (https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts) `[API · canon]`;
  `PullToRefreshBox` `[API · comp]`; swipe actions with `SwipeToDismissBox` ("can be dismissed by swiping left or
  right"; each direction can be turned off) `[API · swipe]` (see `android-components.md`).
- **Rules.** Every swipe action also reachable without a gesture: a visible button or a semantics custom action
  `[Guideline · sem]`; `CAQ:State_Preservation` keeps the scroll position `[Guideline · caq]`; `AAQ3:Config_Changes`
  `[Guideline · aaq]`.
- **States.** Loading, empty (P16), error (P17), refreshing, paginating, item removed with undo (P13), offline cache,
  detail placeholder on expanded.
- **Larger windows.** Expanded shows both panes, the list marking the selected item; narrowing keeps the detail;
  widening from list only shows a placeholder detail `[API · canon]`. Medium shows one pane `[API · canon]`.
- **Mistakes.** Delete only by swipe `[Guideline · sem]`; iOS chevrons and dividers on every row `[Guideline · dg-ios]`.
- **Ask.** What opens from a row? Which row actions, and their non-swipe route? What shows before a selection?

## P9. Search
- **Use.** A search bar at the top when "search is the primary focus of your app"; expands full screen on compact
  `[Guideline · comp]`. Otherwise a search icon in the top app bar [Inferred].
- **Build with.** `SearchBar` with `SearchBarState` (stable since Material3 1.4.0; the older overloads are deprecated, see
  `android-components.md`) and `SearchBarDefaults.InputField`; docked and app-bar variants in
  `android-components.md` (https://developer.android.com/develop/ui/compose/components/search-bar) `[API · comp]`.
- **Rules.** Esc clears search text or focus, `AAQ2:Keyboard_Exit`; predictive back collapses the search
  `[Guideline · dg-pb]`.
- **States.** Idle, focused with recents or suggestions, typing, loading, no results, error, results.
- **Larger windows.** A docked search bar with a dropdown of results instead of a full-screen takeover [Unchecked].
- **Mistakes.** A search screen pushed as a new destination when a search bar would do [Inferred].
- **Ask.** Is search the app's heart or a filter of one list? Recents, suggestions, filters? Can history be cleared?

## P10. Forms and text input
- **Use.** Filled or outlined Material text fields; break long forms into steps; group related fields
  `[Guideline · dg-onb]`.
- **Build with.** `TextField` / `OutlinedTextField` on `TextFieldState`; `SecureTextField` for passwords; keyboard
  options (`keyboardType`, `imeAction`, capitalisation); autofill through `contentType` semantics (`Username`,
  `NewPassword`…) (https://developer.android.com/develop/ui/compose/text/autofill); `imePadding` /
  `WindowInsets.ime` `[API · text]`. Value-based fields are deprecated from Compose 1.13 `[API · text]`.
- **Rules.** Ask only what is needed; state requirements; never prefill passwords `[Guideline · dg-onb]`.
  `CAQ:Autofill_Hints`. `ImeAction.Next` moves focus, `Done` closes the keyboard `[API · text]`. Typed text survives
  rotation, folding and resizing, `AAQ3:Config_Changes`; external keyboard works, `AAQ3:Keyboard_Input`; Enter sends in
  communication apps, `AAQ2:Keyboard_Send`. Confirm before discarding a form on back `[API · pbdev]`.
- **States.** Empty, focused, filled, error with supporting text, disabled, autofilled, keyboard open, largest font.
- **Larger windows.** Maximum width; fields never stretch `[Guideline · dg-adapt]`, `AAQ2:UI_Secondary_Elements`.
- **Mistakes.** One input per screen; guessable password rules hidden; fields hidden behind the keyboard [Inferred].
- **Ask.** For each field: content, keyboard, autofill type, when validated, required or optional?

## P11. Settings
- **Use.** Infrequent preferences only; frequent options live beside their feature; respect system settings, which
  the app must not copy or override `[Guideline · dg-set]`.
- **Build with.** List or list-detail layout of Material list items with switches, checkboxes, radio buttons in a
  dialog or child screen, sliders, date and time pickers; a Quick Settings tile for frequent toggles
  `[Guideline · dg-set]`.
- **Rules.** Neutral, low-risk, battery-friendly defaults; group with headings; 15 or more settings get subscreens;
  the row label matches the subscreen title; dependent settings sit below their parent with the reason they are off;
  no radio buttons for on/off; no version or licence info, no account management, no device-level duplicates; Settings
  in the overflow or drawer after everything but Help & Feedback; reachable when signed out `[Guideline · dg-set]`.
  Per-app language lives in system settings (Android 13); an optional in-app picker uses the public APIs
  (`AppCompatDelegate.setApplicationLocales` or `LocaleManager`), which sync with system settings `[API · applang]`.
- **States.** Default, changed, dependent disabled, controlled by the system.
- **Larger windows.** List-detail: overview as list, subscreens as detail; never full-width single-pane rows
  `[Guideline · dg-set]`.
- **Mistakes.** Settings as a top-level tab without reason; "Options"; labels "Don't…"; generic verbs `[Guideline · dg-set]`.
- **Ask.** Which options are truly needed, and which belong to the system?

## P12. Sheets and dialogs
- **Use.** `AlertDialog` to confirm, request input or choose from a list `[API · comp]`; a full-screen dialog for a
  focused, larger task (iOS's full sheets translate to it) `[Guideline · dg-ios]`; `ModalBottomSheet` for supporting
  content, action and share sheets `[Guideline · dg-ios, dg-common]`.
- **Build with.** `AlertDialog`, `Dialog`, `ModalBottomSheet` (`SheetState`) (https://developer.android.com/develop/ui/compose/components/dialog,
  /bottom-sheets) `[API · comp]`. Close icon on a full-screen dialog `[Guideline · dg-ios]`.
- **Rules.** Sheet has a `paneTitle`; Esc closes dialogs and sheets, `AAQ2:Keyboard_Exit`; back dismisses with a
  predictive animation `[Guideline · dg-pb]`.
- **States.** Open, partially expanded, keyboard open, dismiss with unsaved input.
- **Larger windows.** Bottom sheets get a maximum width or become side sheets; small modals don't cover the screen
  `[Guideline · dg-adapt]`, `AAQ2:UI_Secondary_Elements`.
- **Mistakes.** iOS "Cancel / Done" text in a sheet's top corners; a dialog for a routine choice [Inferred].
- **Ask.** Short self-contained task (sheet or dialog) or part of the main path (new screen)?

## P13. Confirmations, destructive actions and undo
- **Use.** After a reversible action, a `Snackbar` with Undo; before an irreversible one, a dialog [Inferred from
  `comp` and `offline`].
- **Build with.** `SnackbarHost` / `Snackbar`, `SnackbarDuration` (`Short` default, `Long`, `Indefinite`); results
  `ActionPerformed` or `Dismissed` `[API · comp]`; `AlertDialog`.
- **Rules.** Snackbar uses include "action confirmation with Undo" `[Guideline · comp]`; prefer non-modal feedback over
  dialogs for minor confirmations `[Guideline · dg-onb]`. Ctrl+Z / undo shortcuts, `AAQ2:Keyboard_Shortcuts`.
- **States.** Pending (undo available), committed, failed.
- **Larger windows.** Snackbar stays bottom-anchored to its pane [Unchecked].
- **Mistakes.** A confirm dialog for every delete [Inferred].
- **Ask.** Can the server undo it? How long is the undo window?

## Not found or unchecked
- Docked or expanded search on larger windows; the `SwipeToDismissBox` guide page (404; its API reference was read).
- Edge-to-edge opt-out removal at SDK 36 (not stated on the insets page).
- Play's account-deletion help article (13327111), prominent-disclosure article (11150561) and entry page 16810878
  (returned no policy text) not read.
- Guest mode: no Android source.
- Material pages on m3.material.io were not read, by the brief's rule.
