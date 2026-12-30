# The stages

A product designer works in a fixed order because each stage is cheap to change until the next one is built on it.
Each stage below has what it is for, what it reads, what it writes, its checks, its **done list** (copy it into your
reply and tick only what is true) and how it closes. The person's yes is the gate; your checks are evidence shown
with the work, and a yes covers only what was shown.

## Contents
- Rhythm: quick or full
- What you decide, what you ask, what you note
- 1 Discovery · 2 Definition · 3 Structure · 4 System · 5 Screens · 6 Review and delivery · 7 Check against native
- Reopening a stage; resuming in a later conversation

## Rhythm

| | Quick | Full |
|---|---|---|
| When | One screen, one flow, a small app, or the person is in a hurry | A product with several flows, accounts, purchases, several platforms |
| Discovery and definition | One round of questions; the rest assumed and said aloud | Up to three rounds |
| Structure | The screen list and one flow, in the reply and in `SCREENS.md` | The whole map, shown before any screen |
| System | Three designs by three palettes on the two main screens, measured, with their icons | The same on two or three main screens, then the choice, and a second round on what still jars |
| Screens | The flow asked for, every state | Flow by flow, each with its yes |
| Never dropped | The requirements, the native structure, every state, each screen's notes, the review |

A quick rhythm shortens the conversation, never the checks.

## What you decide, ask and note

| | Examples |
|---|---|
| **Decide and say** | Which native component fits; the states a screen has; the text style of an element; token names; anything these references settle |
| **Ask** | Purpose and people; what is in the first version; a choice between structures that both fit; the palette's direction; anything that costs the person something (a custom component, leaving a platform out, a rule the guidance argues against) |
| **Note as open** | What only someone else knows (a backend field, a legal text, an asset to come), with who can answer it |

**A whole run in one reply** («decide tú todo», «llévala hasta la entrega») is still read in this order: the status
line; what was understood and assumed, each stage closed as *assumed*; how the product works, in a few lines; what
was not checked; the questions you would have asked, each with the answer you took, for the person to correct. The
generated themes are offered, not made, until they ask.

## 1. Discovery

**For:** understanding the product and its people before any solution, as a studio's designer does with a client.
**Reads first, in a project with code:** `python3 <skill>/scripts/project_facts.py <project>`; then
[process-context.md](process-context.md).
**Writes:** root `DESIGN.md` and in `docs/design/`: `README.md` (the resume point), `PRODUCT.md` (Product, People, Brand) and
`REQUIREMENTS.md` (Technical requirements, Conventions, Content and data, Constraints, Judged right when).
**Proactively interviews & proposes** like a senior product partner: confirm the app name, core job, platforms, minimum OS, and whether an existing palette or component library must be adopted; then proactively propose missing flows, platform obligations, or UX improvements («¿Lo ves bien para v1 o lo dejamos para después?»): an account brings deletion in
the app; a social sign-in on iOS brings an equivalent option; one-handed mobile ergonomics put frequent actions and
primary navigation in the comfortable **thumb zone** (middle and bottom third, clear of gesture insets); capture
**Jobs-to-be-Done (JTBD)** and real usage context (one-handed, on the move, low light, interrupted sessions) before
any screen is named.

Done when:
- [ ] The problem fits one sentence with no solution in it, and what the person asked for is written in their words.
- [ ] One to three kinds of people are described with their situation and their first need.
- [ ] The seven answers of [design-judgement.md](design-judgement.md) › Understand it are in `PRODUCT.md` › Direction, and none of them
      would serve another app.
- [ ] The technical requirements are settled for every platform of the first version (minimum OS, never below the
      floors; built with; devices and window sizes; kind of app; input; distribution), each the person's word, inferred
      from a named file, or assumed and said aloud.
- [ ] Every platform the person named is in the first version, or they themselves put it off: the skill never drops one.
- [ ] The conventions are written: whether a project exists, the palette shared or per platform, the names to keep.
- [ ] No document holds a template placeholder; every assumption is marked; nothing was invented.

**Closes with** the requirements read back in five or six lines, one of them where it runs («Mac con macOS 27,
SwiftUI, una ventana redimensionable, distribución directa»), and: «¿Es así? Si lo es, defino qué entra en la primera
versión.»

## 2. Definition

**For:** deciding what the product must do, and what the platforms oblige it to do.
**Reads:** the two documents; the patterns files of the platforms in play, for the obligations each requirement
triggers.
**Writes:** `REQUIREMENTS.md` › Scope: the one job, the main flow, the first version as numbered requirements each
traced to a need and with a way to tell it is met; what waits; what is out, with reasons; the platform obligations.

Done when:
- [ ] Every requirement traces to a need or a constraint, and nothing in the first version lacks one.
- [ ] Every platform obligation is listed (account deletion, sign-in equivalence, permissions and their purpose,
      purchases, notifications opt-in, what the stores ask to declare).
- [ ] What waits and what is out are written, so they are not designed by accident.

**Closes with** the first version as a short numbered list and: «¿Falta o sobra algo? Con esto elijo la estructura
en cada plataforma.»

## 3. Structure

**For:** deciding how the product works before any screen is drawn: the structure comes from the need, and each
platform has its own.
**Reads:** `REQUIREMENTS.md`, which must be settled (the gate in [process-context.md](process-context.md)): the
kind of app, the devices and the minimum OS choose among the structures. Then
[need-to-structure.md](need-to-structure.md), the structures file of each platform, the patterns of the screens
involved.
**Writes:** `design.html` (`python3 <skill>/scripts/kit.py design docs/design`), its configuration only, nothing drawn:
every screen with its `flow`, how it is `presentation`ed (root, tab, push, sheet, popover, dialog, window), its
`states`, `what` it is, business `rules` (acceptance criteria), what each `touch` does and which screen it leads to, and per platform the native `structure`
it is. Then `python3 <skill>/scripts/check_design.py <project> --write-notes` writes `SCREENS.md`, `COMPONENTS.md`, and `design.spec.json` from it.

Read every screen of the list against the others and name **what repeats with other data**: a kind of row, a card, a
summary. Those are the product's components; the next stage defines each once. A stretch of a screen is not one, nor is
what the platform already has whole ([design-system.md](design-system.md) › What is a component). Say too where each
screen and each state exists: `platforms` and `statesOn` in the configuration (a Mac has no camera to scan with).

Apply **information architecture & UX laws** before moving to pixels:
- **4-system IA check**: organization (clear grouping), labeling (domain nouns from `PRODUCT.md`), navigation (3–5
  top-level destinations, depth ≤ 3 levels), and search (dedicated tab/bar when content scales).
- **Ergonomics & cognitive budget**: Fitts's Law (primary targets large and in thumb reach), Hick's Law (≤ 4 choices
  at any decision point), Miller's Law (chunk dense data into scannable groups), Jakob's Law (follow each platform's
  native idioms instead of mirroring iOS onto Android), and Doherty Threshold (< 400 ms perceived response; > 1 s
  progress indicator).
- **Zero dark patterns**: never hide cancellation/deletion, pre-check consent boxes, or use guilt-tripping copy.

Checks: `check_design.py` reports a screen that cannot be reached, a dead end, a presentation with no way out, a
touch that leads to no screen, a screen with one state (a dialog or an alert may have one). Screens written and not
drawn yet are listed as `not-drawn-yet`, which does not fail the check at this stage.

Done when:
- [ ] Each platform's structure is named with its native component and its reason, exists at the product's minimum
      OS, and one line says what the system owns in it (the sidebar's material, a bar's glass, where a sheet's
      buttons go).
- [ ] Every requirement of the first version has a screen and a path; every obligation has a screen.
- [ ] Every screen lists its states and says what each touch does; every sheet, popover and dialog says how it
      closes.
- [ ] What repeats across the screens is listed and named, in `PRODUCT.md` › Decisions until the page defines it.
- [ ] The check passes on the graph.

**Closes with** the structure in a few lines per platform, the screen count by flow, and: «¿Te encaja esta
estructura? Lo siguiente es el sistema: paleta, tipografía y componentes.»

## 4. System

**For:** deciding what everything is drawn with, once, so every screen agrees.
**Reads:** [options.md](options.md) and [design-judgement.md](design-judgement.md) to offer the choice; once chosen, [design-system.md](design-system.md), and with `guide.py` the sections
of the foundations and [motion.md](motion.md) in doubt.
**Writes:** `PALETTE.md` (`kit.py docs docs/design PALETTE.md`), then `python3 <skill>/scripts/kit.py palette
docs/design` for `kit/tokens.css` and the Palette view's tables; and in `design.html` the modular generic **components** (Atoms → Molecules → Organisms), each
defined once per platform and inspectable in the `Components` view.

Two things here are the person's to decide, each asked with your recommendation and recorded as a decision: whether
the platforms share **one accent** (Android's roles are derived from it) or each has its own, and the **names of the colours** when they bring a palette
or the project has one: their names are the tokens, and the roles the platforms draw with are mapped onto them.

The direction is reasoned from the product and its people («esta paleta porque estas personas necesitan eso»), never
picked by taste, and offered as **at least three designs with different structures by at least three palettes, each design with its app icon**,
on the two or three screens that decide the product, analysed first ([options.md](options.md)).
No other screen, state or platform is drawn until one is chosen: it would be thrown away. Ask about looks here, not before.

Checks: `python3 <skill>/scripts/tokens.py check docs/design/PALETTE.md --platforms <the platforms in play>`; verify
contrast and component previews in `Palette` and `Components` views.

Done when:
- [ ] Every colour has its role, its light and dark value, and its pair's contrast passes.
- [ ] Text uses the platforms' text styles; a custom typeface has a reason and scales with text size.
- [ ] Every piece the structure named as repeating is a component defined once, in its states, saying when to use it;
      each is native or a composition of native components, or a recorded exception with the person's yes.
- [ ] Motion tokens name a purpose; each has its reduced form.
- [ ] Three different structures were offered before the structure was settled: the choice may reopen stage 3, and that is right.
- [ ] The person chose from `options.html`, three designs by three palettes or more, or left the choice to you and knows it.
- [ ] Every combination shown was measured in light and dark, and looked at critically, before showing it.
- [ ] The product has its icon, chosen with the design: `icon/app-icon.svg` passes `icon.py check`, its layers are built, and it
      was looked at from 1024 down to 29.

**Closes with** the palette, the type and the component list, the review's status line and: «¿Seguimos con este
sistema? Empiezo por el flujo principal.»

## 5. Screens, one flow at a time

**For:** drawing each screen on each platform, in that platform's own components.
**Reads:** [before-drawing.md](before-drawing.md); [html-kit.md](html-kit.md) by section (`guide.py html-kit always`); with `guide.py`, the kit's classes, the patterns and the components these
screens use.
**Writes:** in `design.html`, one template per screen and platform, every state, strings in every language, and each
screen's notes for whoever builds it (the native structure it is and the tips); then `SCREENS.md` and
`COMPONENTS.md`, regenerated with `check_design.py <project> --write-notes`.

Screens are composed, not drawn: each is made of the product's components (`data-use`) and the platform's standard
ones. A piece that turns out to repeat goes back to the system as a component before it is drawn a second time.
**The main screen first, finished, on every platform in play.** Draw it with its states, review it, show it, and wait for
the yes before the rest: a wrong hierarchy costs one screen there and thirty later. When the person hands you the whole
run, the same stop is made with yourself: look at that screen's sheets critically and correct it before going on.

When the person says only that they want changes, or that it is not there yet, never answer with an open question. Look at
the sheets again, name the two or three weakest things yourself, and propose how each would change.

Then go on with the flow the product exists for. Then run the whole review ([quality-review.md](quality-review.md)).

Done when:
- [ ] Every screen of the flow exists on every platform in scope, and every state in its configuration is drawn.
- [ ] Every element names its native component; nothing is custom without its record.
- [ ] Every screen has its notes on every platform in play; `SCREENS.md` and `COMPONENTS.md` are not stale.
- [ ] The review's status line is `REVIEW: PASS`, or every open finding is listed with why it stays, or it is
      `REVIEW: NOT RUN` with what could not run, and the flow then closes as assumed, never as agreed.
- [ ] The critique was done on the pictures: the eight points, the most generic element improved, every screen side by side.
- [ ] The conditions were looked at: light and dark, the largest text size, the long language, right to left,
      increased contrast, the smallest device.

**Closes with** the status line, what was decided in this flow, what was not checked, and one question: «¿Este flujo
está bien así? El siguiente es…»

## 6. Review and delivery

**For:** leaving a folder someone can build from, and you can update from, without the conversation.
**Reads:** [delivery-and-updates.md](delivery-and-updates.md).
**Writes:** `REVIEW.md` (created with `kit.py docs docs/design REVIEW.md` when the first review runs, at the
system stage, and filled at once; here, the whole design reviewed), `README.md` (every state, the date, what a builder reads) and,
on the person's yes, the generated themes in `handoff/`.

Done when:
- [ ] A fresh reader who sees only the folder could build every screen and lists nothing left to ask, or every item
      it lists is an open question the person accepted.
- [ ] The same fresh reader, asked to change one screen, finds where that change lives without reading everything.
- [ ] `README.md` says where the product runs is in `REQUIREMENTS.md` and that the system's rendering prevails over
      the HTML.

**Closes with** where the folder is, the open questions, and: «¿Lo damos por entregado?»

## 7. Check against native

**For:** correcting the design to what the system really draws, once screens are built.
**Reads:** [review-existing.md](review-existing.md) › Checking a built app.
**Writes:** the differences found, in `REVIEW.md`; a row in `PRODUCT.md` › Learnings for each that would change a
future design.

A difference is one of: the kit's approximation (correct the page to the system and note it), an implementation
that departed from the named component (the app changes), or a design decision to revisit (back to its stage). The
HTML follows the system, never the other way round.

## Reopening and resuming

- **Reopening**: when a later stage shows an earlier decision was wrong, say which document changes and why, change
  it there, add the decision that supersedes the old one, mark the document reopened in `README.md`, and rerun the
  checks of every stage the change reaches.
- **Resuming and updating**: a new conversation starts from `README.md`
  ([delivery-and-updates.md](delivery-and-updates.md) › Updating a design), checks it against the files that exist,
  and continues at the first thing still open, without asking again what is settled.
