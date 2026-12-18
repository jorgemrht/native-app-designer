# Riego: reviews

<!-- native-app-designer 1.0.0 · layout 1 -->

Newest first. One entry per review: what it looked at, its status line, the findings still open, what was waived and
why, what it could not check. Differences found once the app is built are entered here too. Earlier entries are
never rewritten.

## 2026-11-30 · Hoy and Planta, iPhone

**Status:** REVIEW: PASS
**Ran:** check_design.py; the page's audit on both screens (light and dark, the largest text size, English and Spanish, iPhone 17e and iPhone 18 Pro Max)

| # | Finding | Severity | Where | State |
|---|---|---|---|---|
| 1 | «Regar ahora» was pinned to the bottom edge, against the active learning in PRODUCT.md | P1 | Planta | fixed: it is the last section of the form |
| 2 | The empty state of Hoy offered no way forward | P2 | Hoy › empty | waived |

**Waived, and why:** 2: with no plants due today there is nothing to do, and Añadir stays in the bar.
**Not checked:** VoiceOver's reading order on a device; the swipe action itself, which a page cannot imitate; the iPhone Duo.
**Differences found after building:** none yet: nothing is built.
