# Android patterns: the native form of each common need

**Scope and versions.** Phones (compact) first, with what changes on medium (600–840 dp) and expanded (840–1200 dp)
windows. Components are Compose Material3 **1.5.0** (2026-11-18); their sizes, stability and what a design may change
are in `android-components.md`, their tokens in `android-foundations.md`; accessibility, quality and writing are in
`android-accessibility-writing.md`; P14–P29 are in `android-patterns-2.md`. Play currently requires new apps and updates
to target **API 36** (from 2026-08-31; extension to 2026-11-01) (required by the store).

**Marks.** **(required by the store)**: Google Play policy, the app can be rejected without it. **(not certain)**: not
confirmed, say so when a design depends on it. **Ask** lines are what to settle with the owner before drawing.

## Contents
- Structure, by window size (read first)
- P1 Splash screen and launch · P2 Onboarding · P3 Sign in, sign up, guest use · P4 Account management and deletion
- P5 Permissions · P6 Notifications · P7 Main navigation and back · P8 List and detail · P9 Search
- P10 Forms and text input · P11 Settings · P12 Sheets and dialogs · P13 Confirmations, destructive actions, undo
- P14 to P29 (feedback, loading, empty, errors and offline, purchases, review, sharing, photos, location, Google Pay,
  help, editing and drafts, charts, widgets, Live Updates, AI) continue in `android-patterns-2.md`
- Not certain: say so when a design depends on it

## Structure, by window size
| Width class | Breakpoint | Panes | Primary navigation |
|---|---|---|---|
| Compact | < 600 dp (99.96 % of phones in portrait) | one | navigation bar (3–5 destinations), or the modal expanded rail from a menu icon for more |
| Medium | 600–840 dp (tablets portrait, unfolded inner displays portrait) | one (recommended) or two | rail with one pane; navigation bar with horizontal items with two |
| Expanded | 840–1200 dp (tablets landscape) | two (list-detail, supporting pane) | rail (expandable) |
| Large / extra-large | 1200–1600 / ≥ 1600 dp | multiple | as expanded |

Drawers are no longer recommended.

- Height classes: compact < 480 dp (phones in landscape), medium 480–900, expanded ≥ 900. A phone in
  landscape is usually expanded in width: two panes only if both are short.
- Size classes come from the window, not the device, and change while the app runs (rotation, folding, split screen,
  desktop windows); never write device ("isTablet") logic.
- Design expanded first for a phone app that exists, then decide medium. Never lock to portrait: for apps targeting API
  36, on screens at least 600dp wide, the system ignores the lock and the app fills the window
  (`android-structures.md`).
- Max widths everywhere: buttons, text fields and bottom sheets never stretch full width on large screens. From
  medium, a bottom sheet may become a side sheet.
- Android draws app bars with titles start-aligned, an Up arrow on child screens, icons (not "Cancel"/"Done" text) to
  dismiss, and fewer dividers and no chevrons in lists. Phone frames: 412 dp, also test 360 dp;
  16 dp margins on small screens; 8 dp grid for components, 4 dp for type and icons.
- Edge to edge: content and backgrounds run under the system bars, text and buttons are inset; no tap or drag targets
  in gesture insets. Enforced on Android 15+ once the app targets SDK 35.

## P1. Splash screen and launch
- **Use.** The system splash (Android 12+) on cold and warm starts, never on hot starts: window background colour,
  centred app icon, then the app. No splash screen of the app's own: one made for Android 11 or
  lower migrates to the `SplashScreen` library.
- **Build with.** `SplashScreen` compat library `androidx.core:core-splashscreen:1.2.0` (from API 23),
  `installSplashScreen()`, `setKeepOnScreenCondition` for a short local load.
- **Rules.** Icon with background 240×240 dp inside a 160 dp circle; without background 288×288 dp inside 192 dp;
  branded image 200×80 dp, but better none; one opaque background colour, light and dark; animated icon ≤ 1,000 ms on
  phones, start delay ≤ 166 ms. App visible or progress shown within 2 s.
- **States.** Cold start, warm start, returning (state restored), slow start (looping icon).
- **Larger windows.** Same system splash; nothing for a design to change.
- **Mistakes.** A custom splash Activity (migrate to the library); a logo or slogan screen; a spinner after the splash.
- **Ask.** What is the first screen (the fixed start destination, P7)? Must anything load before it can show?

## P2. Onboarding
- **Use.** Contextual, just-in-time onboarding by default; a welcome walkthrough only when registration gates all
  content or a preview is impossible. First ask whether a walkthrough is needed at all; motion
  cues or in-context tooltips often do it.
- **Build with.** Rich tooltips (`TooltipBox`), dialogs and sheets for feature discovery; steppers, pagers or progress
  indicators for progress.
- **Rules.** Show value before asking for an account or a permission; a walkthrough always shows a clear way to skip it
  or sign in at once; let people skip and resume, and say what happens to progress; collect only critical data; break
  long setup into steps, but not one input per screen; prime each permission at its moment of need. In-app disclosure
  before collecting personal data outside expectations (required by the store).
- **States.** First run, skipped (where it lives later), resumed mid-way, offline first run, permission denied in setup.
- **Larger windows.** Containment and a maximum width for forms and blocks; buttons and inputs never stretch across
  the screen.
- **Mistakes.** Static slides instead of a preview of real content; progress shown as decoration (a changing
  illustration); a bulk permission request at start; a long scrolling form.
- **Ask.** What must happen before first use, and what can wait until the feature is used? What would a preview show?

## P3. Sign in, sign up and guest use
- **Where.** A modal bottom sheet or a pushed screen when it is asked for at a feature; the first screen, with no way
  out, only when nothing works without an account.
- **Use.** Credential Manager's system bottom sheet (passkeys, saved passwords, Sign in with Google in one list) plus
  a persistent "Sign in with Google" button, because the sheet is dismissible, hides accounts needing
  re-authentication and does not appear without a Google Account. Passkeys as the default way to sign
  up, with a way to sign up without one.
- **Build with.** `CredentialManager` (`androidx.credentials`; passkeys need Android 9, API 28; passwords and Sign in
  with Google from API 19); Digital Asset Links with the website; Restore Credentials for new devices. Passkey icon from
  Google's Material Symbols, filled.
- **Rules.** One system sheet for every method and one persistent button (Google's); more only for a provider the
  product needs, never a wall of them; don't list all sign-up options together as the default;
  show passkey benefits before creating one; button "Create a passkey"; confirm creation; write "Sign in", not "Log in".
  Offer passkey creation after password sign-in, at password reset and in account settings. Recovery ("Forgot password")
  easy to find; state password requirements in the field's native `supportingText` (never floating web-style pills);
  never prefill a password; mask sensitive input. When displaying persistent federated sign-in buttons alongside
  Credential Manager, stack them full-width (`≥ 48 dp` height, official brand mark) rather than squeezing them side by
  side. On auth, recovery, and short single-step screens, anchor the primary CTA (`Continue`, `Send Reset Link`,
  `Create Account`) and account-switch link at the **bottom thumb zone** (`Scaffold` `bottomBar` / `imePadding()`)
  rather than leaving it floating in the upper half above empty space; keep *Sign Out* inside Profile/Settings, never
  mid-screen beside a primary home CTA. Restore the session on a new device; ask for biometrics
  for financial or sensitive data.
- **Guest use.** Android has no pattern of its own for a guest mode. Let the app work without an account where it can,
  and ask at the first feature that needs one.
- **States.** Sheet shown, dismissed (button remains), no credential (`NoCredentialException`), passkey declined, wrong
  password, recovery, account selector with several accounts or providers, signed in silently.
- **Larger windows.** Form at a maximum width; the system sheet is drawn by the system.
- **Mistakes.** A wall of provider buttons; a network call before the sheet appears (an unexpected wait); terms other
  than "Create a passkey", "Sign in", "delete".
- **Ask.** Does the core need an account? Which methods will the backend accept? Is there a website to link
  (asset links)? What does a guest keep after signing up?

## P4. Account management and deletion
- **Use.** An Account screen with the sign-in methods, a passkeys section and a discoverable delete path; Settings
  avoids account management.
- **Build with.** Ordinary list screens (P11); passkey list shows the password manager's name and icon, creation and
  last-use dates, and "delete".
- **Rules.** An app that creates accounts must offer deletion both inside the app and outside it, the outside one a web
  resource linked in Play Console; deletion removes the associated data; deactivating or freezing does not count; say
  what is retained and why (required by the store). Keep settings reachable when signed out if combined with Account.
  Settings should avoid account management, which belongs elsewhere. Don't highlight the device a passkey was made on.
- **States.** Re-authentication, confirm (P13), deleting, scheduled, failed, done and signed out.
- **Larger windows.** List-detail: account sections as the list, each section as the detail.
- **Mistakes.** Delete only by email or support; "deactivate" offered as deletion (required by the store).
- **Ask.** What is deleted, what is kept by law, how long? Immediate or grace period? Where is the web deletion page?

## P5. Permissions
- **Use.** Ask in context, when the person starts the feature; first ask whether a permission is needed at all: the
  photo picker, the location button and system intents avoid one.
- **Build with.** System dialogs via `ActivityResultContracts.RequestPermission` (dialog not customisable);
  `shouldShowRequestPermissionRationale()` decides whether to show the app's own rationale. `LocationButton`
  (`androidx.core.locationbutton`, Compose experimental); photo picker (P21).
- **Rules.** Never block the person; a rationale always has a cancel or "no thanks"; degrade gracefully, be specific
  about what is unavailable, no full-screen warnings; no nagging and no link to system settings to change their mind; a
  second denial is permanent; one-time grants ("Only this time") for location, microphone, camera (Android 11).
  Prominent in-app disclosure immediately before the runtime request where collection is unexpected (for example
  background), with an affirmative consent action; leaving the screen is not consent (required by the store). Minimum
  scope: coarse before fine, foreground before background; background location needs a declaration and core
  justification (required by the store). From 2027-01-27, apps targeting API 37+ must use the Android location button
  for one-time or infrequent location requests; contacts through the Contact Picker unless broad access is core
  (required by the store). Photos: `READ_MEDIA_IMAGES`/`VIDEO` only if system pickers cannot serve core use, with a
  declaration (required by the store). Partial access (Android 14): show what was granted and offer a control to select
  more.
- **States.** Not asked, rationale shown, granted, one-time, partial (photos), approximate, denied, permanently denied,
  revoked while running (process restarts), auto-reset after months unused.
- **Larger windows.** Same system dialog; the rationale is a dialog or inline card, not a full screen.
- **Mistakes.** Asking at launch; a pre-prompt that cannot be dismissed; blocking the app after a refusal; asking for
  fine location when coarse works (required by the store).
- **Ask.** Which action triggers each permission? What works without it? Can a picker or the location button replace it?

## P6. Notifications
- **Use.** Brief, timely information while the app is not in use; one channel per kind.
- **Build with.** `NotificationCompat` templates: standard, big text, big picture, progress, media, messaging
  (`MessagingStyle`), call (`CallStyle`); channels with importance HIGH, DEFAULT, LOW, MIN; categories; groups.
  `POST_NOTIFICATIONS` (Android 13, API 33): off by default for new installs.
- **Rules.** Ask after the person knows the app and from their action (bell, follow, order); a dismissible contextual
  rationale first; don't show the system dialog if they dismissed it. Title under 29 characters, no app name; collapsed
  text under 40, expanded under 80. Avoid variable text in the title: it is cut and does not expand; if it must be
  there, one more word at most beside it and a second version that fits. One or two actions (three is the system's
  limit); no action that repeats tapping the body; tapping opens the related screen; large icon circular for people,
  square otherwise, never branding; set lock-screen visibility public, private or secret. Never: ads for another product
  (forbidden by Play), before first open, re-engagement without value, rating requests, sync, self-recoverable errors,
  holiday greetings. Offer a way to turn that kind off in the notification or beside it, saying what is lost, and all
  the options in settings. SMS only for what is important or urgent: under 160 characters in Latin scripts, under 134 in
  others.
- **States.** Not asked, granted, denied, channel off, grouped, stale (cancel it), ongoing (foreground service, with a
  stop action).
- **Larger windows.** The system owns the shade.
- **Mistakes.** One channel for everything; urgent importance on low-value content; app name in the title.
- **Ask.** Which events notify and how urgent is each? Which channels? Where does each tap land? First good moment?

## P7. Main navigation and back
- **Use.** Compact: `NavigationBar` with 3–5 top-level destinations; for more, the modal expanded rail from a menu icon
  (not a modal drawer); medium: rail with one pane, or the bar with horizontal items with two or when height matters
  less than width; expanded and up: rail, never the bottom bar; tabs as secondary navigation. Primary navigation stays
  on parent screens.
- **Build with.** `NavigationSuiteScaffold` (`material3-adaptive-navigation-suite`): bar when width or height is compact
  or in tabletop posture, rail otherwise; can be set to a drawer on expanded. Navigation library: Navigation 3 (stable,
  1.2.2) or Navigation Compose (in maintenance mode); the design is the same. Back: system back plus `BackHandler` /
  `PredictiveBackHandler` (`activity-compose` ≥ 1.8.0).
- **Rules.** A fixed start destination, the last screen before leaving; Up never exits the app and is absent on the
  start destination; Up and Back are identical inside the task; a deep link builds a realistic back stack. Predictive
  back is on by default; an app opts out with `android:enableOnBackInvokedCallback="false"`, app-wide or per activity.
  On Android 15+ the back-to-home, cross-activity and cross-task animations show for apps migrated to the supported back
  APIs (AndroidX Activity ≥ 1.6.0) and not opted out; a callback enabled for business logic or logging stops them.
  In-app custom back previews: scale to 90 %, 8 dp margins, fade through at 35 %. Never a bar and a rail together, nor a
  bar and a toolbar; every item labelled in one or two words, never truncated (with larger text it wraps and the bar
  grows). Decide what returning to a destination does: keep its scroll, tab and search, or start afresh. No on-screen
  back prompts of the app's own. Settings after all other drawer items except Help & Feedback, never named "Options" or
  "Preferences".
- **States.** Selected destination, badges, each destination's stack, deep-link entry, restored after process death.
- **Larger windows.** Rail on medium and expanded, expanding into a panel on larger sizes; a cover screen may use a
  rail too.
- **Mistakes.** iOS's "More" tab; a back button drawn in the app bar on top-level screens; the same bottom bar on a
  tablet; touch targets under gesture insets.
- **Ask.** What are the 3–5 equal top-level areas? Which is the start destination? Navigation 3 or Navigation Compose
  (the engineers' decision)?

## P8. List and detail
- **Use.** A list of items that open a detail; compact shows one pane, back returns to the list.
- **Build with.** `LazyColumn` of `ListItem`; `NavigableListDetailPaneScaffold`, or with Navigation 3 its
  `ListDetailSceneStrategy` ([android-structures.md](android-structures.md) › Canonical layouts);
  `ListDetailPaneScaffold` with `rememberListDetailPaneScaffoldNavigator`; `PullToRefreshBox`; swipe actions with
  `SwipeToDismissBox` (left or right; each direction can be turned off; it only dismisses: a swipe that reveals buttons is
  a custom part in Compose) (see `android-components.md`).
- **Rules.** Supporting text up to three lines; two or three trailing actions at most; one selection mode at a time; a
  trailing icon is status, an icon button is an action. Every swipe action also reachable without a gesture: a visible
  button or a semantics custom action; the scroll position is kept, also when the window changes.
- **States.** Loading, empty (P16), error (P17), refreshing, paginating, item removed with undo (P13), offline cache,
  detail placeholder on expanded.
- **Larger windows.** Expanded shows both panes, the list marking the selected item; narrowing keeps the detail;
  widening from list only shows a placeholder detail. Medium shows one pane, or two halves when the content is light
  and people jump between items.
- **Mistakes.** Delete only by swipe; iOS chevrons and dividers on every row.
- **Ask.** What opens from a row? Which row actions, and their non-swipe route? What shows before a selection?

## P9. Search
- **Use.** A search bar at the top when search is what the app is mainly for; expands full screen on compact. Search app
  bar when it is global, a bar under the title for one view's content, an icon button when secondary.
- **Build with.** `SearchBar` with `SearchBarState` (stable since Material3 1.4.0; the older overloads are deprecated, see
  `android-components.md`) and `SearchBarDefaults.InputField`; docked and app-bar variants in
  `android-components.md`.
- **Rules.** The hint names what is searched; the query stays visible over the results; filters as chips under the
  field. The hint is also the field's accessibility label. While it searches and when results arrive, something visible
  says so (a search icon, a «Results» label) and the screen reader announces that suggestions appeared. Esc clears
  search text or focus; predictive back collapses the search.
- **States.** Idle, focused with recents or suggestions, typing, loading, no results, error, results.
- **Larger windows.** From medium, docked results under the bar over a scrim, not full screen; the bar stays in its pane.
- **Mistakes.** A search screen pushed as a new destination when a search bar would do.
- **Ask.** Is search the app's heart or a filter of one list? Recents, suggestions, filters? Can history be cleared?

## P10. Forms and text input
- **Use.** Filled fields by default, outlined only where filled has too little contrast, never both on a page; break
  long forms into steps; group related fields.
- **Build with.** `TextField` / `OutlinedTextField` on `TextFieldState`; `SecureTextField` for passwords; keyboard
  options (`keyboardType`, `imeAction`, capitalisation); autofill through `contentType` semantics (`Username`,
  `NewPassword`…); `imePadding` / `WindowInsets.ime`. Value-based fields are deprecated from Compose 1.13.
- **Rules.** 20 dp between fields; error text replaces supporting text and says how to fix it, with an icon; mark
  required or optional; labels on one line, never truncated. Ask only what is needed; state requirements; never prefill
  passwords. `ImeAction.Next` moves focus, `Done` closes the keyboard. Typed text survives rotation, folding and
  resizing; external keyboard works; Enter sends in communication apps. Confirm before discarding a form on back.
- **States.** Empty, focused, filled, error with supporting text, disabled, autofilled, keyboard open, largest font.
- **Larger windows.** Maximum width, columns or panes; full width only on compact.
- **Mistakes.** One input per screen; guessable password rules hidden; fields hidden behind the keyboard.
- **Ask.** For each field: content, keyboard, autofill type, when validated, required or optional?

## P11. Settings
- **Use.** Infrequent preferences only; frequent options live beside their feature; respect system settings, which
  the app must not copy or override.
- **Build with.** List or list-detail layout of Material list items with switches, checkboxes, radio buttons in a
  dialog or child screen, sliders, date and time pickers; a Quick Settings tile for frequent toggles.
- **Rules.** A switch acts at once, without Save; several related options take checkboxes; one of five or fewer takes
  radio buttons, one preselected, more a menu. Neutral, low-risk, battery-friendly defaults; group with headings; 15 or
  more settings get subscreens; the row label matches the subscreen title; dependent settings sit below their parent
  with the reason they are off; no radio buttons for on/off; no version or licence info, no account management, no
  device-level duplicates; Settings in the overflow or drawer after everything but Help & Feedback; reachable when
  signed out. Per-app language lives in system settings (Android 13); an optional in-app picker uses the public APIs
  (`AppCompatDelegate.setApplicationLocales` or `LocaleManager`), which sync with system settings.
- **States.** Default, changed, dependent disabled, controlled by the system.
- **Larger windows.** List-detail: overview as list, subscreens as detail; never full-width single-pane rows.
- **Mistakes.** Settings as a top-level tab without reason; "Options"; labels "Don't…"; generic verbs.
- **Ask.** Which options are truly needed, and which belong to the system?

## P12. Sheets and dialogs
- **Use.** `AlertDialog` to confirm, request input or choose from a list; a full-screen dialog for a
  focused, larger task (iOS's full sheets translate to it); `ModalBottomSheet` for supporting
  content, action and share sheets.
- **Build with.** `AlertDialog`, `Dialog`, `ModalBottomSheet` (`SheetState`). Close icon on a full-screen dialog.
- **Rules.** Dialog: two actions at most, confirm at the trailing edge, dismiss before it, a clear title, never "Are you
  sure?" alone. Full-screen dialog: compact only; X leading, a precise verb (Save, Create) trailing in the bar; discard
  asks, confirm does not. Modal sheet: opens at half the height at most. Sheet has a `paneTitle`; Esc closes dialogs and
  sheets; back dismisses with a predictive animation.
- **States.** Open, partially expanded, keyboard open, dismiss with unsaved input.
- **Larger windows.** Bottom sheets cap at 640 dp, or become side sheets (400 dp at most) from medium, when there is room
  beside the content; a full-screen dialog becomes a basic one, 280–560 dp wide.
- **Mistakes.** iOS "Cancel / Done" text in a sheet's top corners; a dialog for a routine choice.
- **Ask.** Short self-contained task (sheet or dialog) or part of the main path (new screen)?

## P13. Confirmations, destructive actions and undo
- **Use.** After a reversible action, a `Snackbar` with Undo; before an irreversible one, a dialog.
- **Build with.** `SnackbarHost` / `Snackbar`, `SnackbarDuration` (`Short`, `Long`, `Indefinite`; the default depends on
  having an action, see `android-components.md`); results `ActionPerformed` or `Dismissed`; `AlertDialog`.
- **Rules.** A snackbar with an action stays until used or dismissed; without one, 4–10 s. One at a time, two lines at
  most, above the FAB and the navigation bar. Prefer non-modal feedback over dialogs for minor confirmations. Ctrl+Z /
  undo shortcuts.
- **States.** Pending (undo available), committed, failed.
- **Larger windows.** One line, wider, always at the same start or centre position at the bottom, not flush to an edge.
- **Mistakes.** A confirm dialog for every delete.
- **Ask.** Can the server undo it? How long is the undo window?

## Not certain: say so when a design depends on it

- Guest mode: Android has no pattern of its own (P3).
