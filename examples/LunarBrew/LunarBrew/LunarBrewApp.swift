// Copyright 2026 The Lunatap Authors
// Licensed under the Apache License, Version 2.0. See LICENSE in the repository root.

import SwiftUI

@main
struct LunarBrewApp: App {
    @State private var store = Store()

    var body: some Scene {
        WindowGroup {
            RootView()
                .environment(store)
                .tint(Theme.accent)
        }
    }
}
