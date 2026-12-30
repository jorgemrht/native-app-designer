# The app icon

Read this whole when the icon is made or judged; nothing else is needed for it.

When the product has none, **offer it without being asked**: one idea per design, drawn in `options.html` with the palette's
variables, and the chosen one refined. It is delivered as **SVG**, because Apple and Android both ask for vectors where they
can be used: they stay sharp at every size and the systems move, light and tint the layers.

## The idea

One simple shape, readable at 29 points; no words unless they are the brand; no photos, screenshots, interface
pieces, hardware, SF Symbol or look-alike, and no Apple trademark, in the icon or in the app's name. The best one is the
product's own idea, which can then live inside the app too.

## The master

`docs/design/icon/app-icon.svg` (and `app-icon-dark.svg`, the same drawing in its dark colours):

- `viewBox="0 0 1024 1024"`, square corners: each system cuts its own shape. The background is opaque and covers everything.
- One `<g id>` per layer straight under `<svg>`, numbered from back to front with a meaningful name (`0-background`, `1-hills`,
  `2-sun`): the background and one to four more.
- Plain closed shapes with a flat fill or a simple gradient, on round coordinates; curves made of arcs, not traced. Text and
  strokes turned into outlines. No bitmap, filter, mask, shadow, shine, bevel or blur: the system adds the light.
- No thin lines or sharp points: nothing under about 24 units. What matters stays inside the central circle, 939 across, which
  no Android launcher cuts and which clears the Watch's circle; what touches an edge goes on 256 past it, and 342
  at the sides when there is an Apple TV.
- Prefer a few filled shapes that overlap to outlines: the overlap is what gives depth. The layers are delivered opaque; some
  transparency in a front one adds more, and is set in Icon Composer, where it shows with the glass (the script leaves it off).
- Neighbouring layers differ in lightness, not only in hue, so the clear and tinted versions still read.

## The files of each platform

`icon.py check` proves what can be read in the file, and `icon.py build` writes what each platform is built from. **Only the platforms
this design is for**: it reads them from `design.spec.json`, or from `--platforms` when there is none yet. An app that is only for
iPhone gets nothing for Android Studio or Google Play, and one only for Android gets nothing for Xcode; don't mention them either.

| | Files | Built with |
|---|---|---|
| iPhone, iPad, Mac | `apple/AppIcon.icon`, light and dark; a 1024 × 1024 SVG per layer beside it | Dragged into the Xcode project, named in the target's App Icon, and the empty `AppIcon` of the asset catalogue removed. It opens in Icon Composer, where glass and shadow are adjusted. The App Store's image comes from the build |
| Apple Watch | `watch/`: 1088 × 1088, cut in a circle. Never a black ground, which melts into the screen: lighten it | Icon Composer |
| Apple TV | `tvos/`: 800 × 480, two to five layers, the back one opaque. Keep what matters away from the edges: focus crops them, the front layers most. Any text on the top layer | An image stack in Xcode, which wants each layer as an image |
| Android | `android/res/`: vector drawables (foreground, background, monochrome; 108 × 108 dp, 66 safe) and the adaptive icon (Android 8, API 26, or later; an app that supports older ones needs PNGs too) | Copied over `app/src/main/res`, after removing the template's `ic_launcher*` in `drawable`, `drawable-v24`, `mipmap-anydpi*` and the `mipmap-*dpi` folders; the manifest names `@mipmap/ic_launcher` and `ic_launcher_round` |
| Google Play, with Android | `google-play/app-icon-512.png`, written by `capture.mjs --icon` | Uploaded square, 32-bit, with no shadow |

## Alternate icons

Alternate icons, on iPhone, iPad and Apple TV, are chosen in the app's own settings. Each is plainly the same app, cannot be taken for
another, and on iPhone and iPad has its own dark, clear and tinted versions.

## Two rarer places

CarPlay repeats the iPhone's icon, at 120 × 120 and 180 × 180 px, never on black. A Messages extension has its own, with
square corners: 148 × 110, 143 × 100, 120 × 90, 64 × 48 and 54 × 40 px at @2x, 58 × 58 for Settings and 1024 × 1024 for the store.

## One colour

Android's themed icon keeps only what is opaque. The script paints each layer in one tint, so a detail inside a
layer (a stripe on a tower) is lost and the front layer comes out strongest. When that spoils it, draw `app-icon-mono.svg`:
no background, one colour, details as gaps, the subject solid and what goes with it (a beam) lighter by `fill-opacity`. `icon.py check` reads that file too.

## Look at it

**Look at it**: `capture.mjs <docs/design> <out> --icon` cuts it as each system does, from 256 to 29, light and dark. If at 29 it is
a blot, or the row without colour is one flat shape, take pieces away or part the layers in lightness (a phone draws those 29 points with two or three times the pixels, so the real one is a little kinder).
On a Mac with Xcode, `ictool`, inside Icon Composer, draws the clear and tinted versions from the `.icon`, and `actool` proves it builds.

## Only the icon

When that is all they ask for, don't open the other stages: no `options.html`, `PALETTE.md` or screens.
Colours or an idea they already gave are fixed; when no dark colours were given, deepen the ground and keep the subject's own hues,
bright enough to lead, and say they are yours. Draw three compositions of the idea as `icon/option-1.svg`, `-2`, `-3` and look at them
side by side with `capture.mjs <docs/design> <out> --icon --compare`: show them if the choice is open, or choose, if they asked for no
questions, say what you rejected and take the other two out. Look at the one chosen at 1024 too, where a kink in a curve shows. Leave
`icon/` with the files above and a short `icon/README.md`: the idea, the colours, the steps of the table for their platforms and what
nobody has checked. The reply opens with what is in the folder; the review's status line is for screens.
