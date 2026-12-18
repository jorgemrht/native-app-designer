import SwiftUI

struct RootView: View {
    var body: some View {
        TabView {
            Tab("Hoy", systemImage: "sun.max") { NavigationStack { TodayScreen() } }
            Tab("Historial", systemImage: "clock") { NavigationStack { HistoryScreen() } }
            Tab("Perfil", systemImage: "person") { NavigationStack { ProfileScreen() } }
        }
        .tint(.brandPrimary)
    }
}
