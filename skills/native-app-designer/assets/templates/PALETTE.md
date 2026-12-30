---
version: alpha
name: Product name
description: >-
  One or two sentences: what the palette is, how it fits the product's domain, and whether it is shared or per platform.
colors:
  # Apple platforms: 42 roles. The product brings its accent: change `accent` and its three roles, in every appearance, and
  # leave the rest. Another role changes only on the person's decision, under the same name. Android takes its own Material
  # roles from the accent: run `tokens.py roles PALETTE.md` and paste the `android:` block it prints here.
  light:
    label: "#000000"
    label-secondary: "rgba(60, 60, 67, 0.6)"
    label-tertiary: "rgba(60, 60, 67, 0.3)"
    label-quaternary: "rgba(60, 60, 67, 0.18)"
    label-quinary: "rgba(60, 60, 67, 0.09)"
    placeholder: "rgba(60, 60, 67, 0.6)"
    link: "#007AFF"
    background: "#FFFFFF"
    background-secondary: "#F2F2F7"
    background-tertiary: "#FFFFFF"
    grouped-background: "#F2F2F7"
    grouped-background-secondary: "#FFFFFF"
    grouped-background-tertiary: "#F2F2F7"
    fill: "rgba(120, 120, 128, 0.2)"
    fill-secondary: "rgba(120, 120, 128, 0.16)"
    fill-tertiary: "rgba(118, 118, 128, 0.12)"
    fill-quaternary: "rgba(116, 116, 128, 0.08)"
    fill-quinary: "rgba(116, 116, 128, 0.08)"
    separator: "rgba(60, 60, 67, 0.29)"
    separator-opaque: "#C6C6C8"
    accent: "#0088FF"
    accent-background: "rgba(0, 136, 255, 0.12)"
    accent-label: "#000000"
    accent-prominent-label: "#FFFFFF"
    error: "#FF383C"
    error-background: "rgba(255, 56, 60, 0.12)"
    error-label: "#000000"
    error-prominent-label: "#FFFFFF"
    success: "#34C759"
    success-background: "rgba(52, 199, 89, 0.12)"
    success-label: "#000000"
    success-prominent-label: "#FFFFFF"
    warning: "#FF8D28"
    warning-background: "rgba(255, 141, 40, 0.12)"
    warning-label: "#000000"
    warning-prominent-label: "#FFFFFF"
    info: "#0088FF"
    info-background: "rgba(0, 136, 255, 0.12)"
    info-label: "#000000"
    info-prominent-label: "#FFFFFF"
    dimming: "rgba(0, 0, 0, 0.2)"
    shadow: "rgba(0, 0, 0, 0.33)"
  dark:
    label: "#FFFFFF"
    label-secondary: "rgba(235, 235, 245, 0.6)"
    label-tertiary: "rgba(235, 235, 245, 0.3)"
    label-quaternary: "rgba(235, 235, 245, 0.16)"
    label-quinary: "rgba(235, 235, 245, 0.08)"
    placeholder: "rgba(235, 235, 245, 0.6)"
    link: "#0984FF"
    background: "#000000"
    background-secondary: "#1C1C1E"
    background-tertiary: "#2C2C2E"
    grouped-background: "#000000"
    grouped-background-secondary: "#1C1C1E"
    grouped-background-tertiary: "#2C2C2E"
    fill: "rgba(120, 120, 128, 0.36)"
    fill-secondary: "rgba(120, 120, 128, 0.32)"
    fill-tertiary: "rgba(118, 118, 128, 0.24)"
    fill-quaternary: "rgba(118, 118, 128, 0.18)"
    fill-quinary: "rgba(118, 118, 128, 0.18)"
    separator: "rgba(84, 84, 88, 0.6)"
    separator-opaque: "#38383A"
    accent: "#0091FF"
    accent-background: "rgba(0, 145, 255, 0.24)"
    accent-label: "#FFFFFF"
    accent-prominent-label: "#FFFFFF"
    error: "#FF4245"
    error-background: "rgba(255, 66, 69, 0.24)"
    error-label: "#FFFFFF"
    error-prominent-label: "#FFFFFF"
    success: "#30D158"
    success-background: "rgba(48, 209, 88, 0.24)"
    success-label: "#FFFFFF"
    success-prominent-label: "#FFFFFF"
    warning: "#FF9230"
    warning-background: "rgba(255, 146, 48, 0.24)"
    warning-label: "#FFFFFF"
    warning-prominent-label: "#FFFFFF"
    info: "#0091FF"
    info-background: "rgba(0, 145, 255, 0.24)"
    info-label: "#FFFFFF"
    info-prominent-label: "#FFFFFF"
    dimming: "rgba(0, 0, 0, 0.48)"
    shadow: "rgba(0, 0, 0, 0.33)"
  light-hc:
    label: "#000000"
    label-secondary: "rgba(60, 60, 67, 0.8)"
    label-tertiary: "rgba(60, 60, 67, 0.7)"
    label-quaternary: "rgba(60, 60, 67, 0.55)"
    label-quinary: "rgba(60, 60, 67, 0.4)"
    placeholder: "rgba(60, 60, 67, 0.8)"
    link: "#007AFF"
    background: "#FFFFFF"
    background-secondary: "#F2F2F7"
    background-tertiary: "#FFFFFF"
    grouped-background: "#EBEBF0"
    grouped-background-secondary: "#FFFFFF"
    grouped-background-tertiary: "#EBEBF0"
    fill: "rgba(120, 120, 128, 0.28)"
    fill-secondary: "rgba(120, 120, 128, 0.24)"
    fill-tertiary: "rgba(118, 118, 128, 0.2)"
    fill-quaternary: "rgba(116, 116, 128, 0.16)"
    fill-quinary: "rgba(116, 116, 128, 0.16)"
    separator: "rgba(60, 60, 67, 0.37)"
    separator-opaque: "#8E8E93"
    accent: "#1E6EF4"
    accent-background: "rgba(30, 110, 244, 0.12)"
    accent-label: "#000000"
    accent-prominent-label: "#FFFFFF"
    error: "#E9152D"
    error-background: "rgba(233, 21, 45, 0.12)"
    error-label: "#000000"
    error-prominent-label: "#FFFFFF"
    success: "#008932"
    success-background: "rgba(0, 137, 50, 0.12)"
    success-label: "#000000"
    success-prominent-label: "#FFFFFF"
    warning: "#C55300"
    warning-background: "rgba(197, 83, 0, 0.12)"
    warning-label: "#000000"
    warning-prominent-label: "#FFFFFF"
    info: "#1E6EF4"
    info-background: "rgba(30, 110, 244, 0.12)"
    info-label: "#000000"
    info-prominent-label: "#FFFFFF"
    dimming: "rgba(0, 0, 0, 0.2)"
    shadow: "rgba(0, 0, 0, 0.33)"
  dark-hc:
    label: "#FFFFFF"
    label-secondary: "rgba(235, 235, 245, 0.7)"
    label-tertiary: "rgba(235, 235, 245, 0.55)"
    label-quaternary: "rgba(235, 235, 245, 0.4)"
    label-quinary: "rgba(235, 235, 245, 0.2)"
    placeholder: "rgba(235, 235, 245, 0.7)"
    link: "#0984FF"
    background: "#000000"
    background-secondary: "#1C1C1E"
    background-tertiary: "#2C2C2E"
    grouped-background: "#000000"
    grouped-background-secondary: "#242426"
    grouped-background-tertiary: "#363638"
    fill: "rgba(120, 120, 128, 0.44)"
    fill-secondary: "rgba(120, 120, 128, 0.4)"
    fill-tertiary: "rgba(118, 118, 128, 0.32)"
    fill-quaternary: "rgba(118, 118, 128, 0.26)"
    fill-quinary: "rgba(118, 118, 128, 0.26)"
    separator: "rgba(84, 84, 88, 0.68)"
    separator-opaque: "#7C7C80"
    accent: "#5CB8FF"
    accent-background: "rgba(92, 184, 255, 0.24)"
    accent-label: "#FFFFFF"
    accent-prominent-label: "#000000"
    error: "#FF6165"
    error-background: "rgba(255, 97, 101, 0.24)"
    error-label: "#FFFFFF"
    error-prominent-label: "#000000"
    success: "#4AD968"
    success-background: "rgba(74, 217, 104, 0.24)"
    success-label: "#FFFFFF"
    success-prominent-label: "#000000"
    warning: "#FFA056"
    warning-background: "rgba(255, 160, 86, 0.24)"
    warning-label: "#FFFFFF"
    warning-prominent-label: "#000000"
    info: "#5CB8FF"
    info-background: "rgba(92, 184, 255, 0.24)"
    info-label: "#FFFFFF"
    info-prominent-label: "#000000"
    dimming: "rgba(0, 0, 0, 0.48)"
    shadow: "rgba(0, 0, 0, 0.33)"
  macos:
    light:
      label: "rgba(0, 0, 0, 0.85)"
      label-secondary: "rgba(0, 0, 0, 0.5)"
      label-tertiary: "rgba(0, 0, 0, 0.26)"
      label-quaternary: "rgba(0, 0, 0, 0.1)"
      label-quinary: "rgba(0, 0, 0, 0.05)"
      placeholder: "rgba(0, 0, 0, 0.5)"
      link: "#0068DA"
      background: "#FFFFFF"
      background-secondary: "#F9F9F9"
      background-tertiary: "#FFFFFF"
      grouped-background: "#F2F2F7"
      grouped-background-secondary: "#FFFFFF"
      grouped-background-tertiary: "#F2F2F7"
      fill: "rgba(0, 0, 0, 0.1)"
      fill-secondary: "rgba(0, 0, 0, 0.08)"
      fill-tertiary: "rgba(0, 0, 0, 0.05)"
      fill-quaternary: "rgba(0, 0, 0, 0.03)"
      fill-quinary: "rgba(0, 0, 0, 0.01)"
      separator: "rgba(0, 0, 0, 0.1)"
      accent-label: "rgba(0, 0, 0, 0.85)"
      error-label: "rgba(0, 0, 0, 0.85)"
      success-label: "rgba(0, 0, 0, 0.85)"
      warning-label: "rgba(0, 0, 0, 0.85)"
      info-label: "rgba(0, 0, 0, 0.85)"
    dark:
      label: "rgba(255, 255, 255, 0.85)"
      label-secondary: "rgba(255, 255, 255, 0.55)"
      label-tertiary: "rgba(255, 255, 255, 0.25)"
      label-quaternary: "rgba(255, 255, 255, 0.1)"
      label-quinary: "rgba(255, 255, 255, 0.05)"
      placeholder: "rgba(255, 255, 255, 0.55)"
      link: "#419CFF"
      background: "#1E1E1E"
      background-secondary: "#272727"
      background-tertiary: "#2F2F2F"
      grouped-background: "#1E1E1E"
      grouped-background-secondary: "#2C2C2E"
      grouped-background-tertiary: "#3A3A3C"
      fill: "rgba(255, 255, 255, 0.1)"
      fill-secondary: "rgba(255, 255, 255, 0.08)"
      fill-tertiary: "rgba(255, 255, 255, 0.05)"
      fill-quaternary: "rgba(255, 255, 255, 0.03)"
      fill-quinary: "rgba(255, 255, 255, 0.01)"
      separator: "rgba(255, 255, 255, 0.1)"
      accent-label: "rgba(255, 255, 255, 0.85)"
      error-label: "rgba(255, 255, 255, 0.85)"
      success-label: "rgba(255, 255, 255, 0.85)"
      warning-label: "rgba(255, 255, 255, 0.85)"
      info-label: "rgba(255, 255, 255, 0.85)"
    light-hc:
      label: "#000000"
      label-secondary: "rgba(0, 0, 0, 0.76)"
      label-tertiary: "rgba(0, 0, 0, 0.56)"
      label-quaternary: "rgba(0, 0, 0, 0.35)"
      label-quinary: "rgba(0, 0, 0, 0.15)"
      placeholder: "rgba(0, 0, 0, 0.76)"
      link: "#0068DA"
      background: "#FFFFFF"
      background-secondary: "#F9F9F9"
      background-tertiary: "#FFFFFF"
      grouped-background: "#EBEBF0"
      grouped-background-secondary: "#FFFFFF"
      grouped-background-tertiary: "#EBEBF0"
      fill: "rgba(0, 0, 0, 0.5)"
      fill-secondary: "rgba(0, 0, 0, 0.15)"
      fill-tertiary: "rgba(0, 0, 0, 0.1)"
      fill-quaternary: "rgba(0, 0, 0, 0.05)"
      fill-quinary: "rgba(0, 0, 0, 0.03)"
      separator: "rgba(0, 0, 0, 0.35)"
      accent-label: "#000000"
      error-label: "#000000"
      success-label: "#000000"
      warning-label: "#000000"
      info-label: "#000000"
    dark-hc:
      label: "#FFFFFF"
      label-secondary: "rgba(255, 255, 255, 0.7)"
      label-tertiary: "rgba(255, 255, 255, 0.5)"
      label-quaternary: "rgba(255, 255, 255, 0.3)"
      label-quinary: "rgba(255, 255, 255, 0.15)"
      placeholder: "rgba(255, 255, 255, 0.7)"
      link: "#419CFF"
      background: "#1E1E1E"
      background-secondary: "#272727"
      background-tertiary: "#2F2F2F"
      grouped-background: "#1E1E1E"
      grouped-background-secondary: "#363638"
      grouped-background-tertiary: "#444446"
      fill: "rgba(255, 255, 255, 0.5)"
      fill-secondary: "rgba(255, 255, 255, 0.15)"
      fill-tertiary: "rgba(255, 255, 255, 0.1)"
      fill-quaternary: "rgba(255, 255, 255, 0.05)"
      fill-quinary: "rgba(255, 255, 255, 0.03)"
      separator: "rgba(255, 255, 255, 0.3)"
      accent-label: "#FFFFFF"
      error-label: "#FFFFFF"
      success-label: "#FFFFFF"
      warning-label: "#FFFFFF"
      info-label: "#FFFFFF"
  roles:
    # The names the platforms draw with.
    primary: "{colors.light.accent}"
    on-primary: "{colors.light.accent-prominent-label}"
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
    textColor: "{colors.light.label}"
    backgroundColor: "{colors.light.background}"
  grouped-text:
    textColor: "{colors.light.label}"
    backgroundColor: "{colors.light.grouped-background-secondary}"
  # The system's own values reach 3 : 1, not 4.5, outside Increase Contrast. Use them for supporting or large text; what
  # everyone must read takes `label`. Raise these to 4.5 when the product brings its own colour.
  secondary-text:
    textColor: "{colors.light.label-secondary}"
    backgroundColor: "{colors.light.background}"
    minContrast: 3
  primary-action:
    textColor: "{colors.light.accent-prominent-label}"
    backgroundColor: "{colors.light.accent}"
    minContrast: 3
  error-text:
    textColor: "{colors.light.error}"
    backgroundColor: "{colors.light.background}"
    minContrast: 3
  error-banner:
    textColor: "{colors.light.error-label}"
    backgroundColor: "{colors.light.error-background}"
    over: "{colors.light.background}"
  success-banner:
    textColor: "{colors.light.success-label}"
    backgroundColor: "{colors.light.success-background}"
    over: "{colors.light.background}"
  warning-banner:
    textColor: "{colors.light.warning-label}"
    backgroundColor: "{colors.light.warning-background}"
    over: "{colors.light.background}"
  info-banner:
    textColor: "{colors.light.info-label}"
    backgroundColor: "{colors.light.info-background}"
    over: "{colors.light.background}"
---

<!-- native-app-designer 1.1.0 · layout 1 -->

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
