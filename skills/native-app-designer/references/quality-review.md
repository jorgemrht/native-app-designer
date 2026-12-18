# The review: critique, audit, polish

A good designer never ships a destructive button that looks like the others, a sheet that cannot be closed or a bar
where everything crowds together, and no rule of the project has to forbid it. The review is how this skill catches
those things itself. It runs before anything is shown, and on request for a design or an app that already exists.

## Contents
- The three modes and when each runs
- Evidence: what each kind proves
- Audit: the checks, by dimension
- Critique: does it make sense for this product
- Polish: the last pass
- Findings: shape and severity
- The gate: rounds, waivers, the status line
- Reviewing something that already exists
- Checking a built app
- Learning from misses

## The three modes

| Mode | Question | Runs |
|---|---|---|
| **Audit** | Does it break a rule? Measurable: accessibility, usability, the platform's guidelines, layout, copy, anti-patterns. | Every time, first. Mostly by script. |
| **Critique** | Does it make sense for this product and these people? Judgement, kept apart from the audit. | After the audit, before showing a flow; on request. |
| **Polish** | Is every detail finished and consistent across the whole path? | Last, before a flow is shown and before the hand-off. |

The order is: a three-line first impression of each screen, written **before any check runs** (a list of defects
anchors judgement); then the audit; then the full critique, which starts from that first impression; then polish. When a subagent is available and the person is not waiting on a quick answer,
let a fresh one, given only the project's files, do the critique: it has not watched you design and will not defend
the work.

## Evidence

Different evidence supports different claims. Say which you had; never claim more.

| Evidence | Proves | Does not prove |
|---|---|---|
| `check_design.py` on the files | What the package and the pages declare: structure, tokens, labels, roles, ways out | Anything about layout or how it looks |
| The page's audit in a browser | Layout facts in every condition: overlap, cut text, sizes, contrast as drawn | How it looks; reading order; that a label is right |
| Screenshots you looked at | How it looks in the conditions you captured | The conditions you did not capture; gestures |
| The app in a simulator or on a device | What the system really draws; gestures; VoiceOver or TalkBack | Other devices and OS versions |

A page in a phone-shaped frame is an illustration, not the native app: never report it as native behaviour.

## Audit: the checks

Run the scripts, then go through what scripts cannot see. The names in `code` are the audit's check ids. Separate
**Hard Floor** defects (non-waivable: tokenized values, measured light/dark contrast, all 4 data states, ≥ 44 pt / 48 dp
touch targets, reduced-motion fallbacks, no nested cards, no emojis as UI icons, no invented placeholder facts) from
**Reflex Gates** (strong defaults that require an explicit recorded justification in `PRODUCT.md` to break: concentric
radii, 1 primary filled CTA per screen, varied surface separation, max 2 font families / 3 weights, zero AI-slop
visual or typographic tells).

**1. Platform conformance** (critical: it decides whether this reads as a native app)

- Every screen starts from the platform's own structure (`custom-chrome`, `unmapped-component`). No navigation bar,
  tab bar, toolbar, sidebar, inspector, sheet, alert or menu of your own.
- Each component is used for what the platform uses it for: tabs navigate and never act; a sheet holds a short
  task; an alert is rare and never for a common undoable action; a floating action button is one per screen and
  Android only.
- Only what the component lets a design change was changed (the components files say what the system owns).
- Bars: about three groups, one primary action, the rest in the system's overflow (`bar-crowded`); titles under
  fifteen characters; Back and Close are the platform's symbols.
- No idiom of the other platform; no phone layout stretched over a larger window; layout decided by size class.
- Read the platform's patterns file for each screen's kind and check its **Rules** and **Mistakes**: the system's
  sign-in, pickers and permission prompts are used; store rules are met (account deletion, purchase disclosures).

**2. Accessibility**

- Contrast in light, dark and increased contrast (`contrast`; `tokens.py check` for every declared pair). Text in a
  platform's own system colour that falls under the minimum is reported as P2 (`contrast-system-colour`): the system
  raises it under Increase Contrast, but where everyone must read it, use a product colour that passes.
- A title or a tab label that does not fit and ends in an ellipsis is P2 (`title-truncated`): shorten it.
- Text size up to the largest: nothing cut, nothing overlapping, the primary action still reachable (`text-cut`,
  `overlap`, `off-screen` at the largest text size).
- Touch targets: 44 × 44 pt default and 28 minimum on iPhone and iPad; 48 dp on Android; 20 minimum on the Mac (its 28 pt default is the size of the system's own standard controls, so the audit checks the minimum there)
  (`touch-target`, `touch-target-small`).
- Every control has a label that says what it does here (`no-label`); images have alternative text or are marked
  decoration; each screen has one title; the reading order follows the layout.
- Never colour alone (`colour-alone`): a state has its word or symbol.
- Reduced motion and reduced transparency have a designed form (`motion-not-reduced`).
- Every gesture has a visible alternative (a swipe action also in a menu or an edit mode).
- **W3C WCAG 2.2 Mobile Hard Floor:**
  - **SC 2.5.8 Target Size (AA):** `44×44 pt` (iOS/iPadOS) / `48×48 dp` (Android) default; where compact inline controls are unavoidable, minimum `24×24 pt/dp` with `≥ 8 pt/dp` inter-target spacing.
  - **SC 2.5.7 Dragging Movements (AA):** Every drag interaction (reorder, slider, map pin, swipe-to-dismiss) has a single-pointer tap/button alternative.
  - **SC 2.5.4 Motion Actuation (A):** Shake/tilt triggers have an on-screen control alternative and can be disabled.
  - **SC 1.4.10 Reflow (AA) & SC 1.4.12 Text Spacing (AA):** Single-column reflow at `320 pt/dp` with no 2D scrolling (except maps/tables/charts); no clipping when line height (`1.5×`) or spacing expands.
  - **SC 1.4.11 Non-Text Contrast (AA):** Interactive boundaries (input borders, switches, checkboxes, focus rings, sliders) and meaningful icons/charts meet **≥ 3:1** contrast on both platforms.
  - **SC 3.3.7 Redundant Entry (A) & SC 3.3.8 Accessible Authentication (AA):** Never force re-typing already-entered data in the same flow; support Passkeys/Biometrics/AutoFill/OTP and **never block copy-paste** into password or code fields.

**3. Usability**

- **Thumb-Zone Ergonomics:** Place primary navigation, primary CTA, and frequent controls in the natural lower-middle/bottom third; reserve top corners for infrequent or high-friction actions (Settings, destructive triggers); keep targets clear of Home Indicator (`34 pt`) and Android `safeGestures` edges.
- **2-Level Progressive Disclosure & Anti-Pogo-Sticking:** Surface the 0.5 s primary answer immediately; show key decision attributes on list rows so users don't pogo-stick into details; limit secondary disclosure to max 2 levels.
- **3-Tier Error Recovery Routing:** (1) *Inline* next to the field for form validation (validate on blur/submit, preserve entered input, focus first invalid field, say how to fix); (2) *Inline banner (iOS) / Snackbar (Android)* for transient network drops or retries; (3) *Blocking Alert / Dialog ONLY* for critical, unrecoverable, or destructive decisions.
- **4-Point Offline Resilience:** Cache-first rendering (never blank/spinner-lock over cached data), optimistic local save + quiet sync-pending indicator, pre-emptive signaling of online-only actions before form entry, and draft preservation across drops/backgrounding.

- One clear primary action per screen (`two-primary-actions`); the next step is obvious.
- Destructive actions are distinguished and guarded (`destructive-looks-like-the-rest`, `destructive-unguarded`):
  the destructive role, apart from the safe choice, confirmed when it cannot be undone and undoable when it is
  common. Never the default button.
- Every sheet, popover, dialog, cover and inspector has its way to close (`no-way-out`); unsaved work is confirmed
  before it is lost.
- No dead ends (`dead-end`, `unreachable` in `check_design.py`): every screen leads somewhere or back.
- **Mode-Specific Controls Discipline:** Never leak editing/selection-mode chrome (iOS `EditMode` selection circles, delete `⊖` controls, `≡` reorder handles, or Android Contextual Action Mode checkboxes/batch bars) into the normal `full` browsing state; model them strictly as a dedicated `editing` / `selecting` state.
- Every state is designed (`only-one-state`): empty says what belongs here and offers the next step; loading shows
  something at once; an error says what happened and what to do, next to the problem.
- Every action answers: something visibly changes, at once.
- The ten heuristics, each as a question: see Critique.

**4. Layout**

- Nothing overlaps (`overlap`), nothing is cut (`text-cut`, `label-truncated`), nothing leaves the screen
  (`off-screen`), at every device size, text size and language.
- Content respects the safe areas; nothing critical sits under a floating bar, the home indicator or, on the Mac, at
  the bottom of a window.
- Related things are close, different things apart; one alignment per screen; a clear order of importance from the
  top and leading side.
- Text wraps or truncates as the platform does: titles and names may end in an ellipsis on one line, body text and
  button labels never do.
- Right to left: the layout mirrors, directional icons flip, numbers and logos do not (`physical-direction`).

**5. Copy**

- The platform's words («Cancel», «Done», «Delete»), in every language shown, and the product's own terms from
  `PRODUCT.md`, one per concept.
- Buttons are a verb and say the result; never «OK» for a decision, never «Yes» and «No».
- Errors: what happened, why, what to do; no blame, no codes, no «oops».
- Sentence or title case as each platform asks, applied the same everywhere.
- Nothing invented: no fake names, prices, reviews or numbers passed off as real (`untranslated-text` also catches
  text typed outside the strings table).

**6. Motion**: [motion.md](motion.md) › Auditing motion.

**7. Anti-patterns**: read [anti-patterns.md](anti-patterns.md) against the screenshots.

## Critique

Answer in this order, in a few lines each, naming the element every time.

1. **Purpose**: what is this screen for, and does the first thing the eye lands on serve it?
2. **Specificity & Anti-Clone Gate**: if you hide the app name and swap the accent color, could 20 unrelated AI-generated apps use this exact layout unchanged? Verify that the **Layout Archetype**, **Neutral Temperature**, **Native Typographic Voice**, and **Signature Detail** belong unmistakably to this product (`PRODUCT.md` › People). If it reads like a generic template, redesign the hierarchy before showing it.
3. **The walk**: take each kind of person through the main task, tap by tap. Where do they hesitate, wait, read
   twice, or have to remember something from another screen? Then the same with one hand, in a hurry, at the
   largest text size, and for someone who has never seen it.
4. **Ten questions** (Nielsen's heuristics as questions; note only the ones that fail):
   does the person always know what is happening? · are the words theirs? · can they undo and leave? · is the same
   thing always called and placed the same, and as the platform does it? · are mistakes prevented before they
   happen? · is everything needed visible, or must it be remembered? · are there quicker ways for those who repeat
   it? · is anything here that is not needed? · do errors say how to recover? · is help there when needed?
5. **More than four choices** at any decision point is a warning: can it be staged?
6. **What works**, in two or three lines: what must not be lost when fixing the rest.

- **Apple Design Awards bar (six axes):** Before calling a design ready, judge it honestly against award-caliber
  native craft:
  1. *Visuals & Graphics:* Does the main screen have a cohesive, atmospheric theme and a signature focal canvas ("data
     as design"), or does it look like a generic wireframe / Settings list?
  2. *Interaction:* Are primary tasks effortless (direct manipulation, single-tap context switches, clear wayfinding)
     and 100 % idiomatic to Apple 27+ and Android 13+ M3E?
  3. *Delight:* Does it feel alive, intentional, and memorable without gimmicky AI-slop animations?
  4. *Inclusivity:* Does it hold up at AX5 / 200 % text, Dark Mode, Increase Contrast, Reduce Motion, RTL, and
     VoiceOver / TalkBack?
  5. *Progressive disclosure:* Is the 0.5-second answer obvious on arrival while deeper details stay cleanly layered?
  6. *Cognitive load:* ≤4 items per group/decision; no memory bridges or unnecessary context switches.
  If the design feels basic or generic, **redesign the focal canvas before showing it**.

## Polish

Refinement, never a concealed redesign: if the concept is wrong, say so and go back to its stage. Fix in this order,
across the whole path and not one corner of it:

1. broken or blocked tasks, misleading states, paths that cannot be reached;
2. missing states: loading, empty, error, success, disabled, no permission;
3. drift from the system: a value outside the tokens, a one-off where a shared component exists, a screen that
   works differently from its neighbours;
4. visual and motion inconsistencies: alignment, spacing rhythm, icon weight, same-role text in the same style, press
   feedback (`80–150 ms`, zero layout shift), disabled controls (`0.38–0.5` opacity, non-interactive), and decorative
   icons hidden from the accessibility tree;
5. forms, navigation & copy: visible labels (no placeholder-only), validate on blur/submit and clear errors immediately
   on fix, preserve entered values on failed submit, allow paste and password managers, restore scroll/filter state on
   back navigation; terms, capitalisation, punctuation, every language.

Classify each drift before fixing it (a missing token, a one-off, a conceptual mismatch, a local defect) and fix the
cause at the narrowest level that is correct. Then walk the whole path once more at every condition.

## Findings

One shape for every finding, from a script or from you:

> **P1 · no-way-out** · Ajustes › Editar perfil (sheet) · iPhone, todos los estados
> **Qué**: la hoja no tiene Cancelar ni OK. **Por qué importa**: quien la abre por error solo puede salir
> deslizando, y con campos a medio rellenar pierde lo escrito sin aviso. **Arreglo**: Cancelar a la izquierda y OK
> a la derecha en su barra, y confirmar si hay cambios. **Regla**: HIG Sheets; Modality.

| Severity | Means | Rule of thumb |
|---|---|---|
| **P0** | Blocks a task or breaks the platform | No way out; a custom bar where the system has one; text that cannot be read; an action that cannot be reached |
| **P1** | Would make someone struggle, or fails a guideline | Low contrast; small targets; a destructive action like the rest; overlap; cut labels; a missing state |
| **P2** | An annoyance with a way round | A value outside the tokens; a target under the default but over the minimum; uneven spacing |
| **P3** | Polish | Optical alignment; a word that could be shorter |

Unsure between two? «Would the person write to support about this?» If yes, it is at least P1. Keep P3s few: a long
tail buries what matters.

Before reporting, filter: drop a finding if it is taste (you cannot say what it costs the person), if it is a
decision recorded in `PRODUCT.md`, or if it is outside what was asked. Never invent a finding to look thorough;
when it is clean, say so plainly and say what was checked.

## The gate

1. Run `check_design.py`, the page audit and the look. Fix every P0 and P1.
2. Repeat. **Three rounds at most**: if findings remain, stop and show them rather than loop.
3. A finding you judge false is **waived** in the open: its id, where, and a reason someone could disagree with.
   More than a handful of waivers is itself a finding. Never fix a finding by changing the check, deleting the
   attribute that exposed it, or editing the kit.
4. Critique, then polish. Then read the documents against each other: the scripts compare screen ids, but only a
   reader finds a name, a state, a rule or a number that `PRODUCT.md`, `SCREENS.md`, the pages and `REVIEW.md`
   tell differently. The audit also cannot see a row squeezed or a sheet collapsed unless it is rendered in that
   condition: look at the largest text size and the smallest device yourself.
5. Show the work with one status line first, exactly one of:
   - `REVIEW: PASS` (no P0 or P1 left unwaived; say what was checked and what was not, and list the waivers);
   - `REVIEW: OPEN n` (list each open finding and why it stays: a decision the person must take, an asset to come);
   - `REVIEW: NOT RUN` (which part and why: no browser to drive, the page does not exist yet). What did run, the
     checker for instance, is said under «Ran», never as a second status.
   Each review is one entry in `REVIEW.md`: its first impression, what ran, every finding with its state (one
   found and fixed in the same pass is listed as fixed), what was waived, what was not checked.
6. After the status line: what was not checked (always at least: reading order with a screen reader, gestures, what
   the system will draw differently), every assumption made, every placeholder standing in for real content.

Only the person's word ends the review early («enséñamelo como esté»); then the status is `OPEN` with the list.

## Reviewing something that already exists

Asked to critique, audit, polish, restyle or redesign an existing design or app:

1. **Pre-flight & brand truth**: inspect existing tokens, typography and real app screens first; never guess brand
   colours or fonts from memory — extract exact values from real assets or ask once if unavailable. Read
   `docs/design/PRODUCT.md` if there is one; if not, ask what it is for and who uses it, or state your assumption.
2. **Choose one explicit depth contract (never blend):**
   - **Audit (read-only)**: capture current screens, list what works and stays, rank defects by tier (Hard Floor vs
     Reflex Gate, P0–P3), and recommend the lightest depth needed. Does not edit unless asked.
   - **Polish**: fix tokens, contrast, states, typography and slop tells in place without restructuring layout.
   - **Restyle**: keep layout and navigation wiring intact; replace colour, type, radius and surface system.
   - **Full redesign**: preserve all existing content, data, fields, actions and navigation routes (inventory them before
     editing so nothing is silently dropped) while recomposing hierarchy and screens.
3. Say what you are reviewing and from what evidence (files, screenshots, a running app).
4. Report, in this order: the status line; **the verdict** (does it read as a native app?); what works; the findings
   by severity in the shape above, at most the fifteen that matter; what was not reviewed.
5. **Before/after parity & reference discipline**: after any edit, run a cold visual review on rendered screenshots
   asking *"what did the old design do better?"* and *"what still reads as generic?"*. When studying external visual
   references, borrow proportion, palette balance and finish bar — never copy layout, copy or ornament verbatim — and
   pass every borrowed element through the deletion test (if removing it loses no clarity or fact, cut it).
6. End an audit with two or three questions tied to the findings (which to fix first; whether something that looks wrong
   was intended), never a generic «¿qué prefieres?».

## Checking a built app

Once screens exist in SwiftUI or Compose, compare each state with its page, from a simulator, an emulator or a
device, never from the browser.

- Capture the same conditions as the page: light and dark, the largest text size, a long language, the smallest
  device.
- Sort every difference: **the kit's approximation** (the system is right: correct the page, note it), **the
  implementation left the named component** (the app changes), or **a design decision to revisit**.
- The questions that only a real build answers: do system gestures still work (edge swipe back, predictive back)?
  is anything under the notch, the home indicator or the keyboard? does VoiceOver or TalkBack read each screen in
  order, with a title first? does it stay usable at the largest text size on the smallest device?
- Say what produced the evidence (which simulator, which OS) and what stayed untested.

## Learning from misses

A defect the person finds after the review passed is a miss of this skill, not only of this design.

1. Fix it, and look for the same kind of defect everywhere else in the product.
2. Propose a row for `PRODUCT.md` › Learnings in the person's words, as a rule about the **kind** of defect, with
   how to detect it. On their yes it binds every later stage of this product.
3. If a script could have caught it, say so: the monthly upkeep of this skill turns recurring learnings into checks
   and anti-patterns. Never invent the reason for a correction; when you do not know why the person changed
   something, ask.
