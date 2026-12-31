# Native App Designer Agent Skill

![Native App Designer](assets/banner.jpg)

![Version 1.1.0](https://img.shields.io/badge/version-1.1.0-blue)
![Apple 27+](https://img.shields.io/badge/iOS%20%7C%20iPadOS%20%7C%20macOS%20%7C%20tvOS%20%7C%20watchOS-27%2B-lightgrey)
![Android 13+](https://img.shields.io/badge/Android-13%2B%20(M3%20Expressive)-green)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

Your own senior product designer for native apps on **iPhone, iPad, Mac, Apple TV, Apple Watch and Android**, built for people who are not designers and do not use Figma, using any AI coding tool that supports the [Agent Skills open format](https://agentskills.io/home).

You describe what you want to build in plain words. The skill asks what a studio's designer would ask, writes requirements down before any pixel, picks each platform's own structure, builds the design system once (palette, typography, reusable components), designs every screen and state using **native components only**, reviews its own work, and leaves **one interactive HTML visual guide** plus **concise Markdown** so anyone can build the app — or update the design weeks later without starting from zero.

It designs strictly for **iOS, iPadOS, macOS, tvOS and watchOS 27 or later** (SwiftUI, Liquid Glass, Xcode 27+) and **Android 13 / API 33 or later** (Material 3 Expressive in Jetpack Compose), and for nothing older.

## Apps

Apps designed with this skill.

### <img src="assets/apps/filubasel-icon.svg" width="40" alt=""> Filubasel

A VPN app for iPhone, iPad, Mac and Apple TV. **[Open the design](https://jorgemrht.github.io/native-app-designer/example/filubasel/design.html)**, or clone the repository and open [`example/filubasel/design.html`](example/filubasel/design.html) in any browser.

<p>
  <img src="assets/apps/filubasel-profiles.png" width="260" alt="Filubasel on iPhone: the main profile, disconnected, with the Connect button and two more profiles below">
  <img src="assets/apps/filubasel-connected.png" width="260" alt="Filubasel on iPhone: a connected profile, protected, with its on-demand networks">
</p>

## My other skills

They work on their own or together, and each one covers a different part of the same app:

| | Skill | What it does |
|---|---|---|
| <img src="assets/skills/apple-development.png" width="44" alt=""> | **[Apple Development](https://github.com/jorgemrht/jorgemrht-skills)** | Builds it: SwiftUI, concurrency, testing, accessibility, performance and App Store review |
| <img src="assets/skills/vapor-skills.png" width="44" alt=""> | **[Vapor Skills](https://github.com/jorgemrht/vapor-skills)** | Gives it a backend in Swift, with Vapor, PostgreSQL and an API contract |
| <img src="assets/skills/xcode-localizer.png" width="44" alt=""> | **[Xcode Localizer](https://github.com/jorgemrht/xcode-localizer)** | Translates it: String Catalogs in every language, a typed Swift API and a report of each change |
| <img src="assets/skills/macos-sparkle-updates.png" width="44" alt=""> | **[macOS Sparkle Updates](https://github.com/jorgemrht/macos-sparkle-updates)** | Updates it on the Mac: signed and notarized Sparkle 2 updates, outside the Mac App Store |

## Install

### Option A: skills.sh (recommended)

One command installs it for every tool you use. This one covers Claude Code, Codex, Cursor, Antigravity and Grok Build:

```bash
npx skills add jorgemrht/native-app-designer --skill native-app-designer -a claude-code codex cursor antigravity grok
```

In a project, Grok Build in the terminal loads the skill once you trust the folder, which it asks when you open it.

Leave out `-a` and the installer asks which agents to install for. Add `-g` to install it for your user instead of the current project, and run `npx skills update` to update.

### Option B: as a plugin

Pick one way per agent: installing both ways gives you the skill twice.

<details>
<summary><strong>Claude Code</strong></summary>

```text
/plugin marketplace add jorgemrht/native-app-designer
/plugin install native-app-designer@native-app-designer
```

</details>

<details>
<summary><strong>Codex</strong></summary>

```bash
codex plugin marketplace add jorgemrht/native-app-designer
codex plugin add native-app-designer@native-app-designer
```

</details>

<details>
<summary><strong>Antigravity</strong></summary>

```bash
agy plugin install https://github.com/jorgemrht/native-app-designer
```

The plugin also appears in the Antigravity app, under **Plugins > Installed**.

</details>

<details>
<summary><strong>Grok Build in the terminal</strong></summary>

```bash
grok plugin install jorgemrht/native-app-designer --trust
```

Without `--trust`, Grok shows what it would install and stops.

</details>

<details>
<summary><strong>Cursor, now the Grok Build app</strong></summary>

Sign in, open **Customize**, choose **From GitHub Repository**, paste `https://github.com/jorgemrht/native-app-designer` and install **native-app-designer**.

To load it from a clone instead, put the clone itself in the plugins folder, because a symlink to another place is skipped. Then run **Developer: Reload Window**:

```bash
git clone https://github.com/jorgemrht/native-app-designer.git ~/.cursor/plugins/local/native-app-designer
```

</details>

**Requirements:** Python 3.9+ (standard library only) for the bundled scripts, and any modern browser to view `design.html`. Drawing the screens and running the visual audit (`capture.mjs`) needs Node 22 and a Chrome or Chromium; without them, a browser the agent can drive.

## Ask for What You Need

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
4. **System before screens.** Calibrates surface mode (`Operate` / `Read` / `Experience`), domain preset, palette (shared or per-platform, under your colour names with measured WCAG 2.2 AA contrast), SF Symbols 7 ↔ Material Symbols mapping, typography, and reusable components defined once. A new product or a redesign starts from a choice: at least three designs by three palettes, each with its app icon.
5. **Screens, one flow at a time.** Every state (`full`, `empty`, `loading`, `error`) composed with the HTML kit (`data-native` or your own `data-library`) and annotated with build tips for each platform.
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
                         · Palette (click-to-copy swatches, contrast tables, Color.swift & Color.kt
                           downloads)
                         · Platform-aware Inspector (Common: language/RTL, WCAG colour-blindness preview, virtual
                           keyboard, safe areas, screen-reader VoiceOver/TalkBack order, touch targets, +40% stress
                           test · iOS: Dynamic Type, Bold Text, Button Shapes, Reduce Transparency, On/Off Labels ·
                           Android: Font Scale, Display Size, Bold Text, Dynamic Color Material You, foldables)
  design.spec.json       Generated machine-readable contract for coding agents: every screen, states,
                         action transitions, native/library/product components, tokens, and platform build tips.
  options.html           What you choose from before the rest is drawn: three designs or more by three palettes, on the main screens.
  options.css            Those designs' own styles.
  icon/                  The app icon as SVG and what each of your platforms is built from.
  structure.html         Only when you ask about structure: where each platform puts things, in grey blocks.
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

## Not For

App implementation code; websites; React Native or Flutter; visionOS; App Store screenshots; systems older than Apple 27 or Android 13.

## Repository Structure

```text
skills/native-app-designer/
├── SKILL.md          # Rules, stages and which sections each task opens
├── references/       # What the agent reads, by section, when a task needs it
├── scripts/          # Checks, screen captures, icon and colour files
├── assets/           # The HTML kit, the document templates and the platforms' data
├── evals/            # Test cases
└── agents/openai.yaml   # Display metadata for Codex
example/filubasel/    # A finished design
tools/                # Checks for whoever changes the skill
```

The plugin manifests are in `.claude-plugin/`, which Grok Build in the terminal reads too, `.codex-plugin/` and `.agents/plugins/` for Codex, `.antigravity-plugin/`, and `.cursor-plugin/` for Cursor and the Grok Build app.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first, and follow the [Code of Conduct](CODE_OF_CONDUCT.md). Changes between versions are listed in [CHANGELOG.md](CHANGELOG.md).

## About the Author

Created by [Jorgemrht](https://github.com/jorgemrht).

## License

MIT License. See [LICENSE](LICENSE) for details.
