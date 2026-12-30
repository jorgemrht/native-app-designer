# Apple app structures: iPhone, iPad, Mac

> Which structure fits each need, what a design may change in it and what the system owns, for iOS, iPadOS and macOS 27.
> Mac-only structures (windows and scenes, the menu bar, panels, the settings window, menu bar extras, outline and
> column views, Mac split-view and toolbar specifics) are in `apple-structures-mac.md`.
> A number in brackets after an API is the first OS version that has it. «(not certain)» marks what Apple leaves open.

## Contents
- Need → structure
- Liquid Glass: what it changes about structure
- Size classes, iPad windows
- iPhone Duo
- Navigation stack
- Tab bar and the adaptable sidebar
- Split view
- Sidebar
- Inspector
- Toolbars and where items go
- Modality
- Content structures
- Where search goes
- Full screen, settings, iPad menu bar
- Outdated lore to avoid
- Not certain: say so when a design depends on it

## Need → structure

Each cell names the structure, then the SwiftUI root. "Split view" = `NavigationSplitView`; "tab bar" = `TabView`.
Mac cells are expanded in `apple-structures-mac.md`.

| Need | iPhone | iPad | Mac |
|---|---|---|---|
| A few equal top-level areas | Tab bar at the bottom, one `NavigationStack` per tab | Tab bar near the top (`.tabBarOnly` or `.sidebarAdaptable`) | Sidebar in a split view (`sidebarAdaptable` always shows a sidebar on macOS); a toolbar segmented control only for 2–3 views of the same content |
| Many top-level areas or a hierarchy | Tab bar with `TabSection`s (secondary tabs fall into the bar, so keep them few), or a list that drills down in a stack | `TabView` + `.sidebarAdaptable` + `TabSection`, people can customise; or a split view with a sidebar | Split view: sidebar with sections and disclosure (max two levels), content list, detail |
| Browse a collection and open one item | List or grid → push the item in a `NavigationStack` | Two-column split view (list + detail), selection highlighted, when moving between items with the list in view is the main activity; one column in a narrow window | Two- or three-column split view; table as the content column when items have attributes |
| A canvas or main view with something on each side | Canvas full screen; tools in toolbars; the inspector becomes a sheet (`inspector` adapts in compact width) | Split view sidebar + canvas detail + `inspector` trailing column | Same: `NavigationSplitView` + `.inspector`; never custom floating panels |
| Document editing | `DocumentGroup` (system document browser, then the editor) | `DocumentGroup`; a second document opens a second window | `DocumentGroup`: one window per document, File menu commands |
| A short self-contained task | Sheet with Cancel (leading) and Done (trailing; in a form, the main action at the bottom instead); medium detent if progressive | Sheet with page or form sizing | Sheet on the parent window, or a separate window for longer tasks |
| Settings | System Settings app for rare options; in-app settings screen for general ones; task options inside the task | Same; iPad menu bar `App > Settings` opens the app's page in iPadOS Settings | `Settings` scene: window opened by App menu > Settings… (⌘,) with a toolbar of panes |
| A utility that lives in the menu bar | Not available: a widget, Live Activity or control is the nearest system surface | Not available | `MenuBarExtra`, showing a menu (window style only if a menu is too simple) |
| Search as the main activity | Tab with the search role (trailing, separate) or search in the bottom toolbar | Search as a tab or sidebar item for discovery, or trailing toolbar field | Trailing toolbar search field; a sidebar item for a discovery area |
| A secondary list next to its detail inside one area | Push | Content column of a three-column split view | Same, or a table/outline view in the content column |
| Rich media to view without distraction | Full-screen cover (`fullScreenCover`) | Full-screen cover; hide bars contextually | System full screen (⌃⌘F) |

## Liquid Glass: what it changes about structure

- Version: Liquid Glass and every API named in this section (`glassEffect`, `safeAreaBar`, `backgroundExtensionEffect`,
  `ToolbarSpacer`, `ConcentricRectangle`, `tabBarMinimizeBehavior`) arrived in OS 26 and are baseline on the 27+ floor.
- OS 27 additions & gotchas: `TabRole.prominent` (one prominent tab), `Tab.hidden(_:)` (move selection away before hiding
  or `TabView` can crash), `defaultTabBarPlacement(.sidebar)` and `\.isTabViewSidebarAvailable` (read inside `TabView`),
  `toolbarMinimizationBehavior(_:for:)` (minimises the navigation bar on scroll; its one supported placement is
  `.navigationBar`; scroll behaviours on iPhone and iPad only; see availability.md) paired with
  `toolbarMinimizationSafeAreaAdjustment(_:for:)`, `toolbarTitleAlignment` (27.2), `ReservedRegion` /
  `contentMargins(for: .container)` / `toolbarVerticalCompressionBehavior(_:)` (27.1 for iPhone Duo),
  `visibilityPriority(_:)` (`.automatic`, `.low`, `.high`, plus relative `ToolbarItemVisibilityPriority(higherThan:)` /
  `(lowerThan:)`), `.contentMarginsRemoved(_:)` for flush toolbar items (avatars), `ToolbarPlacement.statusBar` with
  `.toolbarVisibility(.hidden, for: .statusBar)` (replacing `statusBarHidden(_:)`), `ForEach`/`EmptyView` as
  `ToolbarContent`, `presentationPlacement(_:)` and `navigationTransition(.crossFade)` (iOS/iPadOS sheets; control
  settings reset inside sheets/popovers; `dismissalConfirmationDialog` is for windows, not sheets — use
  `interactiveDismissDisabled` + a confirmation from Cancel).
- Resizability & iPhone Duo safe-area rules: a launch screen (`UILaunchScreen` / `INFOPLIST_KEY_UILaunchScreen_Generation`)
  is mandatory in iOS 27 (omitting it triggers `ITMS-90870`); horizontal safe-area insets on iPhone Duo can be
  **asymmetric and persistent even in portrait** and can change without a window size change — never assume
  `left == right`, never gate insets on orientation/idiom checks, never use bare `.ignoresSafeArea()` on content, and
  never hardcode bar heights (`44/49/83/88 pt`) or read `UIScreen.main`.
- Controls and navigation (tab bars, sidebars, toolbars) form a functional layer of Liquid Glass floating above the
  content layer. Do not use Liquid Glass in the content layer, except the transient
  glass of a slider or toggle while it is touched.
- Standard bars, sheets, popovers and controls adopt it automatically; reduce custom backgrounds on split views, tab
  bars and toolbars (`NavigationStack`, `NavigationSplitView`, `titleBar` window style, `toolbar`) and let the
  system draw them.
- Two variants: regular (blurs, adjusts luminosity; most system components, anything text-heavy like alerts,
  sidebars, popovers) and clear (highly translucent, only over media); over bright content under clear glass add a
  dark dimming layer of 35 % opacity.
- Scroll edge effect: separates floating bars from content scrolling beneath them; system bars apply it by default;
  styles automatic (preferred: more opaque by itself under a crowded top bar, text outside glass or a pinned table header),
  soft (check legibility over every content), hard; only where a scroll view is behind floating UI; one per view, and in
  split views one per pane, consistent in height. Custom bars get it through
  `safeAreaBar(edge:alignment:spacing:content:)`. Instead of a solid colour under controls,
  use the scroll edge effect.
- Background extension: full-bleed content extends under sidebars, toolbars and tab bars; where a sidebar or
  inspector would cover a hero image, `backgroundExtensionEffect()` mirrors and blurs it underneath. Typical use: a
  view in the detail column of a split view, a single instance.
- Groups: toolbar items sharing a background form a group; separate groups with `ToolbarSpacer`; don't mix text
  and icons within one shared background.
- Shapes: controls, sheets, popovers and windows are concentric with the hardware's corners; use
  `ConcentricRectangle` for custom shapes. Lists, tables and forms have larger row height and
  padding; section headers are title-style, no longer all caps.
- Sheets: larger corner radius; half sheets are inset from the display edges; at full height they turn more opaque.
  Action sheets originate from the control that triggered them. They are modal: a tap outside closes them, it does not act on
  what is behind.
- Tab bar can minimise on scroll (`tabBarMinimizeBehavior(.onScrollDown)`); a search tab goes at the
  trailing end (`Tab(role: .search)`; its two looks are in «Tab bar»).
- No opt-out on the current SDK: `UIDesignRequiresCompatibility` kept the earlier look only temporarily, and the
  system ignores it when building for iOS, iPadOS or macOS 27 or later. Design for Liquid Glass.
- Colour: avoid tinting bar items in a colour similar to the content behind; prefer the default monochrome bars
  over colourful content.

## Size classes, iPad windows

- Two size classes per axis, compact and regular; the system sets them from device, window configuration and
  multitasking; decide layout by size class, never by device type or orientation. The one thing that follows orientation, a
  split view's sidebar on opening, the system does by itself.
- Keep functionality the same when size classes change; you may show more or less of it, e.g. switch tab bar →
  sidebar in larger spaces or expose items otherwise in overflow. A narrow iPad window is still an iPad app: the same
  places, words and controls, in one column.
- iPad windows: full screen (app switcher) or windowed (freely resizable, several on screen, system remembers size and
  place) — the person picks in settings; apps get no indication of the configuration. Windows resize fluidly down to a
  minimum size, not between preset sizes. An app may state its own minimum (`UISceneSizeRestrictions`), a request the
  system may limit: write it when the layout has one.
- Locking the orientation (a game steered by tilting, a drawing) is a preference the system may not honour
  (`prefersInterfaceOrientationLocked`): the layout still holds in the others.
- Windowed iPad apps show window controls at the leading edge of the toolbar: the sidebar toggle, Back and any other leading
  button start after them. Draw one windowed frame to prove it.
- **Draw at least**: full screen in landscape and in portrait, an in-between window and a narrow one as wide as a phone
  [This skill's rule]. The exact width at which a window becomes compact is the system's: don't state one.
- An item worth keeping beside others (a note, a message, a document) can open in its own window: from its context menu, and by
  pinching it open where that fits. Never by default. With two windows drawn, the front one has coloured window controls and
  casts its shadow on those behind.
- The exception is an app of documents: each one opens in its own window, titled with its name, instead of replacing the one on
  screen.
- iPhone Duo has its own section, next.
- From iOS 27 an iPhone app's scene resizes: the system ignores `UIRequiresFullScreen` and resizes the scene anyway,
  safe-area insets can be asymmetric and can change while the app runs, and nothing may be laid out from the
  screen's size, the orientation or the device idiom. For a design: no screen is drawn for one fixed size.
- Device sizes are in `assets/data/apple-devices.json`. Apple has no table of size classes per device or pose: state one
  only where this file does.

## iPhone Duo

The foldable iPhone: an outer display used closed, an inner display used open. The outer display's
point sizes are in `assets/data/apple-measures.json` (iOS 27); the inner display's are not certain.

**One app that resizes, never two layouts.**
- Outer display: compact width, wider and shorter than other iPhone displays. Inner display:
  regular width. Standard components adapt by themselves.
- No custom layout per pose: the one layout expands into the space. Prefer small adjustments to rearranging, and on
  folding move only what has to move to stay visible and easy to tap.
- Functions and the state of every element are the same on both displays. The inner display may show one more
  level of the hierarchy (Mail: the list or a message when closed, both side by side when open). Keep
  the person's place (scroll position, selection) across the fold [This skill's rule].
- Layout margins and safe-area insets only: no fixed widths, nothing tied to one display.
  In a grid, prefer an even number of columns, so that the fold divides it cleanly.

**What the system reserves** (`ReservedRegion`)

| Region | Present | What a design does |
|---|---|---|
| Outer camera | Always: in a corner, in line with the controls on the side; it grows into the Dynamic Island for Live Activities | Nothing sits there |
| Inner camera | Only while the camera is active: the interface moves aside | Nothing is pinned to that spot |
| Fold | Conditional: partly open, it divides the inner display into usable regions and leaves out the centre | Alerts, context menus and sheets move by themselves to avoid the fold; split views match their columns to the two halves; no control and no fixed text crosses the centre (a scrolling article or list stays where it is) |

**Bars move to the side.**
- On the outer display, and on the inner display in landscape, the toolbars, tab bars and navigation
  controls that usually sit at the top and bottom move to the side: from top to bottom, the Dynamic Island, the
  status bar, the toolbar with its navigation buttons, the tab bar. The exception is the inner display in
  portrait, which keeps horizontal bars.
- So the space for content is asymmetrical: account for it. With two apps in Split View each places its controls
  along its outer edge; the side does not flip in right-to-left languages.
- Order, from the top: the main navigation controls (Back, Close), then the prominent actions (Done); the rest keep
  their groups. Items overflow from bottom to top by default; a visibility priority per item changes which stay
  (`visibilityPriority(_:)`, 27). Keep the frequently used actions first, and an item that carries a badge or a status longer
  than a plain one.
- **An item whose label has text stays in a horizontal bar, so prefer a symbol wherever one works.** Keep text buttons
  to a minimum, and give every item both a title and a symbol.
- Group related items (`ToolbarItemGroup`) and never space them by hand. Use the system's overflow menu
  (`ToolbarOverflowMenu`, 27) and keep the ellipsis symbol for it.
- When the tab bar and the toolbar compete for the side: a navigation-focused screen moves toolbar items into the
  overflow menu, so that the tab bar and its destinations stay at hand; a task-oriented screen minimises the
  tab bar to keep the toolbar's actions (`toolbarVerticalCompressionBehavior(_:)`, 27.1).
- As a rule, don't override the default bar placement. A screen that needs no bars may use the full width.
- A game fills the screen in every pose with text and controls at a steady size; it changes its proportions rather than show
  black bars, and puts art in them if they cannot be avoided.

**Two panes.**
- A split view expands on the inner display and collapses to one pane on the outer display. Fully open, the
  leading pane is narrower than the trailing one; partly folded, the two are the same width. The leading pane's
  controls sit at the top of that pane; the trailing pane's go on the vertical bar at the trailing edge.
- `ArrangementView` (27.1) holds a primary and a secondary view. *Split* divides side by side when
  wider than tall and one above the other when taller; *overlay* gives each a side when partly folded and otherwise
  puts the primary over the secondary. Consider one when the layout already looks like it, and
  keep navigation outside it.
- In a split view only the column touching the display's edge gets the vertical bar: the sidebar keeps its horizontal one and
  an inspector has none of its own. A coloured or photographic ground may fill the whole display, under the side bar, while
  everything that is read or touched stays inside the safe area.

**In a design for it:** show the closed and the open device for every root screen; name which items of each bar
are symbols (text stays horizontal and takes the room); say what the inner display adds, never what it changes; and
write in the screen's tips that bar placement, the fold and the cameras are the system's.

## Navigation stack

- **When**: drill-down hierarchy on iPhone; the stack inside each tab and inside split-view columns.
- **Parts**: root view (cannot be removed), pushed views, Back button and swipe-back supplied by the system; title
  in the top toolbar (navigation bar).
- **SwiftUI**: `NavigationStack` + `navigationDestination(for:)`; a `path` binding for deep links and restoration.
  `NavigationView` is deprecated.
- **Handoff** (`NSUserActivity`): what is open on one device can be picked up on another. List the screens that offer it, the
  short title each one gives, and make it land on the same item at the same place, not on the first screen.
- **Design may change**: title and its display mode (large title that collapses to inline on scroll on iOS;
  `toolbarTitleDisplayMode`), title menu (`toolbarTitleMenu`), toolbar items, bar visibility. **System owns**: the Back
  button (standard symbol, no "Back" text), push/pop transition, the bar's glass.
- **Modal tasks**: a modal flow may contain a single path through subviews, never an app-within-the-app.

## Tab bar and the adaptable sidebar

- **When**: navigation between top-level sections, preserving each section's navigation state; never for actions
  (that's a toolbar).
- **iPhone** (iOS 26+): floats at the bottom on Liquid Glass; can minimise on scroll and carry an accessory such as a
  mini player (`tabViewBottomAccessory`, above the bar, inline when minimised); minimise values `automatic`, `never`,
  `onScrollDown`, `onScrollUp`; minimising works only on iPhone.
- **iPad**: near the top of the screen, fixed (`.tabBarOnly`) or with a button that turns it into a sidebar
  (`.sidebarAdaptable`). Tab bar and toolbar can share the same top band. A sidebar without the tab bar option is a
  `NavigationSplitView`.
- **When to offer the sidebar form (iPad)**: there are more places than the bar can hold. The bar keeps the most used ones, the
  sidebar has them all. Decide and write which form shows at launch, and draw both, each with the button that goes to the other.
- **`.sidebarAdaptable` per platform**: iPadOS top tab bar that adapts into a sidebar; iOS bottom tab bar; macOS and
  tvOS always a sidebar; visionOS ornament plus sidebar for sections. It responds to
  rotation and window resizing automatically.
- **Tab sections** (`TabSection`): in the iPad sidebar and tab bar; on iOS and iPad compact width the secondary tabs
  go into the tab bar without section headers — limit them so all fit.
- **Counts**: no fixed maximum on iPhone; use as few as needed and avoid overflow (when tabs don't fit, the trailing
  one becomes a More tab). Customisable iPad tab bar: default list of five or fewer.
- **Rules**: keep the bar visible in every section (a modal may cover it); never disable or hide tabs — explain an empty
  section; labels, single words; filled SF Symbols; badges only for critical information. Icons above labels in compact,
  side by side in regular.
- **Search tab** (`Tab(role: .search)`), at the trailing end, in one of two looks; write which:
  - *Standard*, like the other tabs: opens a page with the field at the top and content to explore. For discovery.
  - *Separate round button*: brings up the keyboard at once and returns to the previous tab on leaving. To find fast.
- **Design may change**: tabs, labels, symbols, badges, sections, customisation (`tabViewCustomization`, people drag
  tabs from sidebar to bar, hide, reorder; macOS gives reordering only), minimise behaviour, accessory. **System owns**:
  position, glass, the sidebar toggle, the More tab, compact/regular label layout.
- **Not a tab bar**: the Mac "tab view" (`NSTabView`-style tabbed control on top of a pane, max six tabs) is
  macOS-only; on iPhone/iPad use a segmented control instead.

## Split view

- **When**: show several levels of the hierarchy at once: sidebar → content → detail; rarely, panes that supplement a main
  view (Keynote's navigator, notes, inspector around the canvas). It earns its room when people keep moving between items
  with the list in view; for a few areas, a tab bar.
- **iPhone**: prefer it only in regular width; compact collapses it.
- **iPad**: two vertical panes (Mail) or three (Keynote). The Mac's version is in `apple-structures-mac.md`.

**What to draw on iPad** (two columns; the widths are those of an 1180 × 820 pt iPad)

| The window | Sidebar | Sidebar toggle | Detail |
|---|---|---|---|
| Landscape, on opening | Shown, 320 pt, its selected row marked | Trailing end of the sidebar's own bar | The other 860 pt, with its own bar: title and actions, no toggle |
| Landscape, hidden by the person | Gone, nothing left of it at the edge | Leading end of the detail's bar | The whole window |
| Portrait, on opening | **Hidden** | Leading end of the detail's bar | The whole window, 820 pt |
| Portrait, shown by the person | Shown, 320 pt | Trailing end of the sidebar's own bar | Pushed, not covered or dimmed: 500 pt left. Lay it out for that width too |
| In-between window | Draw it hidden, as in portrait [This skill's rule] | Leading end of the detail's bar, after the window controls | The whole window |
| Narrow window, as wide as a phone | No columns: the list is a screen of its own | None | A second screen, pushed from the list, with Back |

- **There is one toggle, the system's, and it moves**: never two at once, never one of your own, never a screen without it while
  there are columns. In a window that is not full screen the window controls take the leading end of whichever bar is there: the
  sidebar's while it shows, the detail's while it is hidden.
- **What sits in the sidebar's bar goes away with it.** An Add button there is out of reach in portrait until people open the
  sidebar: an action they always need is also in the detail's bar or content.
- **Portrait opens without the list**, so the detail cannot rely on it: open the last item, or the first; with none, the
  empty state says so and offers the first step. Never a blank pane or a lone «select an item» [This skill's rule].
- **Say what gives way first**: the sidebar, then the inspector (which becomes a sheet), never the detail
  [This skill's rule]. The functions are the same at every width.
- **Three columns**: 320 pt of sidebar and a list of similar width leave little more than 500 pt for the detail in landscape. In
  portrait draw list and detail, with the sidebar hidden, and check that the detail is wider than the list
  [This skill's rule]; which columns the system opens with there: (not certain).
- **Collapse**: in compact width all columns become one stack showing the last column with useful content; list rows with links
  get disclosure chevrons; visibility settings are ignored while collapsed; `preferredCompactColumn` chooses which column
  is on top.
- **Rules**: persistently highlight the selection in each pane that leads to the detail, and fill the detail with that same
  item; consider drag and drop between panes. Hiding panes helps most where the detail is an editor or a canvas: check
  that it works well alone.
- **SwiftUI**: `NavigationSplitView(sidebar:detail:)` or `(sidebar:content:detail:)`; a `NavigationStack` may live
  in a column.
- **Column visibility** (`NavigationSplitViewVisibility`): `automatic` (what the table shows: leave it), `all`, `doubleColumn`
  (content + detail of three, sidebar + detail of two), `detailOnly`; some platforms ignore options: macOS always shows
  the content column.
- **Styles**: `automatic`; `balanced` (detail shrinks to make room for leading columns); `prominentDetail` (detail
  keeps its size as leading columns show/hide).
- **Widths**: on iPad the sidebar is 320 pt and people drag its edge up to 400, so its rows and the detail must hold at both; on the Mac
  they drag the dividers. `navigationSplitViewColumnWidth(_:)`, fixed or `(min:ideal:max:)` per column, is a request the system
  honours as best it can.
- **Design may change**: number of columns, initial visibility, style, preferred widths, content under the sidebar via
  background extension. `toolbar(removing: .sidebarToggle)` only if another visible control brings the sidebar back.
  **System owns**: the sidebar's material, collapse behaviour, divider, toggle and its place, reflow animation.

## Sidebar

- **When**: areas or top-level collections that are many or change, and that people move between all the time; it takes a
  lot of space. On iPhone and iPad consider a tab bar first and let it convert to a sidebar. A short list of saved things or of
  configurations goes in its own tab, a menu or a pushed list [This skill's rule].
- **How it looks on iPad**: a column of the full height of the window, flush with its leading edge: no margin around it, no card, no
  shadow, no scrim over the detail. Its bar holds its title, centred and at normal size (not a large title), any button of its own
  and, at the trailing end, the toggle. Below, rows of 52 pt with a symbol and a title; the selected one is a filled capsule.
- **Hide and show**: people hide it with the toggle or the edge swipe and bring it back the same way. Draw both states of every
  screen that has one. Don't start it hidden yourself: in landscape it opens shown, so that it is found, and in portrait the
  system hides it.
- **Rules**: no more than two levels of hierarchy (deeper → add a content column); disclosure controls for lots of
  content; succinct group titles; SF Symbols; icons default to the accent colour (Mac: the person's system accent), fixed
  colours only for the odd one with a meaning; let people customise and reorder contents.
- **Order on iPad**: first the places that are also tabs; below, the person's own lists, in groups that fold, each editable one
  with its Add at the end. It is not a map of the whole app. A row that can hold things accepts them dropped on it.
- **Content under it**: a hero image or a horizontal row continues beneath by scrolling or background extension; never words.
- **SwiftUI**: first column of `NavigationSplitView`, or `.sidebarAdaptable` tab view; `List` with `.sidebar` list
  style. Mac sizing and placement rules: see `apple-structures-mac.md`.

## Inspector

- A trailing pane showing details of the current selection and updating as it changes. Apple's recommended way to build
  sidebar + content + inspector layouts across platforms is `NavigationSplitView` + `inspector`.
- **SwiftUI**: `inspector(isPresented:content:)`: trailing column in regular width, adapts to a sheet in compact
  width; trailing-column state is restored by the system; `InspectorCommands` adds the standard commands and
  shortcut. Available iOS/iPadOS 17+, macOS 14+.
- **Width**: `inspectorColumnWidth(_:)` or `(min:ideal:max:)`; below `min` it collapses if allowed; on macOS `ideal`
  is the width restored by double-clicking the divider; only some platforms allow flexible widths.
- The button that opens an inspector belongs on the trailing edge of the toolbar.

## Toolbars and where items go

- **Content**: the title, navigation controls (Back/Forward, search), and actions.
- **Three locations**:
  - Leading: Back, the sidebar toggle (it is in the sidebar's own bar while the sidebar shows), then the title, then an
    optional document menu (Duplicate, Rename, Move, Export). Not customisable.
  - Centre: common controls; the title if not leading. On iPad and Mac customisable, and collapses into the
    system overflow menu as the window shrinks.
  - Trailing: important always-visible items, inspector buttons, optional search field, the More menu, and the one
    primary action (Done/Submit, `.prominent` style). Visible at all sizes.
- **Rules**: avoid overcrowding; define what moves to overflow; never add an overflow menu by hand (system adds it
  on iPad and Mac); a More menu only if needed; at most three groups; group by function and frequency; put
  navigation and Done/Close/Save in their own groups; separate text-labelled buttons with fixed space; prefer
  borderless SF Symbols over text (except Edit-like actions); one primary action. On iPhone
  this skill draws top bar buttons icon-only, except Edit, Select and an informative value [This skill's rule].
- **Same action, same place**: an action keeps its group and its end of the bar on iPhone, iPad and Mac, as far as each allows.
- **Titles**: useful per window; never the app name; under 15 characters; may be empty if redundant, but several windows of
  one kind need titles that tell them apart (the document's name, the first line).
- **Back and Close**: standard symbols, no "Back"/"Close" text.
- **iPhone**: only the most important items in the main area, the rest in a More menu; large title collapses on
  scroll. Bars may sit top and bottom (`bottomBar`).
- **SwiftUI placements**: semantic `automatic`, `principal`, `status`, `primaryAction`, `secondaryAction`,
  `confirmationAction`, `cancellationAction`, `destructiveAction`, `navigation`; explicit `topBarLeading`,
  `topBarTrailing`, `topBarPinnedTrailing` (iOS 27), `bottomBar`, `keyboard`, `accessoryBar(id:)`; title areas
  `title`, `subtitle` and `largeTitle` (iOS 26), `largeSubtitle`; deprecated `navigationBarLeading`/
  `navigationBarTrailing`. Overflow is automatic on iOS, iPadOS and macOS.
- **Other API a design may use**: `ToolbarItemGroup`, `ToolbarSpacer` (26), `toolbar(id:)` for customisable toolbars,
  `toolbarRole`, `toolbarTitleMenu`, `toolbarOverflowMenu` (iOS 27), `visibilityPriority` (iOS 27, macOS 26.1),
  `toolbarVisibility`, `toolbarBackgroundVisibility`, `toolbarBackground`, `toolbarColorScheme`,
  `toolbarForegroundStyle`, `toolbar(removing:)`. `toolbarMinimizationBehavior` (27)
  minimises the navigation bar on scroll, the one supported placement.
- **System owns**: the glass background, concentric item shapes, hover/selection states, overflow menu, Back
  button, window controls on iPad. Custom backgrounds and tints are
  discouraged though available.
- **Hide toolbars** contextually for distraction-free viewing, with a reliable way back.

## Modality

- **General**: modal only with a clear benefit; short and simple; title that names the task; obvious dismissal
  (top toolbar button or swipe down on iPhone/iPad; on Mac a button in the content); confirm before losing
  content; one modal at a time (an alert may sit above, never two alerts).
- **Sheet** — scoped task tied to the current context:
  - iPhone/iPad can be modal or nonmodal (Notes' format sheet).
  - Buttons: single view → Cancel leading, Done trailing; multi-step → Cancel leading on the first step, Back leading
    on later steps, Done trailing and inactive until the final step; Done always paired with Cancel or Back; never
    Back + Cancel + Done together. **With fields**, no Done in the bar: the main action is a
    prominent button at the bottom, right above the keyboard, and ✕, alone in the bar, goes at the **trailing** edge
    [This skill's rule].
  - How iOS 27 draws them: `Button(role: .close)` (or `.cancel`) and `Button(role: .confirm)` in the sheet's toolbar are
    icon-only Liquid Glass buttons (✕ leading and ✓ trailing when both are there; ✕ trailing when it is alone), with the
    word as their accessibility label. In the page: `.ios-bar-btn.icon` with `data-icon="close"` / `data-icon="check"`
    and `data-t-attr="aria-label:…"`; a text bar button is reported as `ios-bar-text-button`.
  - Detents: large (full height, default) and medium (about half; inactive in compact height); custom `fraction`,
    `height`, `custom`; only medium = cannot expand. Include a grabber
    in resizable sheets: it is a control (a tap steps through the heights, VoiceOver uses it), so name it. Support swipe
    to dismiss, confirming unsaved changes.
  - iPad: prefer page or form sizing (`presentationSizing(.page / .form)`). In compact height (iPhone landscape) a sheet
    becomes a full-screen cover unless `presentationCompactAdaptation` says otherwise.
  - Only one sheet from the main interface at a time. If something in it opens another, close the first, show the second, and
    bring the first back afterwards only if it is still needed. For long or complex flows use a
    full-screen modal (iOS/iPadOS) or a new window / full screen (Mac).
- **Popover** — small, transient amount of information or functionality next to its source: arrow points at the source;
  closes on outside tap; save work on auto-close; one at a time, never cascaded; nothing on top but an alert; never for
  warnings; avoid in compact views. On iPhone a popover adapts into a sheet.
- **Alert** — critical information needed now: title, optional message, up to three buttons, optional text field
  on iOS/iPadOS/Mac; no alerts at launch or for undoable actions; default button trailing or top, Cancel leading or
  bottom, never the default; destructive style only for unintended destruction (what this
  skill draws: `apple-components-presentation.md`, question 4). SwiftUI
  `alert(_:isPresented:actions:message:)`.
- **Action sheet** — two or more choices about an action the person started (a single destructive one is an alert);
  SwiftUI `confirmationDialog` (Cancel included by default, though the 27 balloon draws none); destructive buttons at
  the top, Cancel at the bottom; never scrolling; use instead of a menu for clarifying choices. Anchored to its source
  control.
- **Full-screen cover** (`fullScreenCover`) — media, camera, multistep editing.
- **Design may change**: content, detents, sizing, grabber, dismissal blocking (`interactiveDismissDisabled`),
  compact adaptation. **System owns**: sheet corner radius, inset, glass
  and opacity change, alert layout and appearance. Remove custom backgrounds from sheets and
  popovers.

## Content structures

- **List / table** — text, hierarchy navigation, options; iOS Settings is a hierarchy of lists. Navigating tables
  persistently highlight the selected row; option lists flash then check. Selecting several rows on
  iPhone and iPad goes through Select or Edit: draw that button and the editing state (an iPad pointer can also drag over the
  items of a grid, as an extra). On the Mac rows are selected directly. A disclosure indicator to drill in, info button
  only for more info; no index alongside trailing accessories. Styles (`ListStyle`): `automatic`, `plain`, `grouped`,
  `insetGrouped`, `inset`, `sidebar`, `bordered` (+ alternating rows), `elliptical`, `carousel`.
- **Table** (`Table`, multi-column, sortable, selectable, column customisation, hierarchical rows): regular width
  (iPad, iPhone Duo inner, Mac) shows headers and all columns; compact width shows only the first column without
  headers — design that column to carry the essentials.
- **Collection** — image-based content in a row or grid; prefer standard row or grid layouts, a table for text;
  avoid changing the layout while people interact. Items of very different sizes go here, not in a list. Leave room round each
  one for its hover, focus or selection effect, clear of its neighbour. Animate inserting, deleting and moving.
  SwiftUI realisation: `LazyVGrid`
  in a `ScrollView` for a large scrolling grid (iOS 14, macOS 11); prefer `Grid`
  unless profiling shows the eager grid is slow. `LazyHGrid` for a horizontal one.
- **Scrolling**, in any of them:
  - Never a scrolling area inside another that scrolls the same way; a horizontal row in a vertical page is fine.
  - Show that there is more: the next item or line appears cut at the edge, not ending exactly on it.
  - Bring into view by itself what matters (a search match, the field being typed in, the selection acted on), moving
    no more than needed.
  - Content that zooms has a smallest and a largest scale that still make sense.
- Mac-only: outline views and column views → `apple-structures-mac.md`.

## Where search goes

- Give search a primary position when it matters; one place to search everything, local filters where sections
  differ; show the current scope.
- **iPhone**: (1) a tab — standard tab style opens a landing page for discovery; button appearance focuses the field
  at once and returns to the previous tab; (2) a toolbar — bottom if there's room (Settings, Mail, Notes), top as a
  button when bottom content must stay clear or there's no bottom toolbar; (3) inline above the list it filters,
  can pin to the top toolbar on scroll.
- **iPad and Mac**: trailing side of the toolbar for most apps, especially split views; top of the sidebar to filter
  the sidebar (Settings); a sidebar item or tab for a discovery area (Music, TV); in compact iPad windows put search
  above the content-list column. Focus the field on arrival in a dedicated area,
  except on iPad with only the virtual keyboard.
- Scope bars and tokens refine search.
- **SwiftUI**: `searchable(text:placement:prompt:)` with `SearchFieldPlacement` `automatic`, `toolbar`,
  `toolbarPrincipal`, `sidebar`, `navigationBarDrawer(displayMode:)`; SwiftUI may not honour the request;
  `Tab(role: .search)`; `searchSuggestions`.

## Full screen, settings, iPad menu bar

- Full-screen mode for games, media and in-depth tasks; don't resize the window programmatically; keep essential
  controls reachable; let people reveal the Dock (iPad, Mac) and choose when to exit.
  iPhone/iPad: the Home indicator hides; defer system gestures only to prevent accidental exits.
- Status bar (iPhone, iPad): keep it legible with a scroll edge effect, and nothing that looks tappable behind it; hide it
  only during full-screen media, with a tap to bring it back, never for good.
- Settings: sensible defaults, few settings, general ones in-app, task options in the task, rarely changed ones in
  the system Settings app with a button to open it; never duplicate system-wide settings.
- iPad menu bar: hidden until the pointer reaches the top or a swipe down; centred; no Apple menu, no menu bar
  extras; window controls appear in it when full screen; every function must also be reachable in the UI; tabs as
  View menu items with shortcuts. It came with iPadOS 26. SwiftUI `commands`.
  - No About, Services or Hide items. Settings only opens the app's page in the system's Settings; a settings screen inside
    the app gets its own item right below.
  - Rows are taller than on the Mac: group more in submenus. Not a store for functions with no other home.
  - A menu of your own holds every action on what it names, by frequency and never alphabetically, in sections, with the symbols
    the app already uses and shortcuts for the common ones. Showing and hiding the sidebar goes in View. What does not
    apply now is dimmed in its place, never removed.

## Outdated lore to avoid

Each line: what the lore says → what holds now.

- "Use `NavigationView`." → Deprecated; use `NavigationStack` or `NavigationSplitView`.
- "iPhone tab bars hold at most five tabs." → The iPhone has no fixed maximum: use few and avoid the More
  overflow; "five or fewer" now applies to the default list of a customisable iPad tab bar.
- "On iPad the tab bar sits at the bottom." → Near the top, optionally converting to a sidebar.
- "Choose either a tab bar or a sidebar." → One adaptable tab view provides both.
- "Give bars a brand colour background." → Reduce custom bar backgrounds; the content informs the bar; use a scroll
  edge effect for separation.
- "Put a solid or translucent strip under floating controls." → Use the scroll edge effect instead.
- "Back button reads 'Back' / Close button reads 'Close'." → Standard symbols, no text.
- "Search goes in a bar under the large title on iPhone." → Bottom toolbar if room, a search-role tab, top toolbar
  as a button, or inline.
- "Action sheets rise from the bottom edge and block the screen." → They originate from their control; they
  are still modal, and a tap outside closes them.
- "iPad multitasking means fixed Split View / Slide Over widths." → Windows resize fluidly to any size down to a
  minimum; plan for narrow, compact and intermediate widths.
- "Lay out by device or orientation." → By size class.
- "iPad has no menu bar." → It has one.
- "Section headers are uppercase." → Title-style capitalisation.
- "Liquid Glass on cards and backgrounds." → Never in the content layer.
- "Hide the sidebar by default for focus." → Leave it to the system: shown in landscape, hidden in portrait.
- "An iPad list on the left is always there." → People hide and show it: draw both, and portrait without it.
- "In portrait the sidebar slides over a dimmed detail." → It pushes the detail.
- "Add your own ••• overflow menu." → The system adds overflow; on iPhone Duo move custom overflow items into the
  system menu.
- "`navigationBarLeading` / `navigationBarTrailing`." → Deprecated; use `topBarLeading` / `topBarTrailing` or
  semantic placements.
- "iPhone bars are always top and bottom." → On iPhone Duo they move to a vertical side bar.
- "A popover works on iPhone." → It adapts into a sheet; avoid popovers in compact views.
- "Sheets fill the iPad screen or use any size." → Prefer page or form sizing.
- "`FileDocument` for document apps." → Deprecated in 27.3; `DocumentGroup` gained
  `init(allowCreating:editor:makeDocument:)`, with `Document`, or `ReadableDocument` alone for a viewer.
- Mac-specific lore → `apple-structures-mac.md`.

## Not certain: say so when a design depends on it

- Default widths for content columns and inspectors, and heights of the iPhone and iPad bars: no official figures.
- The width at which an iPad window becomes compact, and which columns a three-column split view opens with in portrait.
- Which platforms have each `ListStyle`.
