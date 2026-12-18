# Motion

Motion is decided like everything else: from what it is for. Most motion in a native app is the system's and is
never redesigned; what a designer decides is small, and each piece has a named purpose or it is cut.

## Contents

- What the system moves
- Should this move at all
- Choosing the motion on each platform
- Concrete micro-interaction recipes
- Reduced motion
- Motion tokens and the hand-off
- Auditing motion

## What the system moves

Never redesign or rebuild: the push and pop of a navigation stack, a sheet rising and its detents, a popover, an
alert, a menu opening from its button, tab switches (they do not slide), the keyboard, pull to refresh, the
predictive back animation on Android, Liquid Glass reacting to touch, a split view's columns showing and hiding.
Draw their resting states; the hand-off names the component and the system animates it. A custom screen transition
is a custom component, with all that implies.

## Should this move at all

Ask the two questions in this order, before choosing any curve.

**How often does the person trigger it?**

| Frequency | Decision |
|---|---|
| Rare (first run, a milestone, once a week) | Expressive motion is welcome |
| Occasional (a few times a session) | Subtle and fast |
| Constant (every row tapped, every keystroke, a toggle used all day) | No added animation: the control's own state change is enough |
| Triggered from the keyboard or a shortcut | Never animate |

**What is it for?** One word, or it is cut:

| Purpose | Example |
|---|---|
| Feedback | A button acknowledges the press; a save confirms |
| Continuity | An item moves from the list to where it now lives, so the person does not lose it |
| State | Something is live, loading, recording |
| Orientation | Where a panel came from tells where it goes back |
| Softening | A change that would otherwise jump (content arriving) |
| Delight | Rare moments only, never on a frequent action |

Data the person reads does not move for decoration (numbers do not count up; charts do not dance). Motion is never
the only way something is said: pair it with a visible state, a word or a haptic.

## Choosing the motion on each platform

**Apple** ([apple-foundations.md](apple-foundations.md) › Motion). The guidance gives no durations: brief, precise,
realistic, consistent with the gesture (it leaves the way it came), cancellable. SwiftUI's default animation is a
spring with no bounce (`response` 0.55, damping 1.0); `smooth`, `snappy` and `bouncy` are the named presets (their
numbers are not published). Choose by intent and name the preset in the hand-off:

| Intent | Name in the hand-off |
|---|---|
| A state change on a control or a row | the default animation, or `.snappy` |
| Content arriving or leaving | `.smooth`, with a fade |
| A playful, rare moment | `.bouncy` |
| Something that follows the finger | an interactive spring that keeps the gesture's velocity |
| A symbol reacting | an SF Symbol effect (`bounce`, `pulse`, `replace`, `variableColor`) |
| A touch confirmed | `sensoryFeedback` (success, warning, error, selection, impact), sparingly |

**Android** ([android-foundations.md](android-foundations.md) › Motion). Material components take their motion from
the theme's motion scheme: springs for anything that changes shape or position (*spatial*: fast for small
components, default for most, slow for full-screen changes) and springs that never overshoot for colour and opacity
(*effects*). The expressive scheme, the default of `MaterialExpressiveTheme`, bounces slightly on spatial changes;
the standard scheme is for utilitarian elements and recurring interactions. In the hand-off name the spec
(`fastSpatialSpec`, `defaultEffectsSpec`…), not milliseconds. Duration and easing tokens remain for the few custom
transitions that need a fixed time.

On both: exits are quicker and quieter than entrances (~60–70 % of enter duration); small things move faster than large
ones; nothing loops unless it shows that something is live, and then it can be paused or it stops by itself.

## Concrete micro-interaction recipes

When a design specifies a custom micro-interaction beyond standard system chrome, use these calibrated native recipes
(GPU-cheap transform, opacity, or clip only — never layout-thrashing width/height):

| Interaction | Behaviour & timing | Native recipe |
|---|---|---|
| **Tactile press scale** | Scale pressable cards/buttons to `0.97` with zero sibling layout shift; immediate press feedback (`80–160 ms`) | SwiftUI `.snappy(duration: 0.16)` with synchronous `withAnimation` on tap; Compose `spring(stiffness = 600f, dampingRatio = 0.8f)` |
| **Origin-anchored popover / menu** | Scale `0.95 → 1.0` + fade (`125–200 ms`) anchored at the trigger, never from `scale(0)` | SwiftUI `scaleEffect(anchor:)` + `.opacity`; Compose `TransformOrigin` + `fastSpatialSpec` |
| **Centered modal / dialog** | Scale `0.96 → 1.0` (`~250 ms`) paired with a synchronized backdrop scrim fade | Standard system modal/alert first; custom only with `data-custom` |
| **Interruptible drag-to-dismiss** | Finger tracks 1:1; fast flick dismisses below distance threshold; rubber-band friction past bounds; spring settle preserves gesture velocity | SwiftUI `.interactiveSpring` / `.spring(duration: 0.5, bounce: 0.2)`; Compose `defaultSpatialSpec` |
| **Hold-to-confirm destructive** | Linear fill progress (`1.5–2 s`, linear — never eased) + `0.97` press scale; fast `~200 ms` ease-out snap-back on early release | Linear progress animation + haptic confirmation on completion |
| **Synced tab / segment indicator** | Active highlight and label tint transition in lockstep; subtle transient blur (`~2 pt/dp`) only when crossfading dissimilar icons | SwiftUI `matchedGeometryEffect`; Compose animated clip mask / `fastSpatialSpec` |

Keep tap and gesture callbacks synchronous so the animation starts on the same frame (spawn async work after); use
non-uniform stagger (`0 / 50 / 90 / 120 ms`) only for occasional entrances and never block taps while animating.

## Reduced motion

Every motion you add has a reduced form, designed, not just switched off:

| With motion | Reduced |
|---|---|
| Movement across the screen, zoom, scale, depth | A fade, or the change at once |
| A spring with bounce | The same spring with no bounce, or instant |
| A looping "live" mark | A steady mark with its word |
| Motion that follows a gesture | Stays: it is the gesture |
| Blur animating in or out | No blur animation |

Apple's Reduce Motion asks for exactly this (fewer automatic and repetitive animations, tighter springs, fades
instead of slides, no animated depth). On Android the person can remove animations system-wide; the app must stay
understandable with every animation ending at once. On the page, the Motion control shows the reduced form; an
element that still animates there is a finding.

## Motion tokens and the hand-off

`PALETTE.md` › `motion` names each motion by its purpose (`state-change`, `content-enter`, `content-exit`,
`live-pulse`), with a duration and a CSS easing for the page. The hand-off adds, per motion, one line: what moves,
when, why (the purpose word), the platform's name for it, and its reduced form:

> **Guardar** — la fila confirma con el símbolo `checkmark` (efecto `replace`) y un toque háptico de éxito.
> Propósito: feedback. iOS: animación por defecto. Android: `fastEffectsSpec`. Reducido: el símbolo cambia sin
> animación.

List also what was deliberately left without motion, so nobody adds it later.

## Auditing motion

For a design or a built app, list every motion and check each:

| Check | Finding when |
|---|---|
| Purpose | It has no purpose word, or its purpose is decoration on a frequent action |
| Frequency | Anything animates on a constant or keyboard-triggered action |
| System motion | A system transition was rebuilt or restyled |
| Reduced form | Missing, or only shorter |
| Only signal | The motion is the only way a state or a result is shown |
| Same everywhere | One entrance effect applied to every section or every screen |
| Bounce | Bounce on a utility action (a menu, a toggle, a dialog) |
| Exit | An exit as long or as prominent as its entrance; a state that changes with no transition where the eye loses the item |
| Loop | Something loops with no state to show, or cannot be paused |

Report motion findings in the review's shape: what, why it matters, the fix, where. Add two short lists: **kept**
(motion that earns its place) and **left still on purpose**.
