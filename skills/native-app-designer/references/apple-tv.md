# Apple TV: tvOS

> Structures, components, foundations and patterns of an Apple TV app. Floor: tvOS 27, SwiftUI; names and versions are
> those of tvOS 27.3. That an API exists does not say how it looks: for that, see «How the system draws it».
> Companions: [apple-patterns.md](apple-patterns.md), [apple-patterns-2.md](apple-patterns-2.md) and
> [apple-accessibility-writing.md](apple-accessibility-writing.md). «(not certain)» marks what Apple leaves open.

## Contents

- What changes on a TV · Remote and focus · Structures · Components · Type, colour, materials
- Layout · Focus effects and motion · App icon and Top Shelf · Patterns and store rules
- Accessibility and writing · What tvOS does not have · How the system draws it · Availability · Not certain: say so
  when a design depends on it

## What changes on a TV

- A large screen seen from far away, often 8 feet (about 2.5 m) or more, and shared by a household.
- No touch and no pointer: a remote, a game controller, voice or another device; focus says where you are.
- Edge-to-edge artwork, subtle motion, little typing, rare sign-in.
- A design is its own, never the iPad's stretched. **Ask**: what is watched or played; one account or several people
  in the house; is there live content; what a person must type.

## Remote and focus

| Input | What it does in an app |
|---|---|
| Swipe on the touch surface | Moves focus, in the direction of the swipe; along the edge, it runs fast through a long list |
| Press the clickpad | Activates the focused item, or goes deeper; pressed and then swiped, it scrubs through a video |
| Back | Goes to the parent in the hierarchy (not necessarily the previous screen); at the top, leaves to the Home Screen; held, goes there from anywhere. In a game, opens or closes a pause menu |
| Play/Pause | Plays, pauses, resumes media. In a game, the secondary button; it also skips the intro video |
| Guide and page buttons (some compatible remotes) | In a live app: open its programme guide and page through it; while playing, change channel |

- Every element on screen must be reachable by moving focus in a direction. In
  each screen's configuration, write the first focused item, where each direction leads and what Back does.
- Don't move focus unless the person did, except when the focused item disappears. No pointer. In full screen,
  gestures act on the content, not on focus.
- A tap can be accidental: don't react to it during live playback. No new gestures outside games.
- A gesture answers on screen: a thumb resting on the remote can show where to swipe for the info panel.
- SwiftUI: `focusSection()` (lets a swipe reach a group that is not exactly in line), `defaultFocus`,
  `prefersDefaultFocus(_:in:)` with `focusScope`, `@FocusState` and `focused`, `onExitCommand` (Back),
  `onPlayPauseCommand`, `onMoveCommand`. Overriding Back only where it is expected (a game, a step that
  would lose work).

## Structures

| Need | Structure |
|---|---|
| A few equal top-level areas | `TabView`: the tab bar at the top, one `NavigationStack` per tab |
| Many areas, or areas with sections | `TabView` with `.tabViewStyle(.sidebarAdaptable)` and `TabSection`; `tabViewSidebarHeader` / `Footer` |
| Browse and open one title | Rows or grid of lockups → push the detail in a `NavigationStack` |
| Filter a collection | `NavigationSplitView`: categories in the primary pane, results in the secondary |
| Full-screen peer pages | `TabView` with `.tabViewStyle(.page)`; page control; few other focusable things |
| A short task | `fullScreenCover`, `sheet` (always modal) or `alert` |
| Video | The system player, full screen |
| Search | A search tab (`Tab(role: .search)`) whose screen uses `searchable` |

**Tab bar**:
- Height 68 pt, top edge 46 pt from the top of the screen; neither can change. Translucent; only the selected tab is
  opaque.
- A design may set a tint, colour or image for its background, its font (another for the selected item), the tints of
  selected and unselected items, and add button icons (settings, search).
- Too many tabs fade out at the edge: keep them few.
- With one main view in a tab, it scrolls off with the content; with a split view it stays pinned. The remote brings
  focus back to it.
- Live apps: live content, then recordings, then the rest.

**Split view**: one third and two thirds by default, or halves; one title above both, none per pane; centred over a
collection, above the main view when the secondary pane is a single one.

**Scrolling**: no scroll indicators; the system scrolls to keep the focused item visible.

## Components

Start from the standard one. In every case the system owns focus, its animation and its sounds.

| Component | A design may change | Rules |
|---|---|---|
| `Button` (`.bordered`, `.borderedProminent`, `.glass`, `.glassProminent`) | Label, symbol, tint, role | One prominent action; focus must not rely on colour |
| Lockup: `Button` with `.buttonStyle(.card)` (a platter that lifts) or `.borderless` (artwork with text under it; `.hoverEffect(.highlight)` on the image) | Artwork, shape, title, subtitle | Same size within a row. The text above and below grows with the image on focus: leave room for all of it |
| Named lockups: card, caption button, monogram, poster (UIKit: `TVCardView`, `TVCaptionButtonView`, `TVMonogramContentConfiguration`, `TVPosterView`) | Content | A monogram shows a person, image before initials; a poster's text appears on focus. SwiftUI has no types with these names: compose them from the row above |
| `List`, `Form` (`.plain`, `.grouped` list styles) | Row content, sections | A focused row grows and may round its corners: don't mask images yourself |
| `LazyHStack` / `LazyVGrid` in a `ScrollView` | Columns (see Layout), content | `scrollClipDisabled()` so a focused item is not cut; `focusSection()` per row |
| `Toggle`, `Picker` (`.menu`, `.inline`, `.navigationLink`, `.segmented`) | Label, options, tint | Segments are selected by focus alone: nothing focusable near them; to filter, prefer a split view |
| `Menu`, `contextMenu` (touch and hold) | Items, symbols, roles | `Menu` exists from 17, though pull-down and pop-up buttons are not a tvOS pattern: use a menu sparingly |
| `alert`, `confirmationDialog` | Title, message, buttons, roles | See Confirmations |
| `TextField`, `SecureField` | Prompt, `textContentType`, `keyboardType` | Minimise typing |
| `ProgressView` | Label, tint | Spinner or bar |
| `ContentUnavailableView` | Symbol, title, description, actions | Give it a focusable action when there is one |

The same app component (lockup, row, hero) is defined once and used on every screen. A custom focus effect is a
custom component: say so, and only if absolutely necessary.

## Type, colour, materials

**Type.** SF Pro; NY is available. Default 29 pt, minimum 23 pt.
Use text styles:

| Style | Weight | Size / leading (pt) | Emphasised |
|---|---|---|---|
| Title 1 | Medium | 76 / 96 | Bold |
| Title 2 | Medium | 57 / 66 | Bold |
| Title 3 | Medium | 48 / 56 | Bold |
| Headline | Medium | 38 / 46 | Bold |
| Subtitle 1 | Regular | 38 / 46 | Medium |
| Callout | Medium | 31 / 38 | Bold |
| Body | Medium | 29 / 36 | Bold |
| Caption 1 | Medium | 25 / 32 | Bold |
| Caption 2 | Medium | 23 / 30 | Bold |

**Colour.** A limited palette that goes with the app's logo, deferring to content; never colour alone for focus. Light
and dark both exist.

**Palette**:
- Labels, `placeholder`, `link`, the plain backgrounds, fills and `separator` are the ones tvOS draws: write
  «system», not a hex value, and never copy iOS's.
- Every other role (grouped backgrounds, `separator-opaque`, `accent` and the status families, the overlays)
  takes the table's value, light and dark, and with Increase Contrast.

**Materials.** Liquid Glass is in navigation and system surfaces (tab bar, Top Shelf, Control Center); images and
buttons take it when focused. In the content layer, standard materials:

| Material | For |
|---|---|
| `.ultraThin` | Full-screen views needing a light scheme |
| `.thin` | Partial overlays needing a light scheme |
| `.regular` | Partial overlays |
| `.thick` | Partial overlays needing a dark scheme |

`glassEffect` and `GlassEffectContainer` exist (26); on a custom view they are an exception to justify.

## Layout

- Draw on a 1920 × 1080 pt canvas; 4K is the same layout with @2x
  art. One canvas: no size classes to design.
- Safe area: primary content 60 pt from top and bottom, 80 pt from the sides (overscan). Backgrounds run to the edges.
- Grids, 40 pt horizontal spacing and at least 100 pt vertical:

| Columns | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|
| Unfocused width (pt) | 860 | 560 | 410 | 320 | 260 | 217 | 184 | 160 |

- A titled row needs extra space above the title and between it and its items. Keep spacing consistent; what peeks
  offscreen is the same width on both sides.

## Focus effects and motion

- A focused item lifts, lights and moves (parallax); supply art large enough for the focused size and leave room so
  it covers nothing.
- Five states to draw for a custom or art component: unfocused, focused, pressed (brief feedback on choosing),
  selected, unavailable. Over a picture, a button is: unfocused, translucent, close to the picture; focused, a little bigger,
  white with dark text and a longer shadow; pressed, white at its normal size; selected, white, normal size, short
  shadow, its symbol filled (a favourite); unavailable, faint, no shadow, skipped by focus.
- A mock-up shows each screen with one item focused: without it the screen is not designed.
- Motion has a purpose, is brief, can be interrupted and is never the only way to say something. Only a game controller
  can vibrate: never count on a haptic.

## App icon and Top Shelf

**App icon**:
- Layered, required: 2 to 5 layers, 800 × 480 px, landscape, rounded corners applied by the system. Image stack in
  Xcode (Icon Composer is for the other platforms).
- Unmasked rectangular layers; a safe zone (foreground is cropped more); no baked highlights or shadows; text, if
  any, on the top layer. No dark or tinted variants.
- The back layer is fully opaque, or the image is rejected; the ones above may be translucent. Keep the depth so slight
  that it is hardly noticed.
- Preview with Parallax Previewer and on a real TV. Other focusable art: layers encouraged, the title or the character in
  front, secondary things and their shadows in the middle, the backdrop behind.

**Top Shelf** (the area above the dock when the app is in it):
- Static image, the fallback: 2320 × 720 pt (@1x and @2x); not focusable, so nothing that looks pressable.
- Dynamic, from a TV Services extension (`TVTopShelfContentProvider`):

| Layout | Use | Image (pt, actual size) |
|---|---|---|
| Carousel actions (`TVTopShelfCarouselContent`) | What people already know (a new episode, their photos): full-screen video or image, title, short subtitle, Play and More Info (opens its detail in the app) | Full screen |
| Carousel details (same type) | What they must decide on: the same plus summary, cast and other data, and an optional line above the title («Featured on…») | Full screen |
| Sectioned row (`TVTopShelfSectionedContent`) | Recent, new, favourites; fill the width; label sections | Poster 404×608, square 608×608, 16:9 908×512 |
| Inset banners (`TVTopShelfInsetContent`) | 3 to 8 big banners that advance and loop by themselves until one has focus; text inside the image and in its accessibility label | 1940×692 |

- Keep what matters inside the safe zone, the focused size: poster 380×570, square 570×570, 16:9 852×479, banner 1740×620.
  Draw the items without focus at 333×570, 500×500, 782×440 and 1740×560. In a row that mixes shapes, all scale up to the
  tallest.
- Resume and feature new content, not what the person already bought, rented or watched; no ads or prices unless they show
  interest. Video or layered art before a still image.

## Patterns and store rules

**Launch.** A launch screen as on the iPhone ([apple-patterns.md](apple-patterns.md) › P1): nearly identical to the first screen,
without text or logos, and static (no layers).

**Onboarding.** No TV-specific rule; the general one applies: short, skippable, nothing to
type.

**Sign in**:
- Ask only when needed, for as little as possible; prefer finishing on another device (associated domains suggest
  credentials, Sign in with Apple included). `SignInWithAppleButton`. More than a field or two is filled in on a website from
  another device; for an email, the system's email keyboard, which offers recent addresses.
- Shared Apple TV: when the current viewer changes, switch to that person's profile by yourself; with a shared account never
  ask for it each time: share credentials, keep each person's data apart (`kSecUseUserIndependentKeychain`,
  user-management entitlement).
- Guest use when the app's core needs no account; a third-party login needs an equivalent
  privacy-preserving option; an app that creates accounts must offer deletion
  inside the app.
- An app of a TV provider uses the system's provider sign-in. Signed in at system level, it shows no Sign Out; if one is
  unavoidable, it sends people to Settings > TV Provider, never to the privacy settings.

**Lists and browsing.** Rows of lockups for media, `List` for settings and short text; consistent sizes.

**Search**: offer popular, contextual and recent suggestions
(`searchSuggestions`, `searchScopes`); results below. The remote gets a one-line keyboard, other devices a grid:
don't draw your own.

**Entering data.** Buttons and choices before fields. Codes use a digit entry view (UIKit
`TVDigitEntryViewController`), full screen, with a title and prompt that say why. Digits show as they are entered unless the
design asks for them hidden (`isSecureDigitEntry`): write it for whatever is sensitive (a PIN).

**Playback**:
- The system player (`VideoPlayer`; `AVPlayerViewController` for transport-bar items and info tabs).
  A custom one behaves like it.
- What a design may add to it, without drawing a player:

  | Need | Name for the notes |
  |---|---|
  | Chapters, key moments of a match | `navigationMarkerGroups` |
  | A stretch that is not the content (an advert, a legal notice), marked on the bar; no skipping during it | `interstitialTimeRanges`, `requiresLinearPlayback` |
  | A button that appears at a given moment (Skip Intro) | `contextualActions` |
  | Next episode, offered near the end: accepted, refused or left for later | `nextContentProposal` |
  | An item of your own beside subtitles and audio | `transportBarCustomMenuItems` |
  | A tab of your own; an action in the Info tab | `customInfoViewControllers`; `infoViewActions` |
  | Playback speeds on offer | `speeds` |
- Original aspect ratio. Resume without asking. Extra actions in transport controls or a content tab, one or two
  steps. Overlays small, translucent, short-lived and in standard dynamic range: some screens retain a bright image.
- The player shows title, subtitle and description above the transport bar: write the three, short; it also takes artwork, rating
  and genre. Content tabs (information, chapters, related) each have a title and one common height, the tallest one's; a menu
  in the bar has one level of nesting at most.
- A button such as Skip Intro or Recap is there only during the stretch it applies to, and then goes.
- From the TV app: black screen, then the content; no splash or detail screen. On exit, the title's detail with
  Resume, or, when there is no such page, a menu that lists the title. If something must come before the
  video, Select steps through it and Play skips it.
- Loading over 2 s: black with a centred spinner, hardly any branding, gone as soon as playback can start. Sound
  only when the person starts it.
- People follow a second video or app in picture in picture: say whether the app's video supports it.
- An interactive overlay (quiz, check-in) allows at least 0.5 s for the video to pause, with a clear way to dismiss it
  and resume.
- Several profiles: open in the one the TV app names; if it names none, ask before playing.

**Live TV** (the content rules also serve iPhone, iPad and Mac):
- Live is the first tab and plays with one press or none: a Watch Now on the featured or last channel, which disappears as the
  picture takes the whole screen; it may also start by itself after a few seconds without input. Mark live
  items (badge or sash, a «Live» row) and show how far in they are. Actions in the same order
  everywhere: Watch, Start Over, Record, Favorite. Say when the current programme is on again.
- Changing channel gives feedback at once, before the picture arrives. Sound stops on leaving the live tab.
- Guide: opens on the current channel, programme and time; playback continues behind it or in picture in picture;
  favourites and familiar categories; a way to jump through long lists by page. A future programme can be scheduled to record
  from its detail.
- Browsing footer over playback: darkened, current channel marked, the guide's categories; if swiping up opens it, down
  closes it.
- Recording: start and stop in the info panel; in a programme's detail, this one, every episode, only the new
  ones or one team's games; recordings can be played, deleted, and cleaned up by themselves (once watched, or by age).

**SharePlay** works on tvOS: rules in [apple-patterns-2.md](apple-patterns-2.md) › P15.

**Settings.** An in-app screen with few, rarely changed options; task options stay in the task; don't duplicate
system settings.

**Confirmations**:
- Alert with a specific verb and «Cancel»; destructive role when the person did not deliberately choose the loss;
  Cancel is never styled as the default, but the system puts the focus on it when the other button destroys: leave it there.
- Back cancels. A modal has its way out as a button in its content.
- No system undo: confirm what cannot be brought back.

**Empty, loading, error.** `ContentUnavailableView` with a focusable action (retry, browse); `ProgressView` only while
there is nothing to show; an error says what happened and what to do, on the screen or in an alert. Draw where focus
lands in each.

**Store rules**: usable with the Siri Remote or a third-party game controller alone; extra
peripherals only add, and a required game controller is stated clearly. Purchases and privacy as on iPhone
([apple-patterns-2.md](apple-patterns-2.md), [apple-patterns.md](apple-patterns.md)), except that there is no Apple Pay, and
subscribing or signing in is offered with a code sent to another device.

## Accessibility and writing

- Control size 66×66 pt by default, 56×56 minimum; text 29 pt, minimum 23.
- Contrast: 4.5:1 up to 17 pt, 3:1 from 18 pt or bold; check again over artwork and in
  the focused state.
- VoiceOver: every lockup has a label, image-only ones and Top Shelf art included; reading order follows focus.
- Answer Reduce Motion, Reduce Transparency and Increase Contrast (`accessibilityReduceMotion`,
  `accessibilityReduceTransparency`, `colorSchemeContrast`). Text should be able to grow (ideally to
  200 %): let rows grow and wrap, `dynamicTypeSize` exists.
- Captions and audio language from the player. Never colour or motion alone.
- Writing as in [apple-accessibility-writing.md](apple-accessibility-writing.md), shorter: titles read from the
  sofa; say «select» or «press», never «tap» or «click». Several people read the screen at once: decide whom the text
  addresses, and don't speak as if one person were alone.

## What tvOS does not have

Say so and translate the need; never draw these.

- Not supported: Apple Pay, Wallet, App Shortcuts, controls, snippets, edit menus, a status bar, rating indicators, path controls, widgets, Live
  Activities, windows, menu bar, panels, popovers, pull-down and pop-up buttons, sliders, steppers, gauges, activity
  rings, colour wells, disclosure controls, boxes, column and outline views, web views, share sheet (activity views),
  drag and drop, pointing devices, undo and redo.
- Unavailable in SwiftUI on tvOS: `Slider`, `Stepper`, `Gauge`, `DatePicker`, `ColorPicker`, `TextEditor`,
  `Table`, `DisclosureGroup`, `OutlineGroup`, `GroupBox`, `ShareLink`, `popover`, `inspector`, `badge`,
  `swipeActions`, `tabViewBottomAccessory`, `.wheel` and `.palette` pickers, `.sidebar` and `.insetGrouped` lists,
  `.roundedBorder` text fields, `.checkbox` and `.button` toggle styles.
- Web content, long reading and long forms: send them to a phone.

## How the system draws it

tvOS 27.3, 1920 × 1080 points. The kit's `.tv-*` classes draw this.
- **Focus** on a button or row: white, dark text, 4 pt bigger on every side, a soft shadow. It does not scale.
- **Buttons** 66 high, side padding 30, capsule; a destructive one is red text on a dark red fill.
- **`List`** rows 66 high, 14 apart, no fill until focused; **`Form`** rows the same with a grey fill. Side margins 80.
- **`Toggle` in a `Form` is a row that says On or Off**, not a switch. `navigationTitle` is centred, 57 pt bold, grey.
- **`alert`** 584 wide, text leading, two buttons of 250 side by side, Cancel first and holding focus; the screen behind
  dims.
- **`confirmationDialog`** 500 wide, centred text, stacked buttons 440 wide 16 apart, and it adds its own Cancel.
- **`ContentUnavailableView`** symbol about 84 high, 38 pt bold title, 29 pt description, the button focused.
- **Tint colours the text** of toggles, bordered buttons and alert buttons: a dark brand colour is unreadable on the
  dark screen. A light tint, in turn, disappears on the white of focus. So set no tint for the whole app: keep it for
  `.glassProminent` buttons and symbols, and leave the other texts in the system's colours.

## Availability

First tvOS version that has each API; all are at or under the floor of 27.

| API | tvOS | API | tvOS |
|---|---|---|---|
| `TabView`, `sheet`, `Button`, `List`, `Toggle`, `Picker`, `TextField`, `SecureField` | 13 | `onExitCommand`, `onPlayPauseCommand`, `onMoveCommand` | 13 |
| `.card`, `ProgressView`, `fullScreenCover`, `focusScope`, `prefersDefaultFocus` | 14 | `VideoPlayer`, `SignInWithAppleButton`, `.page`, `LazyVGrid` | 14 |
| `searchable`, `confirmationDialog`, `FocusState`, `focusSection`, `Material` | 15 | `NavigationStack`, `NavigationSplitView`, `defaultFocus` | 16 |
| `Menu`, `.borderless`, `.highlight`, `ContentUnavailableView`, `.menu` picker | 17 | `Tab`, `TabSection`, `TabRole.search`, `.sidebarAdaptable` | 18 |
| `.glass`, `.glassProminent`, `glassEffect`, `safeAreaBar` | 26 | `tabViewSidebarHeader` / `Footer`, `.tabs` picker | 27 |

## Not certain: say so when a design depends on it

- No official look or measure for `.card`, `.borderless`, sidebar, player or keyboard on tvOS: say so when a design
  depends on one.
- Whether tvOS has a system text-size setting, and how `dynamicTypeSize` behaves there.
- Store sizes for the icon and screenshots, notifications, and the TV app's integration requirements.
