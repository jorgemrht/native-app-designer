import SwiftUI

@main
struct AtrilApp: App {
    var body: some Scene {
        WindowGroup {
            LibraryView()
        }
        .commands {
            CommandMenu("Partitura") {
                Button("Página siguiente") {}.keyboardShortcut(.rightArrow, modifiers: [])
                Button("Página anterior") {}.keyboardShortcut(.leftArrow, modifiers: [])
            }
        }

        Settings {
            SettingsView()
        }

        MenuBarExtra("Atril", systemImage: "music.note.list") {
            Button("Abrir la última partitura") {}
        }
    }
}

struct SettingsView: View {
    @AppStorage("pedalTurnsPage") private var pedalTurnsPage = true

    var body: some View {
        Form {
            Toggle("El pedal pasa de página", isOn: $pedalTurnsPage)
        }
    }
}
