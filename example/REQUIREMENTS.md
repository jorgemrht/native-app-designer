# SimDrop: requirements

<!-- native-app-designer 1.0.0 · layout 1 -->

**Last updated:** 2026-12-18

Everything the designer needs from the person before designing, and the design is made from it. A statement that is
not the person's own word is marked *assumed*, *inferred from <file>* or *open*. A section still being settled keeps
the marker `<!-- open -->`.

## Technical requirements

Where the product runs. Each cell is the person's word, *inferred from <file>* or *assumed*; «no» in the first row for
a platform that is not in the first version. Keep these row labels: the checks read them. The design is made for iOS,
iPadOS and macOS 27 or later and for Android 13 (API 33) or later, never for an older system.

| | iPhone | iPad | Mac | Android |
|---|---|---|---|---|
| In the first version | yes | no | no (SimDrop for Mac is a separate app) | no |
| Minimum OS | iOS 27 | — | — | — |
| Built with | SwiftUI (assumed) | — | — | — |
| Devices and window sizes | iPhone 17e to iPhone 18 Pro Max, iPhone Duo closed and open | — | — | — |
| Kind of app | Utility: one window, sheets and a full-screen cover | — | — | — |
| Input | Touch; the session forwards touches to the Simulator | — | — | — |
| Distribution | App Store (assumed) | — | — | — |

- **Capabilities and permissions:** camera, to read the Mac's QR (without it: Paste Link); local network, to reach
  the Mac (without it: nothing connects, the app says so and opens Settings).
- **System integrations:** Files (import a `.cer` / `.pem`), the pasteboard through `PasteButton`, Keychain.
- **What the minimum OS rules out:** nothing; iOS 27 is the current version.
- **What this session can verify:** static checks (`tokens.py`, `check_design.py`) and the page's audit in a browser.

## Conventions

- **A project exists:** no: from scratch.
- **Palette:** one for every platform (only iPhone in v1) — decided by the designer, assumed.
- **Colour and token names to keep:** none: the designer names them.
- **Components or a design system to reuse:** none.
- **What must not change:** the session has no toolbar beyond the top way out.

## Scope

**The one job:** see and touch a Mac's Simulator on the iPhone.
**The main flow:** open SimDrop → Scan QR (or Paste Link) → the session opens full screen → touch the app → close.

**First version**

| # | It must | For which need | Met when |
|---|---|---|---|
| 1 | Connect by scanning the Mac's QR | Developer | The session opens from the camera without typing |
| 2 | Connect by pasting a link | Tester | A copied link connects in one tap |
| 3 | Install and verify the Mac's certificate | Both | The full SHA-256 fingerprint is shown and pinned |
| 4 | Show the Simulator full screen with direct touch | Both | No bar covers the app; touches reach the Mac |

**Later:** iPad, several Simulators at once, recording.
**Out of scope, and why:** hardware buttons and a keyboard bar in the session: they covered the app.
**What the platforms and stores oblige:** a purpose string for the camera and for the local network; no account, so
no account deletion.

## Content and data

- **The things the product holds:** certificates (installed, replaced when the Mac regenerates one, removed by the
  person) and recent accesses (expire when the Mac revokes them).
- **Real content, at its extremes:** a long hostname (`Jorges-MacBook-Pro-M5-Max.local`), a 95-character fingerprint,
  no certificate at all, three Macs.
- **Where the data comes from:** on the device and the person's Mac; no backend.
- **Without a connection:** the session shows the error and Retry; certificates stay available.
- **Languages:** Spanish (base) and English; none right to left.

## Constraints

- **Accounts:** none.
- **Payments:** none.
- **Accessibility target:** WCAG 2.2 AA contrast; Dynamic Type to AX5 outside the session; VoiceOver labels on every
  control.
- **Anything else that is fixed:** HTTPS only.

## Judged right when

The person scans the QR and touches the Simulator without help, and agrees the five screens (2026-12).

## Open questions

| # | Question | Recommended answer | Who can answer | What it blocks |
|---|---|---|---|---|
| 1 | Should a tester be able to switch to read-only? | Yes, chosen on the Mac | The person | The session's Control / Read only pill |
