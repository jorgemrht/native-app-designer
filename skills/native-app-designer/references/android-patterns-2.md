# Android patterns, part 2: feedback, data, commerce and services

Continues `android-patterns.md`, which has the structure by window size, P1–P13, the versions and the meaning of the
marks: **(required by the store)**, **(not certain)** and **Ask**.

## Contents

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
- P27. Widgets
- P28. Live Updates: something under way
- P29. Features with AI
- Not certain: say so when a design depends on it

## P14. Feedback and haptics
- **Use.** Snackbars and toasts for brief status without a modal; ripples are Material's touch feedback; haptics
  sparingly.
- **Build with.** Predefined `HapticFeedbackConstants` (Views); in Compose, `HapticFeedbackType` (`Confirm`, `Reject`,
  `ToggleOn`/`Off`, `SegmentTick`, `LongPress`…, most from 1.8.0).
- **Rules.** Few haptics; prefer clear and rich effects, and none before a buzzy one; subtle for frequent events,
  stronger for important ones; in sync with visuals and sound.
- **States.** Pressed (ripple), confirmed (snackbar), failed (inline message), haptic on or off in system settings.
- **Larger windows.** Hover states on actionable elements for mouse and trackpad.
- **Mistakes.** One-shot vibrations; haptics on every scroll tick.
- **Ask.** Which events deserve confirmation, and which only fail visibly?

## P15. Loading
- **Use.** Local data first, then refresh (P17); progress indicators while waiting.
- **Build with.** Linear and circular indicators (determinate 0.0–1.0 or indeterminate), wavy Expressive variants,
  `LoadingIndicator` (Expressive, experimental) — see `android-components.md`.
- **Rules.** Under 200 ms show nothing; 200 ms to 5 s a loading indicator; over 5 s a progress indicator, determinate as
  soon as progress is known; if very long, let people leave. One indicator per group, not per item; a loading indicator
  never turns into a progress one. A skeleton where the layout is known: a subtle pulse from top left to bottom right, and
  the content fades in on top without moving. Feedback if startup passes 2 s; audio starts or shows
  preparing within 1 s. Circular indicators centred on what is loading.
- **States.** First load, refreshing over cache, determinate progress, long wait (over 2 s at startup), cancelled,
  failed (P17).
- **Larger windows.** Indicators sit in the pane that loads, not over the whole window.
- **Mistakes.** A spinner over cached content; a skeleton whose shapes are not those of what arrives, so that it jumps.
- **Ask.** Is the duration known? Can it be cancelled? What shows from cache?

## P16. Empty states
- **Use.** Android has no pattern of its own for empty states. An icon or illustration, one line saying why it is empty,
  one action that fills it.
- **Build with.** Ordinary composables (`Icon`, `Text`, a `Button`) inside the list's pane.
- **Rules.** The text and action follow the writing and touch-target rules in `android-accessibility-writing.md`.
- **States.** First use, no results for a filter or search, cleared by the person, unavailable offline (P17).
- **Larger windows.** In list-detail, the empty detail pane shows a placeholder until a selection.
- **Mistakes.** A blank screen with no next step.
- **Ask.** First use, filtered to nothing, cleared by the person: what does each offer?

## P17. Errors and offline
- **Use.** Offline first: show local data immediately, stay usable without network; reading, at least, always works
  offline.
- **Build with.** Room or DataStore as the source of truth, WorkManager for queued and lazy writes.
- **Rules.** Online-only writes (for example a transfer): hide or disable the action offline, or tell people with a
  non-dismissible `AlertDialog` or a `Snackbar`; lazy writes for critical user data; errors in a loading-content-error
  state. Don't notify for errors the app recovers from by itself. Error copy focuses on the fix, never mocks.
- **States.** Offline with cache, offline without, stale, sync pending, conflict, recoverable, unrecoverable, session
  expired.
- **Larger windows.** Errors stay in the pane they concern.
- **Mistakes.** Waiting for the network before showing anything; a notification for a recoverable error.
- **Ask.** What works offline? Which writes queue, which must be online? What does each error let people do next?

## P18. Purchases and subscriptions
- **Use.** Digital goods and subscriptions through Google Play Billing; physical goods and services never through it
  (required by the store). The paywall is the app's own screen; Play draws the purchase sheet and receipt.
- **Build with.** Play Billing Library 9.1.0: `ProductDetails` for localised prices, `launchBillingFlow`, pending
  purchases. PBL 7 is past its deadline (2026-11-01); PBL 8 until 2027-08-31, PBL 9 until 2028-08-31.
- **Rules.** Disclose terms, price, billing period and auto-renewal without extra steps; describe how and when a trial
  converts and how to cancel; never show an annual plan mainly as a monthly price; fully localised pricing; a clear way
  to dismiss the paywall; an easy online cancel path (a link to Play's subscription centre qualifies)
  (required by the store). Prices must match Play's billing UI; no steering to other payment methods outside enrolled
  programmes (required by the store). Acknowledge within 3 days; keep access in grace period, remove it on account hold;
  support restore (Play's "Resubscribe"). From 2027-01-27, eligibility-based discounts state their
  criteria (required by the store).
- **States.** Products loading, unavailable, pending, cancelled by the person, active, grace period, on hold, paused,
  expired, restored.
- **Larger windows.** Paywall at a maximum width or in a dialog-sized pane.
- **Mistakes.** "Free trial" without the converting price; hidden close; $/month for yearly plans (required by the store).
- **Ask.** Which plan and price lead? Trial and conversion? Where are manage and restore?

## P19. In-app review
- **Use.** The Play In-App Review card after enough use to give useful feedback.
- **Build with.** Play In-App Review (Play Core ≥ 1.8.0; Android 5.0+ with Play Store).
- **Rules.** No button or call-to-action that triggers it; no question before or during it ("Do you like the app?");
  card shown unaltered, no overlays, never removed by the app; the quota is Play's and can change: never design around a
  number. A help screen may encourage reviews this way; never by notification.
- **States.** Shown, not shown (quota reached: the app cannot tell), submitted (the app is not told).
- **Larger windows.** The system draws the card.
- **Mistakes.** A "Rate us" button calling the API (send to the Play listing instead).
- **Ask.** Which moment of success earns the request?

## P20. Sharing
- **Use.** The Android Sharesheet for sending content out; the intent resolver for the next step of a task (open a PDF
  in a viewer).
- **Build with.** `Intent.createChooser` with `ACTION_SEND`; title and thumbnail preview (Android 10+); custom actions
  (Android 14+); at most two custom targets.
- **Rules.** Never the app's own list of share targets; custom targets discouraged; exclude only your own targets.
- **States.** Sharing, cancelled, shared (the target can be reported back to the app).
- **Larger windows.** The system draws the sheet.
- **Mistakes.** An in-app grid of social icons; `*/*` as the MIME type.
- **Ask.** What is shared (link, text, file) and with which preview?

## P21. Photos and camera
- **Use.** The photo picker for existing photos and videos (half-screen, newest first, includes cloud media); camera
  capture only when the app needs it.
- **Build with.** `PickVisualMedia` / `PickMultipleVisualMedia(max)` (`androidx.activity` ≥ 1.7.0); Android 11+ with
  system updates, backported to Android 4.4–10 through Play services.
- **Rules.** Picker before broad media permissions (required by the store); it grants only selected items, so no media
  permission is needed. Camera preview correct in every orientation, fold state and split screen;
  release the camera when another window takes focus.
- **States.** Nothing picked, picked, limit reached, partial access (P5).
- **Larger windows.** The picker is the system's; the camera preview keeps its proportions.
- **Mistakes.** Asking for all photos to pick one; assuming partial access means an empty library.
- **Ask.** Is picking enough, or is in-app capture needed, and why?

## P22. Maps and location
- **Use.** The location button for session-only precise location; coarse location when it is enough (required by the
  store).
- **Build with.** `LocationButton` (colours, outline, size, shape and a label from a fixed list; the icon is fixed;
  falls back to the standard prompt on Android 16 and lower). Which library draws the map is (not certain): the
  engineers choose it.
- **Rules.** Approximate ≈ 3 km², precise ≈ 50 m; background location (Android 10+) needs a foreground grant first, a
  declaration and a prominent disclosure (required by the store). API 37+ one-time location: location button mandatory
  from 2027-01-27 (required by the store). Zooming on the map always has + and − buttons beside the pinch; with a pointer
  the wheel zooms and dragging pans.
- **States.** Not asked, approximate, precise, one-time, denied, background granted, location off in system settings.
- **Larger windows.** Map as the main pane with a supporting pane for results on expanded (supporting-pane layout).
- **Mistakes.** Fine location for a coarse need; background location without a core reason (required by the store).
- **Ask.** Does the feature work with approximate location? Once, while in use, or in the background?

## P23. Google Pay
- **Use.** Physical goods and services; never for digital goods sold in the app (Play Billing) (required by the store).
- **Build with.** `PayButton` (Compose `compose-pay-button`); its use is required to draw the button.
- **Rules.** Minimum width 90 dp, 152 dp for "Buy with Google Pay"; 8 dp clear space; types book, buy, checkout, donate,
  order, pay, plain, subscribe; the theme may change; whether the corner radius may is left open, so keep the default;
  never font, colour or padding; never smaller than other buttons; never own localised text.
- **States.** Available (buy and pay types personalised with card network and last four digits);
  unavailable (hide the button); paying; failed.
- **Larger windows.** Never stretched; keep its minimum and the clear space.
- **Mistakes.** A home-made Google Pay button; Google Pay for in-app digital goods (required by the store).
- **Ask.** What is sold, and through which payment processor?

## P24. Help and tooltips
- **Use.** Help & Feedback in secondary navigation (overflow, bottom of the drawer, settings); labels "Help" and "Send
  Feedback"; frequent topics first, privacy and terms less prominent. Tooltips for icon
  buttons and feature discovery.
- **Build with.** `TooltipBox` with `PlainTooltip` (labels an icon button) or `RichTooltip` (title, text, optional
  action); shown on long-press or hover.
- **Rules.** Plain tooltip: one line, only for controls without text; rich: up to two text buttons; nothing critical in
  either; one at a time. Help and Feedback is secondary: never a primary destination; Settings comes before it in menus.
  An icon button with a tooltip still has its `contentDescription`.
- **States.** Tooltip hidden, shown on long-press or hover; rich tooltip with action.
- **Larger windows.** Help can be a supporting pane next to the task; tooltips on hover.
- **Mistakes.** Help as a tab; privacy and terms at the top of help.
- **Ask.** Which features would people not find by themselves?

## P25. Creating and editing content, drafts, state preservation
- **Use.** Android has no pattern of its own; compose it from forms (P10), dialogs (P12), undo (P13).
- **Build with.** `TextFieldState` held in the ViewModel; Room or DataStore for drafts;
  a `PredictiveBackHandler` enabled only while there is unsaved input.
- **Rules.** Preserve edits: going back never loses data by accident; resume from Recents in the exact state;
  keep text, scroll and playback across configuration changes; confirm before leaving a form with input via a back
  callback; cut, copy, paste, undo, redo shortcuts; Esc aborts editing without saving; preserve data across backups.
- **States.** Empty, editing, unsaved changes, saving, saved, draft restored, conflict after sync (P17).
- **Larger windows.** Tools in constant use beside the content: a supporting pane 360 dp wide on expanded, below
  the main pane on medium; bottom sheet on compact. Stylus text input on Android 14+.
- **Mistakes.** Losing typed text on rotation or back; a discard dialog when nothing changed.
- **Ask.** Autosave or explicit save? Does a draft survive closing the app? Discard confirmation?

## P26. Charts
- **Use.** Compose has no chart composable and Android no chart pattern of its own; draw with `Canvas` and give a text
  summary as its description.
- **Build with.** `Canvas` with `semantics { contentDescription }`.
- **Rules.** Marks need 3:1 against the surface, like any non-text element; more than one visual affordance. Colour
  never the only cue. A dense chart made for analysis is interactive, with the detail of each point on touch, rather than a
  still picture.
- **States.** Loading, no data, partial data, selected point.
- **Larger windows.** More detail and a legend beside the chart; a table in a supporting pane.
- **Mistakes.** A chart with no text alternative.
- **Ask.** Which decision does the chart support? Is a table or text enough? A third-party library is the owner's call.

## P27. Widgets

- **Use.** One journey per widget, not one per screen; variants are configuration. Built with Jetpack Glance. Best
  single tap: continue with the person's own thing. A widget is a glance: decide what disappears first at each size.
- **Layout.** Start from an official one: text, text and image, toolbar, search, list, checklist, on/off actions, full
  image, grid.
- **Aim for.** All four edges of its cells filled; 2x1 and at least two of 1x1, 2x2, 4x2 and 4x4, re-arranged and never
  scaled; a header with the app icon; light and dark; system corners. An expressive full shape only for very little data
  (the weather, one photo); the state still needs a symbol or a word.
- **Floor.** Targets of 48 dp; a maximum size; a preview with believable content; a unique name and description.
- **States.** Content, empty, signed out, loading, error: the last four inside the widget, with the way in.
- **Mistakes.** Asking for configuration when it is useful without it; offering to pin it before the person has done the
  task it speeds up.
- **Ask.** Which one thing is checked or done several times a day?

## P28. Live Updates: something under way
Android 16 (API 36) and later: on 13 to 15 the same thing is an ordinary ongoing notification, and both are designed.
- **Use.** Only if all are true: the person started it, it is happening now, it is urgent in time, it has a clear start
  and end, and it must be watched throughout (a ride, a delivery, a call, a workout). Not for chat, offers, alerts, a
  future appointment or a parcel that takes days.
- **Forms.** Standard, large text, call, progress, metric. Ongoing, with a title that says the critical fact; no custom
  view or coloured background.
- **Progress carries meaning.** Segments are stretches with their own state, points are milestones, and the moving icon
  is the thing itself.
- **Chip.** Icon always, 96 dp at most; under 7 characters it always shows whole: write its text apart («5 min»), same
  format as the card.
- **States.** One notification that changes in place: looking, assigned, arriving, done. While it recalculates, say what
  it is doing. Sound or vibration only when the person must act.
- **Mistakes.** Posting it again after the person dismissed it; actions that serve the app and not the journey.
- **Ask.** What is the one fact that makes someone look at the phone while this lasts?

## P29. Features with AI
Android has no pattern of its own for these; design them with these rules.

- Never an empty prompt: two or three actions taken from what is on screen.
- An open request shows a plan that can be edited before acting; an ambiguous one asks with concrete options.
- When it fails: the limit, a short reason, another way forward, and the progress kept.
- Say what influenced the result; add a deliberate check when the consequence is serious.

## Not certain: say so when a design depends on it

- Empty states, guest mode and charts have no Android pattern of their own: design them with the skill's rules.
