# Apple accessibility, writing, inclusion and right to left

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-12-01 by a second reader and corrected at the sources.
> Scope: iPhone, iPad and Mac. Companion of `apple-foundations.md` (type, colour, materials, motion).

## Contents

- Sources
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
- Not found or unchecked

## Sources
| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| accessibility | HIG Accessibility | https://developer.apple.com/design/human-interface-guidelines/accessibility | last entry Jun 9, 2025 | 2026-11-30 |
| voiceover | HIG VoiceOver | https://developer.apple.com/design/human-interface-guidelines/voiceover | new page Mar 7, 2025 | 2026-11-30 |
| writing | HIG Writing | https://developer.apple.com/design/human-interface-guidelines/writing | last entry Dec 16, 2025 | 2026-11-30 |
| alerts | HIG Alerts | https://developer.apple.com/design/human-interface-guidelines/alerts | last entry Feb 2, 2024 | 2026-11-30 |
| inclusion | HIG Inclusion | https://developer.apple.com/design/human-interface-guidelines/inclusion | no change log | 2026-11-30 |
| rtl | HIG Right to left | https://developer.apple.com/design/human-interface-guidelines/right-to-left | no change log | 2026-11-30 |
| typography | HIG Typography | https://developer.apple.com/design/human-interface-guidelines/typography | last entry Dec 16, 2025 | 2026-11-30 |
| color | HIG Color | https://developer.apple.com/design/human-interface-guidelines/color | last entry Dec 16, 2025 | 2026-11-30 |
| dark-mode | HIG Dark Mode | https://developer.apple.com/design/human-interface-guidelines/dark-mode | last entry Aug 6, 2024 | 2026-11-30 |
| materials | HIG Materials | https://developer.apple.com/design/human-interface-guidelines/materials | last entry Sep 9, 2025 | 2026-11-30 |
| layout | HIG Layout | https://developer.apple.com/design/human-interface-guidelines/layout | last entry Sep 9, 2026 | 2026-11-30 |
| icons | HIG Icons | https://developer.apple.com/design/human-interface-guidelines/icons | last entry Jun 9, 2025 | 2026-11-30 |
| designing-for-macos | HIG Designing for macOS | https://developer.apple.com/design/human-interface-guidelines/designing-for-macos | last entry Oct 28, 2026 | 2026-12-01 |
| sf-symbols | HIG SF Symbols | https://developer.apple.com/design/human-interface-guidelines/sf-symbols | last entry Jul 28, 2025 | 2026-12-01 |
| app-icons | HIG App icons | https://developer.apple.com/design/human-interface-guidelines/app-icons | last entry Oct 28, 2026 | 2026-12-01 |
| nutrition | App Store Connect Help (not App Review): Overview of Accessibility Nutrition Labels | https://developer.apple.com/help/app-store-connect/manage-app-accessibility/overview-of-accessibility-nutrition-labels | labels shown on OS 26+ | 2026-12-01 |
| env | SwiftUI EnvironmentValues: accessibilityReduceMotion, accessibilityReduceTransparency, colorSchemeContrast, legibilityWeight; ColorSchemeContrast | https://developer.apple.com/documentation/swiftui/environmentvalues | iOS 13+, macOS 10.15+ | 2026-11-30 |
| liquid-glass | Adopting Liquid Glass | https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass | "latest SDKs" | 2026-11-30 |
| lcv | UIKit UILargeContentViewerInteraction | https://developer.apple.com/documentation/uikit/uilargecontentviewerinteraction.md | iOS 13+ | 2026-12-01 |
| lcv-swiftui | SwiftUI accessibilityShowsLargeContentViewer() | https://developer.apple.com/documentation/swiftui/view/accessibilityshowslargecontentviewer().md | iOS 15+, macOS 12+ | 2026-12-01 |
| tab-bars / toolbars | HIG Tab bars, HIG Toolbars | https://developer.apple.com/tutorials/data/design/human-interface-guidelines/tab-bars.md · …/toolbars.md | Jun 8, 2026 · Dec 16, 2025 | 2026-12-01 |

The `env` and `liquid-glass` rows passed through WebFetch's summarising model; a phrase may be paraphrased. The
accessibility and typography pages were re-read on 2026-12-01.

## Accessibility

**Principles**: an accessible interface is intuitive (familiar, consistent), perceivable (no single channel carries information) and adaptable (follows system features and personal settings). Audit with Accessibility Inspector. [Guideline · accessibility]

**Text size**
- Let people enlarge text by **at least 200 %** (140 % on watchOS), through Dynamic Type or custom UI. [Guideline · accessibility]
- Default/minimum sizes: iOS, iPadOS 17/11 pt; macOS 13/10 pt. Thin weights need larger sizes. [Guideline · accessibility]
- macOS has no Dynamic Type, so a Mac app meets the 200 % goal only through its own controls (or system ones). [Guideline · typography] [Inferred]
- Layout rules for large text (stacking, no truncation, fewer columns, keep hierarchy) are in `apple-foundations.md` › Typography. [Guideline · typography]
- **Bars at the accessibility sizes.** Tab bar buttons stay small and offer the Large Content Viewer: the API pages say "buttons in a tab bar remain small to leave more room for the main app content", and to use the viewer only where items "must remain small". [API · lcv, lcv-swiftui] Typography adds that people enlarging text "don't expect the tab titles to increase in size". [Guideline · typography] Whether a navigation bar's inline title and toolbar buttons grow or offer the viewer: [Unchecked: the Accessibility, Typography, Tab bars and Toolbars pages and the two API pages do not say]. A custom bar item that must stay small adds the viewer itself. [Inferred]

**Contrast** — Accessibility Inspector uses WCAG Level AA:
| Text size | Weight | Minimum ratio |
|---|---|---|
| up to 17 pt | all | 4.5:1 |
| 18 pt | all | 3:1 |
| all | bold | 3:1 |
[Guideline · accessibility]
- WCAG and APCA are both named as standards. If default colours miss the minimum, at least provide a higher-contrast scheme under Increase Contrast. Check light and dark. [Guideline · accessibility]
- Dark Mode page: never below 4.5:1; aim for 7:1 for custom colours, especially small text. [Guideline · dark-mode]
- Prefer system colours; they carry accessible variants. [Guideline · accessibility]

**Colour alone**: never the only signal; add shapes, icons or text (red-green and blue-orange pairings are hard for colour-blind people); consider letting people customise chart colours. [Guideline · accessibility, color]

**Hit targets and spacing**
| Platform | Default control size | Minimum control size |
|---|---|---|
| iOS, iPadOS | 44×44 pt | 28×28 pt |
| macOS | 28×28 pt | 20×20 pt |
[Guideline · accessibility]
- Padding: about **12 pt** around elements with a bezel; about **24 pt** around the visible edges of elements without one. [Guideline · accessibility]
- On a Mac with a touch display: larger tap targets and controls that expand on touch, keeping size and density for pointer use. [Guideline · designing-for-macos]

**Mobility and input**: simplest gestures for frequent actions; no custom multi-finger gestures; every gesture has an on-screen alternative (swipe to delete + Edit mode); label elements for Voice Control; support Siri/Shortcuts, Full Keyboard Access (don't override system shortcuts), Switch Control, AssistiveTouch, Pointer Control. [Guideline · accessibility]

**Hearing**: captions, subtitles, audio descriptions, transcripts; pair audio cues with haptics and with visual cues. [Guideline · accessibility]

**Cognitive**: simple, familiar interactions; avoid views that auto-dismiss on a timer, prefer explicit dismissal; no autoplay without controls; honour Dim Flashing Lights; care with fast or blinking animation. Assistive Access (iOS, iPadOS): keep only core features, one interaction per screen, confirm hard-to-undo actions twice. [Guideline · accessibility]
- Measured on the iOS 27 simulator at the largest accessibility text size (`assets/data/apple-measures.json`, 2026-12-01): an inline
  navigation title grows from 17 to 21 pt and its bar keeps its height; a large title grows from 34 to 60 pt and its
  bar from 106 to 127; toolbar buttons grow in width only; tab bar labels stay at 10 pt `[Inferred: measured here,
  not stated by Apple]`.

## System settings a design must answer
| Setting | What it asks | API to read it |
|---|---|---|
| Reduce Motion | Cut automatic and repetitive motion (zoom, scale, peripheral); tighter springs, less bounce; motion tracks the gesture; no animated z-depth; fades instead of slides; no animating through blur. [Guideline · accessibility] "Avoid large animations, especially those that simulate the third dimension." [API · env] | `accessibilityReduceMotion` |
| Reduce Transparency | Backgrounds "should not be semi-transparent; they should be opaque" [API · env]; Liquid Glass variants change appearance and some effects are removed or modified. [Guideline · materials] [API · liquid-glass] | `accessibilityReduceTransparency` |
| Increase Contrast | System colours switch to their increased-contrast values (in the colour JSON); every custom colour needs an increased-contrast variant per appearance with clearly higher differentiation. [Guideline · color] | `colorSchemeContrast` → `.standard` / `.increased`; read-only, set by the person [API · env] |
| Bold Text | System fonts respond automatically; custom fonts must implement it. [Guideline · typography] | `legibilityWeight` reflects the Bold Text setting [API · env] |
| Dark Mode | See apple-foundations.md; test with Increase Contrast and Reduce Transparency, alone and together. [Guideline · dark-mode] | `colorScheme` [Unchecked: page not fetched] |
- A design states, for each custom element (custom glass, custom colour, custom animation), what it becomes under each setting. [Inferred]

## VoiceOver
- **Labels**: give every key element an alternative label; system controls have generic ones, so replace them with labels that say what the control does in this app; label every custom element and every icon-only button; keep labels current as content changes. [Guideline · voiceover, icons, liquid-glass]
- **Images**: describe meaningful images, only what the image itself conveys (nearby captions are read anyway); hide purely decorative images (`accessibilityHidden`). Charts get a concise description of what they show, and their interactions must be reachable. [Guideline · voiceover]
- **Titles and headings**: a unique, succinct title per screen (the first thing VoiceOver reads) and accurate section headings. [Guideline · voiceover]
- **Order and grouping**: VoiceOver reads in the language's reading order (US English: top to bottom, left to right). Where a relationship is only visual, group it — e.g. each image with its caption, not all images then all captions. [Guideline · voiceover]
- **Changes**: announce visible content or layout changes. [Guideline · voiceover]
- **Rotor**: expose headings, links and other content types to the rotor. [Guideline · voiceover]
- **Traits** (button, header, selected…): the HIG VoiceOver page does not list them; it points to the SwiftUI accessibility API. [Unchecked]
- Hints: not covered on the page. [Unchecked]

## App Store: Accessibility Nutrition Labels
- Shown on the App Store product page, declared **per device type** in App Store Connect. Features: **VoiceOver, Voice Control, Larger Text (text to "200% or more"), Dark Interface, Differentiate Without Color Alone, Sufficient Contrast, Reduced Motion, Captions, Audio Descriptions**. Larger Text does not apply on Mac; Voice Control not on Apple TV or Watch. An optional accessibility URL can be added. [Guideline · nutrition: App Store Connect Help, not an App Review rule]
- Currently **voluntary** ("voluntary to start"); Apple states it will become required for new apps and updates, with "ample time" first. No date given. Labels display on the App Store across iOS, iPadOS and macOS (since OS 26). [Required · nutrition: future, undated]
- The product designer should plan the nine features so the labels can honestly be declared. [Inferred]

## Writing
**Voice and tone**: decide the app's voice (who you address, how they should feel) and keep a term list; vary tone with the situation (direct for a fall alert, congratulatory for a streak). Be clear and brief; read aloud. Plain language, no jargon, no gendered terms; write for localisation. [Guideline · writing]

**Rules a design applies**
- **Most important first** on each screen; split several ideas across screens. [Guideline · writing]
- **Buttons and links**: almost always a verb; clarity over cleverness ("Send", not "Let's do it!"); links say where they go, never "Click here". [Guideline · writing]
- **Multi-step flows**: start with "Get Started"; use "Continue" or "Next" (or a hint of the next step) consistently; finish with "Done". [Guideline · writing]
- **Pronouns**: "Favorites" over "Your Favorites"; if you use *my*/*your*, don't switch perspective; **never "we"** ("Unable to load content", not "We're having trouble…"). [Guideline · writing] Inclusion adds: address people as *you*, not "the user"; keep *we/our* for the company. [Guideline · inclusion]
- **Device verbs**: "tap" on iPhone and iPad, "click" on Mac; in alerts use "choose" when naming a button. [Guideline · writing, alerts]
- **Empty screens**: welcome, explain, and give the next action with a button or link; nothing crucial there, since the state is temporary. [Guideline · writing]
- **Errors**: prevent first; show next to the problem; no blame; say how to fix it ("Choose a password with at least 8 characters", not "That password is too short"); no "oops"; if many people hit it, redesign the interaction. [Guideline · writing]
- **Text fields**: label every field; placeholder shows format or example ("MM/DD/YYYY", "user@domain"); errors next to the field, phrased as instruction ("Use only letters for your name"), never "Invalid name". [Guideline · writing]
- **Settings labels**: practical; describe what the setting does when on; link straight to a setting instead of describing its path. [Guideline · writing]
- **Delivery**: pick notification, alert or action sheet by urgency and context. [Guideline · writing]

**Capitalisation**: choose title case (more formal) or sentence case (more casual) per element type and apply it everywhere. [Guideline · writing] Fixed rules:
| Element | Rule |
|---|---|
| Button titles (all, alerts included) | Title-style capitalisation, no ending punctuation [Guideline · alerts] |
| Alert title, complete sentence | Sentence case with ending punctuation [Guideline · alerts] |
| Alert title, fragment | Title case, no ending punctuation [Guideline · alerts] |
| Alert message | Complete sentences, sentence case, punctuation [Guideline · alerts] |
| Form/list section headers (Liquid Glass, 26+) | Title-style capitalisation by the system [API · liquid-glass] |

**Alerts**
- Rare; never only informative; not for common undoable actions even if destructive; not at launch. [Guideline · alerts]
- Title states what happened, where and why, at most two lines; never "Error" or an error code. Message only if it adds value. Don't explain the buttons. Tone direct, neutral, never accusatory or minimising. [Guideline · alerts]
- Buttons: up to three; one or two words describing the result ("View All", "Reply", "Erase"); "OK" only in purely informational alerts; never "Yes"/"No"; cancel is always "Cancel" and never the default; a single default-and-only button is "Done", not "Cancel". [Guideline · alerts]
- Placement: likeliest/default button trailing in a row or top in a stack; Cancel leading or bottom. Destructive style only when the destructive result was not the person's deliberate choice. Include Cancel with any destructive action. Esc and Cmd-. cancel. [Guideline · alerts]
- iOS/iPadOS: choices around an intentional action go in an action sheet, not an alert; keep alerts short enough not to scroll at large text. macOS: caution symbol rarely. [Guideline · alerts]

## Inclusion
- Investigate people's goals with empathy; perspectives vary by age, gender identity, race, sexuality, physical and cognitive attributes, disability (permanent, temporary, situational), language and culture, religion, education, opinions, economic context. Inoffensive is not the same as inclusive. [Guideline · inclusion]
- Language: tone that doesn't exclude (not academic); define or avoid technical terms; replace colloquialisms; be careful with humour (hard to translate). [Guideline · inclusion]
- Approachable: clear interface; onboarding people can skip. [Guideline · inclusion]
- Gender: avoid unnecessary gender references ("Subscribers can post…", not "his or her"); nongendered figures for generic people (SF Symbols `person`, `figure`); ask gender only when needed, with options such as nonbinary, self-identify, decline to state, and pronouns. [Guideline · inclusion]
- People and settings: show diversity of race, body, age, ability; avoid stereotyped jobs and affluence; avoid assumptions such as a narrow definition of family or culture-specific security questions. [Guideline · inclusion]
- Disability: people-first wording; never use a disability as a negative metaphor; include people with disabilities in imagery. [Guideline · inclusion]
- Languages: internationalise first; colour meanings change between cultures (white: grief or purity). [Guideline · inclusion]

## Right to left
System frameworks flip standard components automatically in RTL; standard layouts may need no work. [Guideline · rtl]
| Flips | Never flips |
|---|---|
| Layout and text alignment of one- and two-line text | A paragraph (3+ lines) aligns to its own language |
| All items of a list (consistent alignment, even mixed scripts) | Digits inside a number (541, phone, card numbers) |
| Progress controls: sliders, progress bars, rating controls, with their end glyphs and numeral sequence | Numerals themselves |
| Navigation in fixed order: back button points right, next/previous | A control that means a real direction ("to the right") or points at an on-screen area |
| Icons showing text or reading direction | Logos, universal marks (checkmark) |
| Icons showing forward/backward motion (speaker waves) | Real-world objects (clock), right-handed tools (pencil) |
| Order of images when the order means something | Photos, illustrations, artwork (make a new version if direction matters) |
[Guideline · rtl]
- Complex icons: keep the same negation slash; flip a badge if it depicts flipped UI or if keeping it unbalances the icon; keep tool handedness while flipping the base. [Guideline · rtl]
- Numerals: Hebrew uses Western Arabic digits; Arabic may use Western or Eastern; number-centric apps choose per locale, others rely on the system. [Guideline · rtl]
- Arabic/Hebrew beside all-caps Latin may look small: about **+2 pt** for the RTL text balances it. [Guideline · rtl]
- SF Symbols provide RTL and localised variants (signature, rich text, I-beam) that adapt when the device language changes [Guideline · rtl, sf-symbols]; custom symbols can declare directionality. [Guideline · rtl]

## Text that grows in other languages
- The HIG lists *text length* among the locale features a layout must adapt to, next to layout direction and number/date formats. [Guideline · layout]
- It gives **no expansion percentage or rule of thumb**; the measures that absorb it are the Dynamic Type ones: multi-line labels, rows that grow, stacking instead of side-by-side, minimal truncation, and testing with other localizations at the largest and smallest sizes. [Guideline · layout, typography] [Inferred: applying them to translated text]
- Text in an app icon "doesn't support accessibility or localization": include it only when essential to the experience or brand. [Guideline · app-icons]

## iOS 27 System Accessibility Settings & Assistive Tech Contract

Design and specify explicit behavior for every Apple system accessibility override (mirroring *Xcode Environment Overrides* and *Accessibility Inspector*):

- **Button Shapes (`\.accessibilityShowButtonShapes`):** Standard SwiftUI `Button` and `Link` adapt automatically; custom button styles and inline text buttons **must** render an explicit border, capsule fill, or underline when enabled.
- **Differentiate Without Color (`\.accessibilityDifferentiateWithoutColor`):** Custom status indicators, charts, and semantic badges **must** swap color-only cues for distinct shapes, SF Symbols, patterns, or explicit text labels.
- **On/Off Labels:** Native `Toggle` draws `I` / `O` automatically; any rare custom switch must expose explicit symbol/text state indicators when On/Off Labels is enabled.
- **VoiceOver Traits, Hints & Custom Actions:**
  - Never include the control type ("button", "heading") inside `accessibilityLabel` — use traits (`.accessibilityAddTraits(.isHeader)` / `.isSelected`).
  - Keep `accessibilityHint` brief, optional, and starting with a verb describing the outcome.
  - Group multi-element cards with `.accessibilityElement(children: .combine)` and expose swipe/drag/secondary row actions via `.accessibilityAction(named:)`.
- **Voice Control & Switch Control:** Visible button text must match the start of its `accessibilityLabel` (or supply `.accessibilityInputLabels(...)`) so Voice Control users can speak what they see; combine card metadata so Switch Control does not waste scan stops on fragmented labels.
- **Dynamic Type AX1–AX5 Breakpoints (`dynamicTypeSize.isAccessibilitySize`):** Switch horizontal `HStack` metric/form rows to vertical `VStack`, collapse multi-column grids (`2-col → 1-col`), never clamp `.lineLimit(1)` on body or buttons, and attach `.accessibilityShowsLargeContentViewer()` to compact custom chrome items.
- **Liquid Glass Accessibility Fallbacks (iOS 27+):** Never layer Liquid Glass over Liquid Glass and keep readable content off glass surfaces. System `.glassEffect` controls adapt automatically under `accessibilityReduceTransparency` (do not invent custom opaque replacements for system glass); specify solid high-contrast surface fallbacks only for **custom/product translucent overlays** when `accessibilityReduceTransparency` or `colorSchemeContrast == .increased` is active.

## macOS 27 Direct Touch & SwiftUI Localization Rules

- **macOS 27 direct touch & pointer coexistence:** Keep drawn control size/density unchanged for pointer use (default 28×28 pt, min 20×20 pt) and enlarge only the touch hit area (**24×24 pt** floor on macOS; **10–20 pt** touch band on each side of thin dividers/splitters; `.contentShape(.rect)` on small SwiftUI targets). **Zero hover-only actions:** every `.onHover` control must have a touch path (visible on selection, always visible, in `.contextMenu`, or touch-reveal via `TapGesture(count: 1, inputKinds: .directTouch)`).
- **SwiftUI localization & RTL:** Never apply runtime `.textCase(.uppercase)` / `.localizedUppercase` to localized strings (bake casing into the string catalogue); never concatenate localized strings with `+` (use string interpolation); always use `.leading`/`.trailing` (never `.left`/`.right`), `ViewThatFits` for Dynamic Type / long-language overflow, native text styles (never fixed `.font(.system(size:))`), `Text(value, format:)` / `.formatted()`, `@Environment(\.locale)`, and `LocalizedStringResource` on model types.

## Not found or unchecked
- A percentage for text expansion in translation: not published on the pages read.
- `colorScheme` environment value page: not fetched.
- A date when Accessibility Nutrition Labels become mandatory: none given (re-read 2026-12-01).
- `env` and `liquid-glass` facts passed through WebFetch's summarising model and were not re-read.
- Whether a navigation bar's inline title and toolbar buttons grow at AX sizes or show the Large Content Viewer.
