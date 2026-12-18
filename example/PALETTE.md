---
version: alpha
name: SimDrop
description: >-
  One palette shared by the iPhone app: a deep network blue for actions, a calm green for trust and live sessions,
  blue-grey tinted neutrals, and a pure black stage for the Simulator so nothing competes with the app under test.
colors:
  light:
    primary: "#0A54BC"
    on-primary: "#FFFFFF"
    primary-container: "#D8E7FA"
    on-primary-container: "#06203D"
    secondary: "#374A5F"
    on-secondary: "#FFFFFF"
    secondary-container: "#D9E2EE"
    on-secondary-container: "#0C1A26"
    tertiary: "#0A7048"
    on-tertiary: "#FFFFFF"
    sky-top: "#D9E2EE"
    sky-middle: "#BFCEE1"
    sky-bottom: "#9FB3CE"
    surface: "#EEF3F9"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#E5ECF5"
    surface-container: "#D9E2EE"
    surface-container-high: "#CCD8E7"
    surface-container-highest: "#BFCEE1"
    on-surface: "#0C1A26"
    on-surface-variant: "#374A5F"
    outline: "#4A5D72"
    outline-variant: "#C2CFE0"
    inverse-surface: "#121D2D"
    inverse-on-surface: "#EEF5FA"
    inverse-primary: "#6FAEFF"
    error: "#B52317"
    on-error: "#FFFFFF"
    error-container: "#FBE4E2"
    on-error-container: "#7A1009"
    success: "#0A7048"
    on-success: "#FFFFFF"
    warning: "#965A00"
    on-warning: "#FFFFFF"
    screen: "#000000"
    frame: "#050506"
  dark:
    primary: "#6FAEFF"
    on-primary: "#06203D"
    primary-container: "#13345D"
    on-primary-container: "#D8E7FA"
    secondary: "#BCCAD8"
    on-secondary: "#0C1A26"
    secondary-container: "#1E2E44"
    on-secondary-container: "#EEF5FA"
    tertiary: "#5AD6A0"
    on-tertiary: "#04291A"
    sky-top: "#0C1420"
    sky-middle: "#121D2D"
    sky-bottom: "#19293D"
    surface: "#0C1420"
    surface-container-lowest: "#080E17"
    surface-container-low: "#121D2D"
    surface-container: "#19293D"
    surface-container-high: "#22344D"
    surface-container-highest: "#2C415E"
    on-surface: "#EEF5FA"
    on-surface-variant: "#BCCAD8"
    outline: "#9FB0C2"
    outline-variant: "#2C4059"
    inverse-surface: "#EEF3F9"
    inverse-on-surface: "#0C1A26"
    inverse-primary: "#0A54BC"
    error: "#FFA59C"
    on-error: "#4A0B06"
    error-container: "#4A1916"
    on-error-container: "#FFD5D0"
    success: "#5AD6A0"
    on-success: "#04291A"
    warning: "#FFC56B"
    on-warning: "#3D2200"
    screen: "#000000"
    frame: "#050506"
typography:
  ios: {}
rounded:
  card: 16px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
motion:
  session-pill:
    purpose: "Reveal or auto-hide the compact Liquid Glass status pill over the live Simulator canvas"
    duration: "350ms"
    curve: "spring(duration: 0.35, bounce: 0.12)"
    reduced: "opacity crossfade 200ms"
  scanner-lock:
    purpose: "Confirm QR code detection before opening the live Simulator Session"
    duration: "280ms"
    curve: "spring(duration: 0.28, bounce: 0.18)"
    reduced: "immediate highlight border without scale"
components:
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
  error-text:
    textColor: "{colors.light.error}"
    backgroundColor: "{colors.light.surface}"
  error-banner:
    textColor: "{colors.light.on-error-container}"
    backgroundColor: "{colors.light.error-container}"
  success-text:
    textColor: "{colors.light.success}"
    backgroundColor: "{colors.light.surface}"
  warning-text:
    textColor: "{colors.light.warning}"
    backgroundColor: "{colors.light.surface}"
---

<!-- native-app-designer 1.0.0 · layout 1 -->

# SimDrop

The guide for whoever draws or builds anything of this product. The tokens above are the values; this prose says how
to use them. `kit/tokens.css` and the app's themes are generated from this file: change a value here, then generate
again (`kit.py palette`).

## Overview

A developer's utility: quiet, precise, trustworthy. Colour marks only what acts (primary blue) and what is safe or live
(green). Liquid Glass and the system own every bar; the product never paints its own chrome.

## Colors

- `primary` is the one colour of action: the Scan QR button, Connect pills, links. Never decoration.
- `success` and `tertiary` mean trusted or live, always with a word or symbol beside them, never colour alone.
- `screen` (pure black) is the Simulator stage and the camera sheet; content there is the app under test.
- Increased contrast follows the system: no extra `-hc` set yet, every pair above already passes 4.5:1.

## Typography

The platform's text styles only (Dynamic Type from xSmall to AX5). Fingerprints use `.caption.monospaced()` so they
can be compared character by character.

## Layout

The system's margins and list insets. Critical data (hostnames, SHA-256 fingerprints) spans the full row width and
never truncates; status stacks below it.

## Elevation & Depth

No custom shadows. Depth comes from Liquid Glass bars and grouped list backgrounds.

## Motion

Two moments only, both with a reduced-motion alternative: the session pill revealing over the canvas, and the QR lock
before opening the session.
