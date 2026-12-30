# Changelog

All notable changes to **Native App Designer** will be documented in this file.

## [1.1.0] - 2026-12-31

### Fixed
- A list row may shorten what the person wrote, always with an ellipsis: the audit no longer calls it an error.
- In a split view, the create button and the message of an empty app are in the detail, so they stay in sight with the sidebar hidden. The selected row passes contrast under Increase Contrast and is not marked in a narrow window.
- **Android follows Material 3 Expressive throughout**: text fields, time pickers, menus, search and connected groups had older
  measures. A phone in landscape is an expanded window; a supporting pane goes below on medium and beside it, at 360 dp, on
  expanded; navigation labels wrap instead of being cut; a card is either tappable or holds buttons, never both.
- **Bar buttons on iPhone and iPad are the system's 44 pt circle or capsule**; they were drawn at 36.
- Sizes of menus on iPad, spinners, text fields, the iPhone Duo's side tabs, Mac notifications and Mac switches (`.small` is 44 × 20, `.mini` 36 × 16).
- **`pd.audit()` measured nothing in the page's default view**: the screens it drew were hidden, so contrast, cut text, overlaps and touch targets always passed. It now draws them on show and reports `audit-blind` (P0) if any render could not be measured. Designs reviewed with 1.0.0 should be audited again.
- Alerts, confirmation dialogs, menus and iPad sheets are drawn as iOS and iPadOS 27.2 draw them, and Mac alerts as macOS 27 does.
- Alerts, dialogs and menus again, this time measured in light **and dark** with the app's `AccentColor`: clear glass, words in the
  label's colour, the accent only in the default action.
- The code scanner is the live image over the whole screen with one line of help: no black boxes, grid, corner brackets or shutter.
- A button in a widget has the system's size, 34 or 28 pt. The audit asked for the app's 44 there and pushed designs to a wrong one.
- Content that scrolls clear of a bottom bar is no longer reported as an overlap.
- `capture.mjs`: always closes its browser, also when it is interrupted or the browser stops; file names never leave the output folder;
  JavaScript errors make every mode fail; an iPad in landscape is drawn turned whichever iPads the design lists.
- `icon.py check` rejects paint it would have lost: `style` attributes, and colours on the root `<svg>`.
- `check_design.py --write-notes` writes the notes and then checks; it used to finish without checking.
- Apple Watch text grows with the text size, and the telephone keypad has the system's symbols key.

### Changed
- **Any structure that is, or could be, on more screens is a component**, even if one screen has it today. The skill now looks for them on every
  screen, and the checker finds candidates by what they are made of (`block-not-component`). A component can have optional parts (`{name?}`, `data-if`).
  It is the whole piece, not a fragment (`component-is-fragment`), and is named for what it tells, not for how it looks. Its card in the Components view is cut out of the real screens, with every state it has on them, so it cannot differ from the design.
- **It reads much less for each task**: `SKILL.md` keeps to the 5,000 tokens the skill format recommends, with the rules first, and names the sections each
  task opens; `tools/validate_skill.py` fails if it grows past them. The long references are split by use:
  `options.md`, `app-icon.md`, `review-existing.md`, `kit-apple.md` and `kit-android.md` come out of `design-system.md`, `html-kit.md` and `quality-review.md`.
- On iPhone, iPad and Mac the palette now has its roles with their values in light, dark and Increase Contrast: in the `PALETTE.md` template, in the kit and in the instructions. The product brings its accent. Android keeps Material's roles, derived from that accent. A `PALETTE.md` with other names still works.
- `html-kit.md` opens with what every drawing needs and leaves the rest by section: drawing a screen opens about half of what it did.
- What destroys is no longer confirmed by holding a button down: it shuts out people with little dexterity. Android text lines are 40–60 characters.
- `tools/validate_skill.py` also fails on a remote host, a mention of a simulator and wording that tells where a rule comes from.
- `tokens.py swift` no longer copies the roles that keep the system's value.
- New icon and README header, in the style of the author's other skills.
- The example is now `example/filubasel/`: a VPN app for iPhone, iPad, Mac and Apple TV.
- Edit, Select and a value that informs may be words in an iPhone bar (`data-bar-text`).
- Corrected: the system font's tracking is left alone, large Mac buttons are capsules, the zoom is a standard
  transition, digits may roll when a value really changes, and what a coloured ground and a split view do beside the iPhone Duo's side bar.
- The checker accepts a translated `alt`, does not count the states of one piece as repetition, and respects a `data-avoid-when` that names the other component.

### Added
- Installs in Antigravity and Grok Build, besides Claude Code, Codex and Cursor. Every plugin says that Apple TV and Apple Watch are covered.
- **Split views on iPad and Mac behave as the system's**: the sidebar hides, comes back and changes width in the page, opens hidden in
  portrait and shown in landscape, and `capture.mjs` draws each of those and the narrow window.
- Audit: `corner-not-concentric`, `tile-not-centred`, `sidebar-frozen`, `detail-squeezed`, `selection-missing`, `scroll-in-scroll`,
  `alert-buttons`, `destructive-primary`.
- Page dots, the iPad's menu bar, popover arrows, and the Mac's spinner and stepper.
- Lock Screen, its accessories and Live Activities, widget sizes per iPhone, and the keyboards for email, web, phone and search.
- `references/apple-technologies.md`: games, health, home, maps, payments, Camera Control and the rest of the system's technologies.
- Screens and states per platform (`platforms`, `statesOn`), findings the person accepted (`waivers`), the real screen under a sheet (`data-behind`), the keyboard (`data-keyboard`).
- `scripts/capture.mjs`: draws every screen and state and joins them in sheets to look at.
- Audit: `word-broken`, `tight-control`, `state-looks-the-same`. Checker: `component-is-section`, `component-used-once`, `components-look-alike`, and `native-wrapped-as-component` for every system control.
- The main screen is finished and approved on every platform before the rest are drawn.
- Home Screen, widget and notification frames in the system's colours.
- Apple TV (tvOS 27+) and Apple Watch (watchOS 27+): their own reference files, kit styles and device frames, and support in the scripts.
- **Three designs by three palettes before anything else is drawn**: `kit.py options` writes `options.html`, where each design is drawn
  once on the two or three main screens and every palette dresses all of them; `capture.mjs --options` makes the board and measures
  every combination. The checker asks for three of each, really different.
- **The app icon as SVG**: a layered 1024 master, `scripts/icon.py` to check it and to write what each platform is built from
  (`AppIcon.icon` for Xcode, `res/` for Android with its monochrome layer, Watch, Apple TV), only for the platforms of the design,
  and `capture.mjs --icon` for a sheet from 256 to 29 and, with Android, Google Play's PNG.
- **A question about structure is answered with a picture**: `kit.py structure` writes `structure.html`, each platform's arrangement in
  grey blocks, light and dark, compact, medium and expanded, and `capture.mjs --structure` draws it. No interview and no documents for a question.
- `scripts/guide.py`: prints only the sections, the kit's classes or the explanation of a finding that a task needs.
- `references/before-drawing.md`: the short list read before drawing and again before showing. The full catalogue is only looked up.
- `tools/palette.py` keeps every copy of the Apple palette equal.
- `tokens.py check` warns about an Apple role that left its default value and about an accent changed only in part.
- The keyboard is drawn above a sheet and the content ends where it begins; alerts and
  dialogs scroll and stack their buttons at the accessibility text sizes; a dialog can grow out of any button; a control whose text
  comes from a component inside it is no longer reported as unnamed; text over an opaque gradient is measured against the gradient.
- Confirming one irreversible action is always an `alert` with Cancel; several references said `confirmationDialog`
  (`single-choice-dialog`). The dialog is only for two or more real choices.
- `.ios-dock` keeps the main action at the bottom, right above the keyboard, and the audit measures it (`primary-floating`).
- The studio has no size selector for the Mac or Apple TV; the audit still measures every Mac window size.
- A platform the person asked for is designed or put off by them, never dropped, and an update picks up what an older
  version could not cover.
- More rules in the references. Material: screen margins,
  panes, density, limits per component, and what it no longer recommends (navigation drawer, segmented buttons, bottom app bar).
  Apple: audio and video, SharePlay, AI features, Wallet, App Clips, workouts, pointer, web views.
- Apple TV: buttons, rows, alert, dialog, empty state and focus are drawn from the system, no longer guessed.
- Widgets: system background, state without colour, few big targets; the audit measures it
  (`widget-background`, `widget-no-symbol`, `widget-small-text`). A widget no longer reuses the app's list row.
- Depth without decoration, components made of components, and the page that a QR code opens is designed too.
- How to update a design made with an older version of the skill (`references/delivery-and-updates.md`).
- `references/design-judgement.md`: understanding the need, what «attractive» means in eight points that can be checked, the product's own idea,
  options that differ in structure, lists and collections, components with character, one product on every screen, and the critique.
- `references/apple-craft.md`: finer rules for navigation, search, bars, motion, words and each device.
- Android: Live Updates, features with AI, and richer widgets.
- `PRODUCT.md` has a Direction section: seven questions and the product's own idea.
- `.onoff`: a tile that is the control and looks on or off as a whole, with a small round button that shows it can be pressed and the word On or Off.
- Alignment is checked: `misaligned` finds headings, cards, drawings and buttons that miss each other by a few points.
- One margin for titles, sections, cards and the bottom button (16), and contrast is measured over drawings too, not only over flat fills.
- A sheet whose bar only closes it has that button at the trailing edge (`sheet-close-leading`).
- Audit: `alert-not-glass`, `alert-button-tinted`, `alert-default-unreadable`, `scanner-boxed`, `switch-in-tile`, `widget-button-size`, `widget-cut`.
- Audit: text over a transparent bar is measured on what is behind it, and `status-bar-contrast`. A `server` icon in the kit.
- `capture.mjs --views` draws Flow, Components and Palette; `--icon --compare` puts the proposed icons side by side at three sizes.
- Checker: `WAITING` when the work stops, rightly, for an answer; `sample-left`, `template-left-unfilled` and `document-missing`.
- Audit: `destructive-unmarked`. `tokens.py` warns when the brand colour and the error colour are the same.
- Apple Watch text sizes, and widgets in their tinted and clear looks.
- `project_facts.py` reads the colours and fonts a Swift project declares in code.
- Twenty-two test cases in `evals/`, for every platform and for each way a request can arrive.

## [1.0.0] - 2026-12-16

### Added
- Initial standalone plugin repository (`native-app-designer`) with manifests for Claude Code, Codex, Cursor, and `skills.sh`.
- Complete `native-app-designer` skill with 26 self-contained platform and process reference files, 5 standard-library Python scripts (`project_facts.py`, `kit.py`, `tokens.py`, `contrast.py`, `check_design.py`), interactive HTML visual guide kit, document templates, and evaluation fixtures.
- Platform floors set to **iOS, iPadOS, and macOS 27+** (SwiftUI, Liquid Glass, Xcode 27.3) and **Android 13 / API 33+** (Material 3 Expressive in Jetpack Compose).
- Verified `ReservedRegion` (iOS 27.1+) against Xcode 27.3 SDK (`SwiftUICore`) and added Material 3 Expressive standard-vs-expressive guidance and 5 window width breakpoints.
- Fixed `kit.py` `configure()` to strip unused `data-component` templates for platforms not in play, added `singleState` support in `check_design.py`, and clarified script paths and whole-run reply ordering in `SKILL.md`.
