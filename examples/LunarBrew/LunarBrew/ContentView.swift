// Copyright 2026 The Lunatap Authors
// Licensed under the Apache License, Version 2.0. See LICENSE in the repository root.

import SwiftUI

// MARK: - Theme

enum Theme {
    static let night = Color(red: 0.11, green: 0.10, blue: 0.27)
    static let indigo = Color(red: 0.26, green: 0.22, blue: 0.79)
    static let accent = Color(red: 0.36, green: 0.30, blue: 0.86)
    static let moon = Color(red: 0.96, green: 0.77, blue: 0.32)
    static let cream = Color(red: 0.98, green: 0.96, blue: 0.93)
}

// MARK: - Model

struct Drink: Identifiable, Hashable {
    let id: String
    let name: String
    let note: String
    let symbol: String
    let basePrice: Double
    let colors: [Color]
    let category: String
}

enum Size: String, CaseIterable, Identifiable {
    case small = "S", medium = "M", large = "L"
    var id: String { rawValue }
    var extra: Double { self == .small ? 0 : self == .medium ? 0.4 : 0.8 }
    var label: String { self == .small ? "Small" : self == .medium ? "Medium" : "Large" }
}

struct CartLine: Identifiable {
    let id = UUID()
    let drink: Drink
    let size: Size
    let oatMilk: Bool
    var price: Double { drink.basePrice + size.extra + (oatMilk ? 0.5 : 0) }
}

@Observable
final class Store {
    let menu: [Drink] = [
        Drink(id: "moonlight", name: "Moonlight Latte", note: "Vanilla, honey and a sprinkle of cinnamon", symbol: "moon.stars.fill", basePrice: 5.4, colors: [Theme.indigo, Theme.night], category: "Coffee"),
        Drink(id: "eclipse", name: "Eclipse Mocha", note: "Dark chocolate and double espresso", symbol: "cup.and.saucer.fill", basePrice: 5.8, colors: [Color(red: 0.36, green: 0.22, blue: 0.16), Color(red: 0.16, green: 0.10, blue: 0.08)], category: "Coffee"),
        Drink(id: "comet", name: "Comet Cold Brew", note: "Steeped for 18 hours, served over ice", symbol: "snowflake", basePrice: 4.9, colors: [Color(red: 0.13, green: 0.47, blue: 0.67), Color(red: 0.06, green: 0.19, blue: 0.33)], category: "Coffee"),
        Drink(id: "nebula", name: "Nebula Matcha", note: "Ceremonial matcha with oat milk", symbol: "leaf.fill", basePrice: 5.2, colors: [Color(red: 0.33, green: 0.62, blue: 0.36), Color(red: 0.12, green: 0.30, blue: 0.18)], category: "Tea"),
        Drink(id: "aurora", name: "Aurora Chai", note: "Spiced black tea, steamed milk", symbol: "sparkles", basePrice: 4.6, colors: [Color(red: 0.85, green: 0.45, blue: 0.30), Color(red: 0.45, green: 0.18, blue: 0.20)], category: "Tea"),
        Drink(id: "crescent", name: "Crescent Croissant", note: "Butter croissant, baked this morning", symbol: "sun.horizon.fill", basePrice: 3.8, colors: [Color(red: 0.93, green: 0.67, blue: 0.27), Color(red: 0.62, green: 0.36, blue: 0.12)], category: "Bakery"),
    ]
    var cart: [CartLine] = []
    var lastOrderNumber: Int? = nil

    var total: Double { cart.reduce(0) { $0 + $1.price } }
    func add(_ drink: Drink, size: Size, oatMilk: Bool) { cart.append(CartLine(drink: drink, size: size, oatMilk: oatMilk)) }
    func placeOrder() { lastOrderNumber = 1042; cart.removeAll() }
}

func price(_ value: Double) -> String { String(format: "$%.2f", value) }

// MARK: - Root

struct RootView: View {
    @Environment(Store.self) private var store
    @State private var tab = 0

    var body: some View {
        TabView(selection: $tab) {
            NavigationStack { HomeView() }
                .tabItem { Label("Menu", systemImage: "cup.and.saucer") }
                .tag(0)
            NavigationStack { CartView() }
                .tabItem { Label("Cart", systemImage: "bag") }
                .badge(store.cart.count)
                .tag(1)
            NavigationStack { RewardsView() }
                .tabItem { Label("Rewards", systemImage: "star") }
                .tag(2)
        }
    }
}

// MARK: - Home

struct HomeView: View {
    @Environment(Store.self) private var store
    @State private var category = "Coffee"
    private let categories = ["Coffee", "Tea", "Bakery"]

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 22) {
                VStack(alignment: .leading, spacing: 4) {
                    Text("Good evening, Ada")
                        .font(.subheadline).foregroundStyle(.secondary)
                    Text("What are we\nbrewing tonight?")
                        .font(.system(size: 32, weight: .bold, design: .rounded))
                }

                if let featured = store.menu.first {
                    NavigationLink(value: featured) { FeaturedCard(drink: featured) }
                        .buttonStyle(.plain)
                }

                HStack(spacing: 10) {
                    ForEach(categories, id: \.self) { name in
                        Button(name) { withAnimation(.snappy) { category = name } }
                            .font(.subheadline.weight(.semibold))
                            .padding(.horizontal, 16).padding(.vertical, 9)
                            .background(category == name ? Theme.night : Color(.secondarySystemBackground), in: Capsule())
                            .foregroundStyle(category == name ? .white : .primary)
                    }
                }

                LazyVGrid(columns: [GridItem(.flexible(), spacing: 14), GridItem(.flexible(), spacing: 14)], spacing: 14) {
                    ForEach(store.menu.filter { $0.category == category }) { drink in
                        NavigationLink(value: drink) { DrinkTile(drink: drink) }
                            .buttonStyle(.plain)
                    }
                }
            }
            .padding(20)
        }
        .background(Theme.cream.ignoresSafeArea())
        .navigationTitle("Lunar Brew")
        .navigationBarTitleDisplayMode(.inline)
        .navigationDestination(for: Drink.self) { DrinkDetailView(drink: $0) }
    }
}

struct DrinkArt: View {
    let drink: Drink
    var size: CGFloat = 56

    var body: some View {
        ZStack {
            LinearGradient(colors: drink.colors, startPoint: .topLeading, endPoint: .bottomTrailing)
            Circle().fill(.white.opacity(0.10)).frame(width: size * 2.2).offset(x: size * 0.9, y: -size * 0.8)
            Image(systemName: drink.symbol)
                .font(.system(size: size, weight: .semibold))
                .foregroundStyle(.white)
                .shadow(color: .black.opacity(0.25), radius: 8, y: 4)
        }
    }
}

struct FeaturedCard: View {
    let drink: Drink

    var body: some View {
        ZStack(alignment: .bottomLeading) {
            DrinkArt(drink: drink, size: 64)
                .frame(height: 190)
            VStack(alignment: .leading, spacing: 6) {
                Text("TONIGHT'S PICK").font(.caption.weight(.bold)).foregroundStyle(Theme.moon)
                Text(drink.name).font(.title2.weight(.bold)).foregroundStyle(.white)
                Text("From \(price(drink.basePrice))").font(.subheadline).foregroundStyle(.white.opacity(0.8))
            }
            .padding(20)
        }
        .clipShape(RoundedRectangle(cornerRadius: 24, style: .continuous))
        .shadow(color: Theme.indigo.opacity(0.35), radius: 18, y: 10)
        .accessibilityElement(children: .combine)
        .accessibilityLabel("\(drink.name), tonight's pick")
    }
}

struct DrinkTile: View {
    let drink: Drink

    var body: some View {
        VStack(alignment: .leading, spacing: 10) {
            DrinkArt(drink: drink, size: 34)
                .frame(height: 110)
                .clipShape(RoundedRectangle(cornerRadius: 16, style: .continuous))
            Text(drink.name).font(.subheadline.weight(.semibold)).lineLimit(1)
            Text(price(drink.basePrice)).font(.subheadline).foregroundStyle(.secondary)
        }
        .padding(10)
        .background(.white, in: RoundedRectangle(cornerRadius: 20, style: .continuous))
        .accessibilityElement(children: .combine)
        .accessibilityLabel(drink.name)
    }
}

// MARK: - Detail

struct DrinkDetailView: View {
    @Environment(Store.self) private var store
    @Environment(\.dismiss) private var dismiss
    let drink: Drink
    @State private var size: Size = .medium
    @State private var oatMilk = false
    @State private var added = false

    private var total: Double { drink.basePrice + size.extra + (oatMilk ? 0.5 : 0) }

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 24) {
                DrinkArt(drink: drink, size: 92)
                    .frame(height: 300)
                    .clipShape(RoundedRectangle(cornerRadius: 30, style: .continuous))

                VStack(alignment: .leading, spacing: 6) {
                    Text(drink.name).font(.system(size: 30, weight: .bold, design: .rounded))
                    Text(drink.note).foregroundStyle(.secondary)
                }

                VStack(alignment: .leading, spacing: 10) {
                    Text("Size").font(.headline)
                    Picker("Size", selection: $size) {
                        ForEach(Size.allCases) { Text($0.label).tag($0) }
                    }
                    .pickerStyle(.segmented)
                }

                Toggle("Oat milk  +$0.50", isOn: $oatMilk)
                    .font(.headline)
                    .padding(16)
                    .background(.white, in: RoundedRectangle(cornerRadius: 16, style: .continuous))
            }
            .padding(20)
        }
        .background(Theme.cream.ignoresSafeArea())
        .navigationBarTitleDisplayMode(.inline)
        .safeAreaInset(edge: .bottom) {
            Button {
                store.add(drink, size: size, oatMilk: oatMilk)
                withAnimation(.snappy) { added = true }
            } label: {
                Text(added ? "Added to cart" : "Add to cart · \(price(total))")
                    .font(.headline)
                    .frame(maxWidth: .infinity)
                    .padding(.vertical, 18)
                    .background(added ? Color.green : Theme.night, in: Capsule())
                    .foregroundStyle(.white)
            }
            .padding(.horizontal, 20)
            .padding(.bottom, 8)
            .accessibilityIdentifier("addToCart")
        }
    }
}

// MARK: - Cart

struct CartView: View {
    @Environment(Store.self) private var store

    var body: some View {
        Group {
            if let number = store.lastOrderNumber, store.cart.isEmpty {
                OrderConfirmedView(number: number)
            } else if store.cart.isEmpty {
                ContentUnavailableView("Your cart is empty", systemImage: "bag", description: Text("Pick something from the menu."))
            } else {
                List {
                    Section {
                        ForEach(store.cart) { line in
                            HStack(spacing: 14) {
                                DrinkArt(drink: line.drink, size: 20)
                                    .frame(width: 52, height: 52)
                                    .clipShape(RoundedRectangle(cornerRadius: 12, style: .continuous))
                                VStack(alignment: .leading, spacing: 2) {
                                    Text(line.drink.name).font(.headline)
                                    Text(line.size.label + (line.oatMilk ? " · Oat milk" : "")).font(.subheadline).foregroundStyle(.secondary)
                                }
                                Spacer()
                                Text(price(line.price)).font(.headline)
                            }
                        }
                    }
                    Section {
                        HStack {
                            Text("Total").font(.title3.weight(.bold))
                            Spacer()
                            Text(price(store.total)).font(.title3.weight(.bold))
                        }
                        .accessibilityElement(children: .combine)
                    }
                }
                .safeAreaInset(edge: .bottom) {
                    Button { withAnimation(.snappy) { store.placeOrder() } } label: {
                        Text("Place order").font(.headline).frame(maxWidth: .infinity).padding(.vertical, 18)
                            .background(Theme.night, in: Capsule()).foregroundStyle(.white)
                    }
                    .padding(.horizontal, 20).padding(.bottom, 8)
                }
            }
        }
        .navigationTitle("Cart")
    }
}

struct OrderConfirmedView: View {
    let number: Int

    var body: some View {
        VStack(spacing: 18) {
            ZStack {
                Circle().fill(Theme.night).frame(width: 120, height: 120)
                Image(systemName: "moon.stars.fill").font(.system(size: 52)).foregroundStyle(Theme.moon)
            }
            Text("Order confirmed").font(.system(size: 30, weight: .bold, design: .rounded))
            Text("Order #\(String(number)) · Ready in 6 min").font(.headline).foregroundStyle(.secondary)
            Text("We'll let you know when it's on the counter.").foregroundStyle(.secondary)
        }
        .multilineTextAlignment(.center)
        .padding(32)
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(Theme.cream.ignoresSafeArea())
    }
}

// MARK: - Rewards

struct RewardsView: View {
    var body: some View {
        VStack(spacing: 12) {
            Image(systemName: "star.circle.fill").font(.system(size: 64)).foregroundStyle(Theme.moon)
            Text("120 stars").font(.title.weight(.bold))
            Text("30 more for a free drink").foregroundStyle(.secondary)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity)
        .background(Theme.cream.ignoresSafeArea())
        .navigationTitle("Rewards")
    }
}
