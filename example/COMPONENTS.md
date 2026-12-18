# Components

Generated from the design pages by `check_design.py <project> --write-notes`. Do not edit: change the page and run it again.

What the app is built from: the product's own components, each one reusable view or composable built once, then the
platform's native components the pages use.

### Product components

Each is one reusable view (SwiftUI) or composable (Compose), built once and used on the screens listed.

| Component | Platform | Made of | Use it when | Not when | Used on |
|---|---|---|---|---|---|
| `access-card` | iPhone | HStack (Rounded card + compact borderedProminent Capsule Connect) | Mac-anchored Simulator Access cards on Connect (iPhone, iPad, Apple Watch) with a compact 1-tap Connect pill. | Do not use for certificates (use certificate-row). | connect |
| `certificate-row` | iPhone | HStack (List .insetGrouped row + swipeActions .destructive) | Showing an installed Mac authority certificate with its full hostname, verifiable SHA-256 fingerprint, and trust status without truncating critical data. | Do not use for live Simulator sessions or Access links. | certificates |
| `guided-step` | iPhone | HStack (Numbered circle + VStack) | Numbered 1-2-3 setup walkthrough rows on Connect Welcome and Certificates empty state. | Do not use for interactive lists or selectable options. | certificates, connect |

### iPhone

| Native component | Uses | Screens | Documentation |
|---|---|---|---|
| `Apple Camera QR Scanner (3x3 grid + yellow QR detection pill)` | 1 | scan-qr |  |
| `Apple Camera detected QR Link pill` | 1 | scan-qr |  |
| `Apple Camera shutter deck` | 1 | scan-qr |  |
| `Button (.bordered › Paste Link fallback)` | 1 | scan-qr |  |
| `Button (.bordered › Paste Link)` | 1 | connect |  |
| `Button (.bordered › Scan Certificate QR)` | 1 | certificates |  |
| `Button (.borderedProminent Capsule)` | 3 | connect |  |
| `Button (.borderedProminent › Install Certificate)` | 1 | scan-qr |  |
| `Button (.borderedProminent › Open Settings)` | 1 | scan-qr |  |
| `Button (.borderedProminent › fileImporter)` | 1 | certificates |  |
| `Button (.borderedProminent)` | 4 | connect, paste-link, simulator-session |  |
| `Button (.glassEffect Circle › Dismiss)` | 4 | simulator-session |  |
| `Button (.glassEffect Circle)` | 2 | scan-qr |  |
| `Button (Certificate setup card)` | 1 | connect |  |
| `Button (Certificate status card)` | 1 | connect |  |
| `Camera Shutter Button` | 1 | scan-qr |  |
| `Camera top controls (Flash, Live, Torch)` | 1 | scan-qr |  |
| `ContentUnavailableView` | 3 | scan-qr, simulator-session |  |
| `ContentUnavailableView (with prominent Retry action)` | 2 | connect, simulator-session |  |
| `Form` | 1 | paste-link |  |
| `HStack (List .insetGrouped row + swipeActions .destructive)` | 2 | certificates |  |
| `HStack (Numbered circle + VStack)` | 6 | certificates, connect |  |
| `HStack (Rounded card + compact borderedProminent Capsule Connect)` | 3 | connect |  |
| `HStack (inline error callout)` | 1 | certificates |  |
| `HStack (safeAreaInset .top › Close + Centered Title + Access pill)` | 1 | simulator-session |  |
| `HStack (safeAreaInset .top › Close + Centered Title + Paused pill)` | 1 | simulator-session |  |
| `HStack (safeAreaInset .top › Close + Centered Title)` | 2 | simulator-session |  |
| `List (.insetGrouped)` | 2 | certificates |  |
| `NavigationStack › toolbar` | 1 | connect |  |
| `NavigationStack › toolbar (Medium Sheet)` | 1 | paste-link |  |
| `NavigationStack › toolbar (Sheet)` | 1 | certificates |  |
| `PasteButton` | 1 | paste-link |  |
| `PasteButton(payloadType: URL.self)` | 1 | paste-link |  |
| `ProgressView` | 2 | connect, paste-link |  |
| `ProgressView (verifying QR)` | 1 | scan-qr |  |
| `QR viewfinder reticle` | 1 | scan-qr |  |
| `ScrollView` | 1 | connect |  |
| `Section` | 3 | certificates, connect, paste-link |  |
| `Section › footer` | 2 | certificates, connect |  |
| `Section › header` | 2 | certificates, connect |  |
| `SimulatorVideoView (direct touch forwarding)` | 1 | simulator-session |  |
| `TextField (.keyboardType(.URL))` | 1 | paste-link |  |
| `Toolbar (Liquid Glass overlay)` | 1 | scan-qr |  |
| `ToolbarItem (.cancellationAction) › Button` | 2 | certificates, paste-link |  |
| `ToolbarItem (.topBarTrailing) › Button (icon-only Liquid Glass)` | 1 | connect |  |
| `VStack (3-step certificate install card)` | 1 | certificates |  |
| `VStack (Welcome onboarding card)` | 1 | connect |  |
| `ZStack › fullScreenCover Simulator canvas + centered Apple top overlay` | 1 | simulator-session |  |
| `fullScreenCover › ContentUnavailableView` | 2 | simulator-session |  |
| `fullScreenCover › ProgressView` | 1 | simulator-session |  |
| `navigationTitle (.large)` | 1 | connect |  |
| `safeAreaInset(edge: .bottom)` | 4 | certificates, connect, paste-link, scan-qr |  |

### Symbols

| Icon in the pages | SF Symbol | Material Symbol | Used on |
|---|---|---|---|
| `bolt` | `bolt` | `bolt` | iPhone: scan-qr |
| `camera` | `camera` | `photo_camera` | iPhone: scan-qr |
| `chevron-right` | `chevron.forward` | `chevron_right` | iPhone: connect |
| `close` | `xmark` | `close` | iPhone: certificates, paste-link, scan-qr, simulator-session |
| `compass` | `safari` | `explore` | iPhone: scan-qr |
| `copy` | `document.on.document` | `content_copy` | iPhone: paste-link |
| `ipad` | `ipad.sizes` | `tablet_mac` | iPhone: connect |
| `iphone` | `iphone` | `smartphone` | iPhone: connect |
| `link` | `link` | `link` | iPhone: connect, scan-qr |
| `pause` | `pause.fill` | `pause` | iPhone: simulator-session |
| `photo` | `photo` | `image` | iPhone: scan-qr |
| `qr` | `qrcode` | `qr_code_2` | iPhone: certificates, connect, scan-qr |
| `refresh` | `arrow.clockwise` | `refresh` | iPhone: scan-qr |
| `shield` | `checkmark.shield` | `verified_user` | iPhone: certificates, connect, scan-qr |
| `upload` | `arrow.up.circle` | `upload` | iPhone: certificates |
| `warning` | `exclamationmark.triangle` | `warning` | iPhone: certificates |
| `watch` | `applewatch` | `watch` | iPhone: connect |
| `wifi-off` | `wifi.slash` | `wifi_off` | iPhone: connect, simulator-session |

### Custom components

None: every element is native.
