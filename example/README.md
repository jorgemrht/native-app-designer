# SimDrop: the design

<!-- native-app-designer 1.0.0 · layout 1 -->

**As of:** 2026-12-18
**Next:** the person's yes on the five screens, then the Swift theme for the hand-off.
**Changed since last time:** the product context, requirements, palette and review written down for the published example.

To go on with this design or change it in a new conversation, say what you want («sigue con el diseño», «añade una
pantalla de…», «cambia el color principal»): the designer reads this folder first and does not ask again what it
settles.

## Where each thing stands

| File | What it answers | State | Since |
|---|---|---|---|
| `PRODUCT.md` | What was asked for, what the product is and for whom; the decisions and what was learnt | agreed | 2026-11-22 |
| `REQUIREMENTS.md` | Where it runs, the conventions to respect, what the first version must do, what bounds it | assumed (awaiting your yes) | 2026-12-18 |
| `SCREENS.md` | The screens by flow and, for each, its native structure, its native components, what each touch does, tips for building it. Generated from `design.html` | agreed | 2026-12-18 |
| `PALETTE.md` | The colours, under the product's own names, and the few other tokens, with their rules | agreed | 2026-12-18 |
| `COMPONENTS.md` | The reusable pieces: each of the product's components, what it is made of natively, where it is used. Generated from `design.html` | agreed | 2026-12-18 |
| `design.html` | The design itself: the system and every screen, each with its notes beneath it | agreed | 2026-12-18 |
| `REVIEW.md` | What the reviews found, what was waived and why, what could not be checked | in progress | 2026-12-18 |

States: not started · in progress · waiting for you · assumed (awaiting your yes) · agreed (with its date) ·
reopened · skipped (with why).
`kit/` holds what `design.html` loads and is never edited; `handoff/` holds the generated Swift and Compose themes.

## To see the design

Open `design.html` in a browser. Its views are Screens, Flow, Components and Palette; its controls change the
platform, the device, light and dark, the state of a screen, the text size and the language.

## If you build the app

Read `REQUIREMENTS.md` (where it runs), `PALETTE.md` (the colours), `COMPONENTS.md` (build each piece once) and
`SCREENS.md` (each screen: its native structure, its components, what each touch does, the tips). `design.html` is a
visual guide: build with the native components each screen names and never copy a measure or a shape from the
drawing; where the system draws something differently, the system is right. What `REQUIREMENTS.md` leaves open is
asked, never invented, and each difference found once it is built goes in `REVIEW.md`.
