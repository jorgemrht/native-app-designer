# Android accessibility, quality, languages and writing

What a design decides about accessibility in Compose and Material 3 (Compose Material3 **1.5.0**), the quality a
design decides, right-to-left, per-app languages, pseudolocales, and how to write Android UI text. Patterns are in
`android-patterns.md`; component sizes in `android-components.md`. **(not certain)** marks what is not confirmed: say so
when a design depends on it.

## Contents

- Touch targets
- Contrast and colour
- Text size and font scale
- Screen readers: descriptions, states, headings, actions, grouping, order
- Motion and the "Remove animations" setting
- Keyboard, mouse, stylus
- Quality a design decides
- Large screens and foldables: what a design decides
- Right to left
- Per-app languages
- Text expansion and pseudolocales
- Writing Android UI text
- Semantics and focus details
- Android 13+ / M3E System Accessibility, Gestures & Foldable Contract

## Touch targets
- At least 48 dp for every touch target, even where that is larger than the drawn element (kept and unobscured at every
  window size).
- Material `Button`, `IconButton`, `ListItem`, `Checkbox`, `RadioButton`, `Switch`, `Slider`, `Surface` already reserve
  48 dp when they take actions; `Modifier.minimumInteractiveComponentSize` reserves at least 48 dp in each dimension
  for custom elements, keeping their drawn size. Compose's automatic expansion of small targets is not enough: always
  set a large enough minimum size.
- Design consequence: a 24 dp icon may be drawn small, but its tappable area is 48×48 dp; spacing between
  targets must allow that.
- Leave 8 dp or more between targets; pointer-only targets are at least 44 dp.

## Contrast and colour
| Content | Minimum |
|---|---|
| Text under 18 sp, or bold under 14 sp | 4.5:1 |
| Larger text | 3:1 |
| Icons and non-text elements against surfaces | 3:1 |
- The split is the same in pt: large text is 18 pt regular or 14 pt bold and up. Use 4.5:1 for
  all body text.
- Disabled elements are exempt.
- Containers of clustered controls (a group of buttons) need 3:1 against the background; one that stands alone, such as a
  FAB, does not.
- Material's tonal colour roles, used in their pairs, make a scheme accessible by default.
- The essential parts inside an informative picture need contrast too: 3:1 for large text, 4.5:1 for small.
- Never colour alone: add another cue (shape, text, haptics); links get more than one visual affordance.
- Light and dark themes for all content, including web content.

## Text size and font scale
- Sizes in sp so people can scale text; body never under 12 sp.
- Android scales fonts non-linearly, so large text grows less than small text. From Android 14 it goes up to 200 %; test
  with the maximum (200 %) enabled.
- Line length 40–60 characters at every window size.
- When text grows, only text and line height scale: padding, gaps and controls without text stay the same. Side-by-side
  buttons stack; scroll vertically, never both ways.
- Navigation bar and rail: items grow in height with the text and labels may wrap to two lines, whole and in sight up to
  200 %; only beyond that may they be cut. The other accepted way, also for the top app bar and fixed tabs, is to keep the
  text size and show it enlarged in a tooltip on touch and hold.
- Wrap important text. An ellipsis is accessible only if a tooltip or link reveals the rest.
- An app with its own text-size control offers plain multipliers (1.5x, 2x) of the default size.
- Content zoom with Ctrl+scroll and pinch on large screens.
- Design consequence: layouts reflow at large scale (rows wrap, buttons grow taller, no fixed-height text
  containers); test at the largest system font size.

## Screen readers: descriptions, states, headings, actions, grouping, order
TalkBack reads semantics; Switch Access and Voice Access act on them.
| Need | Compose API | Rule |
|---|---|---|
| Name an icon or image | `contentDescription` | describe purpose, not looks; no role words ("Submit", not "Submit button"); unique per item, also in lists |
| Decoration | `contentDescription = null`; `hideFromAccessibility` | decorative items are silent |
| Type of element | `Role` (Button, Switch…) | set on custom controls |
| Current state | `stateDescription` | override the default ("On") with meaning, e.g. "Subscribed" |
| Action wording | `onClickLabel`, `onLongClickLabel` | "Double tap to open this article" instead of the default |
| Gestures | `customActions` | swipe-to-dismiss, drag and drop and other gestures get a named action; never rely on gestures alone |
| Headings | `heading` | marks section titles for heading navigation |
| Window-like panes | `paneTitle` | sheets and panes; unique titles across the app |
| Changing content | `liveRegion` | Polite for most; Assertive sparingly; never on timers |
| Group a row or card | `mergeDescendants = true` | one focus stop; only the parent interactive |
| Replace children | `clearAndSetSemantics` | sparingly |
| Reading order | `isTraversalGroup`, `traversalIndex` | default left-to-right, top-to-bottom; groups read completely first; lower index first |
| Lists and errors | `collectionInfo`, `collectionItemInfo`, `error` | |
- Clickable and toggleable elements merge their children by default.
- Compose 1.8.0 test checks flag contrast, small targets, traversal order and missing labels.
- Alt text gives the meaning in context, without "image of", without repeating the caption, in about 125 characters and
  never over 140. Name the kind of picture only when it helps (chart, map, diagram, screenshot, headshot: "Map of…"). A
  chart: what it shows plus the takeaway, not every point; if made for analysis, its structure and a link to the data.
  Text inside an image goes in its alt text. An animation that says something not written on screen needs alt text, worded
  like a title; a long video takes an audio description instead.
- Headings follow the content's hierarchy, whatever their drawn size: one title per screen, no level skipped.
- Give generic buttons and links ("Save", "Learn more") a label with their object when several share a screen.
- What each component says:
  - Badge: after its destination, the number of a count or "New notification" for a plain dot.
  - Extended FAB: a label that starts with the same first word as the visible one ("Create" → "Create a new invite"), and no
    tooltip. Focus reaches a FAB early: app bar, navigation bar, FAB, then the page.
  - FAB menu: close button first ("Toggle menu", expanded or collapsed), then the items from top to bottom.
  - Split button: the trailing half is named after the action ("More watch options") and says expanded or collapsed.
  - Menu: focus lands on the first item; the icon of an item with text is silent.
  - Chips: radio buttons where only one can be chosen, buttons otherwise.
  - Carousel: the total and the current item. Date: whole ("Monday, August 17"); day initials show the word in a tooltip.
  - Snackbar: announced politely; it never takes or traps focus. Side sheet: announced as a dialog.
- Media: pause, stop, volume and subtitles; a transcript when video carries vital information.
- Design hand-off consequence: for each custom element state its label, role, state wording, heading
  level and gesture alternatives.

## Motion and the "Remove animations" setting
- Read `Settings.Global.ANIMATOR_DURATION_SCALE == 0f` (the system "Remove animations" setting) and disable
  non-essential motion, springs and shimmer when zero (see Semantics and focus details below).
- Reduced motion: replace slides and scaling with a subtle fade; drop parallax and shape morphing.
- Keep meaning independent of motion: every state change is also visible as a static change, and no information is
  conveyed only by an animation; the HTML guide shows the final state of each transition.

## Keyboard, mouse, stylus
- The least: external keyboard text input without relaunch; click, select, scroll with mouse and
  trackpad; stylus works as touch and writes in text fields on Android 14+.
- Better: Tab and arrow navigation through main flows; shortcuts for select, cut, copy, paste, undo, redo; Space
  plays and pauses; Enter sends in communication apps; Esc closes dialogs and menus, clears search, leaves full screen and
  aborts editing; right-click menus next to the item; hover states; a visible focus on custom interactive elements.
- Say where focus starts on each screen and in each complex card (on a search home, the search field).
- Arrows move inside a group (menu, grid, chips, button group) and Tab moves between groups: a set of related buttons is one
  stop, and the group itself takes no focus and no label.
- A dialog takes focus when it opens, on the first thing that can be used; Tab goes round inside it, and closing returns
  focus to its trigger. A modal floating pane does the same, or goes to the next logical element if nothing opened it; a
  non-modal one lets focus in and out, in reading order.
- Shortcuts use two or more keys and are listed somewhere in the app. One of a single key acts only while its component has
  focus, and can be changed. Ctrl+R refreshes, besides the visible button.
- The wheel or two fingers also scroll horizontal rows. On a map the wheel zooms and dragging pans; on a canvas or a
  document the wheel scrolls and Ctrl+wheel zooms; + and − buttons in both.
- Cursor by what is under it: a hand on links and linked pictures, an I-beam on text, resize arrows on the edge of a
  pane that can be resized. In text, dragging with a pointer selects and with a finger scrolls; double click takes the
  word, triple the paragraph.
- Text selected with a pointer or stylus shows no touch handles, and uses the right-click menu; touch selection always
  shows them. Hide the on-screen keyboard while a physical one is attached.

## Quality a design decides

- Consistent experience for all use cases on all form factors.
- Orientations and fold states expose the same features.
- Fills the window in both orientations; not letterboxed.
- Rapid rotation and folding without losing state.
- Vector drawables; no blur or pixelation.
- 40–60 characters per line.
- Light and dark themes, web content included.
- Standard back; no custom on-screen back prompts.
- Back and home work by gesture.
- Exact state on return from Recents or sleep; no data loss on back.
- Relevant notifications, channels, groups; `MessagingStyle` and direct reply for conversations.
- Targets of 48 dp, contrast of 4.5:1 and 3:1, descriptions for images and icons.
- Playback or a preparing indicator within 1 s.
- Picture-in-picture for video.
- Share with the Android Sharesheet.
- Progress shown if loading takes over 2 s.
- Permissions: minimum scope; ask in context; explain; work after denial.
- Autofill types; unified sign-in; biometrics for sensitive data; sign-in restored on new devices.
- Data and state survive backup and device transfer.
- Store screenshots true to the app; no non-Android devices.

Use Material components instead of the older platform ones wherever one exists.

## Large screens and foldables: what a design decides
The first four are the minimum on large screens and foldables; the rest is what makes the app good there.

- Fills the window; no letterboxing; keeps scroll, typed text, keyboard and playback across rotation, folding, resizing.
- Handles combined changes (resize then rotate).
- Fully works in split screen; keeps updating when not focused.
- Camera preview and screen sharing in the right orientation and proportions everywhere.
- Layouts per window size class: rails expanding to panels, grids adding columns, text columns, trailing panels open on
  desktop, multi-pane where useful.
- No full-width sheets, buttons or text fields on large screens; small modals keep context; context menus beside the
  item; rails replace bars; drawers become expanded rails; images not stretched.
- 48 dp wherever touch is possible; visible focus. With a pointer only, 44 dp is the least.
- Cars, TV, XR and games are not covered here.

Store listing: screenshots for tablets and foldables (1:1 and 4:3 inner displays, folded outer screens) are asked for.

## Right to left
- Declare `supportsRtl`; use start and end, never left and right; forward arrows point left in RTL.
- `autoMirrored` flips only simple drawables; mirror by hand when a drawable has several parts or flipping changes its
  meaning.
- **Mirror**: layout and panes, rail (to the right edge), app bar, toolbar order, badges (top left), leading and
  trailing icons, back, forward and send icons, swipe actions; linear progress fills from the right and timelines run
  from it, except in Hebrew. An extended FAB goes to the bottom left on compact and medium; from expanded it stays at
  the bottom right, or in the rail. A side sheet opens on the left edge.
- **Do not mirror**: media controls and their progress, clocks, circular progress, clockwise refresh icons, order of an
  email address (domain to the right); charts in Persian and Urdu. AM/PM goes on the left. The help icon mirrors only in
  some languages (Persian, Urdu).
- Wrap inserted text of the other direction (addresses, phone numbers) with `BidiFormatter.unicodeWrap`; numbers
  through format strings so they follow the locale.
- Preview with `@Preview(locale = "ar")`.

## Per-app languages
- Android 13+: people choose an app's language in system settings (Settings › System › Languages & input › App
  languages, or Settings › Apps › the app › Language).
- Enable it with an automatically generated `LocaleConfig` (AGP 8.1+); an in-app picker is optional and must use
  `AppCompatDelegate.setApplicationLocales` / `LocaleManager` so it stays in sync with system settings (AppCompat 1.6.0+
  for Android 12 and lower).
- Changing the language recreates the activity; Compose re-resolves strings.
- Design consequence: a language row in settings is optional; when present it reflects the system choice.

## Text expansion and pseudolocales
- `en-XA` adds accents, lengthens text and brackets each message; `ar-XB` turns text right-to-left; enable in debug
  builds and pick in Settings with developer options.
- Other languages average 1.5 times the length of English. Design every label to survive the
  `en-XA` lengthening: no fixed widths for text, wrapping allowed.

## Writing Android UI text
These rules hold for every text on screen; the punctuation ones are for English.

- **Capitalisation.** Sentence case for everything: titles, headings, buttons, menu items, navigation, app bars; never
  blocks of capitals.
- **Punctuation (English).** No full stop on a single sentence in labels, tooltips, bullets or dialog bodies; full stops
  with several sentences. No colon after headings. No ellipsis on buttons or menu items, only for work in progress
  ("Loading…"). Exclamation marks only for greetings and real achievements, not empty states. Contractions, except
  where a warning needs the weight of "do not"; the serial comma.
- **Numbers and signs (English).** Thousands separator from 1,000, but not in addresses, frequencies or years; from a
  million, "23M" when only the scale matters and the exact figure when it is the information. Ranges take an en dash
  with no spaces (9 AM–noon); instead of an em dash, a comma or a new sentence; no spaces round a hyphen. "&" only in
  headings, navigation labels, column heads and buttons, and better "and" if it fits. Brackets define a term, never add
  an aside. Emphasis is bold; italics for one word or a name at most. "For example" and "and more", not "e.g." or
  "etc."; months and days in full when there is room.
- **Person.** "You" and "your", or no pronoun; never mixed with "my"; avoid "we"; "I" only for consent. In settings
  labels, impersonal first (below).
- **Consequences.** State what will happen and how to undo it, neutrally, without alarm.
- **For translation.** Short sentences, no idioms, jargon or abbreviations; repeat the noun instead of "it" or "this"; no
  "please", "sorry" or "thank you" in errors ("please" only when asking for something inconvenient). Common time
  abbreviations (AM/PM, min, h) are fine. Not one word as noun and verb in the same text ("filter", "change"). Examples
  that work anywhere; where a local one is needed (a place, a name, a currency, a date format), a note lets the translator
  replace it.
- **Tone.** Clear, assistive, encouraging; errors focus on the fix, never mock or frustrate.
- **Feedback.** Non-modal snackbars and toasts for brief status, not dialogs.
- **Settings labels.** Brief and meaningful, may wrap; most important word first; neutral words ("Block") over "Don't"
  or "Never"; impersonal ("Notifications", not "Notify me"), second person if needed, never first person; no generic
  verbs (Set, Change, Edit, Modify, Manage, Use, Select, Choose); don't repeat the section title; no jargon; supporting
  text only when it adds the current state. The entry is "Settings", never "Options" or
  "Preferences".
- **Help.** "Help" and "Send Feedback" are the standard labels; keep names consistent across platforms.
- **Sign-in vocabulary.** "Sign in" (verb), "sign-in" (noun), not "Log in"; "Sign in with a passkey"; "Create a
  passkey"; "Save a passkey to [password manager]"; "delete" for passkeys; "passkey" lowercase, not a proper noun; lead
  with benefits, not the word "passkey". The same split for its family: "check in" is the verb, "check-in" the noun.
- **Notifications.** Title under 29 characters, the most important information, no app name, no bare variables; collapsed
  text under 40 characters, not repeating the title; expanded under 80; one or two buttons of one or two words. The fact
  goes first in the sentence and, when an action is wanted, say which. Name the weekday, not "today" or "tomorrow", unless
  the notification dismisses itself at a set time. No jokes; an emoji adds to a word, never replaces it, and never goes
  with bad news; none during onboarding.
- **Permissions.** Explain what data and what benefit; say which features are unavailable after a refusal, specifically.
- **Store-facing text.** Screenshots and videos must not misrepresent the app.

## Semantics and focus details
- **`progressBarRangeInfo`**: set `progressBarRangeInfo = ProgressBarRangeInfo(current, range)` on custom progress
  indicators. The loading indicator is announced as a progress bar too, and both say what is loading: "Loading news
  article", "Refreshing page".
- **Bottom sheet handle**: when it is shown, the sheet's top 48 dp are its touch area. It takes focus, has a label and the
  button role, and is the only part of the sheet itself to label.
- **`customActions` for multi-action rows**: consolidate secondary row actions into the container's `customActions` menu
  for Switch Access / Voice Access, and clear redundant child button semantics with `Modifier.clearAndSetSemantics {}`.
- **`stateDescription` ordering & auto-merging**: place `Modifier.semantics { stateDescription = ... }` **before**
  `.toggleable(...)` to override default On/Off labels; `ListItem` (alongside clickable/toggleable elements) merges
  descendants automatically. Accessibility services read the unmerged tree; Compose tests inspect the merged tree by
  default (`useUnmergedTree = true` for unmerged).
- **Keyboard focus & reduced motion**: never confuse a persistent `outline` border with focus; restore focus to the
  trigger when dialogs/sheets/menus close; never trap focus in non-modal panels; replace shimmer with static
  placeholders under reduced motion (`ANIMATOR_DURATION_SCALE`).

## Android 13+ / M3E System Accessibility, Gestures & Foldable Contract

Design and verify against Android's real system accessibility settings and Compose UI Check audits:

- **What each gesture means:** double tap zooms; a sideways swipe changes between peers or acts on a row; long press opens
  more or selects; long press and drag reorders. Do not give one of them another meaning.
- **Display Size + Font Scale 200% Compounding:** Android users can scale **Display Size** (shrinking effective `dp`
  viewport down below `320 dp`) AND **Font Scale (`200%`)** independently. Never hardcode `px` or fixed text-container
  heights; verify combined Largest Display Size + 200% Font Scale so buttons and chips wrap, content scrolls and nothing
  clips (bars: see Text size and font scale).
- **Color Correction & Grayscale Luminance:** Test under Deuteranomaly, Protanomaly, Tritanomaly, and Grayscale
  (`Color Correction`). Status, errors, selection, and charts must remain distinguishable via luminance (`≥ 3:1`
  non-text, `≥ 4.5:1` text) + shape/icon/text; tonal `surfaceContainer*` steps must stay legible in grayscale.
- **Remove Animations (`ANIMATOR_DURATION_SCALE == 0`):** Respect `Animator.areAnimatorsEnabled` /
  `Settings.Global.ANIMATOR_DURATION_SCALE`. Material 3 Expressive bouncy spatial springs, wavy progress indicators,
  Lottie loops, and shimmer skeletons must become a subtle fade, a plain change or a static placeholder when animations
  are removed.
- **Switch Access Scan-Step & Focus Discipline:** Merge card/row children (`mergeDescendants = true`), consolidate
  secondary row actions into `customActions`, guarantee a visible high-contrast focus ring (`≥ 3:1`) on every
  interactive control, and define logical `isTraversalGroup` / `traversalIndex` order.
- **Predictive Back Edge-Gesture Clearance (`safeGestures`):** Keep horizontal swipe actions, sliders, carousels, and
  drag handles clear of the left/right system back-gesture edge zones (`~24–32 dp`) so users do not accidentally trigger
  Predictive Back.
- **Foldable Hinge & Tabletop Ergonomics (`FoldingFeature`):** Never place interactive targets or readable text across a
  physical hinge/fold (`occlusionType`); in tabletop posture, place passive media/content in the upper pane and primary
  touch controls in the lower pane.
