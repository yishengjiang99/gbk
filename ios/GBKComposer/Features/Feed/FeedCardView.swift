import SwiftUI

/// Feed card, laid out like the web card (src/components/social/SocialApp.tsx): the viz fills the top
/// with the action rail down its right side and the play button over its bottom-left corner; title,
/// author line, rating, tags and the prompt box sit below it. The viz is `NowPlayingVizView` in the
/// feed view's saved mode (piano roll by default); the rail's viz button cycles the modes.
/// Width tiers for the feed card, mirroring web 19d0d66 (social.css FEED_DESKTOP_MIN / FEED_SIDE_MIN).
enum FeedCardLayout: Equatable {
    case phone   // < 768 pt: original card
    case wide    // >= 768 pt: full-bleed card, meta under the roll
    case side    // >= 1200 pt: roll left, 360 pt meta panel right

    static let wideMin: CGFloat = 768, sideMin: CGFloat = 1200
    static let sideWidth: CGFloat = 360, gap: CGFloat = 16
    static let padV: CGFloat = 12, padH: CGFloat = 16, rollMetaGap: CGFloat = 8, radius: CGFloat = 14
    static let railButton: CGFloat = 46, railGap: CGFloat = 10, railTop: CGFloat = 24
    static let railInsetWide: CGFloat = 32, railInsetSide: CGFloat = 20
    static let sideTitle: CGFloat = 22, panelPadding: CGFloat = 12

    init(width: CGFloat) {
        self = width >= Self.sideMin ? .side : width >= Self.wideMin ? .wide : .phone
    }

    /// Rail insets inside the roll: wide = 32 from the card's right / 24 from its top (card padding 16/12);
    /// side = 20 from the roll's right edge, 24 from the card top.
    var railTrailingInRoll: CGFloat { self == .side ? Self.railInsetSide : Self.railInsetWide - Self.padH }
    var railTopInRoll: CGFloat { Self.railTop - Self.padV }

    /// Roll render scale: never above 3x (large iPad canvases).
    static func rollScale(_ displayScale: CGFloat) -> CGFloat { min(3, displayScale) }
}

struct FeedCardView: View {
    let song: Song
    let playback: CardPlayback?
    var onTap: () -> Void = {}
    var onRated: (Song) -> Void = { _ in }
    var onOwnerOneStar: (Song) -> Void = { _ in }
    var onComments: () -> Void = {}
    var onReport: () -> Void = {}
    /// Own songs only: replaces the report action in the rail (you can't report your own song).
    var onDelete: () -> Void = {}
    var onTag: (String) -> Void = { _ in }
    /// Open this song in the Studio (web card's "open").
    var onOpen: () -> Void = {}
    /// Fork this song into the Studio (web card's fork button).
    var onFork: () -> Void = {}
    /// "Remix this prompt": hand the song (slug + shared prompt) to the Studio, which
    /// opens a fork of the song in a fresh composer session.
    var onRemixPrompt: (String, String, String) -> Void = { _, _, _ in }
    var remixing = false
    /// Seek to the beginning and loop from there. Shown only on the active card when a hook is in use.
    var showFromStart = false
    var onFromStart: () -> Void = {}

    private var isPlaying: Bool { playback?.isPlaying ?? false }
    @EnvironmentObject private var auth: AuthStore
    @Environment(\.requestSignIn) private var requestSignIn
    @Environment(\.displayScale) private var displayScale
    @State private var layout: FeedCardLayout = .phone
    @State private var vizHeight: CGFloat = 0
    /// One choice for every card (web `gbk_feed_viz_mode`); unknown values draw as piano.
    @AppStorage(FeedVizMode.storageKey) private var vizModeRaw = FeedVizMode.defaultMode.rawValue
    private var vizMode: FeedVizMode { FeedVizMode.parse(vizModeRaw) }

    var body: some View {
        content
            .frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(GeometryReader { g in
                Color.clear
                    .onAppear { layout = FeedCardLayout(width: g.size.width) }
                    .onChange(of: g.size.width) { _, w in layout = FeedCardLayout(width: w) }
            })
    }

    @ViewBuilder private var content: some View {
        switch layout {
        case .phone: phoneCard
        case .wide:
            VStack(alignment: .leading, spacing: FeedCardLayout.rollMetaGap) {
                vizBlock
                metaBlock
            }
            .padding(.vertical, FeedCardLayout.padV).padding(.horizontal, FeedCardLayout.padH)
            .background(Theme.background)
        case .side:
            HStack(alignment: .bottom, spacing: FeedCardLayout.gap) {
                vizBlock
                metaBlock
                    .padding(FeedCardLayout.panelPadding)
                    .frame(width: FeedCardLayout.sideWidth, alignment: .leading)
                    .background(RoundedRectangle(cornerRadius: FeedCardLayout.radius, style: .continuous).fill(Theme.surface))
                    .overlay(RoundedRectangle(cornerRadius: FeedCardLayout.radius, style: .continuous).stroke(Theme.border, lineWidth: 1))
                    .accessibilityIdentifier("feed-meta-panel")
            }
            .padding(.vertical, FeedCardLayout.padV).padding(.horizontal, FeedCardLayout.padH)
            .background(Theme.background)
        }
    }

    private var rollRadius: CGFloat { layout == .phone ? 16 : FeedCardLayout.radius }
    /// Rail chips: comments, open, share, fork, report/delete, plus viz when the song has a preview (web order).
    private var railCount: Int { song.preview == nil ? 5 : 6 }
    /// Web rail-fit.ts: the loosest level whose rail ends above the bottom of the viz (8 pt margin).
    private var railLevel: RailFit.Level {
        let base = layout == .phone ? RailFit.Level(chip: 52, gap: FeedCardLayout.railGap, cols: 1)
                                    : RailFit.Level(chip: FeedCardLayout.railButton, gap: FeedCardLayout.railGap, cols: 1)
        guard vizHeight > 0 else { return base }
        let avail = layout == .phone ? vizHeight - 16 : vizHeight - layout.railTopInRoll - 8
        return RailFit.level(railCount, avail: avail, base: base)
    }

    private var phoneCard: some View {
        VStack(alignment: .leading, spacing: 12) {
            vizBlock
            metaBlock
        }
        .padding(20)
        .background(
            RoundedRectangle(cornerRadius: 28, style: .continuous)
                .fill(Theme.cardGradient)
                .shadow(color: Theme.accent.opacity(0.15), radius: 12, y: 6)
        )
        .overlay(RoundedRectangle(cornerRadius: 28, style: .continuous).stroke(Theme.border, lineWidth: 1))
        .padding(16)
    }

    // MARK: Viz with the web card's overlays

    private var vizBlock: some View {
        NowPlayingVizView(preview: song.preview, playback: playback, mode: vizMode, hookMs: song.hookStartMs, slug: song.slug)
            .environment(\.displayScale, FeedCardLayout.rollScale(displayScale))
            .frame(maxWidth: .infinity, maxHeight: .infinity)
            .background(GeometryReader { g in
                Color.clear
                    .onAppear { vizHeight = g.size.height }
                    .onChange(of: g.size.height) { _, h in vizHeight = h }
            })
            .background(RoundedRectangle(cornerRadius: rollRadius, style: .continuous).fill(Theme.vizBg))
            .clipShape(RoundedRectangle(cornerRadius: rollRadius, style: .continuous))
            .overlay(alignment: .top) {
                if !isPlaying {
                    // Web: the "Tap to play" pill floats over the roll until audio is running.
                    Label("Tap to play", systemImage: "speaker.wave.2.fill")
                        .font(.subheadline.weight(.semibold))
                        .padding(.horizontal, 16).padding(.vertical, 9)
                        .background(Capsule().fill(Theme.surfaceRaised).shadow(color: .black.opacity(0.18), radius: 6, y: 2))
                        .foregroundStyle(Theme.text)
                        .padding(.top, 12)
                        .allowsHitTesting(false)
                }
            }
            .overlay(alignment: layout == .phone ? .trailing : .topTrailing) {
                rail(railLevel)
                    .padding(.trailing, layout == .phone ? 10 : layout.railTrailingInRoll)
                    .padding(.top, layout == .phone ? 0 : layout.railTopInRoll)
                    .accessibilityElement(children: .contain)
                    .accessibilityIdentifier("feed-rail")
            }
            .overlay(alignment: .bottomLeading) {
                HStack(alignment: .center, spacing: 8) {
                    Button(action: onTap) {
                        Image(systemName: isPlaying ? "pause.fill" : "play.fill")
                            .font(.system(size: 22, weight: .bold))
                            .foregroundStyle(Theme.onAccent)
                            .frame(width: 56, height: 56)
                            .background(Circle().fill(Theme.accent).shadow(color: .black.opacity(0.25), radius: 8, y: 3))
                    }
                    .buttonStyle(.plain)
                    .accessibilityLabel(isPlaying ? "Pause" : "Play")
                    if showFromStart {
                        Button("From start", action: onFromStart)
                            .font(.caption.weight(.semibold))
                            .padding(.horizontal, 10).padding(.vertical, 6)
                            .foregroundStyle(Theme.text)
                            .background(Capsule().fill(Theme.surfaceRaised.opacity(0.92)))
                            .overlay(Capsule().stroke(Theme.border, lineWidth: 1))
                            .shadow(color: .black.opacity(0.12), radius: 4, y: 2)
                            .accessibilityLabel("From start")
                            .accessibilityIdentifier("feed-from-start")
                    }
                }
                .padding(12)
            }
            .contentShape(Rectangle())
            .onTapGesture(count: 2) {
                guard !song.isMine else { return }
                auth.gate("Sign in to rate songs.", prompt: requestSignIn) { Task { await quickLove() } }
            }
            .onTapGesture(perform: onTap)
    }

    /// The rail, one column or (tightest level) two columns growing to the left, like web rail-fit.
    @ViewBuilder private func rail(_ lv: RailFit.Level) -> some View {
        if lv.cols > 1 {
            let rows = (railCount + lv.cols - 1) / lv.cols
            HStack(alignment: .top, spacing: lv.gap) {
                ForEach(0..<lv.cols, id: \.self) { c in
                    VStack(spacing: lv.gap) {
                        ForEach(Array(c * rows..<min(railCount, (c + 1) * rows)), id: \.self) { railItem($0, lv) }
                    }
                }
            }
        } else {
            VStack(spacing: lv.gap) {
                ForEach(0..<railCount, id: \.self) { railItem($0, lv) }
            }
        }
    }

    @ViewBuilder private func railItem(_ i: Int, _ lv: RailFit.Level) -> some View {
        switch i {
        case 0:
            railButton(icon: "bubble.left.fill", label: "\(song.commentCount)", lv, action: onComments)
                .accessibilityLabel("Comments")
        case 1:
            railButton(icon: "pencil", label: "open", lv, action: onOpen)
                .accessibilityLabel("Open in Studio")
        case 2:
            // Share the full text (title + author + URL). Passing a URL as the item drops the message on iOS (Copy, X).
            ShareLink(item: song.shareMessage) {
                railLabel(icon: "arrow.up.right", label: "share", lv)
            }
            .buttonStyle(.plain)
            .accessibilityLabel("Share")
            .accessibilityIdentifier("feed-share")
        case 3:
            railButton(icon: "arrow.triangle.branch", label: "\(song.forkCount)", lv, action: onFork)
                .accessibilityLabel("Remix (fork)")
        case 4:
            if song.isMine {
                railButton(icon: "trash", label: nil, lv, action: onDelete)
                    .accessibilityLabel("Delete song")
            } else {
                railButton(icon: "flag", label: nil, lv, action: onReport)
                    .accessibilityLabel("Report")
            }
        default:
            // Cycles the feed view's visualization for every card; the label names the current mode.
            railButton(icon: "rectangle.split.2x1", label: "viz", lv) { vizModeRaw = vizMode.next.rawValue }
                .accessibilityLabel(vizMode.label)
                .accessibilityHint("Changes the visualization")
                .accessibilityIdentifier("card-viz")
        }
    }

    /// One circular button in the right-side rail: glyph over a small caption, like the web card.
    private func railButton(icon: String, label: String?, _ lv: RailFit.Level, action: @escaping () -> Void) -> some View {
        Button(action: action) { railLabel(icon: icon, label: label, lv) }.buttonStyle(.plain)
    }

    private func railLabel(icon: String, label: String?, _ lv: RailFit.Level) -> some View {
        VStack(spacing: 1) {
            Image(systemName: icon).font(.system(size: lv.chip >= 46 ? 16 : lv.chip >= 40 ? 15 : 14, weight: .semibold))
            if let label { Text(label).font(lv.chip > 36 ? .caption2.weight(.medium) : .system(size: 9, weight: .medium)).lineLimit(1) }
        }
        .foregroundStyle(Theme.text)
        .frame(width: lv.chip, height: lv.chip)
        .background(Circle().fill(Theme.surfaceRaised.opacity(0.92)))
        .overlay(Circle().stroke(Theme.border, lineWidth: 1))
        .shadow(color: .black.opacity(0.12), radius: 4, y: 2)
    }

    // MARK: Meta below the viz (web order: title, author line, stars, chips, prompt)

    private var metaBlock: some View {
        VStack(alignment: .leading, spacing: 8) {
            Text(song.title).font(layout == .side ? .system(size: FeedCardLayout.sideTitle, weight: .bold) : .title2.bold()).foregroundStyle(Theme.text).lineLimit(2)
            HStack(spacing: 6) {
                NavigationLink(value: song.author.handle) {
                    Text("@\(song.author.handle)").font(.subheadline)
                }
                .simultaneousGesture(TapGesture().onEnded { ImpressionLogger.shared.mark(.profileTap, song: song.slug) })
                if let badge = song.author.badge, !badge.isEmpty {
                    Text(badge)
                        .font(.caption2.weight(.bold))
                        .padding(.horizontal, 6).padding(.vertical, 2)
                        .background(Capsule().fill(Color(red: 0.05, green: 0.35, blue: 0.25)))
                        .foregroundStyle(Color(red: 0.45, green: 0.95, blue: 0.75))
                }
                if song.author.pro == true { ProBadge() }
                Text("· \(song.playCount) plays").font(.subheadline)
                if let publishedAt = song.publishedAt, publishedAt > 0 {
                    Text("· \(Self.ago(publishedAt))").font(.subheadline)
                }
            }
            .foregroundStyle(Theme.textSecondary)

            RatingView(song: song, onChange: onRated, onOwnerOneStar: onOwnerOneStar)

            if !(song.labels.isEmpty && song.tags.isEmpty) {
                TagChips(labels: song.labels, tags: song.tags, onTag: onTag)
            }

            if song.promptShared == true, let prompt = song.promptText, !prompt.isEmpty {
                let stack = layout == .side
                    ? AnyLayout(VStackLayout(alignment: .leading, spacing: 8)) : AnyLayout(HStackLayout(alignment: .center, spacing: 12))
                stack {
                    Text("\u{201C}\(prompt)\u{201D}")
                        .font(.subheadline).foregroundStyle(Theme.text)
                        .lineLimit(2)
                    if layout != .side { Spacer(minLength: 0) }
                    Button("Remix this prompt") { onRemixPrompt(song.slug, prompt, song.title) }
                        .disabled(remixing)
                        .font(.subheadline.weight(.semibold))
                        .buttonStyle(.bordered)
                        .tint(Theme.accent)
                        .frame(maxWidth: layout == .side ? .infinity : nil)
                }
                .padding(12)
                .background(RoundedRectangle(cornerRadius: 12, style: .continuous).fill(Color(red: 0.05, green: 0.35, blue: 0.25).opacity(0.14)))
                .overlay(RoundedRectangle(cornerRadius: 12, style: .continuous).stroke(Color(red: 0.05, green: 0.35, blue: 0.25).opacity(0.45), lineWidth: 1))
            }
        }
    }

    /// Web `ago`: published_at is epoch milliseconds.
    static func ago(_ millis: Int64) -> String {
        let s = max(0, (Date().timeIntervalSince1970 - Double(millis) / 1000))
        if s < 60 { return "now" }
        if s < 3600 { return "\(Int(s / 60))m" }
        if s < 86400 { return "\(Int(s / 3600))h" }
        return "\(Int(s / 86400))d"
    }

    /// Double-tap = 5 stars (doc: "like" maps to rating).
    private func quickLove() async {
        guard let r = try? await APIClient.shared.send(Endpoints.rate(song.slug, stars: 5), as: RatingSummary.self) else { return }
        ImpressionLogger.shared.markRate(stars: 5, song: song.slug)
        var s = song; s.ratingAvg = r.ratingAvg; s.ratingCount = r.ratingCount; s.myRating = r.myRating
        onRated(s)
    }
}

#if DEBUG
enum PreviewFixtures {
    static let song: Song = {
        let json = """
        {"slug":"preview-song","title":"The Clockwork Cathedral","url":null,
         "author":{"handle":"yisheng","display_name":"yisheng","avatar_url":null,"song_count":11,"rating_avg":4.2,"created_at":0},
         "created_at":0,"published_at":0,"labels":["classical"],"tags":["piano","fugue"],"rating_avg":4.2,"rating_count":5,
         "comment_count":3,"play_count":120,"fork_count":1,"my_rating":null,"media":null,
         "preview":{"tracks":["#4fc3f7","#ffb74d","#81c784","#e57373"],"lo":38,"hi":86,"end":61440,
           "notes":[[0,0,40,62],[1,20,30,74],[2,60,40,50],[3,90,20,81],[0,120,40,65],[1,170,30,77],[2,200,60,46],[3,260,20,84],[0,300,50,69],[1,360,40,72],[2,420,50,55],[3,480,30,79],[0,540,40,60],[1,600,30,70],[2,650,60,48],[3,720,30,86],[0,780,40,64],[1,840,40,75],[2,900,60,43],[3,960,30,82]]},
         "prompt_shared":false,"prompt_text":null,"parent_slug":null,"is_mine":false}
        """
        return try! APIClient.makeDecoder().decode(Song.self, from: Data(json.utf8))
    }()
}

#Preview("Card · Light") {
    FeedCardView(song: PreviewFixtures.song, playback: nil)
        .environmentObject(AuthStore.shared)
        .background(Theme.background)
        .preferredColorScheme(.light)
}

#Preview("Card · Dark") {
    FeedCardView(song: PreviewFixtures.song, playback: nil)
        .environmentObject(AuthStore.shared)
        .background(Theme.background)
        .preferredColorScheme(.dark)
}
#endif
