# The choice: three designs by three palettes

Everything needed to make the page the person chooses from. Besides it read only «What attractive means» and «The product's own
idea» in [design-judgement.md](design-judgement.md), [app-icon.md](app-icon.md) and the platform's structure you will draw.

## Contents

- Three designs by three palettes, never the default look
- Options that are really different
- The page of options: `options.html`

## Three designs by three palettes, never the default look

A white and grey screen with the system's blue, or one purple-to-blue accent on neutrals, is what any generator makes:
professional people read it as generic. It is where a palette starts, never what is offered. At the system stage, for a new
product or a redesign:

1. **Choose the two or three screens that decide the product**: the one it opens on, the one where its job is done and, if it
   has another character, one more. Nothing else is drawn yet.
2. `python3 <skill>/scripts/kit.py options docs/design` writes `options.html`. Draw **at least three designs** on it, each one once
   per screen and only with colour variables, with **different structures** (below).
3. Write **at least three palettes** as values under the names `PALETTE.md` will use. Every palette dresses every design: three
   drawings give nine pictures, and the person can take the structure of one and the colours of another.
4. Each palette has a name from the product's world and one sentence of reason, and changes what is seen, not only the
   buttons: the **ground** (tinted, not plain white in light), the **surfaces**, a **focal surface** in a deep or saturated
   colour that carries 30 to 60 % of the main screen (*Committed* or *Drenched*), the accent, and the state colours in that
   surface. *Restrained* is offered only for dense tools, and as one of the three.
5. The palettes differ in temperature and posture, not only in hue. Elegant comes from few, deliberate colours with depth
   (an ink darker than grey, neutrals tinted toward the anchor hue, one bright signal used little), not from more
   colours or louder ones. Light is judged as hard as dark: a palette that only works in dark is redone.
6. `node <skill>/scripts/capture.mjs docs/design <out> --options` draws the board in light and dark and measures every combination. Look
   at each picture, the icon too: a signal colour can vanish on a ground that another palette did not have. Fix or replace what fails or looks weak. A palette that spoils one design is adjusted, not excused.
7. **Show it**: the board as a picture in the conversation and the page to open, with your recommendation and its reason in two
   lines. Ask one thing: which design and which palette. «B con la 3» is a complete answer, and so is a mix.
8. Record the choice as a decision, with what they said of the rest. The chosen drawings go on to `design.html`, the chosen
   palette to `PALETTE.md`, and everything else is drawn from them.

When the person has already agreed how the screens are laid out (not only which screens there are), the designs are one and the palettes three or more; when the palette is given, the other
way round. A change inside an approved design is not a new round. When the person left the choice to you, make the page all the same,
choose, and say so first.

**Each combination is analysed before anyone sees it.** For each one shown, and again for the one chosen:

- **Theme**: each colour has its reason in the product's world; the direction would not fit an unrelated app.
- **Contrast, measured** on every text, symbol and control over the surface it really sits on, translucent layers
  composited, in light, dark and Increase Contrast, against the minimums below (`tokens.py check`, `contrast.py`).
  One failure and the direction is fixed before it is shown.
- **Accessibility**: states carry a word or a symbol; the picture still reads in grayscale and with red-green and
  blue-yellow colour blindness; large text holds.
- **Harmony, by looking**: screenshot it and read it critically (does the signal stand out, is anything muddy, washed
  out or competing, is light as strong as dark). What would not survive that reading is redone, not explained.

Say with the pictures what was measured (the tightest ratio of each direction) and what was not checked.

**Show the icon with the design.** Each design comes with its own app icon ([app-icon.md](app-icon.md)), dressed by every palette, so the
person sees the whole product: screens and icon. Inside the app the icons are SF Symbols on Apple and Material Symbols
on Android; an idea the library lacks (the product's own mark) is a custom SF Symbol made from Apple's template.

On Apple platforms the chosen direction keeps the **role names** and gives them its own values: that is the person's decision the next section asks for. Bars, sidebars and sheets stay the system's.

## Options that are really different

Always show **three or more**, as finished pictures of the two or three main screens, light and dark, with the product's real
words, and each in at least three palettes. Three colours
of one layout are one option.

- **A, the familiar one, done very well.** The structure the category expects. For whoever wants no risk.
- **B, the one you would choose**, with the idea carrying the screen.
- **C, the one that goes further**: the idea takes over the screen, or something usual disappears.

They differ in at least two of these: what leads (a state, an object, a list, a picture, a figure), how much of the
screen it takes, how the rest is reached (scroll, sheet, page, tap), and density. Write under each one in plain words what
it wins, what it costs and for whom. Recommend one and say why. Each is measured and criticised before being shown: an
option put there to lose wastes the person's time.

When the person picks one, **everything else follows it**: every screen, state, platform and widget is redrawn with that
decision. Their reaction to the ones they rejected is a finding as well; write it in `PRODUCT.md` › Decisions in their own
words. If one part still jars, prepare options for that part alone, inside the chosen design, never a new round of everything.

## The page of options: `options.html`

`kit.py options` writes it before `design.html` exists. It draws every design in every palette by itself; you write:

- **`options` in `#pd-config`**: the designs (`id`, `name`, `idea`, `wins`, `costs`, `for`), the palettes (`id`, `name`, `why`,
  `show`, `colors.light` and `colors.dark`) and what you recommend. A colour `ground` becomes `--color-ground`; use the role
  names of `PALETTE.md` (background, label, accent and its label…) and add the few the designs need, such as the focal
  surface and the text on it. Every palette defines the same names, in light and in dark.
- **One `<template data-design="a" data-screen="home" data-platform="ios">`** per design and screen. `data-behind` takes the
  screen of the same design. The status bar's colour over a dark surface is `--pd-status-ink`.
- **One `<template data-icon-for="a">`** per design: a square SVG whose fills are the palette's variables, so it is seen in
  all of them. It becomes `icon/app-icon.svg`, with final colours and layers, once the person has chosen; no file before.
- **`options.css`**, beside the page, for what is the designs' own.

`capture.mjs --options` draws the board and the screens of every combination, and names what fails with its palettes.
