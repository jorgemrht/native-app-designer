---
version: alpha
name: Riego
description: >-
  A calm leaf green for the one thing the product asks for, watering, on the system's own neutral surfaces.
colors:
  # Every colour that changes with the appearance has the same name in light and in dark.
  light:
    primary: "#1F6B3A"
    on-primary: "#FFFFFF"
    surface: "#FFFFFF"
    on-surface: "#1A1C1E"
    on-surface-variant: "#44474E"
    error: "#B3261E"
    on-error: "#FFFFFF"
  dark:
    primary: "#8FD9A5"
    on-primary: "#00391A"
    surface: "#111318"
    on-surface: "#E2E2E9"
    on-surface-variant: "#C4C6D0"
    error: "#F2B8B5"
    on-error: "#601410"
  # The person decides: one palette for every platform, or a section per platform (android:, ios:, macos:, each with
  # light and dark). Their own colour names are kept; `roles:` maps the names the platforms draw with onto them:
  #   roles:
  #     primary: "{colors.light.brand}"
  # With Android in play, either map Material's roles in `roles:` or run `tokens.py roles` and paste its `android:` block.
typography:
  # Only what the product adds to the platform's text styles. A length in px is a point (Apple) and an sp (Android).
  ios: {}
  android: {}
rounded:
  card: 16px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
motion:
  state-change:
    duration: 200ms
    delay: 0ms
    timingFunction: ease-out
components:
  # A component with textColor and backgroundColor is a contrast pair the check measures in every appearance.
  body-text:
    textColor: "{colors.light.on-surface}"
    backgroundColor: "{colors.light.surface}"
  secondary-text:
    textColor: "{colors.light.on-surface-variant}"
    backgroundColor: "{colors.light.surface}"
  primary-action:
    textColor: "{colors.light.on-primary}"
    backgroundColor: "{colors.light.primary}"
  error-text:
    textColor: "{colors.light.error}"
    backgroundColor: "{colors.light.surface}"
---

<!-- native-app-designer 1.1.0 · layout 1 -->

# Product name

The guide for whoever draws or builds anything of this product. The tokens above are the values; this prose says how
to use them. `docs/design/kit/tokens.css` and the app's themes are generated from this file: change a value here, then
generate again (`tokens.py`).

## Overview

Una app tranquila que se mira con la regadera en la mano: fondo del sistema, un solo verde y texto grande.

## Colors

El verde es para lo que se toca y para lo ya regado. El color de error dice que una planta va con retraso, siempre con su palabra.

## Typography

Los estilos de texto del sistema: título grande en Hoy, cuerpo en el nombre de la planta y secundario en su frecuencia.

## Layout

Los márgenes y las listas agrupadas del sistema; nada propio.
