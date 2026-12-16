import XCTest
@testable import GBKComposer

/// Owner 1-star delete (#269): gate and optimistic remove/rollback.
@MainActor
final class OneStarDeleteTests: XCTestCase {
    private func song(_ slug: String, myRating: Int? = nil, isMine: Bool = false) throws -> Song {
        let json = APIClientTests.prodSong
            .replacingOccurrences(of: "\"the-clockwork-cathedral-mfnrsu7g\"", with: "\"\(slug)\"")
            .replacingOccurrences(of: "\"my_rating\":null", with: "\"my_rating\":\(myRating.map(String.init) ?? "null")")
            .replacingOccurrences(of: "\"is_mine\":false", with: "\"is_mine\":\(isMine)")
        return try APIClient.makeDecoder().decode(Song.self, from: Data(json.utf8))
    }

    private func me(isOwner: Bool?, handle: String = "someone") throws -> Me {
        let owner = isOwner.map { ",\"is_owner\":\($0)" } ?? ""
        let json = "{\"id\":\"u1\",\"handle\":\"\(handle)\",\"is_admin\":true\(owner)}"
        return try APIClient.makeDecoder().decode(Me.self, from: Data(json.utf8))
    }

    func testGateOnlyForOwnerFlagFromServer() throws {
        let s = try song("a")
        XCTAssertTrue(OwnerReject.asks(me: try me(isOwner: true), song: s, stars: 1))
        // Handle or admin status never grants it; only the server's is_owner (matched by user id).
        XCTAssertFalse(OwnerReject.asks(me: try me(isOwner: false, handle: "yishengjiang"), song: s, stars: 1))
        XCTAssertFalse(OwnerReject.asks(me: try me(isOwner: nil, handle: "yishengjiang"), song: s, stars: 1))
        XCTAssertFalse(OwnerReject.asks(me: nil, song: s, stars: 1))
        // 2-5 stars, clearing an existing 1 star, and his own songs stay ordinary.
        XCTAssertFalse(OwnerReject.asks(me: try me(isOwner: true), song: s, stars: 2))
        XCTAssertFalse(OwnerReject.asks(me: try me(isOwner: true), song: try song("a", myRating: 1), stars: 1))
        XCTAssertFalse(OwnerReject.asks(me: try me(isOwner: true), song: try song("a", isMine: true), stars: 1))
    }

    func testOptimisticRemoveAndRollback() async throws {
        let songs = try ["a", "b", "c"].map { try song($0) }
        let model = FeedViewModel(provider: EmptyFeed())
        for s in songs.reversed() { _ = await model.focus(slug: s.slug) { _ in s } }
        XCTAssertEqual(model.items.map(\.slug), ["a", "b", "c"])

        let mid = try XCTUnwrap(model.removeOptimistically(slug: "b"))
        XCTAssertEqual(model.items.map(\.slug), ["a", "c"])
        XCTAssertEqual(mid.successor, "c")
        model.undo(mid)
        XCTAssertEqual(model.items.map(\.slug), ["a", "b", "c"])
        model.undo(mid) // idempotent
        XCTAssertEqual(model.items.map(\.slug), ["a", "b", "c"])

        let last = try XCTUnwrap(model.removeOptimistically(slug: "c"))
        XCTAssertEqual(last.successor, "b")
        XCTAssertNil(model.removeOptimistically(slug: "missing"))
    }
}

private struct EmptyFeed: FeedProviding {
    func feedPage(_ query: FeedQuery, cursor: String?, limit: Int) async throws -> FeedPage {
        FeedPage(items: [], nextCursor: nil)
    }
}
