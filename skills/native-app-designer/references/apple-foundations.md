# Apple foundations: type, colour, materials, layout, symbols, icons, motion, images

> Distilled from official sources, fetched 2026-11-30. Status: reviewed 2026-12-01 by a second reader and corrected at the sources.
> Scope: iPhone (iOS), iPad (iPadOS) and Mac (macOS). Other platforms only where a number is shared.
> The HIG pages carry no OS version number; the current releases at the time of fetching are iOS, iPadOS and
> macOS 27 (Xcode 27.3) [Unchecked: not stated on these pages]. The full type tables are in
> `assets/data/apple-type.json`; the system colour values in `assets/data/apple-colors.json`.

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
- What changed recently
- Not found or unchecked

## Sources
| Key | Page | URL | Change log or version | Fetched |
|---|---|---|---|---|
| typography | HIG Typography | https://developer.apple.com/design/human-interface-guidelines/typography | last entry Dec 16, 2025 | 2026-11-30 |
| color | HIG Color | https://developer.apple.com/design/human-interface-guidelines/color | last entry Dec 16, 2025 | 2026-11-30 |
| dark-mode | HIG Dark Mode | https://developer.apple.com/design/human-interface-guidelines/dark-mode | last entry Aug 6, 2024 | 2026-11-30 |
| materials | HIG Materials | https://developer.apple.com/design/human-interface-guidelines/materials | last entry Sep 9, 2025 | 2026-11-30 |
| layout | HIG Layout | https://developer.apple.com/design/human-interface-guidelines/layout | last entry Sep 9, 2026 | 2026-11-30 |
| sf-symbols | HIG SF Symbols | https://developer.apple.com/design/human-interface-guidelines/sf-symbols | last entry Jul 28, 2025 (SF Symbols 7) | 2026-11-30 |
| icons | HIG Icons | https://developer.apple.com/design/human-interface-guidelines/icons | last entry Jun 9, 2025 | 2026-11-30 |
| app-icons | HIG App icons | https://developer.apple.com/design/human-interface-guidelines/app-icons | last entry Oct 28, 2026 | 2026-11-30 |
| images | HIG Images | https://developer.apple.com/design/human-interface-guidelines/images | last entry Dec 16, 2025 | 2026-11-30 |
| motion | HIG Motion | https://developer.apple.com/design/human-interface-guidelines/motion | last entry Sep 9, 2025 | 2026-11-30 |
| branding | HIG Branding | https://developer.apple.com/design/human-interface-guidelines/branding | last entry Sep 9, 2026 | 2026-11-30 |
| d-ios | HIG Designing for iOS | https://developer.apple.com/design/human-interface-guidelines/designing-for-ios | no change log | 2026-11-30 |
| d-ipados | HIG Designing for iPadOS | https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados | no change log | 2026-11-30 |
| d-macos | HIG Designing for macOS | https://developer.apple.com/design/human-interface-guidelines/designing-for-macos | last entry Oct 28, 2026 | 2026-11-30 |
| hig | HIG index | https://developer.apple.com/design/human-interface-guidelines | — | 2026-11-30 |
| whatsnew | What's new | https://developer.apple.com/design/whats-new/ | — | 2026-11-30 |
| liquid-glass | Adopting Liquid Glass | https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass | "latest SDKs"; Glass type 26.0+ | 2026-11-30 |
| glass | SwiftUI Glass | https://developer.apple.com/documentation/swiftui/glass | iOS/iPadOS/macOS 26.0+ | 2026-11-30 |
| font | SwiftUI Font, Font.TextStyle, Design, Weight, Width | https://developer.apple.com/documentation/swiftui/font | iOS 13+, macOS 10.15+; Width iOS 16+, macOS 13+ | 2026-11-30 |
| dts | SwiftUI DynamicTypeSize | https://developer.apple.com/documentation/swiftui/dynamictypesize | iOS 15+, macOS 12+ | 2026-11-30 |
| animation | SwiftUI Animation (+ default, smooth, snappy, bouncy, spring pages) | https://developer.apple.com/documentation/swiftui/animation | iOS 13+, macOS 10.15+ | 2026-11-30 |
| spring | SwiftUI Spring | https://developer.apple.com/documentation/swiftui/spring | iOS 17+, macOS 14+ | 2026-11-30 |
| colorapi | SwiftUI Color | https://developer.apple.com/documentation/swiftui/color | iOS 13+, macOS 10.15+ | 2026-11-30 |
| accessibility | HIG Accessibility | https://developer.apple.com/tutorials/data/design/human-interface-guidelines/accessibility.md | last entry Jun 9, 2025 | 2026-12-01 |
| rtl | HIG Right to left | https://developer.apple.com/design/human-interface-guidelines/right-to-left | no change log | 2026-11-30 (read for `apple-accessibility-writing.md`) |
| plist | UIDesignRequiresCompatibility (Info.plist) | https://developer.apple.com/documentation/bundleresources/information-property-list/uidesignrequirescompatibility.md | iOS, iPadOS, macOS 26+ | 2026-12-01 |
| avail | Availability table | `availability.md` (this folder): first versions copied from each symbol's page | — | 2026-12-01 |

The developer-documentation pages (liquid-glass to colorapi) were read through WebFetch's summarising model, which
quoted them; a phrase may be paraphrased. Every HIG page was read as Markdown. The color page was re-read on
2026-12-01 (blue light 0,136,255 confirmed).

## Typography

**System fonts**
- San Francisco (SF) is the sans-serif family: SF Pro, SF Compact, SF Arabic, SF Armenian, SF Georgian, SF Hebrew, SF Mono; rounded variants exist for all but SF Mono. New York (NY) is the serif family. [Guideline · typography]
- iOS and iPadOS: system font SF Pro; apps may also use NY. macOS: SF Pro; NY only for Mac Catalyst apps. [Guideline · typography]
- Both families are variable fonts with *dynamic optical sizes*: the system interpolates glyphs to each point size, so no discrete Text/Display choice is needed in a running app. [Guideline · typography]
- Weights run Ultralight to Black; SF also has widths including Condensed and Expanded. SF Symbols share the nine weights. [Guideline · typography] In SwiftUI: `Font.Weight` ultraLight, thin, light, regular, medium, semibold, bold, heavy, black; `Font.Width` compressed, condensed, standard, expanded; `Font.Design` default, serif (NY), rounded, monospaced. [API · font]
- Never embed the system fonts; reach them through `Font.Design`. [Guideline · typography]

**Sizes and legibility**
| Platform | Default size | Minimum size |
|---|---|---|
| iOS, iPadOS | 17 pt | 11 pt |
| macOS | 13 pt | 10 pt |
[Guideline · typography]
- Avoid Ultralight, Thin and Light; prefer Regular, Medium, Semibold, Bold. A thin custom font needs sizes above the recommended ones. [Guideline · typography]
- Few typefaces; hierarchy by weight, size and colour, kept when text size changes. [Guideline · typography]

**Text styles.** A text style fixes weight, size and leading for each text size. Eleven styles on iOS/iPadOS and macOS: Large Title, Title 1, Title 2, Title 3, Headline, Body, Callout, Subhead(line), Footnote, Caption 1, Caption 2 (SwiftUI `largeTitle, title, title2, title3, headline, body, callout, subheadline, footnote, caption, caption2`). [Guideline · typography] [API · font]
- `Font.TextStyle` also lists `extraLargeTitle` and `extraLargeTitle2`; the HIG presents them as visionOS styles for editorial layouts. The case page lists iOS/iPadOS/visionOS availability. Do not design with them for iPhone or Mac. [API · font] [Inferred]
- At the default iOS size (Large): Large Title 34/41, Title 1 28/34, Title 2 22/28, Title 3 20/25, Headline 17/22 Semibold, Body 17/22, Callout 16/21, Subhead 15/20, Footnote 13/18, Caption 1 12/16, Caption 2 11/13 (size/leading pt, Regular unless noted). [Guideline · typography]
- macOS built-in styles: Large Title 26/32, Title 1 22/26, Title 2 17/22, Title 3 15/20, Headline 13/16 **Bold**, Body 13/16, Callout 12/15, Subheadline 11/14, Footnote 10/13, Caption 1 10/13, Caption 2 10/13 **Medium**. [Guideline · typography]
- *Emphasized* weight (the bold trait, SwiftUI `bold()`): Bold for the three titles on iOS; Semibold for the rest; on macOS Headline goes to Heavy and Caption 1 to Medium. Added Dec 16, 2025. [Guideline · typography]
- Leading can be loosened or tightened with symbolic traits (`Font.leading(_:)`); avoid tight leading for three or more lines. [Guideline · typography]
- macOS also has dynamic system font variants matching controls (control content, label, menu, menu bar, message, palette, title, tool tips, user, user fixed pitch, system, bold system). [Guideline · typography]

**Dynamic Type**
- Exists on iOS, iPadOS, tvOS, visionOS, watchOS. **macOS does not support Dynamic Type.** [Guideline · typography]
- Sizes, in order: xSmall, Small, Medium, Large (default), xLarge, xxLarge, xxxLarge, then the larger accessibility sizes AX1-AX5 (SwiftUI `DynamicTypeSize` `.accessibility1`…`.accessibility5`; `isAccessibilitySize`). [Guideline · typography] [API · dts]
- At AX5 Body reaches 53/62 pt and Large Title 60/70 pt; every cell is in the JSON. [Guideline · typography]
- Layout must adapt at every size: stack inline items above/below text, grow rows, reduce columns, keep hierarchy and primary items at the top, minimise truncation (show as much at AX5 as at xxxLarge), grow meaningful icons with the text (SF Symbols do it). [Guideline · typography]
- Not everything must grow: content people care about grows; chrome like tab titles need not. [Guideline · typography]
- Custom fonts must implement Dynamic Type and Bold Text themselves. [Guideline · typography]

**Tracking.** The running system adjusts tracking per point size; mockups in a design tool may need it set by hand. Selected SF Pro values (iOS/iPadOS and macOS tables agree where both list a size): 11 pt +0.06, 12 pt 0, 13 pt −0.08, 15 pt −0.23, 16 pt −0.31, 17 pt −0.43, 20 pt −0.45, 22 pt −0.26, 28 pt +0.38, 34 pt +0.40 (points). The page also tabulates SF Pro Rounded and New York. [Guideline · typography]

## Colour

**System colours.** Red, orange, yellow, green, mint, teal, cyan, blue, indigo, purple, pink, brown, plus grays. Each has default and increased-contrast variants for light and dark (values in the JSON). SwiftUI `Color` offers these plus `gray`, `black`, `white`, `clear`, and the semantic `primary`, `secondary`, `accentColor`. [Guideline · color] [API · colorapi]
- **Do not hard-code the values**: they are reference for design and may change between releases; use the colour APIs. [Guideline · color]
- Values changed on June 9, 2025 (Liquid Glass release): e.g. blue light is now 0,136,255. A palette copied from older references is stale. [Guideline · color]
- iOS/iPadOS grays: systemGray…systemGray6 (UIKit); SwiftUI has only `Color.gray` (= systemGray). [Guideline · color]

**Semantic (dynamic) colours, iOS/iPadOS** — defined by purpose, never redefined (no separator as text, no secondary label as background). [Guideline · color]
| Need | Use |
|---|---|
| Screen background, plain list | systemBackground → secondary → tertiary (overall view → group → group within group) |
| Grouped list/form | systemGroupedBackground → secondaryGrouped → tertiaryGrouped |
| Primary / secondary / tertiary / quaternary text | label, secondaryLabel, tertiaryLabel, quaternaryLabel |
| Placeholder in fields | placeholderText |
| Hairline that lets content show / that hides it | separator / opaqueSeparator |
| Link text | link |
[Guideline · color]

**macOS** has its own set (labelColor…quaternaryLabelColor, controlAccentColor, controlBackgroundColor, controlColor, windowBackgroundColor, textBackgroundColor, selectedContentBackgroundColor, unemphasizedSelected…, separatorColor, gridColor, findHighlightColor, keyboardFocusIndicatorColor, alternatingContentBackgroundColors, underPageBackgroundColor, and more). [Guideline · color]
- macOS accent: an app's accent colour shows only when the person's accent setting is *multicolor*; any other choice replaces it, except fixed-colour sidebar icons. [Guideline · color]

**Tint and accent on iOS/iPadOS.** The app accent colour goes on the *background* of prominent buttons (as the Done button); the selected tab item takes it on its symbol and label, not a background; also badges and status. [Guideline · color, branding]

**Liquid Glass colour** (iOS, iPadOS, macOS 26+ [API · avail])
- Glass has no colour of its own; it takes colour from what is behind. It can be tinted ("stained glass") for emphasis, as the system does for prominent buttons. [Guideline · color]
- Small elements (toolbars, tab bars) switch between light and dark glass with the content below; their symbols and text are monochrome by default. Large elements (sidebars) are more opaque. [Guideline · color]
- Colour sparingly: tint the background of one primary action, never the background of several controls. Over colourful content prefer monochrome bars or a clearly different accent. Keep the resting state (top of a scroll) legible. [Guideline · color]
- **Where brand colour belongs**: mostly in the content layer, where it scrolls under the glass and is picked up dynamically; on controls only for primary actions and status (unread badges, selected tab). Refined Sep 9, 2026. [Guideline · branding]
- Supply light and dark (and increased-contrast) variants for every custom colour, even in a single-appearance app, because glass adapts. [Guideline · color]

**Inclusive colour.** Never colour alone for meaning, state or interactivity; colour meanings vary by culture (rising stocks are red in China). [Guideline · color]

**Colour management.** sRGB is right for most displays; Display P3 for wide colour (16 bits per channel, PNG); provide per-space variants when P3 shades merge on sRGB. Prefer the system colour picker. [Guideline · color]

## Dark Mode
- People expect every app to follow the system setting; **do not offer an app-only appearance switch**. Auto mode can switch while the app runs. [Guideline · dark-mode]
- Dark palettes are not inversions; use semantic colours, and Color Set assets with light and dark variants for custom colours. [Guideline · dark-mode]
- Contrast at least 4.5:1; aim for 7:1 for custom colours, especially small text. Test with Increase Contrast and Reduce Transparency on, alone and together. [Guideline · dark-mode]
- iOS/iPadOS dark backgrounds come in *base* and *elevated* sets; the system switches to elevated for sheets, popovers and multitasking. Prefer system backgrounds so this works. [Guideline · dark-mode]
- Darken white-background content images slightly; give icons separate light/dark versions when an edge disappears. [Guideline · dark-mode]
- A permanently dark UI is acceptable in rare cases, e.g. immersive media. [Guideline · dark-mode]
- macOS desktop tinting (graphite accent): add a little transparency to neutral custom component backgrounds only. [Guideline · dark-mode]

## Materials and Liquid Glass
- Version: Liquid Glass and its APIs (`glassEffect`, `Glass`, `GlassEffectContainer`, `.glass` button styles,
  `backgroundExtensionEffect`, `ConcentricRectangle`) arrived in OS 26 and are baseline on the 27+ floor; standard
  materials date from 15/12 [API · avail].
- Two kinds: **Liquid Glass** forms a functional layer of controls and navigation floating above content; **standard materials** (blur, vibrancy) separate things *within* the content layer. [Guideline · materials]
- **Adopts it by itself**: standard bars, sheets, popovers and controls from SwiftUI, UIKit, AppKit — NavigationStack/NavigationSplitView bars, toolbars, tab bars, split views and sidebars, inspectors, sheets and action sheets, menus. Remove custom backgrounds from them. [API · liquid-glass] [Guideline · materials]
- **Never in the content layer** (app backgrounds, cards, lists). Exception: transient controls such as sliders and toggles take glass while being touched. [Guideline · materials]
- **Custom glass sparingly**, only on the most important functional elements (`glassEffect(_:in:)`, `GlassEffectContainer`, button styles `.glass` / `.glassProminent`). [Guideline · materials] [API · liquid-glass]
- Variants: **regular** blurs and adjusts luminosity; default for most system components and for anything with much text (alerts, sidebars, popovers). **clear** is highly translucent; only over visually rich media (photos, video). Over bright media add a dark dimming layer of 35 % opacity; not needed over dark content or AVKit's own controls. `identity` applies no glass. `tint(_:)` colours it; `interactive(_:)` makes it react to touch. [Guideline · materials] [API · glass]
- Scroll edge effects (not a solid bar background) separate bars from content; full-screen backgrounds extend under bars, sidebars and inspectors; `backgroundExtensionEffect()` mirrors and blurs an image beneath a sidebar. [Guideline · layout] [API · liquid-glass]
- Sheets get a larger corner radius; half sheets are inset and become more opaque when expanded. Use concentric shapes
  (`ConcentricRectangle`, `.concentric(minimum:)`, `.containerShape(_:)`, and OS 27 `GeometryProxy.concentricCornerRadii`)
  inside glass containers; `GlassEffectContainer(spacing:)` groups adjacent glass shapes and `glassEffectUnion(id:namespace:)`
  merges controls while keeping separate VoiceOver items. [API · liquid-glass]
- **Accessibility settings**: both variants change when people pick a preferred glass look, Reduce Transparency or
  Increase Contrast; standard components and `glassEffect` adapt automatically (do **not** invent a custom opaque
  fallback for `glassEffect` under Reduce Transparency; opaque fallbacks apply to custom non-glass translucent
  backgrounds). [Guideline · materials] [API · liquid-glass]
- Standard materials on iOS/iPadOS: ultraThin, thin, regular (default), thick; thicker = more contrast, thinner = more context. Put vibrant label/fill/separator colours on them; avoid quaternary label on thin and ultraThin. Choose by meaning, not by look. macOS: NSVisualEffectView materials, blending behind-window or within-window. [Guideline · materials]
- No way to keep the pre-glass look on the current SDK: `UIDesignRequiresCompatibility` was a temporary key, and "the system ignores this key" when building for iOS, iPadOS or macOS 27 or later. [API · plist]

## Layout
- **Hierarchy**: most important items at the top and leading side; align to make scanning easy; indent for subordination; group with space, containers or separators; progressive disclosure. [Guideline · layout]
- **Controls vs content**: let Liquid Glass and scroll edge effects separate controls; no solid or semi-opaque colour under controls. [Guideline · layout]
- **Safe area**: the region not covered by hardware (Dynamic Island, camera housing) or by bars (status, toolbar, tab bar). Always respect it. Layout guides give standard margins and a readable text width. [Guideline · layout]
- **Margins**: the HIG Layout page names system-defined margins and readable-width guides without fixed constants;
  OS 27.1 exposes `contentMargins(for: .container, edges:)` (16–20 pt on iPhone, asymmetric beside iPhone Duo's
  vertical bar). Draw margins from system guides, not a fixed number. [Guideline · layout]
- **Size classes** (iOS/iPadOS): compact or regular, per axis. Decide layout by size class, never by device or orientation; consider every combination (iPad windows, Slide Over, iPhone Mirroring on Mac can produce any). Keep functionality identical across size classes; show more of it when wider (e.g. tab bar → sidebar); keep the layout familiar to the idiom. [Guideline · layout]
- Adapt to: size classes, screen sizes, orientation and aspect ratio, Dynamic Island, external displays, Display Zoom, resizable windows on iPad and Mac, text size, RTL, locale formats, **text length**. [Guideline · layout]
- macOS: no controls or critical information at the bottom of a window (it often goes off-screen); nothing behind the camera housing. [Guideline · layout]
- **Device sizes**: the Layout page no longer has a Specifications section. Its change log still lists additions of device specifications up to iPhone 17 / iPhone Air (Sep 9, 2025), then "Updated guidance to reflect current best practices" (Sep 9, 2026). So Apple **no longer publishes a device-size table in the HIG**. [Guideline · layout] [Inferred: removed in the Sep 2026 update] Templates live in Apple Design Resources. [Guideline · layout]

## SF Symbols
- Thousands of symbols aligned with SF; availability depends on OS version (a symbol from a newer year is missing on older systems). Never use symbols, or look-alikes, in app icons, logos or trademarks. [Guideline · sf-symbols]
- **Weights**: nine, ultralight to black, matching SF weights; match the adjacent text. **Scales**: small, medium (default), large, relative to SF cap height (`imageScale`). [Guideline · sf-symbols]
- **Rendering modes**: monochrome (one colour); hierarchical (one colour, opacity per layer, for depth); palette (one colour per layer, two or more); multicolor (intrinsic colours, e.g. green leaf, red trash.slash). Automatic gives each symbol's preferred mode; check legibility per context. System colours keep symbols adaptive. [Guideline · sf-symbols]
- **Gradients** (SF Symbols 7+): linear gradient from one source colour, any mode; best at large sizes. [Guideline · sf-symbols]
- **Variable color**: shows a changing value (strength, capacity) by layer thresholds 0-100 %; for change, not depth. [Guideline · sf-symbols]
- **Variants and where each belongs**
| Variant | Use |
|---|---|
| Outline (most common) | toolbars, lists, beside text |
| Fill | iOS tab bars, swipe actions, selection with accent colour |
| Slash | unavailable / off |
| Enclosed (circle, square, rectangle) | legibility at small sizes |
| Language/script variants | adapt automatically to the device language (Latin, Arabic, Hebrew, Hindi, Thai, CJK, Cyrillic, Devanagari…) |
Often the container picks the variant: tab bar → fill, toolbar → outline. [Guideline · sf-symbols]
- **Animations**: appear, disappear, bounce, scale, pulse, variable color, replace (down-up, up-up, off-up; Magic Replace by default for related shapes), wiggle, breathe, rotate, draw on/off (SF Symbols 7+). Use with a clear purpose, judiciously, in the app's tone. [Guideline · sf-symbols]
- **Custom symbols**: start from an exported template; match detail, weight, alignment, perspective; annotate layers; use the component library for badges/enclosures; provide an accessibility label; never alter Apple-product symbols nor draw Apple hardware. [Guideline · sf-symbols]

## Interface icons
- Highly simplified, familiar metaphors; consistent size, detail, stroke weight and perspective; match weight to adjacent text; optical centring with padding. [Guideline · icons]
- No selected-state version for icons in standard bars and buttons; the system draws selection. [Guideline · icons]
- Text in an icon only when essential, localised; abstract text gets an RTL version. Vector (PDF/SVG) for custom icons, or a custom SF Symbol. Accessibility label for every custom icon. No Apple hardware replicas. [Guideline · icons]
- Standard symbols for common actions: Copy `document.on.document`, Paste `document.on.clipboard`, Done/Save `checkmark`, Cancel/Close `xmark`, Delete `trash`, Undo `arrow.uturn.backward`, Redo `arrow.uturn.forward`, Compose `square.and.pencil`, Duplicate `plus.square.on.square`, Rename `pencil`, Move/Folder `folder`, Attach `paperclip`, Add `plus`, More `ellipsis`, Select `checkmark.circle`, Search `magnifyingglass`, Find `text.page.badge.magnifyingglass`, Filter `line.3.horizontal.decrease`, Share/Export `square.and.arrow.up`, Print `printer`, Account/Profile `person.crop.circle`, Like/Dislike `hand.thumbsup`/`hand.thumbsdown`, Archive `archivebox`, Calendar `calendar`, Alarm `alarm`. [Guideline · icons]
- macOS document icons: background fill + centre image (half the canvas, ~10 % margin, image ~80 %) + short term; nothing important top-right (folded corner); sizes 16 to 512 pt @1x/@2x. [Guideline · icons]

## App icons
- **Canvas**: iOS, iPadOS, macOS **1024×1024 px**, square layers; the system masks to a rounded rectangle. (watchOS 1088×1088 circular, visionOS 1024×1024 circular, tvOS 800×480.) Provide unmasked square layers; pre-masked layers spoil highlights. Keep primary content centred. [Guideline · app-icons]
- **Layers**: a background plus one or more foreground layers; the system adds Liquid Glass (specular highlights, refraction, translucency), different between OS versions. Build in Icon Composer: background as solid or gradient, foreground layers as vector (SVG/PDF; PNG for raster/mesh gradients), text outlined; clearly defined edges, no feathering; vary opacity for depth; group layers to tune glass per group. [Guideline · app-icons]
- **Formats** (Oct 28, 2026): layered Icon Composer file (recommended) or a flat bitmap; from a bitmap the system tries to split foreground from background and applies glass only to large simple shapes, not to text or thin lines. [Guideline · app-icons]
- **Appearances**: default, dark, clear light, clear dark, tinted light, tinted dark. The system generates those you don't provide. Keep the same features in all; base dark on the light design; dark, clear and tinted are more subdued. Alternate icons need their own dark, clear and tinted variants and pass App Review. [Guideline · app-icons]
- **Must not**: system-style effects baked in (highlights, shadows, bevels, blurs, glows); photos; screenshots or replicas of UI components; Apple hardware; non-essential words ("Watch", "Play", "New"); very thin lines and sharp corners. Text only if essential to the brand. Simple background, few shapes, consistent across platforms. [Guideline · app-icons]
- Colour spaces: sRGB, Gray Gamma 2.2, Display P3. [Guideline · app-icons]

## Motion
- System components already move, and adapt to accessibility settings and input (glass reacts more strongly to touch than to a trackpad). [Guideline · motion]
- Purposeful only; never the only carrier of information (add haptics, audio); realistic and consistent with the gesture (dismiss the way it came); brief and precise feedback; avoid motion on frequent interactions; let people cancel or interrupt; consider animated SF Symbols. [Guideline · motion]
- **Reduce Motion** asks for: fewer automatic and repetitive animations (zoom, scale, peripheral motion); tighter springs with less bounce; animations tied directly to gestures; no animated depth (z-axis) changes; fades instead of x/y/z transitions; no animating into or out of blur. [Guideline · accessibility] `accessibilityReduceMotion`: "avoid large animations, especially those that simulate the third dimension". [API · animation]
- **SwiftUI defaults** [API · animation, spring]
| API | Documented values |
|---|---|
| `Animation.default` | spring(response: 0.55, dampingFraction: 1.0, blendDuration: 0); before iOS 17 / macOS 14 it was easeInOut |
| `spring(duration:bounce:blendDuration:)` | defaults duration 0.5, bounce 0.0, blendDuration 0; bounce 0 = critically damped, up to 1.0, down to −1.0 (overdamped) |
| `spring(response:dampingFraction:blendDuration:)` | defaults 0.5, 0.825, 0 |
| `smooth` | "predefined duration and no bounce" — numbers not published |
| `snappy` | "small amount of bounce" — numbers not published |
| `bouncy` | "higher amount of bounce" — numbers not published |
| `interactiveSpring`, `interpolatingSpring`, `easeIn/Out/InOut`, `linear` | exist; defaults not on the index page |
`smooth`, `snappy`, `bouncy` take `duration` and `extraBounce`. `Spring` (iOS 17+, macOS 14+) has the same three presets. Duration is a *perceptual* duration (≈ settling time). [API · animation, spring]

## Images
- Points are abstract; scale factors: **iOS @2x and @3x; iPadOS @2x; macOS @1x and @2x**. Design at 1x on whole-point control points, scale up. [Guideline · images]
- Formats: de-interlaced PNG for bitmaps (8-bit palette if 24-bit not needed); JPEG or HEIC for photos; PDF or SVG for flat and interface icons. Embed a colour profile; test on real devices. [Guideline · images]
- RTL: do not flip photos or artwork; reverse the order of images when order means something. [Guideline · rtl]

## Platform character: iPhone, iPad, Mac
- **iPhone**: medium display, held in one or two hands, 1-2 ft away; touch, keyboard, voice. Few controls on screen, secondary actions discoverable; adapt to orientation, Dark Mode, Dynamic Type; put reachable controls in the middle and bottom; support swipe back and row swipes. [Guideline · d-ios]
- **iPad**: large display, held or on a stand, within about 3 ft; touch, keyboard, trackpad, Pencil, voice, often combined. Elevate content, minimise modals and full-screen transitions, size density by distance and input, adapt to multitasking and to running on macOS. [Guideline · d-ipados] iPadOS windows resize continuously and iPadOS has a menu bar. [API · liquid-glass]
- **Mac**: large displays, stationary, keyboard and pointer first; touch on Macs with a touch display is for brief, deliberate actions. Fewer nesting levels and modals, resizable windows and full screen, every command in the menu bar, keyboard shortcuts, precise input, customisable toolbars; for touch, larger tap targets and controls that expand on touch while keeping control size and density for pointer use (Oct 28, 2026). [Guideline · d-macos]

## What changed recently
HIG guidance entries on the What's new page dated Nov 30, 2025 to Nov 30, 2026 (read from the page through WebFetch; resource-only items excluded). [Guideline · whatsnew]
| Date | Page | Change |
|---|---|---|
| Oct 28, 2026 | Designing for macOS | Added guidance for touch input |
| Oct 28, 2026 | Gestures | Gestures and touch input in macOS |
| Oct 28, 2026 | Pointing devices | Revealing hidden controls with touch on Mac; iPadOS/macOS updates |
| Oct 28, 2026 | App icons | App icon format options |
| Oct 13, 2026 | Widgets | Apple HomeView; watchOS specifications |
| Oct 13, 2026 | Live Activities | Limited-width layouts; platforms and specifications |
| Sep 17, 2026 | Apple In-App Purchase | Renamed; refined guidance |
| Sep 9, 2026 | Designing for iPhone Duo | New page: device poses, layouts across two displays, bars on the vertical axis |
| Sep 9, 2026 | Layout | Updated to current best practices (device specifications no longer on the page) |
| Sep 9, 2026 | Branding | Refined guidance for brand colour |
| Sep 9, 2026 | SharePlay | Reorganised; visionOS; custom templates |
| Jun 8, 2026 | Design principles | Reintroduced |
| Jun 8, 2026 | Siri; Snippets (new); App Shortcuts | Siri AI; snippets; app schemas |
| Jun 8, 2026 | Menus | Menu item icons |
| Jun 8, 2026 | Sidebars | Sidebar icon colours; adaptable sidebar style |
| Jun 8, 2026 | Scroll views | Scroll edge effects |
| Jun 8, 2026 | App icons | Refined for Liquid Glass |
| Jun 8, 2026 | Search fields; Searching | Terminology; search as a tab in iOS |
| Jun 8, 2026 | Tab bars | Terminology and art |
| Jun 8, 2026 | Generative AI; Machine learning | Refining results, feedback, model type; minor |
| Jun 8, 2026 | Apple Pay; Wallet | Latest appearance; iOS 27 and Pass Designer |
| Mar 24, 2026 | Sheets | Button placement |
| Mar 24, 2026 | Scroll views | Look to Scroll (visionOS) |
| Dec 16, 2025 | Typography | Emphasized weights in the Dynamic Type tables |
| Dec 16, 2025 | Color; Buttons; Toolbars; Tab bars | Updated for Liquid Glass |
| Dec 16, 2025 | Writing | Language patterns; possessive pronouns |
| Dec 16, 2025 | Images; Menus | visionOS spatial photos; menu breakthrough effects |
| Dec 16, 2025 | Widgets; Live Activities; Apple Pay | All platforms; visionOS/CarPlay/macOS; platforms |
- The index now leads with Design principles, Designing for macOS and Designing for iPhone Duo; its Foundations highlights are Accessibility, App icons, Color, Layout, Materials, Typography. [Guideline · hig]

## Not found or unchecked
- Numeric margins and device screen sizes for iPhone, iPad and Mac: not published on the current Layout page.
- Exact rendering of Liquid Glass under Reduce Transparency and Increase Contrast: described only as "remove or modify certain effects".
- Durations and bounce values of `smooth`, `snappy`, `bouncy`: not on their pages.
- `extraLargeTitle`/`extraLargeTitle2` per-platform intent: inferred from the HIG's visionOS section; `extraLargeTitle2`'s own availability not read.
- The OS version each HIG page describes: not stated; "iOS/iPadOS/macOS 27" is the release current with Xcode 27.3.
- The developer-documentation rows passed through WebFetch's summarising model; a quoted phrase may be paraphrased.
