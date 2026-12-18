# Native iconography: SF Symbols 7 & Material Symbols

Every icon in a native mobile design comes from the platform's own symbol system — **SF Symbols 7+** on Apple
platforms and **Material Symbols** on Android. Never use emojis as UI chrome, never invent custom icons where a
standard platform symbol exists, and never transplant one platform's symbol onto the other.

## Contents
- SF Symbols 7 (iOS, iPadOS, macOS 27+)
- Material Symbols (Android 13+ Material 3 Expressive)
- RTL mirroring rules
- Cross-platform semantic icon catalog (`icons.js`)

## SF Symbols 7 (Apple 27+)

- **Weights & scales**: 9 weights (Ultralight to Black) align 1:1 with San Francisco text weights; match the adjacent
  text weight. Three scales (`small`, `medium` default, `large`) size relative to SF cap height (`imageScale`) — change
  scale for emphasis without breaking weight parity with adjacent text.
- **Rendering modes** (paths grouped into primary / secondary / tertiary layers; always use semantic system colours so
  Dark Mode, vibrancy and Increase Contrast adapt automatically):
  - **Monochrome**: single colour across all layers — default for toolbars, inline text and standard list rows.
  - **Hierarchical**: single colour with automatic per-layer opacity for depth (e.g. `cloud.sun.rain.fill`). Use this
    for depth; **never** use Variable Colour for depth.
  - **Palette**: 2–3 explicit colours mapped to layers (when 2 colours are given on a 3-layer symbol, secondary and
    tertiary share the second colour).
  - **Multicolor**: intrinsic semantic colours (e.g. green `leaf`, red `trash.slash`).
  - **Variable Colour & Gradients (SF Symbols 7+)**: Variable Colour maps 0–100 % thresholds to layers for dynamic
    state (signal strength, volume, capacity — opt static layers out). Single-color linear gradients (SF Symbols 7+)
    work best at large display sizes.
- **Design variants**:
  - `outline` (default): toolbars, navigation bars, lists, inline beside text.
  - `.fill`: tab bars (especially selected state), swipe actions, accent-tinted emphasis. Let system containers pick
    the variant automatically where possible.
  - Enclosed (`.circle`, `.square`, `.rectangle`): improves legibility at small sizes; `.slash` communicates
    off/unavailable state; combinable with `.fill`.
- **Symbol effects**: `appear`, `disappear`, `bounce`, `scale`, `pulse`, `variableColor`, `replace` (Magic Replace
  by default for related shapes), `wiggle`, `breathe`, `rotate`, and `drawOn` / `drawOff` (SF Symbols 7+). Use
  sparingly with a clear purpose word ([motion.md](motion.md)).
- **Hard legal & accessibility rules**:
  - Never use SF Symbols (or look-alikes) inside app icons, logos or trademarks, and never alter copyrighted
    Apple-product symbols. In `kit/icons.js`, device keys (`iphone`, `ipad`, `watch`, `laptop`) exist only for apps
    that literally name or inspect those Apple devices (e.g. a device/simulator manager) — never as generic UI metaphors.
  - Decorative symbols paired with visible text are hidden from the accessibility tree; standalone or interactive
    symbols always carry an `.accessibilityLabel` (noun) and `.accessibilityHint` (action) when non-obvious.

## Material Symbols (Android 13+ M3E)

- **Use Material Symbols** — never the deprecated `material-icons-extended` vector library.
- **Style consistency**: pick **one** family per product and never mix them:
  - **Rounded**: warm, friendly, expressive consumer UI (default for Material 3 Expressive).
  - **Outlined**: crisp, geometric, utilitarian or pro/data tools.
- **Four variable font axes**:
  | Axis | Range / values | Rule |
  |---|---|---|
  | `FILL` | `0` (outlined) → `1` (filled) | `0` for unselected/default states; `1` for active navigation destinations and selected toggles |
  | `wght` | `300` – `500` (`400` default) | Match the adjacent type scale weight (`400` with Body/Label, `500` with Emphasized) |
  | `GRAD` | `-25` to `0` (`+200` emphasis) | Use `-25` on dark surfaces to compensate optically for halation without shifting glyph bounds |
  | `opsz` | `20` / `24` / `40` / `48` | Match the rendered dp size (`20` compact/chips, `24` standard bars/lists, `40`/`48` empty states) |
- **Standard sizes**: `24 dp` inside `48 × 48 dp` touch targets for bars, lists and buttons; `18 dp` inside chips;
  `20 dp` inside compact buttons; `48–56 dp` for empty-state illustrations.

## RTL mirroring rules

Mark directional icons with `data-directional` in `design.html` so they flip automatically in right-to-left languages:

- **Flip**: back/forward chevrons and arrows, send/reply/forward, list bullets, text-alignment bars, sidebar/inspector
  panels, undo/redo, progress/reading-direction arrows.
- **Never flip**: checkmarks, slashes, clocks/timers, media playback controls (play/pause/skip), brand logos,
  magnifying glass, musical notes, and right-handed tools (pencil, wrench).

## Cross-platform semantic icon catalog (`icons.js`)

Use `<i data-icon="<key>"></i>` in `design.html` (add `data-filled` for selected tab/filled variants and
`data-directional` when RTL-mirrored). The kit stamps `data-symbol-ios` and `data-symbol-android` automatically for
`SCREENS.md` and `COMPONENTS.md`.

### Navigation & chrome
| Key | SF Symbol | Material Symbol | RTL |
|---|---|---|---|
| `back` / `arrow-back` | `chevron.backward` | `arrow_back` | Flip |
| `chevron-left` / `chevron-right` / `forward` | `chevron.backward` / `chevron.forward` | `chevron_left` / `chevron_right` | Flip |
| `up` / `down` | `chevron.up` / `chevron.down` | `expand_less` / `expand_more` | — |
| `close` | `xmark` | `close` | — |
| `home` | `house` | `home` | — |
| `search` | `magnifyingglass` | `search` | — |
| `menu` | `line.3.horizontal` | `menu` | — |
| `more` | `ellipsis` | `more_vert` | — |
| `sidebar` / `inspector` | `sidebar.leading` / `sidebar.trailing` | `side_navigation` / `right_panel_open` | Flip |
| `settings` | `gearshape` | `settings` | — |
| `sliders` | `slider.horizontal.3` | `tune` | — |
| `filter` / `sort` | `line.3.horizontal.decrease` / `arrow.up.arrow.down` | `filter_list` / `swap_vert` | — |
| `list` / `grid` | `list.bullet` / `square.grid.2x2` | `list` / `grid_view` | `list`: Flip |

### Actions & editing
| Key | SF Symbol | Material Symbol | RTL |
|---|---|---|---|
| `add` / `plus-circle` / `remove` | `plus` / `plus.circle` / `minus` | `add` / `add_circle` / `remove` | — |
| `check` / `check-circle` / `x-circle` | `checkmark` / `checkmark.circle` / `xmark.circle` | `check` / `check_circle` / `cancel` | — |
| `edit` / `trash` / `archive` | `pencil` / `trash` / `archivebox` | `edit` / `delete` / `archive` | — |
| `share` / `download` / `upload` | `square.and.arrow.up` / `arrow.down.circle` / `arrow.up.circle` | `share` / `download` / `upload` | — |
| `copy` / `paperclip` / `link` | `document.on.document` / `paperclip` / `link` | `content_copy` / `attach_file` / `link` | — |
| `refresh` / `undo` / `redo` | `arrow.clockwise` / `arrow.uturn.backward` / `arrow.uturn.forward` | `refresh` / `undo` / `redo` | `undo`/`redo`: Flip |
| `bookmark` / `heart` / `star` / `flag` | `bookmark` / `heart` / `star` / `flag` | `bookmark` / `favorite` / `star` / `flag` | — |

### Account, security & status
| Key | SF Symbol | Material Symbol | RTL |
|---|---|---|---|
| `person` / `people` / `logout` | `person` / `person.2` / `rectangle.portrait.and.arrow.right` | `person` / `group` / `logout` | `logout`: Flip |
| `lock` / `key` / `shield` | `lock` / `key` / `checkmark.shield` | `lock` / `key` / `verified_user` | — |
| `faceid` / `fingerprint` / `passkey` | `faceid` / `touchid` / `person.badge.key` | `face` / `fingerprint` / `passkey` | — |
| `eye` / `eye-off` | `eye` / `eye.slash` | `visibility` / `visibility_off` | — |
| `info` / `warning` / `help` | `info.circle` / `exclamationmark.triangle` / `questionmark.circle` | `info` / `warning` / `help` | — |
| `bell` / `wifi` / `wifi-off` | `bell` / `wifi` / `wifi.slash` | `notifications` / `wifi` / `wifi_off` | — |

### Communication, productivity, media & domains
| Domain | Keys (SF Symbol ↔ Material Symbol) |
|---|---|
| **Communication** | `mail` (`envelope` / `mail`), `chat` (`bubble.left` / `chat_bubble`), `send` (`paperplane` / `send`), `phone` (`phone` / `call`), `inbox` (`tray` / `inbox`) |
| **Productivity** | `calendar` (`calendar` / `calendar_today`), `clock` (`clock` / `schedule`), `folder` (`folder` / `folder`), `doc` (`doc` / `description`), `tag` (`tag` / `sell`), `layers` (`square.3.layers.3d` / `layers`) |
| **Finance & Commerce** | `wallet` (`wallet.bifold` / `account_balance_wallet`), `card` (`creditcard` / `credit_card`), `cart` (`cart` / `shopping_cart`), `bag` (`bag` / `shopping_bag`), `receipt` (`receipt` / `receipt_long`), `chart` (`chart.bar` / `bar_chart`), `trending-up` (`chart.line.uptrend.xyaxis` / `trending_up`), `trending-down` (`chart.line.downtrend.xyaxis` / `trending_down`), `qr` (`qrcode` / `qr_code_2`) |
| **Weather & Ambient** | `sun` (`sun.max` / `wb_sunny`), `moon` (`moon.stars` / `dark_mode`), `cloud` (`cloud` / `cloud`), `rain` (`cloud.rain` / `rainy`), `wind` (`wind` / `air`), `waves` (`water.waves` / `waves`), `compass` (`safari` / `explore`), `thermometer` (`thermometer.medium` / `device_thermostat`), `drop` (`drop` / `water_drop`), `leaf` (`leaf` / `eco`), `flame` (`flame` / `local_fire_department`) |
| **Health & Fitness** | `activity` (`waveform.path.ecg` / `ecg_heart`), `walk` (`figure.walk` / `directions_walk`), `run` (`figure.run` / `directions_run`), `sleep` (`bed.double` / `bedtime`), `trophy` (`trophy` / `emoji_events`), `target` (`target` / `track_changes`) |
| **Travel & Local** | `pin` (`mappin` / `location_on`), `map` (`map` / `map`), `navigation` (`location` / `near_me`), `plane` (`airplane` / `flight`), `train` (`tram` / `train`), `car` (`car` / `directions_car`), `utensils` (`fork.knife` / `restaurant`), `coffee` (`cup.and.saucer` / `local_cafe`), `ticket` (`ticket` / `confirmation_number`), `globe` (`globe` / `language`) |
| **Media & Creative** | `photo` (`photo` / `image`), `camera` (`camera` / `photo_camera`), `mic` (`mic` / `mic`), `play` (`play.fill` / `play_arrow`), `pause` (`pause.fill` / `pause`), `skip-next` (`forward.end.fill` / `skip_next`), `skip-prev` (`backward.end.fill` / `skip_previous`), `music` (`music.note` / `music_note`), `headphones` (`headphones` / `headphones`), `volume` (`speaker.wave.2` / `volume_up`), `book` (`book` / `menu_book`), `bolt` (`bolt` / `bolt`), `sparkle` (`sparkles` / `auto_awesome`) |
