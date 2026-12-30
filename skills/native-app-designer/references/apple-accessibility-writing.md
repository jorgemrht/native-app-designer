# Apple accessibility, writing, inclusion and right to left

> What an iPhone, iPad or Mac design owes to accessibility, writing, inclusion and other languages, on iOS, iPadOS and
> macOS 27. Companion of `apple-foundations.md` (type, colour, materials, motion). «(not certain)» marks what Apple
> leaves open: say so when a design depends on it.

## Contents

- Accessibility
- System settings a design must answer
- VoiceOver
- App Store: Accessibility Nutrition Labels
- Writing
- Inclusion
- Right to left
- Text that grows in other languages
- iOS 27 System Accessibility Settings & Assistive Tech Contract
- macOS 27 Direct Touch & SwiftUI Localization Rules
- Not certain: say so when a design depends on it

## Accessibility

**Principles**: an accessible interface is intuitive (familiar, consistent), perceivable (no single channel carries
information) and adaptable (follows system features and personal settings). Audit with Accessibility Inspector.

**Text size**
- Let people enlarge text by **at least 200 %** (140 % on watchOS), through Dynamic Type or custom UI.
- Default/minimum sizes: iOS, iPadOS 17/11 pt; macOS 13/10 pt. Thin weights need larger sizes.
- macOS has no Dynamic Type, so a Mac app meets the 200 % goal only through its own controls (or system ones).
- On iOS 27 at the largest accessibility text size (`assets/data/apple-measures.json`): an inline navigation title grows
  from 17 to 21 pt and its bar keeps its height; a large title grows from 34 to 60 pt and its bar from 106 to 127;
  toolbar buttons grow in width only; tab bar labels stay at 10 pt.
- Layout rules for large text (stacking, no truncation, fewer columns, keep hierarchy) are in `apple-foundations.md` ›
  Typography.
- **Bars at the accessibility sizes.** Tab bar buttons stay small, to leave room for the content, and offer the Large
  Content Viewer; people who enlarge text don't expect tab titles to grow. Use the viewer only where an item has to stay
  small. Whether a navigation bar's inline title and toolbar buttons offer the viewer is left open (not certain). A
  custom bar item that must stay small adds the viewer itself.

**Contrast** — Accessibility Inspector uses WCAG Level AA:
| Text size | Weight | Minimum ratio |
|---|---|---|
| up to 17 pt | all | 4.5:1 |
| 18 pt | all | 3:1 |
| all | bold | 3:1 |
- WCAG and APCA are both valid standards. If default colours miss the minimum, at least provide a higher-contrast scheme
  under Increase Contrast. Check light and dark.
- In Dark Mode: never below 4.5:1; aim for 7:1 for custom colours, especially small text.
- Prefer system colours; they carry accessible variants.

**Colour alone**: never the only signal; add shapes, icons or text (red-green and blue-orange pairings are hard for
colour-blind people); consider letting people customise chart colours.

**Hit targets and spacing**
| Platform | Default control size | Minimum control size |
|---|---|---|
| iOS, iPadOS | 44×44 pt | 28×28 pt |
| macOS | 28×28 pt | 20×20 pt |
- Padding: about **12 pt** around elements with a bezel; about **24 pt** around the visible edges of elements without one.
- On a Mac with a touch display: larger tap targets and controls that expand on touch, keeping size and density for
  pointer use.

**Mobility and input**: simplest gestures for frequent actions; no custom multi-finger gestures; every gesture has an
on-screen alternative (swipe to delete + Edit mode); label elements for Voice Control; support Siri/Shortcuts, Full
Keyboard Access (don't override system shortcuts), Switch Control, AssistiveTouch, Pointer Control.

**Hearing**: captions, subtitles, audio descriptions, transcripts; pair audio cues with haptics and with visual cues. When a
sound guides people to something, a mark on screen points to where it is, above all if it is out of view.

**Cognitive**: simple, familiar interactions; avoid views that auto-dismiss on a timer, prefer explicit dismissal; no
autoplay without controls; honour Dim Flashing Lights; care with fast or blinking animation. Assistive Access (iOS,
iPadOS): keep only core features, one interaction per screen, confirm hard-to-undo actions twice. It draws a few large,
plainly named buttons, Back among them: name the two or three functions that survive.

## System settings a design must answer
| Setting | What it asks | API to read it |
|---|---|---|
| Reduce Motion | Cut automatic and repetitive motion (zoom, scale, peripheral); tighter springs, less bounce; motion tracks the gesture; no animated z-depth; fades instead of slides; no animating through blur. No large animations, least of all those that simulate the third dimension. | `accessibilityReduceMotion` |
| Reduce Transparency | Backgrounds become opaque, not semi-transparent; Liquid Glass variants change appearance and some effects are removed or modified. | `accessibilityReduceTransparency` |
| Increase Contrast | System colours switch to their increased-contrast values (in the colour JSON); every custom colour needs an increased-contrast variant per appearance with clearly higher differentiation. | `colorSchemeContrast` → `.standard` / `.increased`; read-only, set by the person |
| Bold Text | System fonts respond automatically; custom fonts must implement it. | `legibilityWeight` reflects the Bold Text setting |
| Dark Mode | See apple-foundations.md; test with Increase Contrast and Reduce Transparency, alone and together. Text that stays dark in Dark Mode (on a coloured fill) can end with less contrast under Increase Contrast: measure it apart. | `colorScheme` |
| Always On (iPhone Lock Screen) | Widgets, Live Activities and notifications stay in sight, dimmed: still legible, balances and health data hidden, and few, quiet changes, since the phone lies face up and any movement distracts. | `isLuminanceReduced`, `privacySensitive()` |
- A design states, for each custom element (custom glass, custom colour, custom animation), what it becomes under each
  setting.

## VoiceOver
- **Labels**: give every key element an alternative label; system controls have generic ones, so replace them with
  labels that say what the control does in this app; label every custom element and every icon-only button; keep labels
  current as content changes.
- **Images**: describe meaningful images, only what the image itself conveys (nearby captions are read anyway); hide
  purely decorative images (`accessibilityHidden`). Charts get a concise description of what they show, and their
  interactions must be reachable.
- **Charts**: decide whether each mark is read (steps per day) or each stretch (a route's climbs); a small chart that is a
  button has one label. A label gives the date or place first and then the value, in the same order every time: whole words
  («June 6», «60 minutes», not «6/6», «60m»), no judgement («almost», «rapidly») and no colours. Hide the visible axis
  labels from VoiceOver, and give the chart a title and a summary for Audio Graphs.
- **Titles and headings**: a unique, succinct title per screen (the first thing VoiceOver reads) and accurate section
  headings.
- **Order and grouping**: VoiceOver reads in the language's reading order (US English: top to bottom, left to right).
  Where a relationship is only visual, group it — e.g. each image with its caption, not all images then all captions.
- **Changes**: announce visible content or layout changes.
- **Rotor**: expose headings, links and other content types to the rotor.
- **Traits and hints** (button, header, selected…): set them through the SwiftUI accessibility API; the rules are in the
  iOS 27 contract below.

## App Store: Accessibility Nutrition Labels
- Shown on the App Store product page, declared **per device type** in App Store Connect. Features: **VoiceOver, Voice
  Control, Larger Text (text to 200 % or more), Dark Interface, Differentiate Without Color Alone, Sufficient Contrast,
  Reduced Motion, Captions, Audio Descriptions**. Larger Text does not apply on Mac; Voice Control not on Apple TV or
  Watch. An optional accessibility URL can be added.
- Currently **voluntary**; they will become required for new apps and updates, with notice first and no date set. Labels
  display on the App Store across iOS, iPadOS and macOS (since OS 26).
- The product designer should plan the nine features so the labels can honestly be declared.

## Writing
**Voice and tone**: decide the app's voice (who you address, how they should feel) and keep a term list; vary tone with
the situation (direct for a fall alert, congratulatory for a streak). Be clear and brief; read aloud. Plain language, no
jargon, no gendered terms; write for localisation.

**Rules a design applies**
- **Most important first** on each screen; split several ideas across screens.
- **Buttons and links**: almost always a verb; clarity over cleverness ("Send", not "Let's do it!"); links say where
  they go, never "Click here".
- **Multi-step flows**: start with "Get Started"; use "Continue" or "Next" (or a hint of the next step) consistently;
  finish with "Done".
- **Pronouns**: "Favorites" over "Your Favorites"; if you use *my*/*your*, don't switch perspective; **never "we"**
  ("Unable to load content", not "We're having trouble…"), not even for the company. Address people as *you*, not
  "the user".
- **Device verbs**: "tap" on iPhone and iPad, "click" on Mac; in alerts use "choose" when naming a button.
- **Empty screens**: welcome, explain, and give the next action with a button or link; nothing crucial there, since the
  state is temporary.
- **Errors**: prevent first; show next to the problem; no blame; say how to fix it ("Choose a password with at least 8
  characters", not "That password is too short"); no "oops"; if many people hit it, redesign the interaction.
- **Text fields**: label every field; placeholder shows format or example ("MM/DD/YYYY", "user@domain"); errors next to
  the field, phrased as instruction ("Use only letters for your name"), never "Invalid name".
- **Settings labels**: practical; describe what the setting does when on; link straight to a setting instead of
  describing its path.
- **Interface words**: help and labels never name the container ("popover", "panel"): name the button or the task.
- **Delivery**: pick notification, alert or action sheet by urgency and context.

**Capitalisation**: choose title case (more formal) or sentence case (more casual) per element type and apply it
everywhere. Fixed rules:
| Element | Rule |
|---|---|
| Button titles (all, alerts included) | Title-style capitalisation, no ending punctuation |
| Alert title, complete sentence | Sentence case with ending punctuation |
| Alert title, fragment | Title case, no ending punctuation |
| Alert message | Complete sentences, sentence case, punctuation |
| Form/list section headers (Liquid Glass, 26+) | Title-style capitalisation by the system |

**Alerts**
- Rare; never only informative; not for common undoable actions even if destructive; not at launch.
- Title states what happened, where and why, at most two lines; never "Error" or an error code. Message only if it adds
  value. Don't explain the buttons. Tone direct, neutral, never accusatory or minimising.
- Buttons: up to three; one or two words describing the result ("View All", "Reply", "Erase"); "OK" only in purely
  informational alerts; never "Yes"/"No"; cancel is always "Cancel" and never the default (when the action itself
  cancels something, both buttons say it in full: "Cancel Subscription", "Keep Subscription"); a single default-and-only
  button is "Done", not "Cancel".
- Placement: likeliest/default button trailing in a row or top in a stack; Cancel leading or bottom. Destructive style
  only when the destructive result was not the person's deliberate choice (what this skill draws:
  `apple-components-presentation.md`, question 4). Include Cancel with any destructive action. Esc and Cmd-. cancel.
- iOS/iPadOS: two or more choices around an intentional action go in an action sheet; confirming one irreversible action
  is an alert; keep alerts short enough not to scroll at large text. macOS: caution symbol rarely.

## Inclusion
- Investigate people's goals with empathy; perspectives vary by age, gender identity, race, sexuality, physical and
  cognitive attributes, disability (permanent, temporary, situational), language and culture, religion, education,
  opinions, economic context. Inoffensive is not the same as inclusive.
- Language: tone that doesn't exclude (not academic); define or avoid technical terms; replace colloquialisms; be
  careful with humour (hard to translate).
- Approachable: clear interface; onboarding people can skip.
- Gender: avoid unnecessary gender references ("Subscribers can post…", not "his or her"); nongendered figures for
  generic people (SF Symbols `person`, `figure`); ask gender only when needed, with options such as nonbinary,
  self-identify, decline to state, and pronouns. An avatar or character starts neutral and people change it, over the
  whole range of identities.
- People and settings: show diversity of race, body, age, ability; avoid stereotyped jobs and affluence; avoid
  assumptions such as a narrow definition of family or culture-specific security questions.
- Disability: people-first wording; never use a disability as a negative metaphor; include people with disabilities in
  imagery.
- Languages: internationalise first; colour meanings change between cultures (white: grief or purity).

## Right to left
System frameworks flip standard components automatically in RTL; standard layouts may need no work.
| Flips | Never flips |
|---|---|
| Layout and text alignment of one- and two-line text | A paragraph (3+ lines) aligns to its own language |
| All items of a list (consistent alignment, even mixed scripts) | Digits inside a number (541, phone, card numbers) |
| Progress controls: sliders, progress bars, rating controls, with their end glyphs and numeral sequence | Numerals themselves |
| Navigation in fixed order: back button points right, next/previous | A control that means a real direction ("to the right") or points at an on-screen area |
| Icons showing text or reading direction | Logos, universal marks (checkmark) |
| Icons showing forward/backward motion (speaker waves) | Real-world objects (clock), right-handed tools (pencil) |
| Order of images when the order means something | Photos, illustrations, artwork (make a new version if direction matters) |
- Complex icons: keep the same negation slash; flip a badge if it depicts flipped UI or if keeping it unbalances the
  icon; keep tool handedness while flipping the base.
- Numerals: Hebrew uses Western Arabic digits; Arabic may use Western or Eastern; number-centric apps choose per locale,
  others rely on the system.
- Arabic/Hebrew beside all-caps Latin may look small: about **+2 pt** for the RTL text balances it.
- SF Symbols provide RTL and localised variants (signature, rich text, I-beam) that adapt when the device language
  changes; custom symbols can declare directionality.

## Text that grows in other languages
- *Text length* is one of the locale features a layout must adapt to, next to layout direction and number/date formats.
- Apple sets **no expansion percentage or rule of thumb**; the measures that absorb it are the Dynamic Type ones:
  multi-line labels, rows that grow, stacking instead of side-by-side, minimal truncation, and testing with other
  localizations at the largest and smallest sizes.
- Text in an app icon can't be localised or read by assistive technology: include it only when essential to the
  experience or brand.

## iOS 27 System Accessibility Settings & Assistive Tech Contract

Design and specify explicit behavior for every Apple system accessibility override (mirroring *Xcode Environment
Overrides* and *Accessibility Inspector*):

- **Button Shapes (`\.accessibilityShowButtonShapes`):** Standard SwiftUI `Button` and `Link` adapt automatically;
  custom button styles and inline text buttons **must** render an explicit border, capsule fill, or underline when
  enabled.
- **Differentiate Without Color (`\.accessibilityDifferentiateWithoutColor`):** Custom status indicators, charts, and
  semantic badges **must** swap color-only cues for distinct shapes, SF Symbols, patterns, or explicit text labels.
- **On/Off Labels:** Native `Toggle` draws `I` / `O` automatically; any rare custom switch must expose explicit
  symbol/text state indicators when On/Off Labels is enabled.
- **VoiceOver Traits, Hints & Custom Actions:**
  - Never include the control type ("button", "heading") inside `accessibilityLabel` — use traits
    (`.accessibilityAddTraits(.isHeader)` / `.isSelected`).
  - Keep `accessibilityHint` brief, optional, and starting with a verb describing the outcome.
  - Group multi-element cards with `.accessibilityElement(children: .combine)` and expose swipe/drag/secondary row
    actions via `.accessibilityAction(named:)`.
- **Voice Control & Switch Control:** Visible button text must match the start of its `accessibilityLabel` (or supply
  `.accessibilityInputLabels(...)`) so Voice Control users can speak what they see; combine card metadata so Switch
  Control does not waste scan stops on fragmented labels.
- **Dynamic Type AX1–AX5 Breakpoints (`dynamicTypeSize.isAccessibilitySize`):** Switch horizontal `HStack` metric/form
  rows to vertical `VStack`, collapse multi-column grids (`2-col → 1-col`), never clamp `.lineLimit(1)` on body or
  buttons, and attach `.accessibilityShowsLargeContentViewer()` to compact custom chrome items.
- **Liquid Glass Accessibility Fallbacks (iOS 27+):** Never layer Liquid Glass over Liquid Glass and keep readable
  content off glass surfaces. System `.glassEffect` controls adapt automatically under `accessibilityReduceTransparency`
  (do not invent custom opaque replacements for system glass); specify solid high-contrast surface fallbacks only for **custom/product
  translucent overlays** when `accessibilityReduceTransparency` or `colorSchemeContrast == .increased` is active.

## macOS 27 Direct Touch & SwiftUI Localization Rules

- **macOS 27 direct touch & pointer coexistence:** Touch reaches a Mac through a touch display or an iPad with Sidecar, so any
  app can receive it, and it is always secondary. Keep drawn control size/density unchanged for pointer use (default
  28×28 pt, min 20×20 pt) and enlarge only the touch hit area (**24×24 pt** floor on macOS; **10–20 pt** touch band on
  each side of thin dividers/splitters; `.contentShape(.rect)` on small SwiftUI targets). **No essential action only on
  hover:** a tap where the control lives reveals it (`TapGesture(count: 1, inputKinds: .directTouch)`) without changing
  the selection, and it is in `.contextMenu` too; don't keep hover controls always visible just for touch, nor add touch
  for tooltips or what touch already does.
- **SwiftUI localization & RTL:** Never apply runtime `.textCase(.uppercase)` / `.localizedUppercase` to localized
  strings (bake casing into the string catalogue); never concatenate localized strings with `+` (use string
  interpolation); always use `.leading`/`.trailing` (never `.left`/`.right`), `ViewThatFits` for Dynamic Type /
  long-language overflow, native text styles (never fixed `.font(.system(size:))`), `Text(value, format:)` /
  `.formatted()`, `@Environment(\.locale)`, and `LocalizedStringResource` on model types.

## Not certain: say so when a design depends on it

- How much a text grows in translation: there is no set percentage.
- When Accessibility Nutrition Labels become mandatory: no date set.
- Whether an inline title and toolbar buttons show the Large Content Viewer at AX sizes.
