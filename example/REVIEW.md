# SimDrop: reviews

<!-- native-app-designer 1.0.0 · layout 1 -->

Newest first. One entry per review: what it looked at, its status line, the findings still open, what was waived and
why, what it could not check. Differences found once the app is built are entered here too. Earlier entries are
never rewritten.

## 2026-12-18 · the five screens, after the kit update

**Status:** REVIEW: NOT RUN (rendered audit: run `pd.audit()` in a browser before the hand-off)
**First impression:** Connect leads with the certificate state and the Mac's accesses, one prominent action at the
bottom. The camera sheet reads as Apple's Camera. The session is the app under test and a minimal way out.
**Ran:** `check_design.py . --folder .` (pass); `tokens.py check PALETTE.md --platforms ios` (16 pairs, 0 errors).

| # | Finding | Severity | Where | State |
|---|---|---|---|---|
| 1 | The three setup steps were drawn by hand on two screens | P2 | connect, certificates | fixed: `guided-step` component |
| 2 | The system components sheet was a screen the studio no longer shows | P2 | design.html | fixed: removed |

**Waived, and why:** the `iphone`, `ipad` and `watch` symbols name the Simulator being viewed, which is the product's
own content.
**Not checked:** the rendered audit (contrast as drawn, cut text, touch targets), VoiceOver order, a real device.
**Differences found after building:** none yet.
