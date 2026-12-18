# Native App Designer Agent Skill

![Native App Designer](assets/banner.jpg)

![Version 1.0.0](https://img.shields.io/badge/version-1.0.0-blue)
![Apple 27+](https://img.shields.io/badge/iOS%20%7C%20iPadOS%20%7C%20macOS-27%2B-lightgrey)
![Android 13+](https://img.shields.io/badge/Android-13%2B%20(M3%20Expressive)-green)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

Your own senior product designer for native apps on **iPhone, iPad, Mac and Android**, built for people who are not designers and do not use Figma, using any AI coding tool that supports the [Agent Skills open format](https://agentskills.io/home).

You describe what you want to build in plain words. The skill asks what a studio's designer would ask, writes requirements down before any pixel, picks each platform's own structure, builds the design system once (palette, typography, reusable components), designs every screen and state using **native components only**, reviews its own work, and leaves **one interactive HTML visual guide** plus **concise Markdown** so anyone can build the app — or update the design weeks later without starting from zero.

It designs strictly for **iOS, iPadOS and macOS 27 or later** (SwiftUI, Liquid Glass, Xcode 27+) and **Android 13 / API 33 or later** (Material 3 Expressive in Jetpack Compose), and for nothing older.

## How to Use This Skill

### Option A: Using skills.sh (recommended)

```bash
npx skills add jorgemrht/native-app-designer --skill native-app-designer -g
```

Leave out `-g` to install only in the current project. Run `npx skills update` to update.

### Option B: Claude Code Plugin

```text
/plugin marketplace add jorgemrht/native-app-designer
/plugin install native-app-designer@native-app-designer
```

### Option C: Codex

```bash
npx skills add jorgemrht/native-app-designer --skill native-app-designer -a codex -g
```

Or add the marketplace:

```bash
codex plugin marketplace add jorgemrht/native-app-designer
codex plugin add native-app-designer@native-app-designer
```

Then invoke `$native-app-designer` followed by your request.

### Option D: Cursor & Gemini CLI

- **Cursor:** clone the repo and symlink it into `~/.cursor/plugins/local/native-app-designer`, then reload the window.
- **Gemini CLI:** `gemini skills install https://github.com/jorgemrht/native-app-designer.git --path skills`

**Requirements:** Python 3.9+ (standard library only) for the bundled scripts, and any modern browser to view `design.html`. Running the page's visual audit (`pd.audit()`) requires a browser the agent can drive.

## Start Here

| You have | Say something like |
|---|---|
| An idea | «Quiero hacer una app para apuntar los gastos del día.» |
| A project with code | «Diseña la pantalla de ajustes de esta app.» · «Diseña la app de Mac de este proyecto.» |
| An iPhone app to adapt | «¿Cómo quedaría en Android?» |
| A design to critique | «Revisa este diseño antes de enseñarlo.» |
| An existing design folder | «Añade una pantalla de…» · «Cambia el color principal.» · «Que se pueda deshacer.» |
| No time for questions | Add «decide tú todo»: it assumes aloud and lists every assumption for you to correct. |

## How It Works

1. **Reads before asking.** In a repo with code, `project_facts.py` inspects minimum OS, frameworks, devices, capabilities, languages, existing colour names and optional external component libraries (`--library <path>`) so nothing the code answers is asked.
2. **Requirements before pixels.** Interviews in focused rounds, questions premises, and captures what the product does, who it is for, where it runs and what the stores require before any screen is drawn.
3. **Platform-native structure.** Every screen is defined in configuration first (flow, presentation, touches, states, native structure per platform — including iPhone Duo and Android foldable postures — never transplanting iPhone idioms to Mac or Android).
4. **System before screens.** Calibrates surface mode (`Operate` / `Read` / `Experience`), domain preset, palette (shared or per-platform, under your colour names with measured WCAG 2.2 AA contrast), SF Symbols 7 ↔ Material Symbols mapping, typography, and reusable components defined once.
5. **Screens, one flow at a time.** Every state (`full`, `empty`, `loading`, `error`) composed with the HTML kit (`data-native` or your own `data-library`) and annotated with build tips from official platform docs.
6. **Review, always.** Static folder/graph/token checks (`check_design.py`), browser layout/contrast/target audit (`pd.audit()`), Hard Floor & Reflex Gates anti-slop checks, and design critique. Every reply showing a design opens with `REVIEW: PASS`, `REVIEW: OPEN n`, or `REVIEW: NOT RUN`.

## What It Leaves in Your Project

A project-root `DESIGN.md` (the standard entry point for coding agents) pointing to `docs/design/` (unless you specify another folder — commit all of it):

```text
DESIGN.md                Project-root agent entry point pointing to docs/design/ and implementation rules.
docs/design/
  design.html            Interactive native design studio:
                         · Screens (3-column Focus Studio with screen rail, live interactive device & Screen Spec
                           panel with acceptance rules, side-by-side iOS vs Android Compare mode, plus Gallery)
                         · Flow (State Readiness bar, User Journey with live previews & clickable error/validation
                           branches, State Matrix, and Compact Map)
                         · Components (atomic Atom/Molecule/Organism catalog with live variant previews, nested
                           composition links, and collapsible SwiftUI/Compose platform mapping)
                         · Palette (click-to-copy swatches, WCAG/HIG contrast tables, official Color.swift & Color.kt
                           downloads)
                         · Platform-aware Inspector (Common: language/RTL, WCAG colorblindness simulator, virtual
                           keyboard, safe areas, screen-reader VoiceOver/TalkBack order, touch targets, +40% stress
                           test · iOS: Dynamic Type, Bold Text, Button Shapes, Reduce Transparency, On/Off Labels ·
                           Android: Font Scale, Display Size, Bold Text, Dynamic Color Material You, foldables)
  design.spec.json       Generated machine-readable contract for coding agents: every screen, states,
                         action transitions, native/library/product components, tokens, and platform build tips.
  README.md              Resume point: as of when, what is next, state of each file, what changed last time.
  PRODUCT.md             Product context, people, decisions (with what was rejected and why), learnings.
  REQUIREMENTS.md        Technical requirements, conventions, scope, content/data, constraints, open questions.
  PALETTE.md             Colours under your own names (light & dark) and other tokens, with contrast checks.
  COMPONENTS.md          Generated from design.html: each reusable piece, native mapping and usage.
  SCREENS.md             Generated from design.html: every screen by flow, native structure, touches, states, tips.
  REVIEW.md              Review log: status line, findings, waivers and what was not checked.
  kit/                   Local assets loaded by design.html (copied in; never edited by hand).
  handoff/               On request: generated Swift asset catalogue and Compose theme from PALETTE.md.
```

## Example

A complete, validated real-world iOS 27 design (**SimDrop**) generated with this skill lives in [`example/`](example/):

- **[Live Interactive Preview](https://jorgemrht.github.io/native-app-designer/example/design.html)** *(or clone the repo and open [`example/design.html`](example/design.html) directly in any browser: Screens Focus & Gallery, Flow, Components + SF Symbols, Palette, and iOS Inspector)*.
- [`example/design.spec.json`](example/design.spec.json) — Machine-readable specification for coding agents.
- [`example/README.md`](example/README.md), [`PRODUCT.md`](example/PRODUCT.md), [`REQUIREMENTS.md`](example/REQUIREMENTS.md), [`PALETTE.md`](example/PALETTE.md), [`SCREENS.md`](example/SCREENS.md), [`COMPONENTS.md`](example/COMPONENTS.md), and [`REVIEW.md`](example/REVIEW.md) — The full Markdown design package (`check_design.py` passes with 0 findings).
- `example/kit/` & `example/assets/` — Self-contained local kit and screen assets.

## Not For

App implementation code; websites; React Native or Flutter; watchOS, tvOS or visionOS; App Store screenshots; systems older than Apple 27 or Android 13.

## License

MIT License. See [LICENSE](LICENSE) for details.
