# [Product name]: the design

<!-- native-app-designer 1.1.0 · layout 1 -->

**As of:** YYYY-MM-DD
**Next:** [the one thing that comes next, and what it waits for]
**Changed since last time:** [what the last session added or changed, or «nothing yet»]

To go on with this design or change it in a new conversation, say what you want («sigue con el diseño», «añade una
pantalla de…», «cambia el color principal»): the designer reads this folder first and does not ask again what it
settles.

## Where each thing stands

| File | What it answers | State | Since |
|---|---|---|---|
| `PRODUCT.md` | What was asked for, what the product is and for whom; the decisions and what was learnt | not started | |
| `REQUIREMENTS.md` | Where it runs, the conventions to respect, what the first version must do, what bounds it | not started | |
| `SCREENS.md` | The screens by flow and, for each, its native structure, its native components, what each touch does, tips for building it. Generated from `design.html` | not started | |
| `PALETTE.md` | The colours, under the product's own names, and the few other tokens, with their rules | not started | |
| `COMPONENTS.md` | The reusable pieces: each of the product's components, what it is made of natively, where it is used. Generated from `design.html` | not started | |
| `design.spec.json` | Machine-readable contract for coding agents: screens, states, transitions, components and tokens. Generated from `design.html` | not started | |
| `options.html` | What the person chose from: the designs by the palettes on the main screens | not started | |
| `design.html` | The design itself: Screens (Focus & Gallery), Flow, Components and Palette | not started | |
| `REVIEW.md` | What the reviews found, what was waived and why, what could not be checked | not started | |

States: not started · in progress · waiting for you · assumed (awaiting your yes) · agreed (with its date) ·
reopened · skipped (with why).
`kit/` holds what `design.html` loads and is never edited; `handoff/` holds the generated Swift and Compose themes.

## To see the design

Open `design.html` in a browser. Its views are **Screens** (Focus Studio & Gallery), **Flow**, **Components** and
**Palette**; its controls change the platform, the device, light and dark, the state of a screen, the text size and
the language.

## If you build the app

Read `design.spec.json` (machine-readable contract), `REQUIREMENTS.md` (where it runs), `PALETTE.md` (the colours), `COMPONENTS.md` (build each piece once) and
`SCREENS.md` (each screen: its native structure, its components, what each touch does, the tips). `design.html` is a
visual guide: build with the native components each screen names and never copy a measure or a shape from the
drawing; where the system draws something differently, the system is right. What `REQUIREMENTS.md` leaves open is
asked, never invented, and each difference found once it is built goes in `REVIEW.md`.
