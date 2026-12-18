---
version: alpha
name: Product name
description: >-
  One or two sentences: what the palette is, how it fits the product's domain, and whether it is shared or per platform.
colors:
  # Complete semantic palette (Material 3 / Apple 27 roles). Every colour has the same name in light and dark.
  # Run `tokens.py roles PALETTE.md --seed "#HEX" --all` to derive a domain-fitted tonal palette from any primary seed.
  light:
    primary: "#0A5CC2"
    on-primary: "#FFFFFF"
    primary-container: "#D6E3FF"
    on-primary-container: "#001B3E"
    secondary: "#545F71"
    on-secondary: "#FFFFFF"
    secondary-container: "#D8E3F8"
    on-secondary-container: "#111C2B"
    tertiary: "#6D5677"
    on-tertiary: "#FFFFFF"
    tertiary-container: "#F6D9FF"
    on-tertiary-container: "#26132F"
    surface: "#F9F9FF"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F3F3FA"
    surface-container: "#EDEDF4"
    surface-container-high: "#E7E8EE"
    surface-container-highest: "#E2E2E9"
    on-surface: "#191C20"
    on-surface-variant: "#44474E"
    outline: "#74777F"
    outline-variant: "#C4C6D0"
    inverse-surface: "#2E3036"
    inverse-on-surface: "#F0F0F7"
    inverse-primary: "#A9C7FF"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#410002"
    success: "#0D6E48"
    on-success: "#FFFFFF"
    warning: "#8A5300"
    on-warning: "#FFFFFF"
  dark:
    primary: "#A9C7FF"
    on-primary: "#003063"
    primary-container: "#00468C"
    on-primary-container: "#D6E3FF"
    secondary: "#BCC7DC"
    on-secondary: "#263141"
    secondary-container: "#3D4758"
    on-secondary-container: "#D8E3F8"
    tertiary: "#D9BDE3"
    on-tertiary: "#3D2946"
    tertiary-container: "#543F5E"
    on-tertiary-container: "#F6D9FF"
    surface: "#111318"
    surface-container-lowest: "#0C0E13"
    surface-container-low: "#191C20"
    surface-container: "#1D2024"
    surface-container-high: "#282A2F"
    surface-container-highest: "#33353A"
    on-surface: "#E2E2E9"
    on-surface-variant: "#C4C6D0"
    outline: "#8E9099"
    outline-variant: "#44474E"
    inverse-surface: "#E2E2E9"
    inverse-on-surface: "#2E3036"
    inverse-primary: "#0A5CC2"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    success: "#5AD6A0"
    on-success: "#003822"
    warning: "#FFC56B"
    on-warning: "#492900"
  # When bringing an external palette/library, keep the product's own token names
  # and map platform roles onto them in `roles:`:
  #   roles:
  #     primary: "{colors.light.brand}"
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
motion: {}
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
  primary-container-text:
    textColor: "{colors.light.on-primary-container}"
    backgroundColor: "{colors.light.primary-container}"
  tertiary-container-text:
    textColor: "{colors.light.on-tertiary-container}"
    backgroundColor: "{colors.light.tertiary-container}"
  error-text:
    textColor: "{colors.light.error}"
    backgroundColor: "{colors.light.surface}"
  error-banner:
    textColor: "{colors.light.on-error-container}"
    backgroundColor: "{colors.light.error-container}"
---

<!-- native-app-designer 1.0.0 · layout 1 -->

# Product name

The guide for whoever draws or builds anything of this product. The tokens above are the values; this prose says how
to use them. `docs/design/kit/tokens.css` and the app's themes are generated from this file: change a value here, then
generate again (`kit.py palette`).

## Overview

- **Pre-Emit Direction Contract:** Layout Archetype (`[e.g. Data Hero / Quiet Utility / Editorial]`), Neutral Temperature (`[cool / warm / stone]`), Native Typographic Voice (`[SF Pro / Roboto Flex + tabular figures]`), Signature Detail (`[one intentional focal craft element]`).
- [Why it looks the way it does, decision by decision, each tied to the product or its people. One line per principle: what it means, what it does not mean, where you see it.]

## Colors

[Each colour's role and where it must not be used. The contrast policy with its numbers. «A colour always comes with its word.»]

## Typography

[The platform's text styles, and which style each kind of element uses. A custom typeface only with its reason.]

## Layout

[Margins from the system; the spacing scale; how the layout changes with the size class.]

## Elevation & Depth

[The system's layers: bars and floating controls are the system's material; content sits on surfaces.]

## Shapes

[System corner radii and concentricity; only document custom radii defined in `rounded:`.]

## Motion & Micro-interaction

[Only what the product adds to system motion; each entry with its named purpose, spring/duration and reduced-motion rule.]

## Voice & Content Strategy

[Tone, concise label style, error phrasing, and localisation rules.]

## Components

[One line per reusable product component: purpose, native primitive per platform, variants/states, tokens used.]

## Do's and Don'ts

[3–5 concrete guardrails specific to this product's visual language.]
