# Reviewing what already exists

For a design or an app somebody brings, and for the app once it is built. The severities, the shape of a finding and the status
line are in [quality-review.md](quality-review.md) › Findings and › The gate.

## Contents

- Reviewing something that already exists
- Checking a built app
- Learning from misses

## Reviewing something that already exists

Asked to critique, audit, polish, restyle or redesign an existing design or app:

1. **Pre-flight & brand truth**: inspect existing tokens, typography and real app screens first; never guess brand
   colours or fonts from memory — extract exact values from real assets or ask once if unavailable. Read
   `docs/design/PRODUCT.md` if there is one; if not, ask what it is for and who uses it, or state your assumption.
2. **Choose one explicit depth contract (never blend):**
   - **Audit (read-only)**: capture current screens, list what works and stays, rank defects by tier (Hard Floor vs
     Reflex Gate, P0–P3), and recommend the lightest depth needed. Does not edit unless asked.
   - **Polish**: fix tokens, contrast, states, typography and slop tells in place without restructuring layout.
   - **Restyle**: keep layout and navigation wiring intact; replace colour, type, radius and surface system.
   - **Full redesign**: preserve all existing content, data, fields, actions and navigation routes (inventory them before
     editing so nothing is silently dropped) while recomposing hierarchy and screens.
3. Say what you are reviewing and from what evidence (files, screenshots, a running app).
4. Report, in this order: the status line; **the verdict** (does it read as a native app?); what works; the findings
   by severity in the shape above, at most the fifteen that matter; what was not reviewed.
   In a design that was not made with this skill, what the checks say about this skill's own format (missing notes, documents,
   `data-` marks, inline styles) is not a defect of the design: gather it in one line, or leave it out.
   A read-only review stays in the reply: write `REVIEW.md` only in a folder that already has these documents, or if they say yes.
5. **Before/after parity & reference discipline**: after any edit, run a cold visual review on rendered screenshots
   asking *"what did the old design do better?"* and *"what still reads as generic?"*. When studying external visual
   references, borrow proportion, palette balance and finish bar — never copy layout, copy or ornament verbatim — and
   pass every borrowed element through the deletion test (if removing it loses no clarity or fact, cut it).
6. End an audit with two or three questions tied to the findings (which to fix first; whether something that looks wrong
   was intended), never a generic «¿qué prefieres?».

## Checking a built app

Once screens exist in SwiftUI or Compose, compare each state with its page, from the captures of the app that the person
gives you, never from the browser. Ask for the ones you need by screen and state.

- Capture the same conditions as the page: light and dark, the largest text size, a long language, the smallest
  device.
- Sort every difference: **the kit's approximation** (the system is right: correct the page, note it), **the
  implementation left the named component** (the app changes), or **a design decision to revisit**.
- The questions that only a real build answers: do system gestures still work (edge swipe back, predictive back)?
  is anything under the notch, the home indicator or the keyboard? does VoiceOver or TalkBack read each screen in
  order, with a title first? does it stay usable at the largest text size on the smallest device?
- Say what produced the evidence (which device, which OS) and what stayed untested.

## Learning from misses

A defect the person finds after the review passed is a miss of this skill, not only of this design.

1. Fix it, and look for the same kind of defect everywhere else in the product.
2. Propose a row for `PRODUCT.md` › Learnings in the person's words, as a rule about the **kind** of defect, with
   how to detect it. On their yes it binds every later stage of this product.
3. If a script could have caught it, say so: the monthly upkeep of this skill turns recurring learnings into checks
   and anti-patterns. Never invent the reason for a correction; when you do not know why the person changed
   something, ask.
