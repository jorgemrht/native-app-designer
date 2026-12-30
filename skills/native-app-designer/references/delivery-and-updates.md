# Delivering a design, and updating it later

The design is delivered as a folder someone can build from in another session, and that you can change in a later
conversation, without the conversation that made it. Nothing is written at the end for the hand-off: every file is
written, or generated, at the stage that decides it, so the folder is complete from the first flow.

The rule that shapes it: **the implementation uses the native components the design names; it never copies the
drawing.** When the built app differs from the page in a spacing, a corner or a tone, the system is right.

## Contents
- What the folder holds, and who reads what
- Delivering: the fresh-reader checks, the generated themes
- Updating a design
- After the build

## What the folder holds

| File | Holds | Written |
|---|---|---|
| `DESIGN.md` (project root) | Standard entry point for coding agents pointing into `docs/design/` and implementation rules | Discovery (`kit.py docs`) |
| `docs/design/design.spec.json` | Machine-readable single source of truth for agents: every screen, states, action transitions, native/library/product components, tokens, and build tips | Generated from `design.html` + `PALETTE.md` (`check_design.py --write-notes`) |
| `docs/design/README.md` | As of when, what is next, the state of each document, what changed, how to continue, what a builder reads | Discovery, and at every stage |
| `docs/design/PRODUCT.md` | What the person asked for, what the product is and for whom, decisions, learnings | Discovery, and ever after |
| `docs/design/REQUIREMENTS.md` | Where it runs, the conventions to respect, the first version, content and data, constraints, open questions | Discovery, definition |
| `docs/design/PALETTE.md` | The colours under the product's names and the few other tokens, with their rules | System |
| `docs/design/COMPONENTS.md` | The product's components (what each is made of natively, when to use it, where it is used), then the native components, the symbols and the custom ones | Generated from `design.html` |
| `docs/design/SCREENS.md` | The screens by flow; for each, its native structure, its native components, what each touch does, its states, tips for building it | Generated from `design.html`, from the structure stage on |
| `docs/design/REVIEW.md` | Each review: its status line, the findings, what was waived and why, what was not checked; the differences found once built | Every review |
| `docs/design/design.html` | The interactive design studio: Focus Studio & Gallery, Flow (User Journey + State Matrix), Components catalog, Palette exporter, and Inspector | Structure, system, screens |
| `docs/design/kit/`, `handoff/` | What the page loads; the generated themes | Installed; on request |

A coding agent starts at root `DESIGN.md`, loads `docs/design/design.spec.json` (plus `PALETTE.md`, `COMPONENTS.md`,
and `SCREENS.md`), and uses `design.html` as the visual reference. You, later, read `docs/design/README.md` and then
only what the request touches.

## Delivering

**Two fresh-reader checks.** Give a fresh subagent only the folder (no conversation) and ask, in turn:

1. «Con estos archivos, ¿qué te haría falta preguntar para construir cada pantalla en <SwiftUI, Compose: las
   plataformas del producto>? Lista lo
   que falta y cada sitio donde dos archivos se contradicen; di para qué sistema mínimo, con qué framework y para
   qué dispositivos lo construirías, y de qué archivo lo sacas; no construyas nada.»
2. «Te piden cambiar <one real change: a field in a form, the accent colour, a new screen in a flow>. Sin leerlo
   todo, ¿qué archivos abres, en qué orden, y dónde vive ese cambio? ¿Qué te faltaría saber?»

Each thing it lists is either answered in the folder (add or clarify it where it belongs) or a real open question
(into `REQUIREMENTS.md` › Open questions, with who answers and what it blocks). Done when both lists are empty or
everything on them is an accepted open question. Without subagents, read the folder yourself as if you had only it,
and say the check ran inline.

**The generated themes**, on the person's yes, into `docs/design/handoff/` (or straight into the app's project
if they ask; that changes their code):

```bash
python3 <skill>/scripts/tokens.py swift docs/design/PALETTE.md -o docs/design/handoff/ios --prefix <Brand>
python3 <skill>/scripts/tokens.py compose docs/design/PALETTE.md -o docs/design/handoff/android --package <package>
```

- Swift: an asset catalogue with one colour set per token, under the product's own names (light, dark and
  high-contrast values), and a tokens file. The roles that keep their default value are left out: the app uses
  the system's semantic colours.
- Compose: `Color.kt`, `Shape.kt`, `Type.kt` and `Theme.kt` on `MaterialExpressiveTheme`; the product's names, and the
  roles mapped onto them, become the colour scheme.
- Suggest, in one line, a test that keeps them equal to `PALETTE.md`.

Then `README.md`: every document's state, the date, and the section for whoever builds it.

## Updating a design

The person comes back: «añade una pantalla de…», «cambia el color…», «en Android no me convence la lista». The
folder holds the logic of the screens, the components, the palette and the decisions, so you start from them.

1. **Read `README.md`**: the date, what was next, each document's state. Then read only what the request touches:

| The change is | Read | It lives in |
|---|---|---|
| What the product must do, a platform, a minimum OS | `REQUIREMENTS.md`, the decisions in `PRODUCT.md` | `REQUIREMENTS.md`; it reopens the screens designed against it |
| A screen: its content, its states, what a touch does | That screen in `SCREENS.md` | Its configuration and its template in `design.html` |
| A new screen | The list at the top of `SCREENS.md`, the flow it joins | A new entry in `design.html`'s configuration first (flow, presentation, touch, notes), then its template; the screens that lead to it |
| A piece that appears on several screens | `COMPONENTS.md`: what it is made of and where it is used | Its definition in `design.html`; every screen follows |
| A colour, a type style, the look | `PALETTE.md`; `REQUIREMENTS.md` › Conventions for whether the palette is shared or per platform | `PALETTE.md`, then `kit.py palette` |
| A finding or a complaint about quality | `REVIEW.md`: what was found, waived, not checked | Wherever the finding lives |

2. **Say where things stand** in two lines and name the change. Trust the files over what you remember; if a file
   and the README disagree, the files win and you say so. A file the README calls agreed and that is not in the
   folder: say it, rebuild it from the other documents without asking again, mark it `assumed (awaiting your yes)`, and stop for that yes before the next stage: going
   on would build on something nobody has seen.
3. **Ask nothing a document settles.** Where the code or the date says something may have moved (a project with
   code: run `project_facts.py` again and compare), ask it as a delta: «la última vez el mínimo era iOS 27; ¿sigue
   siendo así?». If nothing changed, say so and go on.
4. **Before touching anything**, `kit.py install docs/design` and `check_design.py <project>`: what it reports now was there before you.
   Then **make the change in the one place it lives**, and nowhere else by hand. A requirement that changes reopens the
   screens designed against it: say which, and mark them reopened in `README.md` until they are redrawn.
5. **Regenerate and review what it touches**: `kit.py palette` after `PALETTE.md`; `check_design.py <project>
   --write-notes`; the review on the screens the change reaches, not on the whole design (a design made with an older version of this
   skill is the exception, below).
6. **Record it**: a row in `PRODUCT.md` › Decisions (why, what was rejected, where it came from) when something was
   decided; a line in the changelog; `README.md`'s date, its «changed since last time» and the states; an entry in
   `REVIEW.md`.

**A design made with an older version of the skill** (the stamp in its documents says which, but the kit also changes between two designs with the same number:
run `kit.py install` before any change and say so if files changed): install, then
`check_design.py` and `capture.mjs --audit` before touching anything, and list what is new. Findings the old version
missed are corrected in this order: components, screens and states per platform, what the system draws, backgrounds
(`data-behind`), and the rest. Here the review covers the whole design. What the person approved (palette, focal piece,
structure) stays. **Read the decisions, «Later» and the pending notes again:** whatever was put off or left out because the
skill did not cover it (a platform, a component) and now does is part of this update, and a platform the person asked for is
designed, not left as a note; change the stamps and record the version in `REVIEW.md`.

A request for one change is a point change: make that change and leave the rest alone.

- **A request that changes something agreed** («que se pueda deshacer» against a requirement that says one tap is
  final) is the person deciding, not a conflict to ask about: amend the requirement where it is, with the date, add
  a new one only if it is a new capability, and record the decision that supersedes the old one.
- **What you assume to make the change** (the form the undo takes) is a decision whose origin is «the person asked
  for it; the form is assumed», announced in the reply. It becomes an open question only when someone else must
  answer it and it blocks something.
- **States**: a screen changed on an assumption is `assumed (awaiting your yes)` in `README.md`; it returns to
  `agreed` on the person's yes.
- **A finding that predates the change** (the checker reports it before you touch anything): regenerate it if it is
  a generated file out of date (`kit.py palette`, `--write-notes`) and say so; anything else is reported in the
  reply and in `REVIEW.md` as found, not fixed, unless the person asks, and counts in the status line (`REVIEW: OPEN n`).
- **Versions and dates**: each document changed gets its «Last updated»; `PRODUCT.md` gets a new document version
  and a changelog line. Today's date comes from the environment; where it does not say, from the system's clock.
- **The reply** has no stage to close: the status line; where things stood; what changed and in which file; what
  you assumed; what was not checked; and what, if anything, now waits for the person.

## After the build

When screens exist natively, run [review-existing.md](review-existing.md) › Checking a built app, record the
differences in `REVIEW.md`, correct the page to what the system draws, and propose a Learning in `PRODUCT.md` for
anything that would change a future design.
