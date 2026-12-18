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

<!-- native-app-designer 1.0.0 · layout 1 -->

# Product name

The guide for whoever draws or builds anything of this product. The tokens above are the values; this prose says how
to use them. `docs/design/kit/tokens.css` and the app's themes are generated from this file: change a value here, then
generate again (`tokens.py`).

## Overview

[Why it looks the way it does, decision by decision, each tied to the product or its people. One line per principle:
what it means, what it does not mean, where you see it.]

## Colors

[Each colour's role and where it must not be used. The contrast policy with its numbers. «A colour always comes with
its word.»]

## Typography

[The platform's text styles, and which style each kind of element uses. A custom typeface only with its reason.]

## Layout

[Margins from the system; the spacing scale; how the layout changes with the size class.]

## Elevation & Depth

[The system's layers: bars and floating controls are the system's material; content sits on surfaces.]

## Shapes

[The system's shapes for controls and bars; the corners of the product's own content.]

## Motion & Micro-interaction

[Each motion with its purpose and its reduced form. What is deliberately still.]

## Voice & Content Strategy

[Tone, capitalisation, the product's terms, button grammar, empty, loading and error messages, numbers and dates.]

## Components

[One line per component: what it is for, the native component on each platform, its variants and states. Custom
components only as recorded exceptions.]

## Do's and Don'ts

- Do [a rule a reviewer can test].
- Don't [a rule a reviewer can test].
