# Riego: product context

<!-- native-app-designer 1.0.0 · layout 1 -->

**Document version:** v3
**Last updated:** 2026-11-30

## Product
**Asked for (2026-11-27):** «Quiero una app para acordarme de regar las plantas de casa, que me diga cada día cuáles tocan.»
**One line:** Recordar a quien tiene plantas en casa cuándo regar cada una.
**Problem:** Se riega de memoria: unas plantas se ahogan y otras se secan.
**Why they would use it instead of what they use today:** Hoy usan alarmas sueltas del reloj, que no saben qué planta toca.
**Success looks like:** Quien la usa riega cada planta en su día durante un mes sin mirar un calendario.

## People
| Who | Their situation when they use it | What they need first |
|---|---|---|
| Quien cuida plantas en casa | De pie junto a las plantas, con la regadera en una mano | «Necesito ver qué toca regar hoy para no repasar todas.» |

## Brand
- **Name:** Riego
- **Voice:** tranquila, breve.
- **Existing assets:** ninguno.
- **The product's words:** «planta» (no «ejemplar»), «regar» (no «hidratar»).

## Decisions

| # | Date | Decision | Why | Rejected, and why | From | Status |
|---|---|---|---|---|---|---|
| 1 | 2026-11-27 | Sin cuenta en la primera versión | Los datos caben en el dispositivo | Una cuenta para sincronizar: nadie la pidió y obliga a ofrecer su borrado | the person said it | active |
| 2 | 2026-11-28 | Una sola notificación diaria | Menos avisos | Una por planta a su hora: demasiadas para quien tiene veinte plantas | the person said it | active |
| 3 | 2026-11-30 | Marcar como regada se hace deslizando la fila; tocarla abre la ficha | Un gesto por planta, con la regadera en la otra mano; la fila entera sigue siendo el destino | Un círculo que se toca en cada fila: dos destinos en una fila, y el pequeño se falla | left to the designer; the person said yes | active |

## Learnings

| Date | Learning | Evidence | Applies to | Status |
|---|---|---|---|---|
| 2026-11-28 | Nunca un botón principal fijado al borde inferior: la acción va en la barra o al final del contenido | La persona lo corrigió dos veces en otro proyecto | todas las pantallas | active |

## Changelog

- v3 (2026-11-30): Hoy y Planta diseñadas; decisión 3; verde como color principal (PALETTE.md).
- v2 (2026-11-28): Scope aprobado; se añade la decisión 2 y el primer aprendizaje.
- v1 (2026-11-27): initial context.
