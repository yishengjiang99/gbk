import SwiftUI

/// A card taken out of the feed optimistically, so a failed delete can put it back where it was.
struct RemovedCard: Equatable {
    let song: Song
    let index: Int
    let wasPinned: Bool
    let modelVersion: String?
    /// The card that takes its place: the next one, or the previous if it was last.
    let successor: String?
}

@MainActor
final class FeedViewModel: ObservableObject {
    @Published private(set) var items: [Song] = []
    @Published private(set) var error: String?
    @Published var query = FeedQuery() {
        didSet { if query != oldValue { pinned = nil; reloadTask?.cancel(); reloadTask = Task { await reload() } } }
    }
    /// Shown when a deep link / profile tap can't open its song (instead of silently showing another one).
    @Published var focusError: String?
    /// The deep-linked song; survives a reload so a link that lands before the first page stays card 0.
    private var pinned: Song?
    private var cursor: String?
    /// slug → model_version of the feed page that delivered it.
    private(set) var modelVersions: [String: String] = [:]
    private var exhausted = false
    /// Bumped by every reload: a load for an older query can neither apply its page nor block the new query's load.
    private var generation = 0
    private var loadingGeneration: Int?
    private var reloadTask: Task<Void, Never>?
    let provider: FeedProviding

    init(provider: FeedProviding = APIClient.shared) { self.provider = provider }

    func reload() async {
        generation += 1
        items = pinned.map { [$0] } ?? []; cursor = nil; exhausted = false; error = nil
        await loadMoreIfNeeded(current: nil)
    }

    func loadMoreIfNeeded(current: Song?) async {
        guard loadingGeneration != generation, !exhausted else { return }
        if let current, let idx = items.firstIndex(where: { $0.slug == current.slug }), idx < items.count - 3 { return }
        let gen = generation
        loadingGeneration = gen
        defer { if loadingGeneration == gen { loadingGeneration = nil } }
        do {
            let page = try await provider.feedPage(query, cursor: cursor, limit: 20)
            guard gen == generation else { return }
            let known = Set(items.map(\.slug))
            items.append(contentsOf: page.items.filter { $0.midiURL != nil && !known.contains($0.slug) })
            for s in page.items { modelVersions[s.slug] = page.modelVersion ?? "unknown" }
            cursor = page.nextCursor
            exhausted = page.nextCursor == nil
            error = nil
        } catch {
            if gen == generation { self.error = "Couldn't load the feed." }
        }
    }

    /// Deep link: always pin `slug` as card 0 and drop its duplicate below (same as web 42adb71), fetching
    /// `GET /api/songs/:slug` only when it isn't loaded yet. On failure sets `focusError` and returns false.
    /// A song without MIDI is still shown (it just can't play natively).
    func focus(slug: String, fetch: (String) async throws -> Song = { try await APIClient.shared.send(Endpoints.song($0), as: Song.self) }) async -> Bool {
        focusError = nil
        let song: Song
        if let loaded = items.first(where: { $0.slug == slug }) { song = loaded }
        else {
            do { song = try await fetch(slug) }
            catch APIError.notAvailable { focusError = "That song isn't available."; return false }
            catch { focusError = "Couldn't open that song."; return false }
        }
        if song.midiURL == nil { focusError = "This song has no audio yet." }
        pinned = song
        items.removeAll { $0.slug == song.slug }
        items.insert(song, at: 0)
        return true
    }

    func update(_ song: Song) {
        if let i = items.firstIndex(where: { $0.slug == song.slug }) { items[i] = song }
    }

    /// Drop a song the signed-in user just deleted (also unpins it as the deep-link card).
    func remove(slug: String) {
        if pinned?.slug == slug { pinned = nil }
        items.removeAll { $0.slug == slug }
        modelVersions[slug] = nil
    }

    /// Owner 1-star delete (#269): drop the card now; `undo` restores it if the server call fails.
    func removeOptimistically(slug: String) -> RemovedCard? {
        guard let i = items.firstIndex(where: { $0.slug == slug }) else { return nil }
        let next = i + 1 < items.count ? items[i + 1].slug : (i > 0 ? items[i - 1].slug : nil)
        let removed = RemovedCard(song: items[i], index: i, wasPinned: pinned?.slug == slug, modelVersion: modelVersions[slug], successor: next)
        remove(slug: slug)
        return removed
    }

    func undo(_ r: RemovedCard) {
        guard !items.contains(where: { $0.slug == r.song.slug }) else { return }
        items.insert(r.song, at: min(r.index, items.count))
        if r.wasPinned { pinned = r.song }
        modelVersions[r.song.slug] = r.modelVersion
    }
}

struct FeedView: View {
    @EnvironmentObject private var router: DeepLinkRouter
    @EnvironmentObject private var auth: AuthStore
    @Environment(\.requestSignIn) private var requestSignIn
    @Environment(\.scenePhase) private var scenePhase
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @StateObject private var model = FeedViewModel()
    @StateObject private var player = FeedPlayer()
    @State private var visibleSlug: String?
    @State private var commentsFor: Song?
    @State private var reportFor: Song?
    @State private var deleteFor: Song?
    @State private var deleteError: String?
    @State private var rejectFor: Song?
    @State private var tagText = ""
    @State private var scrollCue = FeedViewScrollCue()
    @State private var bounceOffset: CGFloat = 0
    @State private var bounceTask: Task<Void, Never>?

    var body: some View {
        VStack(spacing: 0) {
            filterBar
            GeometryReader { geo in
                ScrollView(.vertical) {
                    LazyVStack(spacing: 0) {
                        ForEach(model.items) { song in
                            FeedCardView(song: song,
                                         playback: playback(for: song),
                                         onTap: { player.toggle() },
                                         onRated: { model.update($0) },
                                         onOwnerOneStar: { rejectFor = $0 },
                                         onComments: { commentsFor = song },
                                         onReport: { auth.gate("Sign in to report.", prompt: requestSignIn) { reportFor = song } },
                                         onDelete: { deleteFor = song },
                                         onTag: { model.query.tag = $0; tagText = $0 },
                                         onOpen: { router.openInStudio(slug: song.slug, fork: false) },
                                         onFork: { router.openInStudio(slug: song.slug, fork: true) },
                                         onRemixPrompt: { slug, prompt, title in router.remixPrompt(slug: slug, prompt: prompt, title: title) },
                                         remixing: router.remixLoadingSlug != nil,
                                         showFromStart: player.currentSlug == song.slug && player.hookOrigin > 0 && !player.playsFromStart,
                                         onFromStart: { player.seekToStart() })
                            .frame(width: geo.size.width, height: geo.size.height)
                            .id(song.slug)
                            .accessibilityElement(children: .contain)
                            .accessibilityIdentifier("feedCard-\(song.slug)")
                            .task { await model.loadMoreIfNeeded(current: song) }
                        }
                    }
                    .scrollTargetLayout()
                    // Visual only: does not change scroll position, paging, or the visible card.
                    .offset(y: -bounceOffset)
                }
                .scrollTargetBehavior(.paging)
                .scrollPosition(id: $visibleSlug)
                .scrollIndicators(.hidden)
                .modifier(ScrollSpeedLogger())
                .modifier(ScrollInteractionWatcher { cancelBounceForUserScroll() })
                .overlay(alignment: .bottom) {
                    if scrollCue.showsHint {
                        FeedViewScrollCueHint(pulse: !reduceMotion)
                            .padding(.bottom, 24)
                    }
                }
            }
            .clipped()
        }
        .background(Theme.background.ignoresSafeArea())
        .overlay {
            if model.items.isEmpty {
                if let err = model.error { Text(err).foregroundStyle(Theme.accent) }
                else { ProgressView().tint(Theme.accent) }
            }
        }
        .alert(model.focusError ?? "", isPresented: Binding(get: { model.focusError != nil }, set: { if !$0 { model.focusError = nil } })) {}
        .confirmationDialog("Delete this song?", isPresented: Binding(get: { deleteFor != nil }, set: { if !$0 { deleteFor = nil } })) {
            Button("Delete", role: .destructive) {
                if let song = deleteFor { deleteFor = nil; Task { await delete(song) } }
            }
            Button("Cancel", role: .cancel) {}
        } message: {
            Text("This removes the song from the feed for everyone. Your project in the Studio is not deleted, so you can publish it again.")
        }
        .alert(deleteError ?? "", isPresented: Binding(get: { deleteError != nil }, set: { if !$0 { deleteError = nil } })) {}
        .confirmationDialog("Remove this song?", isPresented: Binding(get: { rejectFor != nil }, set: { if !$0 { rejectFor = nil } }), titleVisibility: .visible) {
            Button("Delete", role: .destructive) {
                if let song = rejectFor { rejectFor = nil; Task { await reject(song) } }
            }
            Button("Cancel", role: .cancel) {}
        } message: {
            Text(OwnerReject.confirm)
        }
        .sheet(item: $commentsFor) { song in
            CommentsSheet(song: song) { delta in
                var s = song; s.commentCount = max(0, s.commentCount + delta); model.update(s)
            }
        }
        .sheet(item: $reportFor) { song in
            ReportBlockSheet(kind: "song", target: song.slug, author: song.author.handle)
        }
        .task {
            player.onStart = { slug in Task { _ = try? await APIClient.shared.send(Endpoints.play(slug), as: [String: Int].self) } }
            // Cold start: the link arrived before this view. Focus first; the reload keeps the pinned song as card 0.
            if let link = router.pending { await open(link) }
            if model.items.count <= 1 { await model.reload() }
        }
        .onChange(of: visibleSlug) { old, slug in
            playVisible(slug)
            if let slug, let idx = model.items.firstIndex(where: { $0.slug == slug }), old != nil {
                if idx > 0 { dismissScrollCue() }
                else if slug != old { cancelBounceForUserScroll() }
            }
        }
        // Section change (sort chip, label, #tag): the old section's song must not keep playing while the new one loads,
        // and the new section starts fresh from its first card.
        .onChange(of: model.query) { _, _ in
            player.stop(); ImpressionLogger.shared.end(); visibleSlug = nil
            bounceTask?.cancel(); bounceTask = nil; bounceOffset = 0
            scrollCue.resetScheduleIfBounceStillPending()
        }
        .onChange(of: model.items.map(\.slug)) { _, slugs in
            if let first = slugs.first, visibleSlug == nil || !slugs.contains(visibleSlug!) {
                visibleSlug = first; playVisible(first)
            } else if let slug = visibleSlug, let idx = model.items.firstIndex(where: { $0.slug == slug }) {
                considerScrollCue(index: idx)
            }
        }
        .onChange(of: router.pending) { _, link in
            if let link { Task { await open(link) } }
        }
        .onChange(of: scenePhase) { _, phase in
            // Decided: the feed pauses when the app leaves the foreground (matches web pausing when the tab is hidden).
            if phase != .active { player.pause(); ImpressionLogger.shared.suspend() }
        }
        .onDisappear { player.pause(); ImpressionLogger.shared.end() }
    }

    private var filterBar: some View {
        ScrollView(.horizontal) {
            HStack(spacing: 8) {
                ForEach(FeedSort.allCases) { sort in
                    Chip(title: sort.title, selected: model.query.sort == sort) { model.query.sort = sort }
                }
                Divider().frame(height: 20)
                Menu {
                    Button("Any label") { model.query.label = nil }
                    ForEach(SongLabel.all, id: \.self) { label in Button(label) { model.query.label = label } }
                } label: {
                    Chip(title: model.query.label ?? "Label", selected: model.query.label != nil, action: {})
                        .allowsHitTesting(false)
                }
                HStack(spacing: 4) {
                    Image(systemName: "number")
                    TextField("tag", text: $tagText)
                        .textInputAutocapitalization(.never).autocorrectionDisabled()
                        .frame(width: 80)
                        .onSubmit { model.query.tag = tagText.trimmingCharacters(in: .whitespaces).lowercased().nilIfEmpty }
                    if model.query.tag != nil {
                        Button { tagText = ""; model.query.tag = nil } label: { Image(systemName: "xmark.circle.fill") }
                    }
                }
                .padding(.horizontal, 10).padding(.vertical, 6)
                .background(Capsule().fill(Theme.chip))
            }
            .padding(.horizontal, 16).padding(.vertical, 8)
        }
        .scrollIndicators(.hidden)
        .foregroundStyle(Theme.accent)
    }

    /// Delete the signed-in user's own published song (DELETE /api/shares/:slug, owner-only on the server).
    /// On success the card leaves the feed at once; on failure the card stays and an error is shown.
    private func delete(_ song: Song) async {
        do {
            _ = try await APIClient.shared.send(Endpoints.deleteSong(song.slug), as: OKResult.self)
            if player.currentSlug == song.slug { player.stop() }
            model.remove(slug: song.slug)
        } catch {
            deleteError = "Couldn't delete the song. Please try again."
        }
    }

    /// Owner confirmed a 1-star delete: the card leaves at once and the next song shows; `PUT .../rating {stars: 1}`
    /// removes it on the server (#269). On failure the card goes back and a short error shows.
    private func reject(_ song: Song) async {
        // Move to the successor before the card leaves, so the items change doesn't fall back to card 0.
        let wasVisible = visibleSlug == song.slug
        if wasVisible, let i = model.items.firstIndex(where: { $0.slug == song.slug }) {
            visibleSlug = i + 1 < model.items.count ? model.items[i + 1].slug : (i > 0 ? model.items[i - 1].slug : nil)
        }
        guard let removed = model.removeOptimistically(slug: song.slug) else { return }
        do {
            _ = try await APIClient.shared.send(Endpoints.rate(song.slug, stars: 1), as: RatingSummary.self)
            ImpressionLogger.shared.markRate(stars: 1, song: song.slug)
        } catch {
            model.undo(removed)
            if wasVisible { visibleSlug = song.slug }
            deleteError = "Couldn't remove the song. Please try again."
        }
    }

    private func open(_ link: DeepLink) async {
        switch link {
        case .tag(let name): router.pending = nil; tagText = name; model.query.tag = name
        case .feed: router.pending = nil
        case .share(let slug):
            router.pending = nil
            guard await model.focus(slug: slug) else { return }
            visibleSlug = slug
            playVisible(slug)
        case .user, .inbox, .studioSong, .studio: break
        }
    }

    /// Only the visible, active card animates.
    private func playback(for song: Song) -> CardPlayback? {
        guard player.currentSlug == song.slug else { return nil }
        let slug = song.slug
        let p = player
        return CardPlayback(time: { [weak p] in p?.currentSeconds(for: slug) },
                            duration: { [weak p] in p?.durationSeconds(for: slug) },
                            analyzer: p.analyzer,
                            isPlaying: p.isPlaying)
    }

    private func playVisible(_ slug: String?) {
        guard let slug, let idx = model.items.firstIndex(where: { $0.slug == slug }),
              let url = model.items[idx].midiURL else { return }
        let p = player
        let hook = model.items[idx].hookStartMs
        ImpressionLogger.shared.start(song: slug, position: idx, feed: model.query.sort.rawValue,
                                      modelVersion: model.modelVersions[slug] ?? "unknown",
                                      hookStartMs: hook,
                                      time: { p.currentSeconds(for: slug) }, duration: { p.durationSeconds(for: slug) })
        let next = idx + 1 < model.items.count ? model.items[idx + 1] : nil
        player.play(slug: slug, url: url, hookStartMs: hook, next: next.flatMap { n in n.midiURL.map { (slug: n.slug, url: $0) } })
        considerScrollCue(index: idx)
    }

    private func considerScrollCue(index: Int) {
        guard index == 0 else { return }
        if scrollCue.firstSongStartedPlaying(hasNextCard: model.items.count > 1) {
            scheduleFeedViewBounce()
        }
    }

    /// Nudge the feed view content up 70 pt, then spring back. Offset is visual only.
    private func scheduleFeedViewBounce() {
        bounceTask?.cancel()
        bounceTask = Task { @MainActor in
            do { try await Task.sleep(for: .seconds(FeedViewScrollCue.playDelay)) } catch { return }
            guard !Task.isCancelled else { return }
            guard scrollCue.bounceDeadlineReached(reduceMotion: reduceMotion) else { return }
            withAnimation(.easeOut(duration: FeedViewScrollCue.nudgeDuration)) {
                bounceOffset = FeedViewScrollCue.nudgePoints
            }
            do { try await Task.sleep(for: .seconds(FeedViewScrollCue.nudgeDuration)) } catch { bounceOffset = 0; return }
            guard !Task.isCancelled else { bounceOffset = 0; return }
            withAnimation(.spring(duration: FeedViewScrollCue.springBackDuration, bounce: 0.22)) {
                bounceOffset = 0
            }
        }
    }

    private func cancelBounceForUserScroll() {
        // The simultaneous DragGesture fires this for every drag event of every swipe.
        // Mutating @State on each event invalidates the view mid-gesture and the paging
        // ScrollView drops the swipe, so only touch state when something actually
        // changes: the first scroll marks the cue, and a pending or running bounce
        // is cancelled exactly once. Every later event is a read-only no-op.
        let hadBounceWork = bounceTask != nil || bounceOffset != 0
        guard hadBounceWork || !scrollCue.hasScrolled else { return }
        if !scrollCue.hasScrolled { scrollCue.userScrolled() }
        bounceTask?.cancel()
        bounceTask = nil
        if bounceOffset != 0 { bounceOffset = 0 }
    }

    private func dismissScrollCue() {
        bounceTask?.cancel()
        bounceTask = nil
        bounceOffset = 0
        scrollCue.swipedToNextCard()
    }
}

struct Chip: View {
    let title: String
    let selected: Bool
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            Text(title).font(.subheadline.weight(.semibold))
                .padding(.horizontal, 14).padding(.vertical, 6)
                .foregroundStyle(selected ? Theme.onAccent : Theme.accent)
                .background(Capsule().fill(selected ? Theme.accent : Theme.chip))
        }
        .buttonStyle(.plain)
    }
}

extension String {
    var nilIfEmpty: String? { isEmpty ? nil : self }
}

/// Feeds the scroll offset to ImpressionLogger.noteScroll for `scroll_v` (iOS 18+; older systems send none).
private struct ScrollSpeedLogger: ViewModifier {
    func body(content: Content) -> some View {
        if #available(iOS 18.0, *) {
            content.onScrollGeometryChange(for: Double.self, of: { Double($0.contentOffset.y) }) { _, y in
                ImpressionLogger.shared.noteScroll(offset: y)
            }
        } else { content }
    }
}

/// Calls `onInteract` when the user starts dragging the feed (iOS 18+). Never attach a DragGesture to the
/// ScrollView for this: it steals the pan and breaks swiping. On iOS 17 a swipe to another card still ends the cue.
private struct ScrollInteractionWatcher: ViewModifier {
    let onInteract: () -> Void
    func body(content: Content) -> some View {
        if #available(iOS 18.0, *) {
            content.onScrollPhaseChange { _, phase in
                if phase == .interacting { onInteract() }
            }
        } else { content }
    }
}
