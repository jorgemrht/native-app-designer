# Android patterns, part 2: feedback, data, commerce and services

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-11-30 by a second reader and corrected at the sources on 2026-12-01.

Continues `android-patterns.md` (window-size structure, P1–P13, tags and versions are explained there). Same tags:
**[Required]** Play policy · **[Guideline]** · **[API]** · **[Inferred]** · **[Unchecked]**; `CAQ:` Core app quality,
`AAQ<tier>:` Adaptive app quality; every **Ask** is [Inferred]. Pages marked * were read through a fetch agent.

## Contents

- Sources
- P14. Feedback and haptics
- P15. Loading
- P16. Empty states
- P17. Errors and offline
- P18. Purchases and subscriptions
- P19. In-app review
- P20. Sharing
- P21. Photos and camera
- P22. Maps and location
- P23. Google Pay
- P24. Help and tooltips
- P25. Creating and editing content, drafts, state preservation
- P26. Charts
- P27. Widgets (exists; when to consider it)
- Not found or unchecked

## Sources
| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| dg-onb | Onboarding (design guide) | https://developer.android.com/design/ui/mobile/guides/patterns/onboarding | no date | 2026-11-30 |
| dg-notif | Notifications (design guide) | https://developer.android.com/design/ui/mobile/guides/home-screen/notifications | no date | 2026-11-30 |
| dg-set | Settings (design guide) | https://developer.android.com/design/ui/mobile/guides/patterns/settings | no date | 2026-11-30 |
| dg-help | Help and Feedback screens | https://developer.android.com/design/ui/mobile/guides/patterns/help-content | no date | 2026-11-30 |
| dg-ios | Translate iOS designs to Android | https://developer.android.com/design/ui/mobile/guides/foundations/translate-designs | no date | 2026-11-30 |
| dg-widg* | Widgets (design guide) | https://developer.android.com/design/ui/mobile/guides/widgets | no date | 2026-11-30 |
| canon | Canonical layouts (Compose) | https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts | no date | 2026-11-30 |
| navg* | Navigation guide; Navigation and Navigation 3 releases | https://developer.android.com/guide/navigation · https://developer.android.com/jetpack/androidx/releases/navigation · https://developer.android.com/jetpack/androidx/releases/navigation3 | Navigation 2.10.2 (2026-09-23, maintenance mode); Navigation 3 1.2.2 (2026-11-18) | 2026-11-30 |
| pbdev | Add support for the predictive back gesture | https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture | no date | 2026-12-01 |
| pbcompose | Add predictive back animations (Compose) | https://developer.android.com/develop/ui/compose/system/predictive-back-setup | no date | 2026-12-01 |
| dg-a11y | Accessibility (design guide) | https://developer.android.com/design/ui/mobile/guides/foundations/accessibility | no date | 2026-12-01 |
| haptype | `HapticFeedbackType` (Compose API reference) | https://developer.android.com/reference/kotlin/androidx/compose/ui/hapticfeedback/HapticFeedbackType | `compose-ui` 1.0.0; most constants 1.8.0 | 2026-12-01 |
| caq | Core app quality | https://developer.android.com/docs/quality-guidelines/core-app-quality | no date | 2026-11-30 |
| aaq | Adaptive app quality, tiers 3, 2, 1 | https://developer.android.com/docs/quality-guidelines/adaptive-app-quality (/tier-3, /tier-2, /tier-1) | archive: Tier 2 of 2026-04-07 superseded | 2026-11-30 |
| perm | Request runtime permissions | https://developer.android.com/training/permissions/requesting | no date | 2026-11-30 |
| notifperm | Notification runtime permission | https://developer.android.com/develop/ui/views/notifications/notification-permission | no date | 2026-11-30 |
| offline | Build an offline-first app | https://developer.android.com/topic/architecture/data-layer/offline-first | no date | 2026-11-30 |
| iar | Google Play In-App Review API | https://developer.android.com/guide/playcore/in-app-review | Play Core ≥ 1.8.0 | 2026-11-30 |
| share | Send simple data to other apps | https://developer.android.com/training/sharing/send | no date | 2026-11-30 |
| picker | Photo picker | https://developer.android.com/training/data-storage/shared/photo-picker | `androidx.activity` ≥ 1.7.0 | 2026-11-30 |
| partial* | Partial photo and video access (Android 14) | https://developer.android.com/about/versions/14/changes/partial-photo-video-access | Android 14 | 2026-11-30 |
| loc* | Location permissions; Location button | https://developer.android.com/develop/sensors-and-location/location/permissions · https://developer.android.com/guide/topics/permissions/private-alternatives/location-button | Android 17 (API 37) | 2026-11-30 |
| bill* | Play Billing: integrate, subscriptions, deprecation FAQ, release notes | https://developer.android.com/google/play/billing/integrate (and /subscriptions, /deprecation-faq, /release-notes) | PBL 9.1.0 (2026-06-18) | 2026-11-30 |
| hap | Haptics design principles | https://developer.android.com/develop/ui/views/haptics/haptics-principles | no date | 2026-12-01 |
| text* | Autofill; user input; keyboard animations; insets | https://developer.android.com/develop/ui/compose/text/autofill · /text/user-input · /system/keyboard-animations · /system/insets | Compose 1.13 deprecations | 2026-11-30 |
| comp* | Compose components: snackbar, dialog, bottom sheets, pull to refresh, search bar, tooltip, progress | https://developer.android.com/develop/ui/compose/components/ (snackbar, dialog, bottom-sheets, pull-to-refresh, search-bar, tooltip, progress) | no date | 2026-11-30 |
| gpay | Google Pay brand guidelines; PayButton API (developers.google.com, Google's own developer site) | https://developers.google.com/pay/api/android/guides/brand-guidelines · https://developers.google.com/pay/api/android/guides/resources/pay-button-api | brand page read whole; the second URL serves the setup tutorial (read to 200,000 of 221,352 characters) | 2026-12-01 |
| pol-perm* | Play policy: Permissions and APIs that access sensitive information; preview of 2027 changes | https://support.google.com/googleplay/android-developer/answer/16558241 · https://support.google.com/googleplay/android-developer/answer/16909972 | effective 2027-01-27, 2027-04-14, 2027-08-25 items | 2026-11-30 |
| pol-subs* | Play policy: Subscriptions | https://support.google.com/googleplay/android-developer/answer/9900533 | item effective 2027-01-27 | 2026-11-30 |
| pol-pay* | Play policy: Payments | https://support.google.com/googleplay/android-developer/answer/9858738 | no date | 2026-11-30 |
| pol-tapi* | Play target API level requirements | https://support.google.com/googleplay/android-developer/answer/11926878 | API 36 from 2026-08-31 | 2026-11-30 |

## P14. Feedback and haptics
- **Use.** Snackbars and toasts for brief status without a modal `[Guideline · dg-onb]`; ripples are Material's touch
  feedback `[Guideline · dg-ios]`; haptics sparingly: "less is more" `[Guideline · hap]`.
- **Build with.** Predefined `HapticFeedbackConstants` (Views)
  (https://developer.android.com/develop/ui/views/haptics/haptics-principles) `[API · hap]`; in Compose,
  `HapticFeedbackType` (`Confirm`, `Reject`, `ToggleOn`/`Off`, `SegmentTick`, `LongPress`…, most from 1.8.0) `[API · haptype]`.
- **Rules.** "less is more"; prefer clear and rich effects; "Given the choice of buzzy haptics or no haptics… choose
  no haptics"; subtle for frequent events, stronger for important ones; in sync with visuals and sound `[Guideline · hap]`.
- **States.** Pressed (ripple), confirmed (snackbar), failed (inline message), haptic on or off in system settings.
- **Larger windows.** Hover states on actionable elements for mouse and trackpad, `AAQ2:Hover_States`.
- **Mistakes.** One-shot vibrations; haptics on every scroll tick [Inferred from `hap`].
- **Ask.** Which events deserve confirmation, and which only fail visibly?

## P15. Loading
- **Use.** Local data first, then refresh (P17); progress indicators while waiting `[API · offline]`.
- **Build with.** Linear and circular indicators (determinate 0.0–1.0 or indeterminate), wavy Expressive variants,
  `LoadingIndicator` (Expressive, experimental) — see `android-components.md` `[API · comp]`.
- **Rules.** Feedback if startup passes 2 s, `CAQ:App_Startup_Time`; audio starts or shows preparing within 1 s,
  `CAQ:Audio_Playback_Start` `[Guideline · caq]`. Circular indicators centred on what is loading `[Guideline · comp]`.
- **States.** First load, refreshing over cache, determinate progress, long wait (over 2 s at startup), cancelled, failed (P17).
- **Larger windows.** Indicators sit in the pane that loads, not over the whole window [Inferred].
- **Mistakes.** A spinner over cached content [Inferred]; skeleton screens have no Android guidance (not found).
- **Ask.** Is the duration known? Can it be cancelled? What shows from cache?

## P16. Empty states
- **Use.** No Android page covers empty states [Unchecked: not in the design-guide index read]. [Inferred] An
  icon or illustration, one line saying why it is empty, one action that fills it.
- **Build with.** Ordinary composables (`Icon`, `Text`, a `Button`) inside the list's pane [Inferred].
- **Rules.** None specific on Android [Unchecked: no page found]; the text and action follow the writing and touch-target rules
  in `android-accessibility-writing.md`.
- **States.** First use, no results for a filter or search, cleared by the person, unavailable offline (P17).
- **Larger windows.** In list-detail, the empty detail pane shows a placeholder until a selection `[API · canon]`.
- **Mistakes.** A blank screen with no next step [Inferred].
- **Ask.** First use, filtered to nothing, cleared by the person: what does each offer?

## P17. Errors and offline
- **Use.** Offline first: show local data immediately, stay usable without network; "at a minimum… perform reads
  without network access" `[API · offline]`.
- **Build with.** Room or DataStore as the source of truth, WorkManager for queued and lazy writes `[API · offline]`.
- **Rules.** Online-only writes (for example a transfer): hide or disable the action offline, or tell people with a
  non-dismissible `AlertDialog` or a `Snackbar`; lazy writes for critical user data; errors in a loading-content-error
  state `[API · offline]`. Don't notify for errors the app recovers from by itself `[Guideline · dg-notif]`. Error copy
  focuses on the fix, never mocks `[Guideline · dg-onb]`. `CAQ:Stability_ANR` `[Guideline · caq]`.
- **States.** Offline with cache, offline without, stale, sync pending, conflict, recoverable, unrecoverable, session
  expired.
- **Larger windows.** Errors stay in the pane they concern [Inferred].
- **Mistakes.** Waiting for the network before showing anything; a notification for a recoverable error
  `[API · offline]`, `[Guideline · dg-notif]`.
- **Ask.** What works offline? Which writes queue, which must be online? What does each error let people do next?

## P18. Purchases and subscriptions
- **Use.** Digital goods and subscriptions through Google Play Billing; physical goods and services never through it
  `[Required · pol-pay]`. The paywall is the app's own screen; Play draws the purchase sheet and receipt `[API · bill]`.
- **Build with.** Play Billing Library 9.1.0: `ProductDetails` for localised prices, `launchBillingFlow`, pending
  purchases (https://developer.android.com/google/play/billing/integrate) `[API · bill]`. PBL 7 is past its deadline
  (2026-11-01); PBL 8 until 2027-08-31, PBL 9 until 2028-08-31 `[API · bill]`.
- **Rules.** Disclose terms, price, billing period and auto-renewal without extra steps; describe how and when a trial
  converts and how to cancel; never show an annual plan mainly as a monthly price; fully localised pricing; a clear way
  to dismiss the paywall; an easy online cancel path (a link to Play's subscription centre qualifies)
  `[Required · pol-subs]`. Prices must match Play's billing UI; no steering to other payment methods outside enrolled
  programmes `[Required · pol-pay]`. Acknowledge within 3 days; keep access in grace period, remove it on account hold;
  support restore (Play's "Resubscribe") `[API · bill]`. From 2027-01-27, eligibility-based discounts state their
  criteria `[Required · pol-subs]`.
- **States.** Products loading, unavailable, pending, cancelled by the person, active, grace period, on hold, paused,
  expired, restored `[API · bill]`.
- **Larger windows.** Paywall at a maximum width or in a dialog-sized pane [Inferred].
- **Mistakes.** "Free trial" without the converting price; hidden close; $/month for yearly plans `[Required · pol-subs]`.
- **Ask.** Which plan and price lead? Trial and conversion? Where are manage and restore?

## P19. In-app review
- **Use.** The Play In-App Review card after enough use to give useful feedback `[Guideline · iar]`.
- **Build with.** Play In-App Review (Play Core ≥ 1.8.0; Android 5.0+ with Play Store)
  (https://developer.android.com/guide/playcore/in-app-review) `[API · iar]`.
- **Rules.** No button or call-to-action that triggers it; no question before or during it ("Do you like the app?");
  card shown unaltered, no overlays, never removed by the app; quota value is "an implementation detail"
  `[Guideline · iar]`. A help screen may encourage reviews this way `[Guideline · dg-help]`; never by notification
  `[Guideline · dg-notif]`.
- **States.** Shown, not shown (quota reached: the app cannot tell), submitted (the app is not told) [Inferred from `iar`].
- **Larger windows.** The system draws the card [Inferred].
- **Mistakes.** A "Rate us" button calling the API (send to the Play listing instead) `[Guideline · iar]`.
- **Ask.** Which moment of success earns the request?

## P20. Sharing
- **Use.** The Android Sharesheet for sending content out; the intent resolver for the next step of a task (open a PDF
  in a viewer) `[API · share]`.
- **Build with.** `Intent.createChooser` with `ACTION_SEND`; title and thumbnail preview (Android 10+); custom actions
  (Android 14+); at most two custom targets (https://developer.android.com/training/sharing/send) `[API · share]`.
- **Rules.** "Don't display your app's own list of share targets"; custom targets discouraged; exclude only your own
  targets `[Guideline · share]`. `CAQ:System_Sharesheet` `[Guideline · caq]`.
- **States.** Sharing, cancelled, shared (the target can be reported back to the app) `[API · share]`.
- **Larger windows.** The system draws the sheet [Inferred].
- **Mistakes.** An in-app grid of social icons; `*/*` as the MIME type `[Guideline · share]`.
- **Ask.** What is shared (link, text, file) and with which preview?

## P21. Photos and camera
- **Use.** The photo picker for existing photos and videos (half-screen, newest first, includes cloud media); camera
  capture only when the app needs it `[API · picker]`.
- **Build with.** `PickVisualMedia` / `PickMultipleVisualMedia(max)` (`androidx.activity` ≥ 1.7.0); Android 11+ with
  system updates, backported to Android 4.4–10 through Play services
  (https://developer.android.com/training/data-storage/shared/photo-picker) `[API · picker]`.
- **Rules.** Picker before broad media permissions `[Required · pol-perm]`; it grants only selected items, so no
  media permission is needed [Inferred from `picker`, `pol-perm`]. Camera preview correct in every orientation, fold
  state and split screen, `AAQ3:Camera_Preview`; release the camera when another window takes focus, `AAQ3:Multi-Resume`.
- **States.** Nothing picked, picked, limit reached, partial access (P5).
- **Larger windows.** The picker is the system's; camera preview proportions per `AAQ3:Camera_Preview` `[Guideline · aaq]`.
- **Mistakes.** Asking for all photos to pick one; assuming partial access means an empty library `[API · partial]`.
- **Ask.** Is picking enough, or is in-app capture needed, and why?

## P22. Maps and location
- **Use.** The location button for session-only precise location; coarse location when it is enough
  `[API · loc]`, `[Required · pol-perm]`.
- **Build with.** `LocationButton` (colours, outline, size, shape and a label from a fixed list; the icon is fixed;
  falls back to the standard prompt on Android 16 and lower) `[API · loc]`. Map rendering: no page read covers it
  (Maps Compose was dropped as unverified) [Unchecked].
- **Rules.** Approximate ≈ 3 km², precise ≈ 50 m; background location (Android 10+) needs a foreground grant first, a
  declaration and a prominent disclosure `[API · loc, perm]`, `[Required · pol-perm]`. API 37+ one-time location:
  location button mandatory from 2027-01-27 `[Required · pol-perm]`.
- **States.** Not asked, approximate, precise, one-time, denied, background granted, location off in system settings.
- **Larger windows.** Map as the main pane with a supporting pane for results on expanded (supporting-pane layout)
  `[API · canon]` [Inferred for maps].
- **Mistakes.** Fine location for a coarse need; background location without a core reason `[Required · pol-perm]`.
- **Ask.** Does the feature work with approximate location? Once, while in use, or in the background?

## P23. Google Pay
- **Use.** Physical goods and services; never for digital goods sold in the app (Play Billing) `[Required · pol-pay]`.
- **Build with.** `PayButton` (Compose `compose-pay-button`); its use is required to draw the button `[API · gpay]`.
- **Rules.** Minimum width 90 dp, 152 dp for "Buy with Google Pay"; 8 dp clear space; types book, buy, checkout,
  donate, order, pay, plain, subscribe; theme and corner roundness may change, though the same page's don'ts forbid
  altering "button radius"; never font, colour or padding; never smaller than other buttons; never own localised
  text `[Guideline · gpay]`.
- **States.** Available (buy and pay types personalised with card network and last four digits) `[Guideline · gpay]`;
  unavailable (hide the button) [Inferred: the page does not say]; paying; failed.
- **Larger windows.** Never stretched; keep its minimum and the clear space [Inferred].
- **Mistakes.** A home-made Google Pay button; Google Pay for in-app digital goods `[Guideline · gpay]`, `[Required · pol-pay]`.
- **Ask.** What is sold, and through which payment processor?

## P24. Help and tooltips
- **Use.** Help & Feedback in secondary navigation (overflow, bottom of the drawer, settings); labels "Help" and "Send
  Feedback"; frequent topics first, privacy and terms less prominent `[Guideline · dg-help]`. Tooltips for icon
  buttons and feature discovery `[Guideline · comp, dg-onb]`.
- **Build with.** `TooltipBox` with `PlainTooltip` (labels an icon button) or `RichTooltip` (title, text, optional
  action); shown on long-press or hover `[API · comp]`.
- **Rules.** Help and Feedback is secondary: never a primary destination; Settings comes before it in menus
  `[Guideline · dg-help, dg-set]`. Plain tooltips describe icon buttons; the page's examples still give each icon a
  `contentDescription` `[API · comp]`.
- **States.** Tooltip hidden, shown on long-press or hover; rich tooltip with action `[API · comp]`.
- **Larger windows.** Help can be a supporting pane next to the task [Inferred]; tooltips on hover, `AAQ2:Hover_States`.
- **Mistakes.** Help as a tab; privacy and terms at the top of help `[Guideline · dg-help]`.
- **Ask.** Which features would people not find by themselves?

## P25. Creating and editing content, drafts, state preservation
- **Use.** No Android pattern page; composed from forms (P10), dialogs (P12), undo (P13) [Inferred].
- **Build with.** `TextFieldState` held in the ViewModel `[API · text]`; Room or DataStore for drafts `[API · offline]`;
  a `PredictiveBackHandler` enabled only while there is unsaved input `[API · pbdev]`.
- **Rules.** Preserve edits and prevent "accidental data loss due to back navigation"; resume from Recents in the
  exact state, `CAQ:State_Preservation`; keep text, scroll and playback across configuration changes,
  `AAQ3:Config_Changes`, `AAQ3:Config_Combinations`; confirm before leaving a form with input via a back callback
  `[API · pbdev]`; cut, copy, paste, undo, redo shortcuts, `AAQ2:Keyboard_Shortcuts`; Esc aborts editing without saving,
  `AAQ2:Keyboard_Exit`; preserve data across backups, `CAQ:App_Data_Backup`.
- **States.** Empty, editing, unsaved changes, saving, saved, draft restored, conflict after sync (P17).
- **Larger windows.** Supporting pane for tools: 50/50 on medium, 70/30 on expanded; bottom sheet on compact
  `[API · canon]`. Stylus text input on Android 14+, `AAQ3:Stylus_Text_Input`.
- **Mistakes.** Losing typed text on rotation or back; a discard dialog when nothing changed [Inferred from `caq`].
- **Ask.** Autosave or explicit save? Does a draft survive closing the app? Discard confirmation?

## P26. Charts
- **Use.** No chart composable or chart pattern page in Compose or the design guide [Unchecked: no page found]; draw with
  `Canvas` and give a text summary as its description [Inferred].
- **Build with.** `Canvas` with `semantics { contentDescription }` [Inferred].
- **Rules.** 3:1 "between surfaces and non-text elements", so for marks too; more than one visual affordance
  `[Guideline · dg-a11y]`. Colour never the only cue [Inferred for charts].
- **States.** Loading, no data, partial data, selected point.
- **Larger windows.** More detail and a legend beside the chart; a table in a supporting pane [Inferred].
- **Mistakes.** A chart with no text alternative [Inferred].
- **Ask.** Which decision does the chart support? Is a table or text enough? A third-party library is the owner's call.

## P27. Widgets (exists; when to consider it)
- **Exists.** Home-screen widgets give "a clear and actionable view" of app content; one primary use case, within the
  sizing rules (https://developer.android.com/design/ui/mobile/guides/widgets) `[Guideline · dg-widg]`. Built with
  Jetpack Glance [Unchecked on the design page]. Consider it only when a glanceable or one-tap job exists [Inferred].

## Not found or unchecked
- Compose haptics guide page (both candidate URLs 404); the `HapticFeedbackType` constants come from its API reference.
- Docked or expanded search on larger windows, snackbar placement on larger windows, `SwipeToDismissBox` guide page (404).
- Edge-to-edge opt-out removal at SDK 36 (not stated on the insets page).
- Play's account-deletion help article (13327111), prominent-disclosure article (11150561) and entry page 16810878
  (returned no policy text) not read.
- Empty states, skeletons, guest mode, charts: no Android source.
- Material pages on m3.material.io were not read, by the brief's rule.
