import SwiftUI

// The app's colours live in Assets.xcassets as colour sets with light and dark values.
extension Color {
    static let brandPrimary = Color("BrandPrimary")   // the accent: actions and selection
    static let inkPrimary = Color("InkPrimary")       // main text on SurfaceCard
    static let surfaceCard = Color("SurfaceCard")     // cards on the grouped background
}

extension Font {
    static let cardTitle = Font.headline
    static let cardDetail = Font.subheadline
}
