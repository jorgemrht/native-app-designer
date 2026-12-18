import SwiftUI

struct LibraryView: View {
    @State private var selection: Score.ID?
    @State private var scores: [Score] = []

    var body: some View {
        NavigationSplitView {
            List(scores, selection: $selection) { score in
                Text(score.title)
            }
        } detail: {
            if let selection {
                ScoreView(id: selection)
            } else {
                ContentUnavailableView("Elige una partitura", systemImage: "music.note")
            }
        }
        .toolbar {
            Button("Abrir…", systemImage: "folder") {}
        }
    }
}

struct Score: Identifiable {
    let id: URL
    let title: String
}

struct ScoreView: View {
    let id: Score.ID

    var body: some View {
        Text(id.lastPathComponent)
    }
}
