# Riego: requirements

<!-- native-app-designer 1.0.0 · layout 1 -->

**Last updated:** 2026-11-28

## Technical requirements
| | iPhone | iPad | Mac | Android |
|---|---|---|---|---|
| In the first version | yes | no, later | no | no, later |
| Minimum OS | iOS 27 | | | |
| Built with | Xcode 27, SwiftUI, Swift 6 (*assumed*) | | | |
| Devices and window sizes | every current iPhone, portrait only | | | |
| Kind of app | an app, no extensions in the first version | | | |
| Input | touch | | | |
| Distribution | App Store | | | |

- **Capabilities and permissions:** notificaciones locales, pedidas tras añadir la primera planta; sin ellas la lista de hoy sigue funcionando.
- **System integrations:** notificaciones locales.
- **What the minimum OS rules out:** lo que estas referencias fechan en iOS 27; cada caso lleva su alternativa en la entrega.
- **What this session can verify:** *open*

## Conventions
- **A project exists:** no: from scratch
- **Palette:** one for every platform (*assumed*)
- **Colour and token names to keep:** none: the designer names them

## Scope
**First version**

| # | It must | For which need | Met when |
|---|---|---|---|
| 1 | Mostrar las plantas que toca regar hoy | ver qué toca | la lista de hoy abre la app |
| 2 | Marcar una planta como regada | no repasar todas | un toque la quita de hoy y fija su próxima fecha |
| 3 | Añadir una planta con su frecuencia de riego | empezar a usarla | nombre, foto opcional y cada cuántos días |
| 4 | Avisar el día que toca | no depender de abrirla | una notificación diaria, pedida tras añadir la primera planta |

**Later:** compartir el cuidado con otra persona; iPad; Android.
**Out of scope, and why:** identificar plantas con la cámara (otro producto).
**What the platforms and stores oblige:** permiso de notificaciones pedido en contexto; sin cuenta, así que no hay borrado de cuenta.

## Constraints
- **Accounts:** ninguna.
- **Payments:** ninguno.
- **Backend and data:** todo en el dispositivo.
- **Offline:** funciona entera sin conexión.
- **Languages:** español e inglés.
- **Accessibility target:** guías de Apple; texto hasta el tamaño más grande.
- **Existing code and conventions:** ninguno.

## Judged right when
- **Who says it is right:** la persona que la pidió.
- **What would show it:** riega sus plantas una semana sin abrir otra app ni mirar un calendario.

## Open questions

| # | Question | Recommended answer | Who can answer | What it blocks |
|---|---|---|---|---|
| | *none open* | | | |
