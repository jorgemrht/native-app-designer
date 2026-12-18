# Android accessibility, quality items, languages and writing

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-11-30 by a second reader and corrected at the sources on 2026-12-01.

**Scope.** What a design decides about accessibility in Compose and Material 3 (Compose Material3 **1.5.0**), the
Core app quality and Adaptive app quality items a design decides (with IDs), right-to-left, per-app languages,
pseudolocales, and Google's guidance for Android UI text. Patterns are in `android-patterns.md`; component sizes in
`android-components.md`. No page read here shows a change-log date. Pages marked * were read through a fetch agent
(WebFetch underneath). Tags as in `android-patterns.md`.

## Contents

- Sources
- Touch targets
- Contrast and colour
- Text size and font scale
- Screen readers: descriptions, states, headings, actions, grouping, order
- Motion and the "Remove animations" setting
- Keyboard, mouse, stylus
- Core app quality items a design decides
- Adaptive app quality items a design decides
- Right to left
- Per-app languages
- Text expansion and pseudolocales
- Writing Android UI text
- Verified Semantics & Focus additions (2026-12-16, `semantics.md.txt`)
- Android 13+ / M3E System Accessibility, Gestures & Foldable Contract
- Not found or unchecked

## Sources
| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| dg-a11y | Accessibility (design guide) | https://developer.android.com/design/ui/mobile/guides/foundations/accessibility | no date | 2026-11-30 |
| a11y-apps* | Make apps more accessible | https://developer.android.com/guide/topics/ui/accessibility/apps | no date | 2026-11-30 |
| a11y-princ* | Principles for improving app accessibility | https://developer.android.com/guide/topics/ui/accessibility/principles | no date | 2026-11-30 |
| c-a11y* | Accessibility in Compose (index) | https://developer.android.com/develop/ui/compose/accessibility | no date | 2026-11-30 |
| c-sem* | Semantics | https://developer.android.com/develop/ui/compose/accessibility/semantics | no date | 2026-11-30 |
| c-def* | API defaults | https://developer.android.com/develop/ui/compose/accessibility/api-defaults | no date | 2026-11-30 |
| c-scale* | Support user-scalable content | https://developer.android.com/develop/ui/compose/accessibility/scalable-content | no date | 2026-11-30 |
| c-trav* | Modify traversal order | https://developer.android.com/develop/ui/compose/accessibility/traversal | no date | 2026-11-30 |
| c-merge* | Merging and clearing | https://developer.android.com/develop/ui/compose/accessibility/merging-clearing | no date | 2026-11-30 |
| c-test* | Accessibility testing (Compose) | https://developer.android.com/develop/ui/compose/accessibility/testing | Compose 1.8.0 checks | 2026-11-30 |
| caq | Core app quality | https://developer.android.com/docs/quality-guidelines/core-app-quality | no date | 2026-11-30 |
| aaq | Adaptive app quality (overview, Tier 3, Tier 2, Tier 1) | https://developer.android.com/docs/quality-guidelines/adaptive-app-quality | archive lists Tier 2 of 2026-04-07 | 2026-11-30 |
| lang* | Support different languages and cultures | https://developer.android.com/training/basics/supporting-devices/languages | no date | 2026-11-30 |
| l10n* | Localize your app | https://developer.android.com/guide/topics/resources/localization | no date | 2026-11-30 |
| pseudo* | Test your app with pseudolocales | https://developer.android.com/guide/topics/resources/pseudolocales | no date | 2026-11-30 |
| applang | Per-app language preferences | https://developer.android.com/guide/topics/resources/app-languages | Android 13; AppCompat ≥ 1.6.0 | 2026-11-30 |
| dg-onb | Onboarding (design guide), UX writing | https://developer.android.com/design/ui/mobile/guides/patterns/onboarding | no date | 2026-11-30 |
| dg-set | Settings (design guide), write for settings | https://developer.android.com/design/ui/mobile/guides/patterns/settings | no date | 2026-11-30 |
| dg-pk | Passkeys (design guide), content style | https://developer.android.com/design/ui/mobile/guides/patterns/passkeys | no date | 2026-11-30 |
| dg-notif | Notifications (design guide), style | https://developer.android.com/design/ui/mobile/guides/home-screen/notifications | no date | 2026-11-30 |
| dg-help | Help and Feedback screens | https://developer.android.com/design/ui/mobile/guides/patterns/help-content | no date | 2026-11-30 |
| perm | Request runtime permissions | https://developer.android.com/training/permissions/requesting | no date | 2026-11-30 |
| dg-ios | Translate iOS designs to Android | https://developer.android.com/design/ui/mobile/guides/foundations/translate-designs | no date | 2026-11-30 |
| a14 | Android 14 features: non-linear font scaling to 200% | https://developer.android.com/about/versions/14/features | Android 14 | 2026-12-01 |

## Touch targets
- At least 48 dp for every touch target, "even if this extends past the UI element visual" `[Guideline · dg-a11y]`;
  `CAQ:Touch_Target_Size`, `AAQ2:Touch_Targets` (kept and unobscured at every window size).
- Material `Button`, `IconButton`, `ListItem`, `Checkbox`, `RadioButton`, `Switch`, `Slider`, `Surface` already reserve
  48 dp when they take actions; `Modifier.minimumInteractiveComponentSize()` "reserves at least 48 dp" in each dimension
  for custom elements, keeping their drawn size `[API · c-def, a11y-apps]`. Compose's automatic expansion of small
  targets is not enough: "always use a large enough minimum size" `[API · c-def]`.
- Design consequence [Inferred]: a 24 dp icon may be drawn small, but its tappable area is 48×48 dp; spacing between
  targets must allow that.

## Contrast and colour
| Content | Minimum | Source |
|---|---|---|
| Text under 18 sp, or bold under 14 sp | 4.5:1 | `[Guideline · a11y-apps]` |
| Larger text | 3:1 | `[Guideline · a11y-apps]` |
| Icons and non-text elements against surfaces | 3:1 | `[Guideline · dg-a11y]` |
- Core app quality states the same split in pt ("less than 18 pt or less than 14 pt if text is bold"),
  `CAQ:Visual_Contrast` `[Guideline · caq]`; the design guide simply says text "at least 4.5:1" `[Guideline · dg-a11y]`.
  [Inferred] Use 4.5:1 for all body text to satisfy both.
- Material's tonal colour system is "central to making color schemes accessible by default" `[Guideline · dg-a11y]`.
- Never colour alone: "Use cues other than color" (shape, text, haptics) `[Guideline · a11y-princ]`; links get more than
  one visual affordance `[Guideline · dg-a11y]`.
- Light and dark themes for all content, including web content, `CAQ:Theme_Support` `[Guideline · caq]`.

## Text size and font scale
- Sizes in sp so people can scale text; body never under 12 sp `[Guideline · dg-a11y]`.
- Android scales fonts non-linearly ("applies a non-linear scale for better readability"), so large text grows less
  than small text `[API · c-scale]`. From Android 14 "the system supports font scaling up to 200%", non-linearly;
  test with the maximum (200 %) enabled `[API · a14]`. A c-scale sample comment's ~0.75x–3.5x is in-app zoom only
  `[API · c-scale]`.
- Line length 45–75 characters per line in every language, `CAQ:Line_Length` `[Guideline · caq]`.
- Content zoom with Ctrl+scroll and pinch on large screens, `AAQ2:Content_Zoom` `[Guideline · aaq]`.
- Design consequence [Inferred]: layouts reflow at large scale (rows wrap, buttons grow taller, no fixed-height text
  containers); test at the largest system font size.

## Screen readers: descriptions, states, headings, actions, grouping, order
TalkBack reads semantics; Switch Access and Voice Access act on them `[Guideline · dg-a11y, a11y-princ]`.
| Need | Compose API | Rule |
|---|---|---|
| Name an icon or image | `contentDescription` | describe purpose, not looks; no role words ("Submit", not "Submit button"); unique per item, also in lists `[Guideline · a11y-apps]`; `CAQ:Content_Description` |
| Decoration | `contentDescription = null`; `hideFromAccessibility` | decorative items are silent `[API · a11y-princ, c-merge]` |
| Type of element | `Role` (Button, Switch…) | set on custom controls `[API · a11y-apps, c-sem]` |
| Current state | `stateDescription` | override the default ("On") with meaning, e.g. "Subscribed" `[API · c-sem]` |
| Action wording | `onClickLabel`, `onLongClickLabel` | "Double tap to open this article" instead of the default `[API · c-def]` |
| Gestures | `customActions` | swipe-to-dismiss, drag and drop and other gestures get a named action `[API · c-sem]`; never rely on gestures alone `[Guideline · dg-a11y]` |
| Headings | `heading()` | marks section titles for heading navigation `[API · c-sem, a11y-princ]` |
| Window-like panes | `paneTitle` | sheets and panes; unique titles across the app `[API · c-sem, a11y-princ]` |
| Changing content | `liveRegion` | Polite for most; Assertive sparingly; never on timers `[API · c-sem]` |
| Group a row or card | `mergeDescendants = true` | one focus stop; only the parent interactive `[API · a11y-princ, c-merge]` |
| Replace children | `clearAndSetSemantics` | "use it sparingly" `[API · c-merge]` |
| Reading order | `isTraversalGroup`, `traversalIndex` | default left-to-right, top-to-bottom; groups read completely first; lower index first `[API · c-trav]` |
| Lists and errors | `collectionInfo`, `collectionItemInfo`, `error()` | `[API · c-sem]` |
- Clickable and toggleable elements merge their children by default `[API · c-def]`.
- Compose 1.8.0 test checks flag contrast, small targets, traversal order and missing labels `[API · c-test]`.
- Media: pause, stop, volume and subtitles; a transcript when video carries vital information `[Guideline · a11y-princ]`.
- Design hand-off consequence [Inferred]: for each custom element state its label, role, state wording, heading
  level and gesture alternatives.

## Motion and the "Remove animations" setting
- Read `Settings.Global.ANIMATOR_DURATION_SCALE == 0f` (the system "Remove animations" setting) and disable non-essential motion, springs and shimmer when zero (see `Verified Compose Accessibility & Localization Checks` below).
- Keep meaning independent of motion: every state change is also visible as a static change, and no information is conveyed only by an animation; the HTML guide shows the final state of each transition.

## Keyboard, mouse, stylus
- Tier 3: external keyboard text input without relaunch (`AAQ3:Keyboard_Input`); click, select, scroll with mouse and
  trackpad (`AAQ3:Mouse_Trackpad_Basic`); stylus works as touch and writes in text fields on Android 14+
  (`AAQ3:Stylus_Basic`, `AAQ3:Stylus_Text_Input`) `[Guideline · aaq]`.
- Tier 2: Tab and arrow navigation through main flows (`AAQ2:Keyboard_Navigation`); shortcuts for select, cut, copy,
  paste, undo, redo (`AAQ2:Keyboard_Shortcuts`); Space plays and pauses (`AAQ2:Keyboard_Media_Playback`); Enter sends in
  communication apps (`AAQ2:Keyboard_Send`); Esc exits: closes dialogs and menus, clears search, exits full screen,
  aborts editing (`AAQ2:Keyboard_Exit`); right-click context menus next to the item (`AAQ2:Context_Menus`,
  `AAQ2:UI_Secondary_Elements`); hover states (`AAQ2:Hover_States`); a visible focus state on custom interactive
  elements (`AAQ2:Drawable_Focus`) `[Guideline · aaq]`.

## Core app quality items a design decides
| ID | What the design must make true | Source |
|---|---|---|
| Consistent_UX | consistent experience for all use cases on all form factors | caq |
| Display_State_Parity | orientations and fold states expose the same features | caq |
| Fullscreen_Display | fills the window in both orientations; not letterboxed | caq |
| Orientation_Transitions | rapid rotation and folding without losing state | caq |
| Graphic_Quality | vector drawables; no blur or pixelation | caq |
| Line_Length | 45–75 characters per line | caq |
| Theme_Support | light and dark themes, web content included | caq |
| Back_Button_Nav | standard back; no custom on-screen back prompts | caq |
| Back_Gesture_Nav | gesture back and home | caq |
| State_Preservation | exact state on return from Recents or sleep; no data loss on back | caq |
| Notification_Quality / Conversation_Quality | relevant notifications, channels, groups; `MessagingStyle` and direct reply for conversations | caq |
| Touch_Target_Size / Visual_Contrast / Content_Description | 48 dp; 4.5:1 and 3:1; descriptions | caq |
| Audio_Playback_Start | playback or a preparing indicator within 1 s | caq |
| Video_PiP | picture-in-picture for video | caq |
| System_Sharesheet | share with the Android Sharesheet | caq |
| App_Startup_Time | progress shown if loading takes over 2 s | caq |
| Minimize_Permissions / Runtime_Permissions / Permission_Rationale / Graceful_Degradation | minimum scope; ask in context; explain; work after denial | caq |
| Autofill_Hints / Credential_Manager / Biometric_Authentication / App_Logins_Restoration | autofill types; unified sign-in; biometrics for sensitive data; sign-in restored on new devices | caq |
| App_Data_Backup | data and state survive backup and device transfer | caq |
| Play_Misleading_Content / Play_Device_References | store screenshots true to the app; no non-Android devices | caq |
Material components are to be used "in place of Android platform components where possible" `[Guideline · caq]`.

## Adaptive app quality items a design decides
Tier 3 (adaptive ready) is Google Play's baseline for large screens and foldables; Tier 2 and Tier 1 earn promotion
and badging `[Guideline · aaq]`.
| Tier · ID | What it asks | Source |
|---|---|---|
| 3 · Config_Changes | fills the window; no letterboxing; keeps scroll, typed text, keyboard and playback across rotation, folding, resizing | aaq |
| 3 · Config_Combinations | handles combined changes (resize then rotate) | aaq |
| 3 · Multi-Window_Functionality / Multi-Resume | fully works in split screen; keeps updating when not focused | aaq |
| 3 · Camera_Preview / Media_Projection | correct orientation and proportions everywhere | aaq |
| 3 · Keyboard_Input / Mouse_Trackpad_Basic / Stylus_Basic / Stylus_Text_Input | see above | aaq |
| 2 · Responsive_adaptive_layouts | layouts per window size class: rails expanding to panels, grids adding columns, text columns, trailing panels open on desktop, multi-pane where useful | aaq |
| 2 · UI_Secondary_Elements | no full-width sheets, buttons or text fields on large screens; small modals keep context; context menus beside the item; rails replace bars; drawers become expanded rails; images not stretched | aaq |
| 2 · Touch_Targets / Drawable_Focus | 48 dp everywhere; visible focus | aaq |
| 2 · Keyboard_* / Context_Menus / Content_Zoom / Hover_States | see above | aaq |
| 1 · per experience | desktop, foldables (postures), camera and audio, stylus, cars, TV, XR, games, widgets: separate pages, not read here | aaq |
Store listing: screenshots for tablets and foldables (1:1 and 4:3 inner displays, folded outer screens) are asked for
`[Guideline · aaq]`.

## Right to left
- Declare `supportsRtl`; use start and end, never left and right; forward arrows point left in RTL `[API · lang]`.
- `autoMirrored` flips only simple drawables; mirror by hand when a drawable has several parts or flipping changes its
  meaning; the full what-to-mirror list is Material's bidirectionality page (not read) `[API · lang]`.
- Wrap inserted text of the other direction (addresses, phone numbers) with `BidiFormatter.unicodeWrap()`; numbers
  through format strings so they follow the locale `[API · lang]`.
- Preview with `@Preview(locale = "ar")` `[API · lang]`.

## Per-app languages
- Android 13+: people choose an app's language in system settings (Settings › System › Languages & input › App
  languages, or Settings › Apps › the app › Language) `[API · applang]`.
- Enable it with an automatically generated `LocaleConfig` (AGP 8.1+); an in-app picker is optional and must use
  `AppCompatDelegate.setApplicationLocales` / `LocaleManager` so it stays in sync with system settings (AppCompat 1.6.0+
  for Android 12 and lower) `[API · applang]`.
- Changing the language recreates the activity; Compose re-resolves strings `[API · applang]`.
- Design consequence [Inferred]: a language row in settings is optional; when present it reflects the system choice.

## Text expansion and pseudolocales
- `en-XA` adds accents, lengthens text and brackets each message; `ar-XB` turns text right-to-left; enable in debug
  builds and pick in Settings with developer options `[API · pseudo]`.
- No percentage for text expansion is given on the pages read [Unchecked]. [Inferred] Design every label to survive the
  `en-XA` lengthening: no fixed widths for text, wrapping allowed.

## Writing Android UI text
No standalone Android UI-writing guide was found on developer.android.com; Material's content guidance lives on
m3.material.io, which this file does not use. What the Android design guides say:
- **Tone.** Clear, assistive, encouraging; errors focus on the fix, never mock or frustrate `[Guideline · dg-onb]`.
- **Feedback.** Non-modal snackbars and toasts for brief status, not dialogs `[Guideline · dg-onb]`.
- **Settings labels.** Brief and meaningful, may wrap; most important word first; neutral words ("Block") over "Don't"
  or "Never"; impersonal ("Notifications", not "Notify me"), second person if needed, never first person; no generic
  verbs (Set, Change, Edit, Modify, Manage, Use, Select, Choose); don't repeat the section title; no jargon; supporting
  text only when it adds the current state `[Guideline · dg-set]`. The entry is "Settings", never "Options" or
  "Preferences" `[Guideline · dg-set]`.
- **Help.** "Help" and "Send Feedback" are the standard labels; keep names consistent across platforms
  `[Guideline · dg-help]`.
- **Sign-in vocabulary.** "Sign in" (verb), "sign-in" (noun), not "Log in"; "Sign in with a passkey"; "Create a
  passkey"; "Save a passkey to [password manager]"; "delete" for passkeys; "passkey" lowercase, not a proper noun; lead
  with benefits, not the word "passkey" `[Guideline · dg-pk]`.
- **Notifications.** Title ≤ 30 characters, the most important information, no app name, no bare variables; text
  ≤ 40 characters, not repeating the title `[Guideline · dg-notif]`.
- **Permissions.** Explain what data and what benefit; say which features are unavailable after a refusal, specifically
  `[Guideline · perm]`.
- **Capitalisation.** No Android page read states a rule for button or title capitalisation [Unchecked]; the examples
  above use sentence case ("Send Feedback" is the one title-case label) [Inferred].
- **Store-facing text.** Screenshots and videos must not misrepresent the app, `CAQ:Play_Misleading_Content`.

## Verified Semantics & Focus additions (2026-12-16, `semantics.md.txt`)
- **`progressBarRangeInfo`**: set `progressBarRangeInfo = ProgressBarRangeInfo(current, range)` on custom progress indicators.
- **`customActions` for multi-action rows**: consolidate secondary row actions into the container's `customActions` menu for Switch Access / Voice Access, and clear redundant child button semantics with `Modifier.clearAndSetSemantics {}`.
- **`stateDescription` ordering & auto-merging**: place `Modifier.semantics { stateDescription = ... }` **before** `.toggleable(...)` to override default On/Off labels; `ListItem` (alongside clickable/toggleable elements) merges descendants automatically. Accessibility services read the unmerged tree; Compose tests inspect the merged tree by default (`useUnmergedTree = true` for unmerged).
- **Keyboard focus & reduced motion**: never confuse a persistent `outline` border with focus; restore focus to the trigger when dialogs/sheets/menus close; never trap focus in non-modal panels; replace shimmer with static placeholders under reduced motion (`ANIMATOR_DURATION_SCALE`).

## Android 13+ / M3E System Accessibility, Gestures & Foldable Contract

Design and verify against Android's real system accessibility settings and Compose UI Check audits:

- **Display Size + Font Scale 200% Compounding:** Android users can scale **Display Size** (shrinking effective `dp` viewport down below `320 dp`) AND **Font Scale (`200%`)** independently. Never hardcode `px` or fixed text-container heights; verify combined Largest Display Size + 200% Font Scale so buttons, chips, and app bars wrap or scroll without clipping.
- **Color Correction & Grayscale Luminance:** Test under Deuteranomaly, Protanomaly, Tritanomaly, and Grayscale (`Color Correction`). Status, errors, selection, and charts must remain distinguishable via luminance (`≥ 3:1` non-text, `≥ 4.5:1` text) + shape/icon/text; tonal `surfaceContainer*` steps must stay legible in grayscale.
- **Remove Animations (`ANIMATOR_DURATION_SCALE == 0`):** Respect `Animator.areAnimatorsEnabled()` / `Settings.Global.ANIMATOR_DURATION_SCALE`. Material 3 Expressive bouncy spatial springs, wavy progress indicators, Lottie loops, and shimmer skeletons must snap cleanly or show static placeholders when animations are removed.
- **Switch Access Scan-Step & Focus Discipline:** Merge card/row children (`mergeDescendants = true`), consolidate secondary row actions into `customActions`, guarantee a visible high-contrast focus ring (`≥ 3:1`) on every interactive control, and define logical `isTraversalGroup` / `traversalIndex` order.
- **Predictive Back Edge-Gesture Clearance (`safeGestures`):** Keep horizontal swipe actions, sliders, carousels, and drag handles clear of the left/right system back-gesture edge zones (`~24–32 dp`) so users do not accidentally trigger Predictive Back.
- **Foldable Hinge & Tabletop Ergonomics (`FoldingFeature`):** Never place interactive targets or readable text across a physical hinge/fold (`occlusionType`); in tabletop posture, place passive media/content in the upper pane and primary touch controls in the lower pane.

## Not found or unchecked
- A text-expansion percentage; plural and date-format guidance (not on the localisation pages read).
- A capitalisation rule for Android UI text; a standalone Android writing guide.
- Material's bidirectionality (mirroring) list and any m3.material.io content, by the brief's rule.
- Tier 1 experience pages (desktop, stylus, camera and audio) not read.
