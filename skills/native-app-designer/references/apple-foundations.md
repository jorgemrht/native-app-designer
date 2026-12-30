# Apple foundations: type, colour, materials, layout, symbols, icons, motion, images

> Scope: iPhone (iOS), iPad (iPadOS) and Mac (macOS); other platforms only where a number is shared. The numbers are
> for iOS, iPadOS and macOS 27 (Xcode 27.3). The full type tables are in `assets/data/apple-type.json`; the system
> colour values in `assets/data/apple-colors.json`; the 42 roles a palette
> is written with, in `assets/data/apple-palette.json`. «(not certain)» marks what Apple leaves open.

## Contents
- Typography: system fonts, text styles, Dynamic Type, weights, tracking, minimum sizes
- Colour: system and semantic colours, accent, Liquid Glass colour, brand colour
- Dark Mode
- Materials and Liquid Glass
- Layout: safe areas, margins, size classes, alignment, device sizes
- SF Symbols
- Interface icons
- App icons
- Motion
- Images
- Platform character: iPhone, iPad, Mac
- Design principles
- Not certain: say so when a design depends on it
- Which devices the design offers

## Typography

**System fonts**
- San Francisco (SF) is the sans-serif family: SF Pro, SF Compact, SF Arabic, SF Armenian, SF Georgian, SF Hebrew, SF
  Mono; rounded variants exist for all but SF Mono. New York (NY) is the serif family.
- iOS and iPadOS: system font SF Pro; apps may also use NY. macOS: SF Pro; NY only for Mac Catalyst apps.
- Both families are variable fonts with *dynamic optical sizes*: the system interpolates glyphs to each point size, so
  no discrete Text/Display choice is needed in a running app.
- Weights run Ultralight to Black; SF also has widths including Condensed and Expanded. SF Symbols share the nine
  weights. In SwiftUI: `Font.Weight` ultraLight, thin, light, regular, medium, semibold, bold, heavy, black;
  `Font.Width` compressed, condensed, standard, expanded; `Font.Design` default, serif (NY), rounded, monospaced.
- Never embed the system fonts; reach them through `Font.Design`.

**Sizes and legibility**
| Platform | Default size | Minimum size |
|---|---|---|
| iOS, iPadOS | 17 pt | 11 pt |
| macOS | 13 pt | 10 pt |
- Avoid Ultralight, Thin and Light; prefer Regular, Medium, Semibold, Bold. A thin custom font needs sizes above the
  recommended ones.
- Few typefaces; hierarchy by weight, size and colour, kept when text size changes.

**Text styles.** A text style fixes weight, size and leading for each text size. Eleven styles on iOS/iPadOS and macOS:
Large Title, Title 1, Title 2, Title 3, Headline, Body, Callout, Subhead(line), Footnote, Caption 1, Caption 2 (SwiftUI
`largeTitle, title, title2, title3, headline, body, callout, subheadline, footnote, caption, caption2`).
- `Font.TextStyle` also has `extraLargeTitle` and `extraLargeTitle2`, visionOS styles for editorial layouts that also
  compile on iOS and iPadOS. Do not design with them for iPhone or Mac.
- At the default iOS size (Large): Large Title 34/41, Title 1 28/34, Title 2 22/28, Title 3 20/25, Headline 17/22
  Semibold, Body 17/22, Callout 16/21, Subhead 15/20, Footnote 13/18, Caption 1 12/16, Caption 2 11/13 (size/leading pt,
  Regular unless noted).
- macOS built-in styles: Large Title 26/32, Title 1 22/26, Title 2 17/22, Title 3 15/20, Headline 13/16 **Bold**, Body
  13/16, Callout 12/15, Subheadline 11/14, Footnote 10/13, Caption 1 10/13, Caption 2 10/13 **Medium**.
- *Emphasized* weight (the bold trait, SwiftUI `bold()`): on iOS, Bold for Large Title, Title 1 and Title 2, Semibold
  from Title 3 down; on macOS Headline goes to Heavy and Caption 1 to Medium.
- Leading (`Font.leading(_:)`): looser in wide columns and long passages; tighter only for two lines where height is
  short, as in a row; never tight for three or more.
- macOS also has dynamic system font variants matching controls (control content, label, menu, menu bar, message,
  palette, title, tool tips, user, user fixed pitch, system, bold system).

**Dynamic Type**
- Exists on iOS, iPadOS, tvOS, visionOS, watchOS. **macOS does not support Dynamic Type.**
- Sizes, in order: xSmall, Small, Medium, Large (default), xLarge, xxLarge, xxxLarge, then the larger accessibility
  sizes AX1-AX5 (SwiftUI `DynamicTypeSize` `.accessibility1`…`.accessibility5`; `isAccessibilitySize`).
- At AX5 Body reaches 53/62 pt and Large Title 60/70 pt; every cell is in the JSON.
- Layout must adapt at every size: stack inline items above/below text, grow rows, reduce columns, keep hierarchy and
  primary items at the top, minimise truncation (show as much at AX5 as at xxxLarge), grow meaningful icons with the
  text (SF Symbols do it).
- Not everything must grow: content people care about grows; chrome like tab titles need not.
- Custom fonts must implement Dynamic Type and Bold Text themselves.

**Tracking.** The running system adjusts tracking per point size; mockups in a design tool may need it set by hand.
Selected SF Pro values (the same on iOS/iPadOS and macOS): 11 pt +0.06, 12 pt 0, 13 pt −0.08, 15 pt −0.23, 16 pt −0.31,
17 pt −0.43, 20 pt −0.45, 22 pt −0.26, 28 pt +0.38, 34 pt +0.40 (points). SF Pro Rounded and New York have values of
their own.

## Colour

**System colours.** Red, orange, yellow, green, mint, teal, cyan, blue, indigo, purple, pink, brown, plus grays. Each
has default and increased-contrast variants for light and dark (values in the JSON). SwiftUI `Color` offers these plus
`gray`, `black`, `white`, `clear`, and the semantic `primary`, `secondary`, `accentColor`.
- **Do not hard-code the values**: they are reference for design and may change between releases; use the colour APIs.
- Values changed with Liquid Glass (OS 26): e.g. blue light is now 0,136,255. A palette copied from older references is
  stale.
- iOS/iPadOS grays: systemGray…systemGray6 (UIKit); SwiftUI has only `Color.gray` (= systemGray).

**Semantic (dynamic) colours, iOS/iPadOS** — defined by purpose, never redefined (no separator as text, no secondary
label as background).
| Need | Use |
|---|---|
| Screen background, plain list | systemBackground → secondary → tertiary (overall view → group → group within group) |
| Grouped list/form | systemGroupedBackground → secondaryGrouped → tertiaryGrouped |
| Primary / secondary / tertiary / quaternary text | label, secondaryLabel, tertiaryLabel, quaternaryLabel |
| Placeholder in fields | placeholderText |
| Hairline that lets content show / that hides it | separator / opaqueSeparator |
| Link text | link |

**macOS** has its own set (labelColor…quaternaryLabelColor, controlAccentColor, controlBackgroundColor, controlColor,
windowBackgroundColor, textBackgroundColor, selectedContentBackgroundColor, unemphasizedSelected…, separatorColor,
gridColor, findHighlightColor, keyboardFocusIndicatorColor, alternatingContentBackgroundColors,
underPageBackgroundColor, and more).
- macOS accent: an app's accent colour shows only when the person's accent setting is *multicolor*; any other choice
  replaces it, except fixed-colour sidebar icons.

**Tint and accent on iOS/iPadOS.** The app accent colour goes on the *background* of prominent buttons (as the Done
button); the selected tab item takes it on its symbol and label, not a background; also badges and status.
- **The colour that says «this can be tapped» is never on what does nothing.** If links and borderless buttons use the
  accent, headings, figures and decorative icons use neither it nor a near neighbour.

**Liquid Glass colour** (iOS, iPadOS, macOS 26+)
- Glass has no colour of its own; it takes colour from what is behind. It can be tinted ("stained glass") for emphasis,
  as the system does for prominent buttons.
- Small elements (toolbars, tab bars) switch between light and dark glass with the content below; their symbols and text
  are monochrome by default. Large elements (sidebars) are more opaque.
- Colour sparingly: tint the background of one primary action, never the background of several controls. Over colourful
  content prefer monochrome bars or a clearly different accent. Keep the resting state (top of a scroll) legible.
- **Where brand colour belongs**: mostly in the content layer, where it scrolls under the glass and is picked up
  dynamically; on controls only for primary actions and status (unread badges, selected tab).
- Supply light and dark (and increased-contrast) variants for every custom colour, even in a single-appearance app,
  because glass adapts.

**Inclusive colour.** Never colour alone for meaning, state or interactivity; colour meanings vary by culture. Gain and
loss depend on the market: in Chinese a rising price is red and a falling one green. A design with money or trends in
several languages makes that pair a value of the locale, with an arrow or a sign beside it.

**Colour management.** sRGB is right for most displays; Display P3 for wide colour (16 bits per channel, PNG); provide
per-space variants when P3 shades merge on sRGB. Prefer the system colour picker.

## Dark Mode
- People expect every app to follow the system setting; **do not offer an app-only appearance switch**. Auto mode can
  switch while the app runs.
- Dark palettes are not inversions; use semantic colours, and Color Set assets with light and dark variants for custom
  colours.
- Contrast at least 4.5:1; aim for 7:1 for custom colours, especially small text. Test with Increase Contrast and Reduce
  Transparency on, alone and together.
- iOS/iPadOS dark backgrounds come in *base* and *elevated* sets; the system switches to elevated for sheets, popovers
  and multitasking. Prefer system backgrounds so this works.
- Look at every full-colour image, illustration and icon on both grounds. Keep one asset if it works on both; if an edge
  or its dark parts sink into the ground, adjust it or make a second one. Darken white-background images slightly.
- A permanently dark UI is acceptable in rare cases, e.g. immersive media.
- macOS desktop tinting (graphite accent): add a little transparency to neutral custom component backgrounds only.

## Materials and Liquid Glass
- Version: Liquid Glass and its APIs (`glassEffect`, `Glass`, `GlassEffectContainer`, `.glass` button styles,
  `backgroundExtensionEffect`, `ConcentricRectangle`) arrived in OS 26 and are baseline on the 27+ floor; standard
  materials date from 15/12.
- Two kinds: **Liquid Glass** forms a functional layer of controls and navigation floating above content; **standard
  materials** (blur, vibrancy) separate things *within* the content layer.
- **Adopts it by itself**: standard bars, sheets, popovers and controls from SwiftUI, UIKit, AppKit —
  NavigationStack/NavigationSplitView bars, toolbars, tab bars, split views and sidebars, inspectors, sheets and action
  sheets, menus. Remove custom backgrounds from them.
- **Never in the content layer** (app backgrounds, cards, lists). Exception: transient controls such as sliders and
  toggles take glass while being touched.
- **Custom glass sparingly**, only on the most important functional elements (`glassEffect(_:in:)`,
  `GlassEffectContainer`, button styles `.glass` / `.glassProminent`).
- Variants: **regular** blurs and adjusts luminosity; default for most system components and for anything with much text
  (alerts, sidebars, popovers). **clear** is highly translucent; only over visually rich media (photos, video). Over
  bright media add a dark dimming layer of 35 % opacity; not needed over dark content or AVKit's own controls.
  `identity` applies no glass. `tint(_:)` colours it; `interactive(_:)` makes it react to touch.
- Scroll edge effects (not a solid bar background) separate bars from content; full-screen backgrounds extend under
  bars, sidebars and inspectors; `backgroundExtensionEffect()` mirrors and blurs an image beneath a sidebar.
- Sheets get a larger corner radius; half sheets are inset and become more opaque when expanded. Use concentric shapes
  (`ConcentricRectangle`, `.concentric(minimum:)`, `.containerShape(_:)`, and OS 27
  `GeometryProxy.concentricCornerRadii`) inside glass containers; `GlassEffectContainer(spacing:)` groups adjacent glass
  shapes and `glassEffectUnion(id:namespace:)` merges controls while keeping separate VoiceOver items.
- **Accessibility settings**: both variants change when people pick a preferred glass look, Reduce Transparency or
  Increase Contrast; standard components and `glassEffect` adapt automatically (do **not** invent a custom opaque
  fallback for `glassEffect` under Reduce Transparency; opaque fallbacks apply to custom non-glass translucent
  backgrounds).
- Standard materials on iOS/iPadOS: ultraThin, thin, regular (default), thick; thicker = more contrast, thinner = more
  context. Put vibrant label/fill/separator colours on them; avoid quaternary label on thin and ultraThin. Choose by
  meaning, not by look. macOS: NSVisualEffectView materials, blending behind-window or within-window.
- No way to keep the pre-glass look on the current SDK: `UIDesignRequiresCompatibility` was a temporary key, and the
  system ignores it when building for iOS, iPadOS or macOS 27 or later.

## Layout
- **Hierarchy**: most important items at the top and leading side; align to make scanning easy; indent for
  subordination; group with space, containers or separators; progressive disclosure.
- **Controls vs content**: let Liquid Glass and scroll edge effects separate controls; no solid or semi-opaque colour
  under controls.
- **Safe area**: the region not covered by hardware (Dynamic Island, camera housing) or by bars (status, toolbar, tab
  bar). Always respect it. Layout guides give standard margins and a readable text width.
- **Margins**: the system defines the margins and the readable width, without fixed constants;
  OS 27.1 exposes `contentMargins(for: .container, edges:)` (16–20 pt on iPhone, asymmetric beside iPhone Duo's
  vertical bar). Draw margins from system guides, not a fixed number.
- **Size classes** (iOS/iPadOS): compact or regular, per axis. Decide layout by size class, never by device or
  orientation; consider every combination (iPad windows, Slide Over, iPhone Mirroring on Mac can produce any). Keep
  functionality identical across size classes; show more of it when wider (e.g. tab bar → sidebar); keep the layout
  familiar to the idiom.
- Adapt to: size classes, screen sizes, orientation and aspect ratio, Dynamic Island, external displays, Display Zoom,
  resizable windows on iPad and Mac, text size, RTL, locale formats, **text length**.
- macOS: no controls or critical information at the bottom of a window (it often goes off-screen); nothing behind the
  camera housing.
- **Device sizes**: there is **no official device-size table** to design against. The ones this skill draws are under
  «Which devices the design offers».

## SF Symbols
- Thousands of symbols aligned with SF; availability depends on OS version (a symbol from a newer year is missing on
  older systems). Never use symbols, or look-alikes, in app icons, logos or trademarks.
- **Weights**: nine, ultralight to black, matching SF weights; match the adjacent text. **Scales**: small, medium
  (default), large, relative to SF cap height (`imageScale`).
- **Rendering modes**: monochrome (one colour); hierarchical (one colour, opacity per layer, for depth); palette (one
  colour per layer, two or more); multicolor (intrinsic colours, e.g. green leaf, red trash.slash). Automatic gives each
  symbol's preferred mode; check legibility per context. System colours keep symbols adaptive.
- **Gradients** (SF Symbols 7+): linear gradient from one source colour, any mode; best at large sizes.
- **Variable color**: shows a changing value (strength, capacity) by layer thresholds 0-100 %; for change, not depth.
- **Variants and where each belongs**
| Variant | Use |
|---|---|
| Outline (most common) | toolbars, lists, beside text |
| Fill | iOS tab bars, swipe actions, selection with accent colour |
| Slash | unavailable / off |
| Enclosed (circle, square, rectangle) | legibility at small sizes |
| Language/script variants | adapt automatically to the device language (Latin, Arabic, Hebrew, Hindi, Thai, CJK, Cyrillic, Devanagari…) |
Often the container picks the variant: tab bar → fill, toolbar → outline.
- **Animations**: appear, disappear, bounce, scale, pulse, variable color, replace (down-up, up-up, off-up; Magic
  Replace by default for related shapes), wiggle, breathe, rotate, draw on/off (SF Symbols 7+). Use with a clear
  purpose, judiciously, in the app's tone.
- **Custom symbols**: start from an exported template; match detail, weight, alignment, perspective; annotate layers;
  use the component library for badges/enclosures; provide an accessibility label; never alter Apple-product symbols nor
  draw Apple hardware.

## Interface icons
- Highly simplified, familiar metaphors; consistent size, detail, stroke weight and perspective; match weight to
  adjacent text; optical centring with padding.
- No selected-state version for icons in standard bars and buttons; the system draws selection.
- Text in an icon only when essential, localised; abstract text gets an RTL version. Vector (PDF/SVG) for custom icons,
  or a custom SF Symbol. Accessibility label for every custom icon. No Apple hardware replicas.
- Standard symbols for common actions: Copy `document.on.document`, Paste `document.on.clipboard`, Done/Save
  `checkmark`, Cancel/Close `xmark`, Delete `trash`, Undo `arrow.uturn.backward`, Redo `arrow.uturn.forward`, Compose
  `square.and.pencil`, Duplicate `plus.square.on.square`, Rename `pencil`, Move/Folder `folder`, Attach `paperclip`, Add
  `plus`, More `ellipsis`, Select `checkmark.circle`, Search `magnifyingglass`, Find `text.page.badge.magnifyingglass`,
  Filter `line.3.horizontal.decrease`, Share/Export `square.and.arrow.up`, Print `printer`, Account/Profile
  `person.crop.circle`, Like/Dislike `hand.thumbsup`/`hand.thumbsdown`, Archive `archivebox`, Calendar `calendar`, Alarm
  `alarm`.
- For editors: Cut `scissors`, `bold`, `italic`, `underline`, `textformat.superscript`, `textformat.subscript`,
  `text.alignleft`, `text.aligncenter`, `text.justify`, `text.alignright`; to front and to back
  `square.3.layers.3d.top.filled` and `.bottom.filled`; one step, `square.2.layers.3d.top.filled` and `.bottom.filled`.
- macOS document icons: background fill + centre image (half the canvas, ~10 % margin, image ~80 %) + short term;
  nothing important top-right (folded corner); sizes 16 to 512 pt @1x/@2x. Fewer and thicker lines at middle sizes, none
  at 16 px.

## App icons
- **Canvas**: iOS, iPadOS, macOS **1024×1024 px**, square layers; the system masks to a rounded rectangle. (watchOS
  1088×1088 circular, visionOS 1024×1024 circular, tvOS 800×480.) Provide unmasked square layers; pre-masked layers
  spoil highlights. Keep primary content centred.
- **Layers**: a background plus one or more foreground layers; the system adds Liquid Glass (specular highlights,
  refraction, translucency), different between OS versions. Build in Icon Composer: background as solid or gradient,
  foreground layers as vector (SVG/PDF; PNG for raster/mesh gradients), text outlined; clearly defined edges, no
  feathering; vary opacity for depth; group layers to tune glass per group.
- **Formats**: layered Icon Composer file (recommended) or a flat bitmap; from a bitmap the system tries to split
  foreground from background and applies glass only to large simple shapes, not to text or thin lines.
- **Appearances**: default, dark, clear light, clear dark, tinted light, tinted dark. The system generates those you
  don't provide. Keep the same features in all; base dark on the light design; dark, clear and tinted are more subdued.
  Alternate icons need their own dark, clear and tinted variants and pass App Review.
- **Must not**: system-style effects baked in (highlights, shadows, bevels, blurs, glows); photos; screenshots or
  replicas of UI components; Apple hardware; non-essential words ("Watch", "Play", "New"); very thin lines and sharp
  corners. Text only if essential to the brand. Simple background, few shapes, consistent across platforms.
- Colour spaces: sRGB, Gray Gamma 2.2, Display P3.

## Motion
- System components already move, and adapt to accessibility settings and input (glass reacts more strongly to touch
  than to a trackpad).
- Purposeful only; never the only carrier of information (add haptics, audio); realistic and consistent with the gesture
  (dismiss the way it came); brief and precise feedback; avoid motion on frequent interactions; let people cancel or
  interrupt; consider animated SF Symbols.
- **Reduce Motion** asks for: fewer automatic and repetitive animations (zoom, scale, peripheral motion); tighter
  springs with less bounce; animations tied directly to gestures; no animated depth (z-axis) changes; fades instead of
  x/y/z transitions; no animating into or out of blur. `accessibilityReduceMotion` on: no large animations, least of all
  those that simulate the third dimension.
- **SwiftUI defaults**
| API | Values |
|---|---|
| `Animation.default` | spring(response: 0.55, dampingFraction: 1.0, blendDuration: 0); before iOS 17 / macOS 14 it was easeInOut |
| `spring(duration:bounce:blendDuration:)` | defaults duration 0.5, bounce 0.0, blendDuration 0; bounce 0 = critically damped, up to 1.0, down to −1.0 (overdamped) |
| `spring(response:dampingFraction:blendDuration:)` | defaults 0.5, 0.825, 0 |
| `smooth` | a preset duration and no bounce — numbers not certain |
| `snappy` | a small bounce — numbers not certain |
| `bouncy` | a larger bounce — numbers not certain |
| `interactiveSpring`, `interpolatingSpring`, `easeIn/Out/InOut`, `linear` | exist; defaults not certain |
`smooth`, `snappy`, `bouncy` take `duration` and `extraBounce`. `Spring` (iOS 17+, macOS 14+) has the same three
presets. Duration is a *perceptual* duration (≈ settling time).

## Images
- Points are abstract; scale factors: **iOS @2x and @3x; iPadOS and watchOS @2x; macOS and tvOS @1x and @2x**. Design at
  1x on whole-point control points, scale up.
- Formats: de-interlaced PNG for bitmaps (8-bit palette if 24-bit not needed); JPEG or HEIC for photos; PDF or SVG for
  flat and interface icons. Embed a colour profile; test on real devices.
- Text over an image needs a layer or a shadow behind it that guarantees contrast. An image that does something is a
  `Button` with the image, not an image with a tap. For an icon, a symbol before a bitmap. An image sequence keeps one
  size.
- Background art keeps its proportions and scales to fill. Supply image beyond the usual crop, with nothing essential
  near the edges: windows can be very wide or very tall.
- RTL: do not flip photos or artwork; reverse the order of images when order means something.

## Platform character: iPhone, iPad, Mac
- **iPhone**: medium display, held in one or two hands, 1-2 ft away; touch, keyboard, voice. Few controls on screen,
  secondary actions discoverable; adapt to orientation, Dark Mode, Dynamic Type; put reachable controls in the middle
  and bottom; support swipe back and row swipes. With permission, use what the device already knows (payment,
  biometrics, location) instead of asking people to type it.
- **iPad**: large display, held or on a stand, within about 3 ft; touch, keyboard, trackpad, Pencil, voice, often
  combined. Elevate content, minimise modals and full-screen transitions, size density by distance and input, adapt to
  multitasking and to running on macOS. Controls on the canvas sit within reach of the hands that hold it, without
  covering the content. iPadOS windows resize continuously and iPadOS has a menu bar.
- **Mac**: large displays, stationary, keyboard and pointer first; touch on Macs with a touch display is for brief,
  deliberate actions. Fewer nesting levels and modals, resizable windows and full screen, every command in the menu bar,
  keyboard shortcuts, precise input, customisable toolbars; for touch, larger tap targets and controls that expand on
  touch while keeping control size and density for pointer use.

## Design principles
Eight, for weighing a decision when no rule settles it: **purpose** (what matters most, done very well), **agency**
(people act their way, leave flows, recover from mistakes), **responsibility** (privacy, honest about what it does),
**familiarity** (known concepts, consistency, clear feedback), **flexibility** (every person, input and size; when a
window narrows, a device opens or the design changes platform, content and controls stay where people expect them and
the change is eased), **simplicity** (nothing unnecessary; not minimalism), **craft** (every detail, kept current),
**delight** (a chosen feeling, never decoration in the way of the task). Don't argue from «clarity, deference, depth»:
these replace it.

## Not certain: say so when a design depends on it

- Numeric margins and device screen sizes for iPhone, iPad and Mac: no official figures.
- How Liquid Glass looks under Reduce Transparency and Increase Contrast, beyond some effects being removed or changed.
- Durations and bounce values of `smooth`, `snappy` and `bouncy`.

## Which devices the design offers

The studio's device selector holds the **last two generations** that run the OS floor, one frame per screen size: models
that share a size are one entry, and an older model with the same size adds nothing. Apple TV is one frame. Apple Watch
is the largest and the smallest current case (46 mm and 40 mm); the person is not asked to pick a model. The list is in
`kit/pd.js`, with the point sizes of the Xcode 27.3 device types: update them when Apple ships new hardware.
A project narrows it with `devices` in the page's configuration.
