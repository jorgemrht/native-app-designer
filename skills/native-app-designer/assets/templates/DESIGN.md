<!-- native-app-designer 1.1.0 · layout 1 -->

# Design System & Architecture Guide

> **For coding agents & engineers:** This file is the root entry point for the product's native app design. All detailed design documents, machine-readable specs, and the interactive visual preview live in [`docs/design/`](docs/design/).

## Source of Truth (`docs/design/`)

Read these files before implementing any screen, component, or theme token. A file that is not there yet belongs to a stage the design has not reached: `docs/design/README.md` says where it stands. Until `design.spec.json` exists there is nothing to build.

1. **[`docs/design/design.spec.json`](docs/design/design.spec.json)** — Machine-readable contract for agents: every screen, its states (`full`, `loading`, `empty`, `error`), action transitions, native SwiftUI / Jetpack Compose structure, component inventory, and semantic tokens. **Start here when generating code.**
2. **[`docs/design/PALETTE.md`](docs/design/PALETTE.md)** & **[`docs/design/kit/tokens.css`](docs/design/kit/tokens.css)** — Brand & semantic color tokens for Light, Dark, and Increased Contrast, verified for contrast, plus typography, shape, spacing, and motion tokens.
3. **[`docs/design/SCREENS.md`](docs/design/SCREENS.md)** — Screen-by-screen specification: presentation style, navigation flow, state transitions, native components, and platform-specific build tips.
4. **[`docs/design/COMPONENTS.md`](docs/design/COMPONENTS.md)** — Reusable product components, existing design-system library components (if adopted), and native platform APIs.
5. **[`docs/design/PRODUCT.md`](docs/design/PRODUCT.md)** & **[`docs/design/REQUIREMENTS.md`](docs/design/REQUIREMENTS.md)** — Product context, audience, target platforms, the app's real minimum OS (the design is drawn for iOS, iPadOS, macOS, tvOS and watchOS 27 and Android 13; it never raises that minimum), and scope decisions.
6. **[`docs/design/design.html`](docs/design/design.html)** — Interactive native preview (open in any browser): 3-column Focus Studio, User Journey & State Matrix flows, searchable Components catalog, Palette exporter, and Accessibility/Touch-Target Inspector.

## Implementation Rules

- **Native APIs first:** Build every screen with the native structures of its own platform, SwiftUI on Apple's and Jetpack Compose on Android, named in `design.spec.json` and `SCREENS.md`. Never translate HTML/CSS pixel layouts literally; where the platform draws a control differently, the platform is right.
- **No cross-platform leakage:** Never apply Apple Liquid Glass or iOS navigation chrome on Android, and never apply Material 3 tonal containers or FABs on iOS.
- **All states are required:** Implement every state listed per screen (`full`, `loading`, `empty`, `error`, `validation`) and every action transition documented in `design.spec.json`.
- **Keep docs in sync:** After updating `docs/design/PALETTE.md` or `docs/design/design.html`, regenerate tokens and agent specs with `kit.py palette` and `check_design.py <project> --write-notes`.
