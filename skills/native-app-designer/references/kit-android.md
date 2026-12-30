# The kit's classes: Android

Each class imitates one Material 3 component. `python3 <skill>/scripts/guide.py kit android fab chip` prints only those rows.

## Components: Android (`.md`, `android.css`)

| Class | Imitates |
|---|---|
| `.md-appbar` (`.center`, `.medium`, `.large`, `.scrolled`) › `.md-icon-btn`, `.md-appbar-title` | `TopAppBar`, `CenterAlignedTopAppBar`, `MediumFlexibleTopAppBar`, `LargeFlexibleTopAppBar` |
| `.md-appbar-titles` › `.md-appbar-title` + `.md-appbar-subtitle` | The `subtitle` of a `TopAppBar`; medium and large bars grow for it |
| `.md-appbar` › `.md-search` + `.md-icon-btn` | `AppBarWithSearch` |
| `.md-icon-btn` (`.filled`, `.tonal`, `.outlined`) | `IconButton` and its variants; with `aria-pressed`, `IconToggleButton`: chosen, it turns square |
| `.md-scroll`, `.md-pad`, `.md-section-title` | The scrolling content of a `Scaffold` |
| `.md-btn` (`.tonal`, `.elevated`, `.outlined`, `.text`, `.error`, `.wide`) | `Button`, `FilledTonalButton`, `ElevatedButton`, `OutlinedButton`, `TextButton` |
| `.md-btn.xs`, `.m`, `.l`, `.xl`; `.square` | Heights 32, 56, 96, 136 (40 with none); the square shape |
| `.md-btn.toggle` + `aria-pressed` | `ToggleButton`; add `.tonal`, `.elevated` or `.outlined` |
| `.md-btn-group` (`.tonal`, `.xs`, `.m`, `.hug`) › `button` + `aria-pressed` | Connected `ButtonGroup`: choose a view or an option. `.hug`: as wide as its labels |
| `.md-standard-group` (`.xs`, `.m`, `.l`, `.xl`) › `.md-btn`, `.md-icon-btn` | Standard `ButtonGroup`: related actions |
| `.md-split-btn` (`.tonal`) › two `button`s, the second with `aria-expanded` | `SplitButtonLayout` |
| `.md-fab` (`.medium`, `.large`, `.above-navbar`) | `FloatingActionButton`, `MediumFloatingActionButton`, `LargeFloatingActionButton`, extended when it has a label |
| `.md-fab-menu` (`.secondary`, `.tertiary`) › `.md-fab-item`s, `.md-fab-close` | `FloatingActionButtonMenu`, open |
| `.md-floating-toolbar` (`.vibrant`, `.vertical`) › `.md-icon-btn`, `.md-fab` | `HorizontalFloatingToolbar`, `VerticalFloatingToolbar` |
| `.md-docked-toolbar` › `.md-icon-btn` | `FlexibleBottomAppBar`: a screen's actions; never with a navigation bar |
| `.md-card` (`.elevated`, `.outlined`) › `.md-card-body` | `Card`, `ElevatedCard`, `OutlinedCard` |
| `.md-list-item` (`.two`, `.three`, `.selected`) › `.md-list-item-body`, `.md-trailing`, `.md-avatar`; `.md-divider` | `ListItem`; `HorizontalDivider` |
| `.md-list.segmented` › `.md-list-item`s | `SegmentedListItem`: settings and grouped rows; no dividers inside |
| `.md-field` (`.outlined`, `.focused`, `.error`) › `.md-field-body`; `.md-supporting` | `TextField`, `OutlinedTextField`, supporting text |
| `.md-field.expressive` (`.outlined`, `.focused`, `.error`); `.md-field-group` | The Expressive text field, for new designs: corners 16 (Compose draws 12), label always inside; fields of one subject, joined |
| `.md-search` (`.focused`); `.md-search-view` (`.docked`) › `.md-search`, `.md-scroll` | `SearchBar`; the open search, full screen, or docked from medium |
| `.md-switch`, `.md-checkbox` (`.error`), `.md-radio` | `Switch`, `Checkbox` (`aria-checked="mixed"` for `TriStateCheckbox`), `RadioButton` |
| `.md-chip` (in `.md-chips`, `.wrap`) | `FilterChip`; `aria-selected="true"` and a check when chosen |
| `.md-input-chip` › two `button`s: the name, then the X | `InputChip`: what the person entered |
| `.md-slider` (`.s`, `.m`, `.l`, `.xl`, `.centered`) | `Slider`: tracks of 24, 40, 56, 96 (16 with none); `--value: 40%` |
| `.md-slider.range` › `<i>`; `.md-slider` › `.md-stops` › `<i>`s | `RangeSlider` (`--from`, `--value`); the stops of a stepped slider: `.on` under the active track, `.at` under the handle |
| `.md-segmented` | `SegmentedButton`: only for an app that has it; a new screen uses `.md-btn-group` |
| `.md-progress` (`.thick`), `.md-loading` | `LinearProgressIndicator`, `CircularProgressIndicator` |
| `.md-loading-expressive` (`.contained`) | `LoadingIndicator`, `ContainedLoadingIndicator`: a still approximation of a loop of seven shapes |
| `.md-badge` (`.dot`), `.md-status` | `Badge`, inside a `.md-nav-item` or `.md-icon-btn`; a state mark |
| `.md-tabs` (`.icons`, `.secondary`, `.scroll`) | `PrimaryTabRow`, `SecondaryTabRow` and their scrollable forms |
| `.md-navbar` (`.horizontal`, `.tall`) › `.md-nav-item` | `ShortNavigationBar`, 64 high; `.horizontal` at 600 to 839; `.tall`, the old `NavigationBar` of 80. `.short` changes nothing |
| `.md-layout` › `.md-rail` (`.narrow`, `.expanded`, `.modal`) | `WideNavigationRail`; `.modal` opens over the content with `.expanded` and a scrim |
| `.md-layout` › `.md-pane` (`.list`, `.supporting`) | Panes of `ListDetailPaneScaffold` or `SupportingPaneScaffold`: halves at 600 to 839, then a fixed pane of 360, 412 from 1200 |
| `.md-scrim` + `.md-sheet`, `.md-dialog` (`.with-icon`) › `.md-dialog-actions` | `ModalBottomSheet`; `AlertDialog`, centred under its icon |
| `.md-snackbar` | `Snackbar`; it rises above the bar and the FAB |
| `.md-menu` (`.vibrant`) › `.md-menu-item`s, or `.md-menu-group`s of them | `DropdownMenu`; groups instead of dividers; `aria-checked="true"` on the chosen item |
| `.md-side-sheet` (`.modal`, `.detached`) › `header`, `.md-scroll` | A side sheet (Compose has no component for it: a composition) |
| `.md-tooltip` (`.rich`, `.below`, `.end`) | `PlainTooltip`, `RichTooltip`, inside the button it names, or beside it in a `position: relative` box |
| `.md-scroll-field` (`.three`, `.four`, `.typing`) › `span`, `b`, `span` | `ScrollField`: the value before, the chosen one, the next |
| `.md-time-picker` (`.inline`) › `.md-time-fields` or `.md-dial`, `.md-dialog-actions` | `TimePickerDialog`: `.md-scroll-field`, `.md-colon`, `.md-scroll-field`, `.md-period`; or the clock |
| `.md-date-picker` (`.docked`, `.inline`) › `.md-date-head`, `.md-date-nav`, `.md-date-grid`, `.md-dialog-actions` | `DatePickerDialog`; days `.today`, `.from`, `.in-range`, `.to`, `aria-selected` |
| `.md-carousel` (`.multi`, `.hero`) › `.md-carousel-item` (`.medium`, `.small`) | `HorizontalUncontainedCarousel`, `HorizontalMultiBrowseCarousel`, `HorizontalCenteredHeroCarousel` |
| `.md-empty` | An empty state (Material has no component for it: a composition) |
| Text: `.md-display-large … .md-label-small`; `.md-emphasized`; `.variant` | The type scale; its emphasized weight; on-surface-variant |

**Window sizes.** Put `data-max-width="599"` on `.md-navbar`, `data-min-width="600" data-max-width="839"` on a second one with `.horizontal`, and `data-min-width="840"` on the rail, so one
template adapts as `NavigationSuiteScaffold` does. Margins are 16, and 24 from 600, by themselves.

**States in a still picture.** `.is-hover`, `.is-focus` and `.is-pressed` draw a state on buttons, chips, rows, tabs and navigation items; `disabled` draws its own form. The focus ring is
secondary. Never leave one of these on a normal screen.

**Fill against fill.** The parts not chosen of `.md-btn-group`, and `.md-field.expressive`, are surface-container: on a page or pane of that colour use `.tonal` and `.outlined`.
`.md-list.segmented` reads best on a screen with `data-class="md-grouped"`.

**For a product's main screens**, tonal and with no outline: `.md-hero-card`, `.md-bento` › `.md-tile`, `.md-media-card`, `.md-media-cover`, `.md-hero`, `.md-stat-strip`,
`.md-metric-hero`, `.md-ring`, `.md-sparkline`, `.md-skeleton`, `.md-sticky-bar`.

**How they nest**: `.md-hero-card` holds your text and one `.md-btn`; `.md-sticky-bar` (a summary and one `.md-btn`) lies over the end of the screen, outside `.md-scroll`, whose content
keeps clear of it with its own bottom padding. Outside `.md-scroll` too: `.md-fab`, `.md-fab-menu`, toolbars, `.md-snackbar`, menus, sheets, dialogs and pickers.

- `.md-dial` holds twelve `button`s in order, 1 to 12, the chosen one with `aria-checked="true"`; their targets meet at the edge, so each carries `data-overlap-ok`.
- `.md-date-grid` holds seven `span`s for the weekdays, an empty `span` for each blank day, then the days as `button`s.
- `.md-date-head` holds a `span` (what to choose) and a `div` with the date in `strong` and the edit button; `.md-date-nav`, the month as `.md-btn.text` and two `.md-icon-btn`.
- A `.md-menu` is a list, not a tile: give it `data-align-free`.
