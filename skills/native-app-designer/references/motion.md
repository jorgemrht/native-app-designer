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
alert, a menu opening from its button, tab switches (on Apple platforms they do not slide; on Android content tabs slide
together and navigation bar or rail destinations fade), the keyboard, pull to refresh, the
predictive back animation on Android, Liquid Glass reacting to touch, a split view's columns showing and hiding.
Draw their resting states; the hand-off names the component and the system animates it. The system has two pushes: the slide, for
rows of text, and the **zoom** (`navigationTransition(.zoom)`), when what is tapped is large and visual and becomes the next screen.
Both are standard. Any other screen transition is a custom component, with all that implies.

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

**A state change is a sentence.** Write it before drawing it («the shutter opens», «the bar fills») and move only what it
names; the rest cross-fades or stays. Show the change on the thing and in words, not only on the button. Two symbols for
two states share their enclosure, so that they read as one object changing.

Data the person reads does not move for decoration (numbers do not count up on arrival, nor charts grow). When a visible value
really changes, its digits may roll (`contentTransition(.numericText())`). When a chart's period, marks or axis range change,
animate that change once, so that nobody misreads it, and say it too (title, VoiceOver announcement). Motion is never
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
| A symbol reacting | an SF Symbol effect, by what it says (below) |
| A touch confirmed | `sensoryFeedback` (success, warning, error, selection, impact), sparingly, as strong and as sharp as the animation it goes with |

**What a symbol effect says**: `bounce`, it happened or it needs you · `scale`, it stays selected · `pulse`, `breathe`, `variableColor`, it is
still going on · `rotate`, it is working · `wiggle`, a change or an action you might miss · `replace`, a new state (down-up; up-up
when it moves forward; off-up to stress the next action) · `drawOn`, progress or direction.

**Where a haptic is felt**: iPhone and Apple Watch. On iPad only with an Apple Pencil Pro or some trackpads; on the Mac, a Force Touch
trackpad during a drag or a force click; on Apple TV, a game controller. There it never counts as one of the ways a result is told.

**Haptic, sound and picture tell one event**: the same instant and the same matter. Small and hard is light and crisp; large or soft
is deep and dull; the strength follows the force or the speed of the gesture. One tap for something that happens, a sustained one
only while something lasts. A sound of your own that is heard often varies a little each time, or it tires.

**Which haptic, on Apple**: what success, impact and selection mean is in [apple-patterns.md](apple-patterns.md) › P14. On the Mac,
alignment (it snapped to a guide) or level change (a new stage of pressure), only in answer to what the person is doing. With a
Pencil, a drawing that snaps to a guide or a ruler. A pattern of its own (Core Haptics) mixes taps and sustained vibration, each
with an intensity and a sharpness: mostly for games, and written as those two values over time.

**Android** ([android-foundations.md](android-foundations.md) › Motion). Material components take their motion from
the theme's motion scheme: springs for anything that changes shape or position (*spatial*: fast for small
components, default for most, slow for full-screen changes) and springs that never overshoot for colour and opacity
(*effects*). The expressive scheme, the default of `MaterialExpressiveTheme`, bounces slightly on spatial changes;
the standard scheme is for utilitarian elements and recurring interactions. In the hand-off name the spec
(`fastSpatialSpec`, `defaultEffectsSpec`…), not milliseconds. Duration and easing tokens remain for the few custom
transitions that need a fixed time. Menus, dialogs, snackbars and tooltips expand along one axis, away from the nearest
edge, never by uniform scale; the navigation bar's indicator grows from the icon's centre, also along one axis. Between two
contents the old one fades out completely before the new one fades in.

On both: exits are quicker and quieter than entrances (~60–70 % of enter duration); small things move faster than large
ones; nothing loops unless it shows that something is live, and then it can be paused or it stops by itself.
An animation can be caught halfway: a new touch or a change of mind starts from where the thing is on screen, never from its end.

## Concrete micro-interaction recipes

When a design specifies a custom micro-interaction beyond standard system chrome, use these calibrated native recipes
(GPU-cheap transform, opacity, or clip only — never layout-thrashing width/height):

| Interaction | Behaviour & timing | Native recipe |
|---|---|---|
| **Tactile press scale** | A card or tile of your own scales to `0.97`, never the system's buttons, rows, bars or glass, which already answer the finger; with zero sibling layout shift; immediate press feedback (`80–160 ms`) | SwiftUI `.snappy(duration: 0.16)` from the `ButtonStyle`'s `isPressed` (it starts when the finger touches down; the action happens on release); Compose `spring(stiffness = 600f, dampingRatio = 0.8f)` |
| **Origin-anchored popover / menu** | Scale `0.95 → 1.0` + fade (`125–200 ms`) anchored at the trigger, never from `scale(0)`. When its content grows or shrinks, the size animates, so that it does not look like another one | SwiftUI `scaleEffect(anchor:)` + `.opacity`; on Android no scale: the component's own expansion along one axis |
| **Centered modal / dialog** | Scale `0.96 → 1.0` (`~250 ms`) paired with a synchronized backdrop scrim fade | Standard system modal/alert first; custom only with `data-custom`; on Android no scale: the dialog's own expansion |
| **Interruptible drag-to-dismiss** | Finger tracks 1:1; fast flick dismisses below distance threshold; rubber-band friction past bounds; spring settle preserves gesture velocity | SwiftUI `.interactiveSpring` / `.spring(duration: 0.5, bounce: 0.2)`; Compose `defaultSpatialSpec` |
| **Synced tab / segment indicator** | Active highlight and label tint transition in lockstep; subtle transient blur (`~2 pt/dp`) only when crossfading dissimilar icons | SwiftUI `matchedGeometryEffect`; Compose animated clip mask / `fastSpatialSpec` |

No hold-to-confirm for what destroys: touching and holding means «show more», and a timed hold shuts out people with little
dexterity. A destructive button, then the system's alert or dialog with Cancel.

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
