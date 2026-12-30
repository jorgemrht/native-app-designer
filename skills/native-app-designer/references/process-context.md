# The product's context

Three short files in the project's `docs/design/` folder (or another folder the user names), plus a concise
`DESIGN.md` entry point at the project root, are written first, read at the start of every conversation and built on
by every later stage: `README.md` (where the work stands and what each file is), `PRODUCT.md` (what the product is,
who it is for, what is decided and what was learnt) and `REQUIREMENTS.md` (where it runs, what the first version must
do, what bounds it). None holds a visual decision: the look is `PALETTE.md`'s. Someone who asks a company for an app
is asked these things before anyone draws; so is the person here.

## Contents

- The first reply
- Where the person starts
- Reading an existing project
- Writing the context
- The technical requirements
- Asking (decision-tree frontier)
- What a designer needs from the person
- Keeping it current

## The first reply

With nothing written yet it has the same things whatever was asked for, a single screen included:

- one line saying the requirements are written first, in `docs/design/`, and no screen is drawn before them;
- `README.md`, `PRODUCT.md` and `REQUIREMENTS.md` already written (`kit.py docs docs/design`): filled with what the request and the code say (a fact
  from the code names its file), marked open where they do not, no template placeholder left;
- «lo que he entendido»: what is known, what you assumed, what is missing, in a few lines the person can correct;
- at most **three** questions, each asking one thing, with why it matters and a recommended answer. «¿Qué hace y para quién es?» is two. First what
  the product is (asked openly, with two or three examples instead of a recommendation), then the premise, then where it runs; what does not fit
  stays marked open in the documents and is said to be assumed. With no platform named, assume iPhone and Android phone. Never which colours or style they
  like; whether a brand, a palette or a component library exists is a requirement;
- the premise the request carries, questioned first when the product may not need it (a login assumes an account);
- for one screen, or an app moved to another platform, the native structure it would take, in words, as a proposal to confirm. A request that leads away from
  native is answered with its cost first, and the native way to get it (`guide.py need-to-structure away`).

## Where the person starts

Say which of the three it is, in one line with your evidence, before anything else. It bounds how much you may
change.

| Start | Evidence | What you do |
|---|---|---|
| **From scratch** | No app code, no design files | Propose everything: structure, palette, type, components, icon. Discovery is a conversation. |
| **An existing project** | App code, an asset catalogue, a theme, strings, a design system | Read it first (below) and work inside it: keep its names, reuse its components, propose a new one only where nothing there serves. Draft `PRODUCT.md` from what you read, then ask what is wrong and what is missing. |
| **Conventions handed over** | The person gives a colour nomenclature, a palette, or an external component library (e.g. a Swift package or a Compose UI module) | Scan the library first (`project_facts.py <project> --library <path>`), inventory its components and token names, and work under those names. Mark library components with `data-library="<Lib> › <Component>"` (never `data-custom`). Check contrast and native guidance, and say plainly where a convention conflicts with the platform. |

A request for one change to a finished design («cambia el botón de la ficha») is a point change: make that change,
run the review on what it touches, and leave the rest alone.

## Reading an existing project

The code is context you find yourself, never a question you ask. Start with the facts script, which reads the
deployment targets, the frameworks, the device families, the entitlements, the purpose strings, the languages, the
colour names and the structures in the code, each with the first file it was read in. It does not say what
is missing or does nothing (an entitlement with no purpose string, a button with no action): read the main screens for that:

```bash
python3 <skill>/scripts/project_facts.py <project>
```

Then read enough of the code to answer what the script cannot (what each screen is, the words the product uses), and
record the answers with their file paths in `REQUIREMENTS.md` › Technical requirements and Constraints.

| What to find | Apple project | Android project |
|---|---|---|
| Platforms and minimum OS | targets, `IPHONEOS_DEPLOYMENT_TARGET`, `MACOSX_DEPLOYMENT_TARGET`, supported destinations | `minSdk`, `targetSdk`, `compileSdk` in the Gradle files |
| Colours and their names | `*.xcassets/*.colorset`, `Color` and `ShapeStyle` extensions, an accent colour set | `Color.kt`, `Theme.kt`, `colors.xml`, the `ColorScheme` passed to the theme |
| Text styles | `Font` extensions, use of `.font(.body)` against fixed sizes, custom fonts in Info.plist | `Type.kt`, the `Typography` passed to the theme, font resources |
| Components that exist | the design-system folder or module, `View` types reused across screens, `ButtonStyle`s, view modifiers | composables reused across screens, a design-system module |
| The structure in use | the root: `TabView`, `NavigationSplitView`, `NavigationStack`, `WindowGroup`, `Settings`, `MenuBarExtra` | `NavigationSuiteScaffold`, `NavigationBar`, `NavHost` or Navigation 3 routes, the pane scaffolds |
| Screens and flows | one file per screen, navigation destinations, sheets presented | routes, destinations, dialogs and sheets |
| Languages | `Localizable.xcstrings` and its languages, right-to-left ones among them | `res/values-*/strings.xml` |
| The words the product uses | string keys and values, a glossary, the README | the same |
| What the project says about itself | `README`, `CLAUDE.md`, `PALETTE.md`, a glossary, decision records | the same |

What the project already has of its own (a `design/` folder, a `DESIGN.md` at its root, a design-system module, a
palette with its colour names) is read as its conventions and never written over: this skill writes inside
`docs/design/` and adds a root `DESIGN.md` only where the project has none; its `PALETTE.md` takes the project's names.

What you read is a hypothesis, not the person's approval: show it as a draft and ask for corrections. A project with
custom chrome where the platform has its own (a hand-made tab bar, floating panels) is a finding to raise with its
cost, not a convention to continue silently.

## Writing the context

`python3 <skill>/scripts/kit.py docs docs/design` creates `README.md`, `PRODUCT.md` and `REQUIREMENTS.md` from the
templates. Keep the templates' headings and row labels, which the checks read, and write the content in the person's language.

A template copied is a document to fill at once: write what the request and the code already say, each with its
standing, and leave `<!-- open -->` only where something is really unsettled: a section filled in and marked *assumed* does not keep it. A file left as its template is a
defect, and `check_design.py` reports it. In a project with code, write this draft before asking anything: the draft
is what the person corrects, and a table shown only in the reply is lost with the conversation.

**`REQUIREMENTS.md`** is the client's brief as a designer takes it down. In order:

- **Technical requirements**: where the product runs. The next section is about this one.
- **Conventions**: what exists and must be respected: whether a project exists and what was read in it; whether the
  palette is one for every platform or one each (the person decides, with your recommendation); the colour and
  token names to keep; components or a design system to reuse; what must not change.
- **Scope**: the one job the product exists for; the main flow, from opening the app to done; the first version as
  numbered requirements, each traced to a need, with how to tell it is met; what waits; what is out, with the reason;
  and the **platform obligations** the scope triggers, taken from the patterns files (an account means deletion in
  the app; a third-party sign-in on iOS means an equivalent option; digital goods mean the store's purchase system;
  a permission means its purpose and what works without it).
- **Content and data**: the things the product holds and what happens to each over time; real content at its
  extremes (the longest name, the largest amount, none, hundreds); where the data comes from; what works without a
  connection; the languages, and whether one is right to left.
- **Constraints**: accounts, payments, the accessibility target, anything else that is fixed.
- **Judged right when**: who says the design is right, and what would show it.
- **Open questions**: each with your recommended answer, who can answer it and what it blocks.

**`PRODUCT.md`**, in order: **Product** (what the person asked for, briefly and in their words with its date; one line
with no solution in it; the problem; why people would use it instead of what they use today; what success looks
like); **People** (one to three kinds, each with their situation and what they need, as needs: «Necesito… para…»);
**Direction** (the seven answers of [design-judgement.md](design-judgement.md) › Understand it; those that need the person's word stay open);
**Brand** (the name, the voice as three to five attributes, existing assets, the references the person likes and
what is taken from each, the product's words with the synonyms to avoid); **Decisions**, **Learnings**,
**Changelog**.

Every statement carries its standing where it is not the person's own word: **assumed** (you chose, they have not
confirmed), **inferred** (from the code or a document, named) or **open**. A section still being settled keeps the
marker `<!-- open -->`; `check_design.py` counts them, so progress is never read from memory. Leave a field empty
rather than inventing it: an invented user, price or quote is a defect.

## The technical requirements

Where the product runs decides what can be designed, so it is settled before any structure, the way the people and
the problem are. A design for «an app» with no operating system, device or kind of app behind it is a guess: macOS
27 in a resizable window, a menu bar extra, and an iPhone app that must still run two versions back are three
different designs of the same idea. It is also the first thing any agent that touches the product needs, and the one
it cannot work out by itself.

**The floors.** This skill designs for iOS, iPadOS, macOS, tvOS and watchOS 27 or later and for Android 13 (API 33) or later, and
for nothing older: the look and the components changed at those versions (Liquid Glass; Material 3 Expressive in
Compose), and its references describe what comes after. A project whose deployment target is lower keeps it, but the
design is made for these versions: write the floor in the Minimum OS cell, say so to the person, and note the
project's own lower target beside it, with one line that people there get the fallbacks of
[availability.md](availability.md), listed for the pieces the design uses. `check_design.py` reports a minimum below the floor.

Fill `REQUIREMENTS.md` › Technical requirements for every platform in the first version. Each cell is the person's own
word, *inferred from <file>* (cite the file `project_facts.py` names) or *assumed* and said aloud. Keep the
template's headings and row labels as they are, whatever language the document is in: the checks read them.

| Row | What it settles | What it changes in the design |
|---|---|---|
| **Minimum OS** | The oldest system the first version runs on | Which components and looks exist. These references describe the latest versions; [availability.md](availability.md) says which version each component first exists in and what to use below it. Anything newer than the minimum needs that fallback, written under «What the minimum OS rules out» and again in the hand-off. A minimum equal to the current version rules out nothing. |
| **Built with** | The SDK, the UI framework and the language: SwiftUI, UIKit or AppKit; Compose or Views | The component names in `data-native` and in the hand-off; whether a SwiftUI-only or Compose-only component is available at all |
| **Devices and window sizes** | Which iPhones and iPads; the Mac window's minimum and default size and whether it resizes; Android's window size classes; a foldable | The devices each page lists and its audit renders; the size classes the structure adapts across |
| **Kind of app** | iPhone and iPad: an app, and which extensions (a widget, a share extension). Mac: one window, several, document-based, a menu bar extra, with or without a Settings window. Android: phone, tablet, foldable, large screen | The structure itself: scenes, windows, menu bar commands |
| **Input** | Touch, pointer and keyboard, Pencil, voice | Target sizes, hover, keyboard shortcuts and focus, context menus |
| **Distribution** | The App Store, TestFlight only, direct with notarisation, Google Play, an enterprise channel | Which store rules bind the scope, the sandbox on the Mac, what must be declared |
| **Capabilities and permissions** | Entitlements, purpose strings, background modes | The permission screens and the states without each permission |
| **System integrations** | Notifications, widgets, share, files, shortcuts, the menu bar, the Dock | Screens and states outside the app's own window |
| **What this session can verify** | Static checks (`tokens.py`, `check_design.py`) and whether you have a browser to drive for the live 4-view audit | What the review can run, and what it lists as not checked from the first day |

Ask only what the code does not say. In a quick rhythm the whole table is one question with every cell filled in as
your recommendation («Mac, macOS 27, SwiftUI, una ventana redimensionable con barra lateral, distribución directa:
¿sí?»), so one «sí» settles it and one word corrects it.

**The gate.** The structure stage does not start while a platform of the first version has an empty or open cell in
Minimum OS, Built with, Devices and window sizes, Kind of app or Distribution; `check_design.py` reports each one.
When a requirement changes later (a lower minimum OS, a new platform, a menu bar extra added), say plainly which
stages it reopens: the structure and every screen were designed against the old one.

## Asking (decision-tree frontier)

Act like a senior product owner and designer interviewing a client: listen first, map the unsettled decisions as a
**decision tree**, and work the **frontier** (only the decisions whose prerequisites are already settled) in short
structured rounds until nothing that affects structure, flows, data or system is left silently guessed.

- **Open by listening.** Invite the person to say everything they have in mind, in any order.
- **Investigate facts yourself first.** Never ask anything the project code, an asset catalogue, or a handed-over
  component library can answer.
- **Then «lo que he entendido»**, three short lists in the reply: what is known (from the person; from the code or
  library, with its file), what you assumed (defaults from the table below), what is missing.
- **Ask the frontier in numbered rounds** (up to three questions per round in quick rhythm, or the full unsettled
  frontier when the person asks for a deep interview), in this order: purpose and people → functional scope, screens,
  navigation flows and data per screen → where it runs and whether a component library and/or palette already exist
  (the two paths); never taste before requirements. Format each question clearly with its recommended answer worded
  so «sí» accepts it:
  - **Q1 — <title>:** <single concrete question + why it matters>
    - **Recomendación:** <recommended answer accepted with «sí»>
- **Offer the way out** in every question: «aún no lo sé» records it in Open questions, with what it blocks, and
  moves on.
- **Announce what you decide**: «Me lo dejaste a mí: elijo X. Dime si prefieres otra cosa.» Then record it as
  assumed.
- **Recompute the frontier each round**: settled answers unlock downstream questions; raise conflicts immediately
  rather than settling them silently.
- **Route what only someone else knows** (a backend contract, a brand owner's assets, a legal text) to Open
  questions, with who answers.
- **Read the requirements back before the structure**: five or six lines (what it is, for whom, where it runs, the
  palette/library convention, the screens and flows of the first version) and get a yes. Silence is not a yes;
  «decide tú» is one, recorded as assumed.
- **Stop asking when** the frontier is empty — every branch of functional scope, screens, flows, data and platform
  is settled or explicitly assumed, and the next answer would not change the structure, the system or a screen.

Never ask: for an aesthetic direction, colours or type before the requirements exist; anything the project answers;
anything a document already settles; the person to confirm a platform fact these references state. Never send the
product's name, its people or its idea to an outside service.

## What a designer needs from the person

Nine groups. For each: read it in the project if there is one; else take what the person said; else assume the
default and say it; else ask. Every answer has one place where it is written, so nothing is asked twice.

| Group | What to find out | Read it in | Default when left to you | Written in |
|---|---|---|---|---|
| Purpose | What it is in one sentence; the problem; what people do about it today; the one job it exists for | The README, the app's own texts | None: asked, open | `PRODUCT.md` › Product; `REQUIREMENTS.md` › Scope |
| People | Who uses it; where they are and what they are doing when they open it; what they need first | | A phone held in one hand, in short sessions | `PRODUCT.md` › People |
| Scope | What the first version must do; the main flow from opening to done; what waits; what is out; whether the core needs an account; whether anything is sold | Screens and routes in the code | The smallest set that completes the main job; no account until something needs it; nothing sold | `REQUIREMENTS.md` › Scope |
| Where it runs | Platforms in the first version; minimum OS; built with; devices and window sizes (the iPhone Duo, the iPad, the Mac's window); kind of app; input; distribution; permissions; system integrations | `project_facts.py` | The platform named, else iPhone and Android phone; the floors (version 27; Android 13, API 33); SwiftUI and Compose; every current size; the platform's store | `REQUIREMENTS.md` › Technical requirements |
| What exists | Whether there is a project; components or a design system to reuse; what must not change | The code, its design-system module | From scratch | `REQUIREMENTS.md` › Conventions |
| Brand, palette and names | Whether there is a name, a logo, a palette, a typeface; the colour and token names to keep; one palette for every platform or one each | Asset catalogues, theme files | None: proposed in the system stage; one shared palette, Android's Material roles mapped onto it | `REQUIREMENTS.md` › Conventions; `PRODUCT.md` › Brand |
| Content and data | The things it holds and their life; real content at its extremes; where the data comes from; without a connection; languages, any right to left; what personal data it collects | Models, string catalogues | On the device; reads work offline; the person's language and English; nothing personal beyond what the screens show | `REQUIREMENTS.md` › Content and data |
| Constraints | The accessibility target; the store obligations the scope triggers; anything fixed | | Each platform's guidance and WCAG 2.2 AA contrast, text up to the largest size | `REQUIREMENTS.md` › Constraints, Scope |
| Judged right | Who approves; what would show the design works | | The person, when they complete the main flow on the page without help | `REQUIREMENTS.md` › Judged right when |

Taste (which colours, what mood, apps they like) is not in this table: it is asked in the system stage, from what
the product and its people need.

## Keeping it current

- **`README.md` is where a conversation starts.** It has `**As of:**` (the date of the last change), `**Next:**` (the
  one thing that comes next and what it waits for), `**Changed since last time:**`, and a table with the state of
  each document: not started, in progress, waiting for you, assumed (awaiting your yes), agreed (with its date),
  reopened, skipped (with why). A
  document is marked agreed only on the person's yes; you never approve your own work. When the person hands you the
  whole run («decide tú todo», «llévala hasta la entrega»), each closes as *assumed*, with its read-back in the reply,
  and their later yes approves it. Orientation reads this file, checks it against the files that exist (no
  `SCREENS.md` means the structure has not happened, whatever the table says), says where things stand in two or
  three lines and continues at the first thing still open.
- **Every document opens with the stamp** `<!-- native-app-designer 1.1.0 · layout 1 -->` (using the skill's current version). Leave it:
  `check_design.py` reads it and says when a folder follows an older layout.
- **Version**, in `PRODUCT.md`: `**Document version:** vN` and `**Last updated:**`. Every substantive change, in any
  document, adds one line at the top of **Changelog**, newest first: the document and sections touched and the
  reason. Never rewrite past entries. A change of platform, people or scope is said plainly to the person: the
  screens were designed against the old one.
- **Decisions**: one row each, never rewritten: the date, the decision, why, **what was rejected and why**, **where
  it came from** (the person said it, read in a named file, assumed, left to you, or «the person asked for it; the
  form is assumed») and its status (*active*,
  *superseded by #n*). A decision that is hard to reverse, surprising without context or a real trade-off (a custom
  component, a rule the platform's guidance argues against, a platform left out, the palette shared or split) always
  gets a row. A review treats an active decision as a decision, not a defect.
- **Learnings**: what the person corrected or the built app revealed: date, the learning in one sentence specific
  enough to change a design, the evidence, what it applies to, status (*active*, *watch*, *retired*). Propose a row
  when the person corrects the same kind of thing twice, when they find a defect the review missed, or when the
  native build differs from the design; add it on their yes. Active learnings are read before every stage and bind
  it like a house rule for this product: where one contradicts a pattern of this skill, the learning wins.
