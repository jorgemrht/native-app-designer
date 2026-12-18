# Anti-patterns

What a good designer never ships. Read this list **before drawing** (each entry says how to avoid it) and **before
showing** (each says how to spot it). An entry has: the tell, why it hurts, how it is detected (a check id from the
page audit or `check_design.py`, or *look*), and the fix. Severity is the default; context can raise it.

The list grows: each monthly round of this skill adds what the references and real use turned up, and
`PRODUCT.md` › Learnings holds a product's own.

## Contents
- AI-slop & visual craft bans
- Cognitive load violations
- Structure and chrome
- Actions
- Presentations
- Layout and text
- Colour and contrast
- States and feedback
- Copy
- Platform transplants
- Accessibility
- Motion
- Process

## AI-slop & visual craft bans

Hard bans and category-default habits that make AI-designed apps look identical and amateur. Never ship these unless the product brief genuinely earns them (items marked **BAN** are never earned back):

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **Identical card grid scaffold** | Uniform icon + heading + text cards repeated as page structure, or nested cards inside cards | look | Match the layout to one of the 6 native archetypes ([domain-presets.md](domain-presets.md)); use native lists, sections, and varied surface rhythm; zero nested cards | P1 |
| **Reflex hero-metric template** | Big number + small label + 2×2 bento + sparkline reused for unrelated products | look | Use telemetry layouts only when live measurement is the core job; otherwise lead with the product's real content (editorial, workspace, media, commerce, stream) | P1 |
| **Eyebrow / kicker spam (BAN)** | Tracked ALL-CAPS mini-label above every section heading | look | Delete the eyebrow; let native hierarchy (`largeTitle`, `headline`, `titleMedium`) and section headers speak | P1 |
| **Decorative section numbers (BAN)** | `01 / 02 / 03` or internal screen codes (`SC-01`) stamped onto user-facing screens | look | Remove unless sequence is real user-facing progress (e.g., Step 2 of 4 in an onboarding flow) | P1 |
| **Gradient text (BAN)** | Multi-colour gradient fills on headings or numbers | look | Create emphasis with weight, size, tabular numerals, and contrast — never gradient text | P1 |
| **Side-stripe accent borders (BAN)** | A 3–4 px coloured bar down the leading edge of a rounded card | look | Use a full subtle border, tonal surface tint (`primaryContainer` / tinted fill), or a leading SF/Material Symbol | P1 |
| **Zero-offset coloured glow halos (BAN)** | Neon/coloured `0 0 24px` blur halos behind buttons, cards, or text | look | Real elevation uses a subtle vertical offset and soft neutral shadow, or pure tonal surfaces on Android M3E | P1 |
| **Dead grey on tinted surfaces** | Neutral grey secondary text (`#8e8e93`) placed on a coloured or tinted card | look; `contrast` | Tint secondary text from the surface's own hue family (or `onPrimaryContainer` / `onSecondaryContainer`) and verify ≥ 4.5 : 1 contrast | P1 |
| **Decorative chrome filler** | Sparklines, progress rings, or pill badges added as visual decoration with no real user value | look | Every visual element must carry real product data or a real action; remove decorative filler | P2 |
| **Monospace as "technical" costume** | Monospace font used on ordinary headings, buttons, or nav labels | look | Reserve monospace strictly for code, IDs, or `.monospacedDigit()` tabular alignment on live numbers | P2 |
| **Emoji / Unicode replacing icons (BAN)** | Emoji or Unicode glyphs standing in for UI icons | look | Always use official **SF Symbols 7** (iOS/iPadOS/macOS) and **Material Symbols** (Android) in one consistent weight and rendering mode | P1 |
| **Flat spacing rhythm** | Equal vertical gaps above and below every heading so headings float mid-air | look | Gestalt proximity: always put **more space above a heading than below it** so every title binds visually to its own content | P2 |
| **Double elevation** | A 1 px outline border combined with a wide soft drop shadow on the same card | look | Declare elevation **once**: tonal surface fill, hairline border, or soft shadow — never stack two | P2 |
| **Sketch / fake-grain SVG ornament** | Faux hand-drawn doodle SVGs, `feTurbulence` noise, or striped/grid wallpaper backgrounds with no canvas underneath | look | Use real product imagery, crisp geometric data visuals, or clean native surfaces | P2 |
| **Theme chosen by category habit** | Defaulting to dark mode "because it's finance/fitness" or light mode without thinking | look | Choose Light, Dark, or Adaptive based on the **physical use scene** (ambient light, glanceability, reading duration) and design both with full parity | P2 |

## Cognitive load violations

Humans hold **≤ 4 items** in working memory at any decision point. Check every screen against these 8 violations before showing it:

| Violation | Tell | Fix | Sev. |
|---|---|---|---|
| **1. Wall of options** | 8+ ungrouped choices, filters, or actions competing at once | Chunk into ≤ 4 items per group, highlight the recommended choice, use progressive disclosure | P1 |
| **2. Memory bridge** | User must remember a value from Screen A to act on Screen B | Keep essential context visible inline (summary header, subtotal, selected date) where the decision happens | P1 |
| **3. Hidden navigation** | User has to guess where they are or how to return | Always show clear active tab/rail state, navigation title, and predictable back/dismiss affordance | P1 |
| **4. Jargon barrier** | Internal engineering or domain acronyms exposed in UI copy | Use plain user language; if a domain term is required, clarify it inline | P2 |
| **5. Visual noise floor** | Every card, icon, and label carries the same visual weight | Enforce one focal point, 2–3 secondary items, and quiet supporting metadata | P2 |
| **6. Inconsistent pattern** | The same type of action behaves differently on two screens | Standardize patterns across the entire app through modular product components | P1 |
| **7. Multi-task demand** | One screen demands reading, filtering, editing, and deciding simultaneously | Sequence the flow: one primary job per screen, secondary tasks in sheets or push views | P2 |
| **8. Context switch** | User must bounce between tabs or modals to gather facts for one choice | Co-locate the facts required for the decision right beside the primary action | P2 |

## Structure and chrome

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **Invented navigation bar** | A top bar, header or title strip drawn by hand; a hidden title bar with a custom one in its place | `custom-chrome`, `unmapped-component`; look | The platform's own: `NavigationStack` toolbar, the window toolbar, `TopAppBar` | P0 |
| **Floating panels of your own** | Side panels, cards or palettes that float over the content where the platform has a sidebar, an inspector or a supporting pane | look; `custom-chrome` | `NavigationSplitView` with `inspector`; the pane scaffolds. Extend content beneath the sidebar instead of making it transparent | P0 |
| **Recoloured system chrome** | A brand-coloured bar, a tinted sidebar, a custom tab bar background | look; the components file's "system owns" column | Draw it as the system does; put the brand in the content and on the one primary action | P1 |
| **Glass in the content** | Blur and translucency on cards, rows or backgrounds | look | Glass is for the layer of bars and floating controls only; content uses surfaces | P1 |
| **Tabs that act** | A tab that opens a sheet, creates something or logs out | look | Tabs navigate between places; actions go in toolbars and buttons | P1 |
| **Too many top-level places** | A tab bar that overflows into More; seven items in a navigation bar | look; `bar-crowded` | Fewer areas, or a sidebar or a rail on wider windows; sections in an adaptable tab view | P1 |
| **Hidden core navigation** | The main places behind a menu icon on a phone where three to five tabs fit | look | A tab bar or a navigation bar | P1 |
| **Structure by device** | A layout chosen by "iPad" or "landscape" rather than by the space there is | look at the narrowest and widest window | Size classes and window size classes | P1 |
| **Stretched phone** | The phone layout scaled up on an iPad, a Mac window or an expanded Android window | look at the large device | The larger structure: split view, list-detail, panes | P1 |
| **Redrawn native control** | Hand-drawn switch, button, progress bar or form redrawing what SwiftUI or Compose already provides | look; `data-custom` | Use the system control tinted with the theme (`apple-components-controls.md` / `android-components.md`); only draw custom views where no native control exists | P1 |
| **Web-style auth & field pills** | Cramped side-by-side social sign-in buttons, or floating rule pills below a password input instead of native helper text | look | Stack full-width official Sign in with Apple / Google buttons (`≥ 50 pt` / `48 dp`); put field requirements in native `Section` footer (Apple) or `supportingText` (Android) | P2 |
| **Web cards on flat white / CTA over TabBar** | White bordered boxes on flat `#fff` in iOS instead of `systemGroupedBackground` (`#f2f2f7`) + borderless white cards; full-width CTA button colliding above a floating `TabView`; or raw grey web inputs in a sheet instead of grouped `Form` rows | look | Use `.ios-grouped` canvas (`#f2f2f7` / `#000`) with borderless `.ios-hero-card` / `.ios-bento` / `.ios-rows`; put creation actions in the top toolbar (`+`) on tabbed screens; use grouped `Form` sections inside sheets; on Android use tonal `surfaceContainer*` cards with zero outline borders | P1 |
| **AI-slop motion & double elevation** | Pulsing status dots/badges, stagger-spam on utility lists, motion-on-mount for static headings, animating from `scale(0)`, or 1 px border + wide shadow / glow halos | look | Animate only meaningful state changes from `scale(0.9)+` with `transform-origin` anchored to the trigger; declare elevation once (surface, border, or shadow) | P2 |

## Actions

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **Destructive like the rest** | «Dar de baja», «Eliminar», «Cerrar sesión» in the same style as their neighbours | `destructive-looks-like-the-rest` | The destructive role (red where the platform draws it red), set apart from the safe choice | P1 |
| **Destructive unguarded** | A destructive action with no confirmation and no undo | `destructive-unguarded` | Confirm what cannot be undone; offer undo for what is common and reversible; never both | P1 |
| **Destructive as the default** | The destructive button is the prominent one, or the one Return activates | look | The safe choice is the default; Cancel is always there | P1 |
| **Two primary actions** | Two filled or prominent buttons competing on one screen | `two-primary-actions` | One primary; the other secondary or in the toolbar | P1 |
| **No primary action** | Every button the same weight; the next step is not obvious | look (squint: what stands out?) | Give the main action the platform's prominent style | P2 |
| **Crowded bar** | More items than the bar holds; items touching; a title pushed out | `bar-crowded`, `overlap` | About three groups; the least used into the system's overflow; shorten the title | P1 |
| **Overflow by hand** | A hand-made «•••» menu where the system adds its own | look | Let the system overflow; set which items leave first | P2 |
| **Gesture only** | An action reachable only by swipe, long press or drag | look | The same action in a menu, a button or an edit mode | P1 |
| **Icon nobody can read** | An unlabelled symbol whose meaning is not standard | look; `no-label` | A standard symbol, or a text label; always an accessibility label | P1 |
| **iOS 27 top bar text button or text pill** | Putting any visible text label on a top navigation bar button (`.ios-bar-btn` without `.icon`) or placing a text status pill (`● Caducado`, `● Control`) in `.topBarLeading`/`.topBarTrailing` on iOS 27 | `ios-bar-text-button`, `ios-nav-text-pill` | Use **icon-only circular Liquid Glass buttons** (`.ios-bar-btn.icon` with SF Symbol + `aria-label`); put status in the centered navigation subtitle or `ContentUnavailableView` | P1 |
| **Redundant sheet action** | Duplicating the same Add/Upload primary action in both the sheet's top-right toolbar (`+`) and the sheet's bottom footer CTA | look | Pick one canonical slot: bottom thumb-zone primary CTA or top-right toolbar, never both | P1 |
| **Fake camera / QR placeholder** | Drawing a QR scanner as a plain blue rounded box with a tiny icon instead of a realistic live Apple Camera / `DataScannerViewController` viewfinder | look | Show a dark live camera stage (`.ios.dark-canvas` + `.ios-camera-stage` / `.ios-camera-reticle`) with corner viewfinder brackets framing a QR target and circular dark Liquid Glass controls | P1 |

## Presentations

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **No way out** | A sheet, popover, dialog, cover or inspector without Cancel, Close or Done | `no-way-out` | The platform's button where the platform puts it; a gesture alone only for a sheet with nothing to lose | P0 |
| **Done without Cancel** | A sheet with fields and only one button | `no-way-out` (P1 form) | Cancel leading, Done trailing (on iOS 27, icon-only ✕ and ✓ with those words as labels); confirm if there are changes | P1 |
| **Modal by reflex** | A sheet or an alert for something that is not a task or a decision | look | Show it in place; push it; use an inspector | P2 |
| **Alert for the ordinary** | An alert to confirm a common, undoable action, or only to inform | look | No alert: do it and offer undo; inform in place | P2 |
| **Stacked modals** | A sheet over a sheet; a popover from a popover | look; `design.html`'s configuration | One at a time; a flow inside one sheet | P1 |
| **Lost work** | Dismissing a sheet with edits discards them silently | look; the screen's notes | Ask before discarding; or save a draft | P1 |
| **Restyled system sheet** | A custom share sheet, photo picker, sign-in or purchase screen | look; patterns file | The system's own; draw it as a labelled placeholder | P0 |

## Layout and text

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **Overlap** | Two elements on top of each other at some size, text size or language | `overlap` | Let rows grow and items stack; remove fixed heights | P1 |
| **Cut text** | Text clipped mid-word, or a label ending in «…» on a button, or a hostname/URL/cryptographic fingerprint truncated to 2 characters because a wide trailing pill stole the row width | `text-cut`, `label-truncated` | Wrap; shorten the string; stack status below or use a compact leading icon so critical identifiers (hostnames, SHA-256 fingerprints, URLs) stay legible | P1 |
| **Off the screen** | Content past the edge on the smallest device or the long language | `off-screen` | Flexible widths; wrap; scroll in the natural direction | P1 |
| **Fixed sizes** | A font size, a row height or a width typed in | `fixed-font-size`; look at the largest text | Text styles; minimum heights | P2 |
| **Under the system** | Content beneath the status bar, the home indicator, a floating bar, the keyboard | look | Safe areas; bottom padding under floating bars; fields above the keyboard | P1 |
| **Critical at the bottom of a Mac window** | The main action or a warning at the window's bottom edge | look | The toolbar or the content's top | P2 |
| **Everything the same weight** | No order of importance: same size, same colour, same spacing everywhere | look (squint) | One thing first; group; three levels of text at most | P2 |
| **Cards inside cards** | Nested bordered boxes; every row its own card | look | A list; one level of grouping | P1 |
| **Row with everything in it** | A row carrying five kinds of information and three actions | look; `overlap` at large text | Title, one secondary line, one trailing value; the rest in the detail | P2 |

## Colour and contrast

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **Low contrast** | Grey text on a tinted surface; text on a photo | `contrast`; `tokens.py check` | Measure on the least favourable surface; darken or lighten to the nearest passing value | P1 (P0 under 3 : 1) |
| **Colour alone** | A red dot, a green border, a coloured row with no word or symbol | `colour-alone` | The state's word or symbol beside its colour | P1 |
| **Dark mode as an afterthought** | Inverted colours; a pure-white card on black; a missing dark value | `tokens.py check` (parity); look | Design both together; elevated surfaces lighter, never inverted | P1 |
| **Accent everywhere** | The accent on every icon, title and control | look | The accent marks what is acted on, once per screen | P2 |
| **Red as decoration** | Red used for brand or emphasis next to red errors | look | Red is for errors and destruction | P2 |
| **Literal colours** | A hex value in a page or a component | `literal-colour` | A token | P2 |
| **A palette from nowhere** | Colours with no reason tied to the product; the default purple gradient | look; `PALETTE.md` › Overview | One sentence of reason per colour, or change it | P2 |

## States and feedback

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **Mode-specific controls in default state** | Showing iOS `EditMode` controls (selection circles, red delete `⊖` circles, `≡` reorder handles, batch action bar) or Android Contextual Action Mode checkboxes/batch bars permanently in the normal browsing state | look | Keep the default `full` state clean and native; place selection circles, reorder handles, and batch bars strictly in an explicit `editing` / `selecting` state triggered by `EditButton` / *Select* (iOS) or long-press / Contextual Action Mode (Android) | P1 |
| **State mixing (leaking full-state dock into error/empty)** | Leaving a `full`-state bottom action dock (e.g. `Scan QR` / `Paste Link`) visible on an `error` or `loading` state while showing a centered `ContentUnavailableView` | `state-leak-footer` | Hide `full`-state docks in `error` and `loading` states (`data-not-state="error loading"` or `data-state="full empty"`); render the recovery action (`Retry` / `Open Settings`) cleanly inside the centered `ContentUnavailableView` (`.ios-empty`) | P1 |
| **Restyled `ContentUnavailableView` error/empty screen** | Wrapping the SF Symbol in a decorative colored square badge or inventing a custom error card on iOS instead of SwiftUI's native `ContentUnavailableView` (unless the user explicitly asks for another style) | look | Default every iOS empty/error/unavailable state to native centered `ContentUnavailableView` (`.ios-empty`): bare 52 pt SF Symbol (`<i data-icon="...">`), bold title, secondary description, and optional recovery button | P1 |
| **Only the full state** | A screen designed with ideal content only | `only-one-state` | Empty, loading, error, long text, offline, no permission, where they apply | P1 |
| **Dead-end empty state** | «No hay nada» and nothing to do | look | Say what belongs here and offer the action that fills it | P1 |
| **Spinner on everything** | A blank screen with a spinner for content that could show at once | look | Show what is known; placeholders; progress where the wait is long | P2 |
| **Silent action** | A tap with no visible result | look; the walk | A state change at once; a confirmation where the result is elsewhere | P1 |
| **Error far from its cause** | A banner at the top for a field at the bottom; an alert for a field error | look | The message next to the field, saying how to fix it | P1 |
| **Dead end** | A screen with no way forward or back | `dead-end`, `unreachable` | An exit; a way back | P0 |
| **Ideal data only** | Short names, three items, no missing values | look with long names, zero items, a hundred items | Design the worst case as a state | P2 |

## Copy

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **«OK» for a decision; «Sí» / «No»** | A confirmation whose buttons do not say what they do | look | A verb that names the result: «Eliminar», «Conservar» | P1 |
| **Blame and codes** | «Entrada inválida», «Error 403», «Ups» | look | What happened, why, what to do | P2 |
| **Two words for one thing** | «Cuenta» here, «Perfil» there | look; `PRODUCT.md` › Brand | One term per concept | P2 |
| **Glued sentences** | A sentence built from fragments; a plural made by adding «s» | look at the strings | Whole sentences per case, as the platform's string catalogues do | P2 |
| **Untranslated or missing strings** | Text typed into the page; a key missing in one language | `untranslated-text`, `missing-translation` | Every string in the table, in every language | P1 |
| **Invented facts** | Fake reviews, prices, people, numbers shown as real | look | Real content, or a marked placeholder listed in the hand-off | P1 |
| **Placeholder as label** | A field whose only label disappears on typing | look | A visible label; the placeholder shows the format | P1 |

## Platform transplants

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **iOS on Android** | A bottom tab bar drawn the iOS way, a back chevron with a title beside it, switches the iOS shape, action sheets | look; `data-native` names the wrong platform | The Material component for the same need ([need-to-structure.md](need-to-structure.md)) | P1 |
| **Android on iOS** | A floating action button, a navigation drawer, a snackbar, a top tab row, Android-style `FilterChip` strips above a list, or permanent leading checkboxes/selection circles on iOS list rows outside `EditMode` | look | Use a toolbar primary action, tab bar or sidebar, inline banner, `Menu` filter in the toolbar (or `Picker(.segmented)` for 2–4 scopes), and reveal leading selection circles **only** in iOS `EditMode` (`EditButton` / `Select`) — never in normal browsing state (except dedicated single-purpose checklist apps) | P1 |
| **Web on native** | Hover-only actions, underlined links as buttons, a hamburger menu, breadcrumbs, a footer | look | The platform's controls and navigation | P1 |
| **Phone on the Mac** | Big touch-sized rows, sheets for everything, no menu commands, one window | look | Denser controls, the toolbar and the menu bar, windows, inspectors | P1 |
| **Old lore** | «Clarity, deference, depth» chrome; a 49 pt tab bar pinned to the bottom of an iPad; uppercase section headers; `NavigationView` | the Apple structures files' "Outdated lore" lists | What the current guidance says | P1 |

## Accessibility

| Anti-pattern | Tell | Detected by | Fix | Sev. |
|---|---|---|---|---|
| **Small targets** | Controls under 44 pt (iPhone, iPad) or 48 dp (Android); targets touching | `touch-target`, `touch-target-small` | The platform's default size; space between targets | P1 |
| **Unlabelled control** | An icon button with no accessibility label | `no-label` | A label that says what it does here | P1 |
| **Text that does not scale** | Fixed sizes; a layout that only works at the default text size | `fixed-font-size`; the audit at the largest size | Text styles; stack at large sizes | P1 |
| **Motion that cannot be reduced** | Animation with no reduced form | `motion-not-reduced` | A designed reduced form ([motion.md](motion.md)) | P1 |
| **Timed disappearance** | A message that vanishes before it can be read, with no other trace | look | Explicit dismissal, or the information stays somewhere | P2 |
| **Left and right** | Physical directions in layout; an arrow that does not flip | `physical-direction`; the right-to-left condition | Start and end; `data-directional` on icons of direction | P2 |
| **Drag-only control (WCAG 2.5.7)** | Reorder handle, slider, or sheet dismissible only by dragging | look | Provide a single-pointer tap/button alternative (Move Up/Down, `+`/`−` stepper, Close button) | P1 |
| **Blocked paste / cognitive-only auth (WCAG 3.3.8)** | Password or OTP field blocking paste, or lacking Passkey/AutoFill support | look; screen notes | Enable system AutoFill, Passkeys/Biometrics, and never block copy-paste | P1 |
| **Redundant form entry (WCAG 3.3.7)** | Asking the user to re-type info already entered earlier in the same flow | look; flow walk | Auto-populate or offer single-tap reuse of previously entered values | P2 |
| **Modal alert for form error** | Blocking Alert/Dialog used for an inline input validation failure | look | Show inline error text beside the field, preserve user input, and reserve alerts for critical/destructive choices | P1 |
| **Top-corner or floating mid-screen primary CTA** | Frequent primary action placed in a top corner, OR a short single-step screen (forgot password, verification, onboarding, confirmation) leaving the primary CTA floating in the upper half with an empty void underneath; or placing *Sign Out* in the middle of a home screen beside the main CTA | look | Anchor the primary CTA of short single-step flows at the **bottom thumb zone** (`safeAreaInset(edge: .bottom)` in SwiftUI / `bottomBar` in Compose, rising above the keyboard); keep *Sign Out* in Profile/Settings at the bottom of a grouped list, never competing on Home | P1 |
| **Hinge-straddling control** | Button, text, or modal split across a foldable's physical hinge | look on `foldable-open` / `foldable-tabletop` | Respect `FoldingFeature` bounds; keep passive content in upper pane and controls in lower pane in tabletop | P1 |

## Motion

See [motion.md](motion.md) › Auditing motion. The three that matter most: animation on a frequent action; a rebuilt
system transition; bounce on a utility control.

## Process

| Anti-pattern | Tell | Fix |
|---|---|---|
| **Drawing first** | A screen before the product context and the structure exist | Go back: discovery, then structure, made short if the person is in a hurry |
| **Asking what the project answers** | A question about colours, languages or screens that the code states | Read first; show what you found |
| **Silent defaults** | A choice the person never heard | Say every assumption; record it |
| **A check reported as passed that did not run** | «Revisado» with no browser, no screenshots | `REVIEW: NOT RUN`, with what and why |
| **Fixing by hiding** | Removing an attribute, a state or a string so the audit stops complaining | Fix the design; waive in the open if the finding is false |
| **Measures from the HTML in the hand-off** | «La barra mide 52 px» | Name the component; the system sizes it |
| **Copying a reference's look** | A competitor's screen redrawn | Take the pattern that works, never the look |
