# SimDrop: the product

<!-- native-app-designer 1.0.0 · layout 1 -->

**Document version:** v1
**Last updated:** 2026-12-18

What the product is and who it is for; what was decided and what was learnt. Where it runs, what it must do and what is still open are in
`REQUIREMENTS.md`; the colours in `PALETTE.md`; where the work stands in `README.md`.
A statement that is not the person's own word is marked *assumed*, *inferred from <file>* or *open*.
A section still being settled keeps the marker `<!-- open -->`.

## Product

**Asked for:** an iPhone app to see and touch, full screen, a Simulator running on the developer's Mac, with no
browser chrome (2026-11, the person's words: «ver y tocar el Simulator del Mac en el iPhone, sin barras de navegador»).
**One line:** iOS developers and testers who want to try the app they are building on a real phone in their hand.
**Problem:** today they test on the Mac's Simulator with a mouse, or through a web viewer whose toolbars cover the app.
**Why they would use it instead of what they use today:** direct touch, the whole screen for the app under test, and a
connection that trusts only their own Mac.
**Success looks like:** a developer scans the QR their Mac shows and is touching the Simulator in under ten seconds.

## People

| Who | Their situation when they use it | What they need first |
|---|---|---|
| iOS developer | At their desk, Mac running Xcode and SimDrop for Mac, iPhone in hand | «Necesito tocar mi app en el iPhone para notar cómo responde de verdad» |
| Tester or designer on the same network | Given a link or a QR by the developer, never set up the Mac | «Necesito ver la build sin instalar nada para opinar sobre ella» |

**Their words:** «sin barras de navegador», «a pantalla completa», «que solo confíe en mi Mac».

## Brand

- **Name:** SimDrop (the person's word).
- **Voice:** short, technical, calm; says exactly what failed and what to do next.

| Attribute | Means | Does not mean | A line that shows it |
|---|---|---|---|
| Precise | Names the Mac, the certificate and the cause | Jargon for its own sake | «Este QR pertenece a MacBook-Pro.local, pero su certificado aún no está instalado» |
| Quiet | The app under test gets the screen | Decoration, mascots | «Solo el Simulator a pantalla completa y la salida mínima arriba» |

- **Existing assets:** the SimDrop for Mac QR screen (`assets/simdrop-mac-qr.png`); no logo or palette handed over.
- **References the person likes, and what is taken from each (the pattern, never the look):** Apple's Camera (how a
  QR is detected and offered as a pill), Screen Sharing (full screen with a minimal way out).
- **The product's words:**

| Term | Means | Do not say |
|---|---|---|
| Access | A link or QR that lets this iPhone view a Simulator | invitation, session token |
| Certificate | The Mac's local authority the app pins in Keychain | key, SSL thing |
| Simulator | The Xcode Simulator running on the Mac | emulator, device |

## Decisions

One row when a decision is taken, never rewritten: a later one supersedes it. «From» is where it came from: the
person said it, read in a named file, assumed, or left to the designer.

| # | Date | Decision | Why | Rejected, and why | From | Status |
|---|---|---|---|---|---|---|
| 1 | 2026-11-20 | `NavigationStack` root, no `TabView` | One core job: connect and view | Tabs for Certificates and Sessions: two places nobody visits daily | left to the designer | active |
| 2 | 2026-11-20 | The session has no bottom toolbar | The app under test owns the screen | Home, Rotate and Screenshot buttons: they covered the app | the person said it | active |
| 3 | 2026-11-21 | HTTPS only, certificate pinned per Mac | Trust only the person's own Mac | Accepting any self-signed certificate: unsafe on shared networks | the person said it | active |

## Learnings

What the person corrected or the built app revealed. Active rows bind every later stage. Retire, never delete.

| Date | Learning | Evidence | Applies to | Status |
|---|---|---|---|---|
| 2026-11-22 | Top bars carry icons only; status goes in the title's subtitle | The person rejected a text pill in the session bar | every iOS top bar | active |

## Changelog

Newest first. One line per version: the document and sections touched, and why.

- v1 (2026-12-18): initial context, written down for the published example.
