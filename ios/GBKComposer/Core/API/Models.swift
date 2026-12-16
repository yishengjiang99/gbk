import Foundation

// Shapes from docs/social-api.md (v1), checked against prod (44b3be2).
// Decoded with APIClient.makeDecoder() (convertFromSnakeCase). Times are epoch milliseconds.

struct User: Codable, Hashable, Identifiable {
    let handle: String
    let displayName: String?
    let avatarUrl: String?
    let songCount: Int?
    let ratingAvg: Double?
    let createdAt: Int64?
    /// Public Pro flag (#133): bare boolean from the server; no source or expiry is ever exposed.
    var pro: Bool? = nil
    /// Public author badge (e.g. "AI artist"), shown next to the handle like the web card.
    var badge: String? = nil
    var id: String { handle }
}

/// `Me` = User + private fields.
struct Me: Codable, Hashable {
    let id: String
    let handle: String
    let displayName: String?
    let avatarUrl: String?
    let songCount: Int?
    let ratingAvg: Double?
    let createdAt: Int64?
    let dmPolicy: String?
    let handleChanged: Bool?
    let isAdmin: Bool?
    /// Site owner (@yishengjiang), matched by user id on the server (#269): a 1-star rating removes the song.
    var isOwner: Bool? = nil
    /// `"google"|"apple"|"phone"|"github"|"guest"` (guest-accounts spec).
    let provider: String?
    let isGuest: Bool?
    /// Entitlements (social-api.md "Entitlements in GET /api/me"), guests too.
    var pro: Bool? = nil
    /// `"stripe" | "apple" | nil`
    var proSource: String? = nil
    /// Unix ms; nil = lifetime (or no Pro).
    var proExpiresAt: Int64? = nil
    /// `"Production" | "Sandbox" | nil`
    var proEnvironment: String? = nil
    /// Paywall state from the server (`ai_budget` / `render_limit`, `third_song_seen`).
    var paywall: MePaywall? = nil

    /// Server says Pro and it hasn't expired.
    func hasActivePro(now: Date = Date()) -> Bool {
        guard pro == true else { return false }
        guard let e = proExpiresAt else { return true }
        return Double(e) / 1000 > now.timeIntervalSince1970
    }

    var asUser: User {
        User(handle: handle, displayName: displayName, avatarUrl: avatarUrl, songCount: songCount, ratingAvg: ratingAvg, createdAt: createdAt, pro: pro)
    }
}

/// The `paywall` object in `GET /api/me`: a live hard limit (`ai_budget`, `render_limit`), plus
/// whether the one-time 3rd-song popup has already been shown. Retired reasons (`landing`,
/// `second_composition`, `export_after_2`, `ai_limit`) are never returned. `export` is a hard
/// reason too, but it arrives as a 402 (or `/api/paywall/check`), not on this object.
struct MePaywall: Codable, Hashable {
    let eligible: Bool
    let reason: String?
    /// Unix ms when the server cooldown ends; nil when not cooling down.
    let cooldownUntil: Int64?
    /// True once the account has been shown (or dismissed) the 3rd-song paywall.
    var thirdSongSeen: Bool? = nil

    static let softReasons: Set<String> = ["third_song"]
    static let hardReasons: Set<String> = ["export", "ai_budget", "render_limit"]
    static func isHard(_ reason: String) -> Bool { hardReasons.contains(reason) }
}

/// `402 Payment Required` body for a paywalled action (docs/social-api.md "The 402 body").
struct PaywallRequired: Codable, Hashable {
    let code: String?
    let reason: String?
    let message: String?
    let signedIn: Bool?
    let paywall: PaywallOffer?

    var effectiveReason: String { paywall?.reason ?? reason ?? "" }
    var isHard: Bool { paywall?.hard ?? MePaywall.isHard(effectiveReason) }
}

struct PaywallOffer: Codable, Hashable {
    let reason: String
    let hard: Bool
    var defaultPlan: String? = nil
    var trialDays: Int? = nil
    var pricingUrl: String? = nil
}

struct SongMedia: Codable, Hashable {
    let mp3: String?
    let wav: String?
    let midi: String?
}

/// Piano-roll preview. Prod shape (src/agent/piano-roll-preview.ts):
/// `{ tracks: [color], trackNames?: [name], lo, hi, end, notes: [[trackIndex, start, length, pitch]] }`.
/// The doc says `{ notes: [[pitch,start,dur,track]], duration }`; both decode here.
struct SongPreview: Codable, Hashable {
    let tracks: [String]?
    let lo: Double?
    let hi: Double?
    let end: Double?
    let duration: Double?
    let notes: [[Double]]?
    /// Track names by track index ("" when unnamed); missing on previews cached before gbk #254.
    var trackNames: [String]? = nil
}

/// Feed item / song detail (`GET /api/feed`, `GET /api/songs/:slug`).
struct Song: Codable, Hashable, Identifiable {
    let slug: String
    let title: String
    let url: String?
    let author: User
    let createdAt: Int64
    let publishedAt: Int64?
    let labels: [String]
    let tags: [String]
    var ratingAvg: Double?
    var ratingCount: Int
    var commentCount: Int
    var playCount: Int
    let forkCount: Int
    var myRating: Int?
    let media: SongMedia?
    let preview: SongPreview?
    let promptShared: Bool?
    let promptText: String?
    let parentSlug: String?
    let isMine: Bool
    /// Hook start, milliseconds from 0 (`hook_start_ms`). Missing, null, or out of range plays from 0.
    var hookStartMs: Int64? = nil
    /// Canonical share wording from the server (`share_title` / `share_text` / `x_intent_url`).
    var shareTitle: String? = nil
    var shareText: String? = nil
    var xIntentUrl: String? = nil

    var id: String { slug }
    /// `"Title" by @handle`; prefers the server `share_title`, else builds the same wording.
    var shareLine: String { shareTitle?.isEmpty == false ? shareTitle! : SongShareText.line(title: title, handle: author.handle) }
    /// Full share body for ShareLink (title + author + URL). Prefer the server `share_text`.
    var shareMessage: String { shareText?.isEmpty == false ? shareText! : SongShareText.text(title: title, handle: author.handle, url: shareURL) }
    var mp3URL: URL? { media?.mp3.flatMap(URL.init(string:)) }
    /// What the feed plays: the song's MIDI, sequenced live through SF2Engine (no MP3/WAV playback).
    var midiURL: URL? { media?.midi.flatMap(URL.init(string:)) }
    /// Public song page; opening it in the app shows this card (DeepLink.share).
    var shareURL: URL { URL(string: "https://\(DeepLink.host)/s/\(slug)")! }
}

/// Generic cursor page: `{ items: [...], next_cursor }`.
struct Page<Item: Codable>: Codable {
    let items: [Item]
    let nextCursor: String?
    /// Feed only: ranker version that produced this page (logged with each impression).
    var modelVersion: String? = nil
}
typealias FeedPage = Page<Song>

struct UserProfilePage: Codable {
    let user: User
    let songs: [Song]
    let nextCursor: String?
}

struct RatingSummary: Codable, Hashable {
    let ratingAvg: Double?
    let ratingCount: Int
    let myRating: Int?
    /// Owner 1-star rejection (#269): the song was removed.
    var removed: Bool? = nil
}

/// Owner rejection (#269): only the site owner's 1 star (not a clear, not on his own song) asks to delete.
enum OwnerReject {
    static let confirm = "Rate 1 star and remove this song? It disappears from gbk for everyone and goes to the artist's rejected list."
    static func asks(me: Me?, song: Song, stars: Int) -> Bool {
        me?.isOwner == true && stars == 1 && song.myRating != 1 && !song.isMine
    }
}

struct Comment: Codable, Hashable, Identifiable {
    let id: String
    let author: User
    let body: String
    let createdAt: Int64
    let canDelete: Bool
}

struct ReportResult: Codable { let ok: Bool; let id: String? }
struct OKResult: Codable { let ok: Bool }
struct PushUnregisterResult: Codable { let ok: Bool; let removed: Bool? }

struct TagCount: Codable, Hashable { let tag: String; let count: Int }
struct LabelCount: Codable, Hashable { let label: String; let count: Int }
struct TopTags: Codable { let tags: [TagCount]; let labels: [LabelCount]? }

struct TokenPair: Codable {
    let accessToken: String
    let tokenType: String?
    let expiresIn: Int?
    let refreshToken: String?
    let me: Me?
    /// Upgrade result when a guest bearer was sent with Apple/Google sign-in: "linked" | "merged".
    let upgraded: String?

    init(accessToken: String, tokenType: String?, expiresIn: Int?, refreshToken: String?, me: Me?, upgraded: String? = nil) {
        self.accessToken = accessToken; self.tokenType = tokenType; self.expiresIn = expiresIn
        self.refreshToken = refreshToken; self.me = me; self.upgraded = upgraded
    }
}

struct WebCode: Codable { let code: String; let expiresIn: Int? }

/// P4 (not live). `Message` = `{ id, from: handle, body, share: Song|null, created_at }`.
struct Message: Codable, Hashable, Identifiable {
    let id: String
    let from: String
    let body: String
    let share: Song?
    let createdAt: Int64
}

/// P4 inbox row: `{ with: User, last: Message, unread, updated_at }`.
struct Conversation: Codable, Hashable, Identifiable {
    let with: User
    let last: Message?
    let unread: Int
    let updatedAt: Int64
    var id: String { with.handle }
}

/// Fixed label set from the doc.
enum SongLabel {
    static let all = ["ambient", "lofi", "classical", "jazz", "rnb", "electronic", "cinematic", "game", "pop", "experimental", "wip"]
}

struct APIErrorBody: Codable, Hashable { let code: String?; let message: String? }

/// Same wording as `src/agent/share-text.ts`: `"Title" by @handle`, Untitled if the title is missing.
enum SongShareText {
    static func line(title: String?, handle: String?, xHandle: String? = nil, forX: Bool = false) -> String {
        let raw = (title ?? "").trimmingCharacters(in: .whitespacesAndNewlines)
        let name = raw.isEmpty ? "Untitled" : raw.replacingOccurrences(of: "\"", with: "'")
        let quoted = "\"\(name)\""
        if forX, let x = storedXHandle(xHandle) { return "\(quoted) by @\(x)" }
        var h = (handle ?? "").trimmingCharacters(in: .whitespacesAndNewlines)
        if h.hasPrefix("@") { h = String(h.dropFirst()) }
        if !h.isEmpty { return "\(quoted) by @\(h)" }
        return quoted
    }

    /// X handle only when already stored and valid (1-15 letters, digits, or underscore). Never guessed.
    static func storedXHandle(_ raw: String?) -> String? {
        guard var h = raw?.trimmingCharacters(in: .whitespacesAndNewlines), !h.isEmpty else { return nil }
        if h.hasPrefix("@") { h = String(h.dropFirst()) }
        let ok = (1...15).contains(h.count) && h.unicodeScalars.allSatisfy { CharacterSet.alphanumerics.contains($0) || $0 == "_" }
        return ok ? h : nil
    }

    /// Share body: the line, then the /s/<slug> URL. Used as the ShareLink item so Copy/X/Messages keep the text.
    static func text(title: String?, handle: String?, url: URL, xHandle: String? = nil, forX: Bool = false) -> String {
        "\(line(title: title, handle: handle, xHandle: xHandle, forX: forX))\n\(url.absoluteString)"
    }
}
