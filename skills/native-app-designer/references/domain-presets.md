# Mobile domain presets & design modes

Prevent consecutive apps from converging on identical Settings-list wireframes or generic purple cards. Before drawing
a palette or screen, classify the product into a **Surface Mode**, pick its **Domain Preset** as a starting point
(never a rigid template), calibrate the **Accent Contrast Split**, and apply **Design Verbs** during review and
iteration.

## Contents

- Three surface modes
- Twelve mobile domain presets
- Accessible accent split & dark-mode parity
- Modular post-generation design verbs
- Breaking AI Homogeneity: 6 Native Layout Archetypes
- 5 Mandatory Art Direction Decisions (Before Drawing)
- Anti-Cloning & Divergence Protocol (3 Runs = 3 Distinct Apps)

## Three surface modes

Every screen belongs to one primary mode before styling:

| Mode | When to use | Apple 27+ (Liquid Glass) | Android 13+ (M3 Expressive) | Dials (Variance / Density / Motion) |
|---|---|---|---|---|
| **Operate** | Finance, utilities, developer/pro tools, admin, settings, dense lists | System grouped surfaces, crisp SF Pro, tabular numerals, monochrome glass chrome, zero decorative blur | `quiet` intensity budget, `MotionScheme.standard()`, solid `surfaceContainer*` hierarchy, Material Symbols Outlined | Low / Compact / Functional |
| **Read** | Editorial, news, docs, notes, long-form learning | Generous whitespace, New York serif or SF Pro hierarchy, 60–65 ch measure on wide screens, scroll-edge fade | `clear` intensity budget, emphasized display headlines with calm body, generous vertical rhythm | Medium / Balanced / Functional |
| **Experience** | Weather, astronomy, fitness, travel, hospitality, media, creative | Atmospheric domain-native canvas, full-bleed media/instruments, Liquid Glass floating chrome over rich content | `expressive` intensity budget on 1 hero/CTA, `MotionScheme.expressive()`, Material Symbols Rounded, expressive shapes (`20–48 dp`) | High / Airy / Expressive |

## Twelve mobile domain presets

On Apple platforms the neutrals below apply to the content (a hero, imagery, an illustration): text, backgrounds, fills
and separators keep their roles ([design-system.md](design-system.md)), and the preset picks the accent.

Use the matching vertical to anchor colour posture, typography pairing, navigation shell and the **one Signature
focal canvas** per primary screen. Always adapt to the product's actual requirements and brand truth (`PRODUCT.md`).

| Vertical | Mode | Colour posture | Light / Dark direction | Typography pairing (iOS ↔ Android) | Canonical shell (iPhone ↔ Android) | Signature focal canvas (never a generic list) |
|---|---|---|---|---|---|---|
| **Finance & Banking** | Operate | Restrained (≤ 5 % accent) | Cool slate/porcelain neutrals; deep navy or emerald accent; gain and loss colours only for deltas, always with a sign or an arrow, and set by locale (in Chinese red is up and green is down) | SF Pro + `.monospacedDigit()` ↔ Roboto Flex (`tnum`) | Floating tab bar (3–4 tabs) ↔ `NavigationBar` | Live balance & cash-flow curve with single-tap period scrubber + categorized ledger |
| **Health & Wellness** | Read / Experience | Restrained | Warm off-white / deep charcoal-sage neutrals; organic sage, teal or muted indigo accent | SF Pro Rounded (titles) + SF Pro ↔ Roboto Flex Rounded | Tab bar + daily sheet ↔ `NavigationBar` + modal bottom sheet | Readiness or habit gauge (an arc, dots or a bar; if a ring, a single one, labelled, in a colour and thickness unlike Activity rings) with calm daily check-in strip & gentle trend |
| **Fitness & Activity** | Experience | Committed (30–60 % hero) | Crisp high-contrast neutral or true-dark workout canvas; energetic coral, volt-lime or electric cyan accent | SF Pro Bold + tabular digits ↔ Roboto Flex Emphasized (`tnum`) | Tab bar + full-screen live session ↔ `NavigationBar`; the live session, without it, has a floating toolbar | Live pace, effort or route instrument (large figure, curve, zones on a bar; never concentric rings) + 1-tap start workout control. Move, Exercise and Stand only as Apple's own Activity rings |
| **Weather, Sky & Ambient** | Experience | Drenched (surface is the mood) | Atmospheric sky/ocean gradients tuned to live condition & time of day; crisp white/ink glass overlays | SF Pro + tabular telemetry ↔ Roboto Flex Emphasized | Paged locations or bottom sheet over live canvas ↔ `NavigationBar` / edge-to-edge canvas | Interactive 24-hour curve or celestial dial answering the 0.5-second question immediately |
| **Travel & Hospitality** | Experience | Restrained (photos lead) | Warm gallery white / warm charcoal; single confident destination accent (deep teal, coral, ochre) | SF Pro Bold titles + regular body ↔ Roboto Flex | Floating tab bar + search tab ↔ `NavigationBar` + `SearchBar` | Full-bleed editorial media cards with horizontal category pills & floating map toggle |
| **Commerce & Marketplace** | Experience / Operate | Restrained | Pure neutral canvas so product photography stays colour-accurate; single brand CTA accent | SF Pro + tabular prices ↔ Roboto Flex (`tnum`) | Floating tab bar + sticky glass checkout bar ↔ `NavigationBar` + sticky tonal bar | Editorial visual feed + sticky price/action bar with instant variant chips |
| **Media & Audio** | Experience | Drenched / Dark-first | Deep neutral or true-dark surfaces; vibrant accent derived from current artwork (with contrast guard) | SF Pro ↔ Roboto Flex | Floating tab bar + mini-player accessory (`tabBarMinimizeBehavior`) ↔ `NavigationBar` + docked player | Large artwork stage with interactive scrub bar, synced lyrics/chapters & queue sheet |
| **Reading & News** | Read | Restrained | Paper-warm ivory / soft ink-charcoal; single editorial accent (crimson, cobalt, ochre) | New York serif headlines + SF Pro body ↔ Editorial serif + Roboto Flex | Floating tab bar + clean reader push ↔ `NavigationBar` + top app bar | Magazine-grade lead story card with clear reading-time rhythm and distraction-free reader |
| **Social & Messaging** | Operate / Read | Restrained | Clean system surfaces; single brand accent for outgoing bubbles & unread badges | SF Pro ↔ Roboto Flex | Floating tab bar + search + compose toolbar button ↔ `NavigationBar` + `FAB` | Unread-first conversation list with inline status/typing cues and fluid keyboard-attached composer |
| **Productivity & Tasks** | Operate | Restrained | Crisp system neutrals; cobalt, indigo or graphite accent; priority colour always paired with icon/word | SF Pro + tabular dates ↔ Roboto Flex | Floating tab bar / iPad split view + inspector ↔ `NavigationBar` / `NavigationRail` + `FAB` | Today focus queue with inline completion, smart date chips & quick-capture sheet |
| **Food & Local Discovery** | Experience | Restrained / Committed | Clean warm stone / espresso dark; appetizing saffron, tomato or herb-green accent | SF Pro Rounded / Bold ↔ Roboto Flex | Floating tab bar + search ↔ `NavigationBar` + `SearchBar` | Dish-first photo cards with live ETA/distance pills and instant reorder / basket bar |
| **Developer & Pro Tools** | Operate | Restrained | High-clarity neutral surfaces; steel-blue, emerald or amber status accents; monospace only for real code/IDs | SF Pro + SF Mono (code only) ↔ Roboto Flex + monospace (code only) | `NavigationSplitView` + inspector (iPad/Mac) / compact stack (iPhone) ↔ `NavigationRail` / list-detail | Structured status/diff/log view with filter chips and keyboard/command shortcuts |

Dark-first says which appearance is drawn first, not that the other is missing: both are designed and the app follows the system.
Dark only is a rare exception, such as immersive media, with its reason in `PRODUCT.md` › Decisions.

A game takes no preset: its own world gives colour and type, and the system's rules hold for its menus, text sizes, control sizes and
safe areas ([apple-technologies.md](apple-technologies.md) › Games).

## Accessible accent split & dark-mode parity

A single saturated brand hue rarely passes WCAG 2.2 AA (`≥ 4.5 : 1`) as both a button fill with white text *and* as
small tinted text on a light surface (for example, Apple's link `#007AFF` sits at `4.02 : 1` with white text). Split
custom accents into three measured tokens in `PALETTE.md`:

- **`primary` / `--accent`**: icons, focus rings, active indicators (`≥ 3 : 1` against surfaces).
- **`primary-fill`**: filled primary button background paired with `on-primary` (`≥ 4.5 : 1`).
- **`primary-text`**: tinted text links and row labels on light and dark surfaces (`≥ 4.5 : 1`).
- **Tinted neutrals**: when defining custom surfaces (Android, or content outside Apple's backgrounds), tint neutrals subtly toward the
  anchor hue rather than raw `#000000` / `#FFFFFF`, and tune dark-mode surfaces/borders independently (never invert
  light greys).

## Modular post-generation design verbs

When the person asks to refine an existing design — or during your own review before showing — run the exact verb
needed instead of doing an unfocused rewrite:

| Verb | What it does |
|---|---|
| **Audit** | Read-only check against Hard Floor, Reflex Gates, platform rules and accessibility. Quote measured numbers (`12 pt, 2.3 : 1`), never vague adjectives; separate platform rule vs. suggestion. |
| **Polish** | Fix tokens, contrast pairs, missing states, optical alignment, tabular numerals, icon weights and copy in place without changing layout structure. |
| **Distill** | Enforce the **1 : 3 containment budget** (max 1 explicit container per 3 content units, max 2 levels deep; zero cards-in-cards) and run a *"remove one accessory"* pass on every screen. |
| **Harden** | Verify the full async & edge-case matrix: `< 200 ms` immediate feedback, `200 ms–5 s` local / M3E `LoadingIndicator`, measurable determinate progress, geometry-matched skeletons, empty/error/offline states, dirty-sheet confirmation, AX5 / 200 % font scaling, RTL and safe areas. |
| **Dial up / Dial down** | Intentionally shift the three dials (Visual Variance, Information Density, Motion Intensity) and M3E/Liquid Glass expression up for consumer immersion or down for focused utility. |

## Breaking AI Homogeneity: 6 Native Layout Archetypes

Never reuse the same *"hero card + 2×2 bento + 1 list row"* template across unrelated products. Before drawing any screen, pick the **Layout Archetype** that genuinely fits the product's core job and record it in `PALETTE.md`:

| Archetype | Best for | Structural rhythm | Typographic & visual voice |
|---|---|---|---|
| **1. Editorial / Storytelling** | Reading, travel, culture, recipes, journaling | Generous whitespace, large photography or atmospheric header, asymmetrical editorial rhythm, unboxed body sections | `New York` (iOS `.serif`) or expressive Display + crisp body, warm paper/stone neutrals |
| **2. Instrument / Telemetry** | Health, fitness, weather, finance, energy, sports | High-signal hero visual (gauge, curve, live readout), structured metric grid, tabular numerals (`.monospacedDigit()`), dense scannable rows | `SF Pro` + monospaced numerals / M3 expressive numerals, crisp slate or OLED dark neutrals |
| **3. Workspace / Utility** | Tasks, notes, email, calendar, developer & productivity tools | Zero decorative fluff, immediate list/table/outline hierarchy, quick filter chips, prominent search, keyboard & swipe efficiency | `SF Pro` / `Roboto` standard weights, calm neutral surfaces, restrained single accent |
| **4. Spatial / Media Canvas** | Maps, photography, music, astronomy, video, AR | Edge-to-edge live canvas, minimal floating Liquid Glass (iOS) or scrim/tonal (Android) controls, sheets on demand. AR also draws its coaching, placing and recovery states ([apple-technologies.md](apple-technologies.md) › Augmented reality) | Compact floating chrome, adaptive canvas drawn in dark first, zero heavy card walls |
| **5. Transactional / Commerce** | Bookings, retail, delivery, ticketing, marketplaces | Decision-first hierarchy (visual + price + availability above the fold), scannable trust cues, anchored primary CTA | High-contrast clarity, warm or crisp neutrals, unmistakable primary action prominence |
| **6. Social / Stream** | Messaging, communities, feeds, collaborative hubs | Lightweight dividers over heavy cards, avatar-anchored hierarchy, inline quick actions, chronological or threaded flow | Friendly `SF Pro Rounded` or clean sans, low-noise chrome so user content leads |

## 5 Mandatory Art Direction Decisions (Before Drawing)

Record these 5 decisions in `PALETTE.md` so every app feels intentionally art-directed by a senior designer rather than generated from a generic AI default:

1. **Layout Archetype** (from the 6 above — never default blindly to a bento dashboard).
2. **Neutral Temperature & Chromatic Posture** (choose intentional warm stone/paper, cool slate/mist, pure OLED black or elevated charcoal neutrals for the dark appearance + 1 purposeful brand accent — never unexamined default teal/indigo; verify every pair ≥ WCAG 2.2 AA `4.5:1` / `3:1` in Light, Dark, and Increased Contrast).
3. **Native Typographic Voice** (iOS `.default` vs `.rounded` vs `.serif` New York vs `.monospaced`; Android M3 Expressive Display/Headline pairing).
4. **Iconography System** (exact **SF Symbols 7** rendering mode & weight for iOS and **Material Symbols** `Rounded` vs `Outlined` + `FILL`/`GRAD` axes for Android — surfaced on every screen).
5. **The Signature Detail** (one memorable, product-specific visual or interactive craft detail that makes the app recognizable even with the logo hidden).

## Anti-Cloning & Divergence Protocol (3 Runs = 3 Distinct Apps)

When running the skill across multiple products, enforce these concrete mechanisms so designs never collapse into lookalikes:

- **The Rut Exclusion Step:** Before sketching, explicitly name (a) the screen this category *always* ships by cliché and (b) its predictable opposite. Reject both as default starting points.
- **4 Explicit Color Postures (declare one in `PALETTE.md`):**
  1. **Restrained:** Calibrated warm or cool neutrals + 1 signal accent (<8% of viewport, reserved strictly for primary actions & active states).
  2. **Committed:** One saturated brand/tonal color owns 30–60% of key regions (e.g., hero canvas, active sheet, `primaryContainer`).
  3. **Full Palette:** 3–4 named semantic roles (field, container, signal, ink), each with a bounded job.
  4. **Drenched:** The screen surface *is* the color; ink and dividers derive from it. Leave Liquid Glass untinted: it picks up the ground by itself. Only the primary action may be tinted, in a color clearly different from the ground.
  - Ban unexamined category-cliché hues (default blue for finance, default green for health, purple-indigo gradients) AND ban the cliché *"warm cream + high-contrast serif + terracotta"* default unless explicitly requested by the brief.
- **The Surface Ladder (4 rungs — never use the same rung everywhere):** Progress intentionally from **Whitespace → Hairline divider → Tonal well (no border) → Elevated card (border OR shadow, never both)**. Compute nested corner radii concentrically (`inner = outer - padding`).
- **The Serif / Sans Split (Editorial & Reading):** Keep navigation chrome, tabs, buttons, and metadata strictly in native sans-serif (`SF Pro` / `Roboto Flex`); apply editorial serif (`New York` / serif display) only on content canvases and story headlines.
- **6-Axis Structural Fingerprint:** Every app commits to a distinct combination across: (1) *Header posture*, (2) *Content topology*, (3) *Surface separation rung*, (4) *Primary action voice*, (5) *Media / visual treatment*, and (6) *Signature motion & haptics* (`sensoryFeedback` / `HapticFeedback`).
- **Pre-Emit Direction Contract (in `PALETTE.md`):** Before drawing any screen, write 5 crisp lines: *Thesis · Own-World · First Viewport · Signature Move · Anti-Default Refused*.
- **Competitor Swap & Skeleton Tests:** (a) Replace the app name with a competitor's — if nothing feels off, sharpen specificity. (b) Strip all copy mentally — if hierarchy and purpose aren't legible from layout, scale, and spacing alone, fix the structure.
