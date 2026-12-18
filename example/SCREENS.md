# SimDrop: screen by screen

Generated from the design pages by `check_design.py <project> --write-notes`. Do not edit: change the page and run it again.

> The pages are a visual guide. Build each screen with the native structure and components named here, never by
> copying the drawing; where the system draws something differently, the system is right.

## The screens

| Screen | Flow | Presented as | Reached from | States |
|---|---|---|---|---|
| Conectar (`connect`) | connect-and-view | root | Conectar | ready, welcome, loading, error |
| Certificados (`certificates`) | connect-and-view | sheet | Certificados, Conectar, Escanear QR | installed, empty, error |
| Escanear QR (`scan-qr`) | connect-and-view | sheet | Certificados, Conectar, Escanear QR | scanning, loading, no-camera, error |
| Pegar enlace (`paste-link`) | connect-and-view | sheet | Conectar, Escanear QR, Pegar enlace | ready, loading, error |
| Sesión del Simulator (`simulator-session`) | connect-and-view | full-screen | Conectar, Escanear QR, Pegar enlace, Sesión del Simulator | live, loading, paused, error |

## Conectar (`connect`) · design.html

Root screen with Mac certificate readiness, paired Mac Access cards (iPhone, iPad, Apple Watch), a clean Welcome onboarding card when empty, and bottom Scan QR dock.

**States:** ready, welcome, loading, error

**Presented as:** root

**When touched:**

- Tocar Escanear QR → abre la cámara nativa para leer el QR de SimDrop en tu Mac (Escanear QR)
- Tocar Pegar enlace → abre la hoja para conectar con un Link copiado (Pegar enlace)
- Tocar Certificados → abre el gestor de certificados locales del Mac (Certificados)
- Tocar Conectar en un Simulator → abre la sesión a pantalla completa del Simulator (Sesión del Simulator)
- Sin red local → muestra ContentUnavailableView centrado con Reintentar (Conectar)

### iPhone

- **Structure:** NavigationStack root with large title (SimDrop), icon-only trailing Certificates toolbar button, Mac-anchored Access cards (iPhone, iPad, Apple Watch), and bottom action dock.
- **Native components:** `Button (.bordered › Paste Link)`, `Button (.borderedProminent Capsule)`, `Button (.borderedProminent)`, `Button (Certificate setup card)`, `Button (Certificate status card)`, `ContentUnavailableView (with prominent Retry action)`, `HStack (Numbered circle + VStack)`, `HStack (Rounded card + compact borderedProminent Capsule Connect)`, `NavigationStack › toolbar`, `ProgressView`, `ScrollView`, `Section`, `Section › footer`, `Section › header`, `ToolbarItem (.topBarTrailing) › Button (icon-only Liquid Glass)`, `VStack (Welcome onboarding card)`, `navigationTitle (.large)`, `safeAreaInset(edge: .bottom)`
- **Product components** (in COMPONENTS.md): `access-card`, `guided-step`
- **Tips for building it:**
  - Large title collapses automatically into the Liquid Glass navigation bar on scroll.
  - Keep the trailing Certificates ToolbarItem icon-only (.topBarTrailing) with accessibilityLabel.
  - Center both ProgressView (loading) and ContentUnavailableView (error) vertically in the viewport and hide the bottom dock.

## Certificados (`certificates`) · design.html

Guided in-app Mac certificate manager: upload a .cer/.pem file, verify its full SHA-256 fingerprint without truncation, or follow the 3-step install guide.

**States:** installed, empty, error

**Presented as:** sheet

**When touched:**

- Tocar Subir certificado → abre el selector nativo de Archivos para importar .cer o .pem (Certificados)
- Tocar Escanear QR de certificado → abre el escáner para descargar y verificar desde el Mac (Escanear QR)
- Subir archivo no válido → muestra aviso de error y mantiene los certificados previos (Certificados)
- Tocar Cerrar → cierra la hoja y vuelve a Conectar

### iPhone

- **Structure:** NavigationStack inside a .large modal sheet with leading Close button, full-width Mac certificate rows (or 3-step install guide when empty), and bottom Upload CTA.
- **Native components:** `Button (.bordered › Scan Certificate QR)`, `Button (.borderedProminent › fileImporter)`, `HStack (List .insetGrouped row + swipeActions .destructive)`, `HStack (Numbered circle + VStack)`, `HStack (inline error callout)`, `List (.insetGrouped)`, `NavigationStack › toolbar (Sheet)`, `Section`, `Section › footer`, `Section › header`, `ToolbarItem (.cancellationAction) › Button`, `VStack (3-step certificate install card)`, `safeAreaInset(edge: .bottom)`
- **Product components** (in COMPONENTS.md): `certificate-row`, `guided-step`
- **Tips for building it:**
  - Use SwiftUI .fileImporter(isPresented:allowedContentTypes: [.x509Certificate, .data]) for uploading .cer/.pem/.der files.
  - Render the SHA-256 fingerprint with .font(.caption.monospaced()) and .textSelection(.enabled) on its own full-width line.

## Escanear QR (`scan-qr`) · design.html

Authentic Apple Camera QR scanner (DataScannerViewController) focusing directly on the SimDrop Mac app's QR code, with Paste Link fallback.

**States:** scanning, loading, no-camera, error

**Presented as:** sheet

**When touched:**

- Detectar QR de SimDrop → conecta con el Mac y abre la sesión del Simulator (Sesión del Simulator)
- Tocar Pegar enlace → abre la hoja para introducir el Link manualmente (Pegar enlace)
- QR de Mac sin certificado → abre Certificados para instalar y confiar en el Mac (Certificados)
- Sin permiso de cámara → muestra estado centrado con Abrir Ajustes y Pegar enlace (Escanear QR)
- Tocar Cerrar → cierra el escáner y vuelve a Conectar

### iPhone

- **Structure:** Full-bleed camera viewfinder inside a .large modal sheet on dark-canvas with circular Liquid Glass Close and Torch controls and bottom Paste Link pill.
- **Native components:** `Apple Camera QR Scanner (3x3 grid + yellow QR detection pill)`, `Apple Camera detected QR Link pill`, `Apple Camera shutter deck`, `Button (.bordered › Paste Link fallback)`, `Button (.borderedProminent › Install Certificate)`, `Button (.borderedProminent › Open Settings)`, `Button (.glassEffect Circle)`, `Camera Shutter Button`, `Camera top controls (Flash, Live, Torch)`, `ContentUnavailableView`, `ProgressView (verifying QR)`, `QR viewfinder reticle`, `Toolbar (Liquid Glass overlay)`, `safeAreaInset(edge: .bottom)`
- **Tips for building it:**
  - Wrap VisionKit DataScannerViewController (recognizedDataTypes: [.barcode(symbologies: [.qr])]) or AVCaptureSession.
  - Keep .preferredColorScheme(.dark) on the camera sheet so status bar and overlay chrome stay crisp white over video.

## Pegar enlace (`paste-link`) · design.html

Compact .medium sheet to paste a SimDrop HTTPS Link (including its certificate fingerprint fragment) and connect.

**States:** ready, loading, error

**Presented as:** sheet

**When touched:**

- Tocar Conectar (Link válido) → inicia la sesión con el Simulator del Mac (Sesión del Simulator)
- Link inválido o caducado → muestra el motivo exacto debajo del campo (Pegar enlace)
- Tocar Cerrar → descarta la hoja sin conectar

### iPhone

- **Structure:** NavigationStack inside a .medium/.large modal sheet with full-width grouped URL TextField, native PasteButton, and bottom Connect CTA.
- **Native components:** `Button (.borderedProminent)`, `Form`, `NavigationStack › toolbar (Medium Sheet)`, `PasteButton`, `PasteButton(payloadType: URL.self)`, `ProgressView`, `Section`, `TextField (.keyboardType(.URL))`, `ToolbarItem (.cancellationAction) › Button`, `safeAreaInset(edge: .bottom)`
- **Tips for building it:**
  - Use SwiftUI PasteButton(payloadType: URL.self) so iOS never shows an unexpected Allow Paste banner.
  - Keep the primary Conectar button anchored at the bottom via .safeAreaInset(edge: .bottom).

## Sesión del Simulator (`simulator-session`) · design.html

Pure-black full-screen Simulator viewport with centered Apple-style top bar (Close leading, Simulator title centered, Access pill trailing) and direct screen touch — zero web toolbars.

**States:** live, loading, paused, error

**Presented as:** full-screen

**When touched:**

- Tocar la pantalla del Simulator → envía el toque directamente al Simulator en el Mac (en modo Control) (Sesión del Simulator)
- Tocar X (Cerrar sesión) → cierra la sesión y vuelve a Conectar
- Pausa desde el Mac → muestra estado en pausa centrado hasta que el Mac reanude (Sesión del Simulator)
- Caída de red o Access caducado → muestra error centrado con Reintentar (Sesión del Simulator)

### iPhone

- **Structure:** fullScreenCover on pure black (#000000) with centered 3-column top overlay (X leading, Simulator title centered, Access pill trailing) and full-screen interactive Simulator canvas.
- **Native components:** `Button (.borderedProminent)`, `Button (.glassEffect Circle › Dismiss)`, `ContentUnavailableView`, `ContentUnavailableView (with prominent Retry action)`, `HStack (safeAreaInset .top › Close + Centered Title + Access pill)`, `HStack (safeAreaInset .top › Close + Centered Title + Paused pill)`, `HStack (safeAreaInset .top › Close + Centered Title)`, `SimulatorVideoView (direct touch forwarding)`, `ZStack › fullScreenCover Simulator canvas + centered Apple top overlay`, `fullScreenCover › ContentUnavailableView`, `fullScreenCover › ProgressView`
- **Tips for building it:**
  - Keep the top overlay below the Dynamic Island safe area and center the Simulator title as Apple HIG specifies.
  - Map SwiftUI/UIKit touch coordinates directly to the Simulator logical point space.

