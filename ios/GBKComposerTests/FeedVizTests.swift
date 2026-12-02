import XCTest
@testable import GBKComposer

/// Feed view visualization modes: mirrors the expected numbers in web test/viz-modes.test.ts (gbk #254/#255).
final class FeedVizTests: XCTestCase {
    typealias V = VizMath

    func testModesOrderLabelsAndSavedChoice() {
        XCTAssertEqual(FeedVizMode.allCases.map(\.rawValue), ["piano", "falling", "waveform", "lanes", "radial", "particles"])
        XCTAssertEqual(FeedVizMode.allCases.map(\.label), ["Piano", "Falling", "Waveform", "Lanes", "Radial", "Particles"])
        XCTAssertEqual(FeedVizMode.particles.next, .piano)
        XCTAssertEqual(FeedVizMode.storageKey, "gbk_feed_viz_mode")
        XCTAssertEqual(Set(FeedVizMode.allCases.map(\.vizDescription)).count, 6)
        for v in [nil, "", "PIANO", "spectrogram", "<script>", "null"] { XCTAssertEqual(FeedVizMode.parse(v), .piano, v ?? "nil") }
        XCTAssertEqual(FeedVizMode.parse("radial"), .radial)
        let d = UserDefaults(suiteName: "FeedVizTests")!
        d.removePersistentDomain(forName: "FeedVizTests")
        XCTAssertEqual(FeedVizMode.parse(d.string(forKey: FeedVizMode.storageKey)), .piano)
        d.set(FeedVizMode.lanes.rawValue, forKey: FeedVizMode.storageKey)
        XCTAssertEqual(FeedVizMode.parse(d.string(forKey: FeedVizMode.storageKey)), .lanes)
    }

    func testFalling() {
        let fh = 820.0
        XCTAssertEqual(V.FALL.fallSec, 2.0)
        XCTAssertEqual(V.fallY(10, 10, fh), fh)
        XCTAssertEqual(V.fallY(12, 10, fh), 0)
        XCTAssertEqual(V.fallY(11, 10, fh), fh / 2)
        XCTAssertGreaterThan(V.fallY(9.5, 10, fh), fh)
        XCTAssertEqual(V.keyboardHeight(1000), 180)

        let r = V.keyboardRange([48, 84])
        XCTAssertTrue(r.lo <= 48 && r.hi >= 84 && r.lo >= 46 && r.hi <= 86)
        XCTAssertFalse(V.isBlack(r.lo) || V.isBlack(r.hi))
        let narrow = V.keyboardRange([60, 64])
        XCTAssertGreaterThanOrEqual(narrow.hi - narrow.lo + 1, V.FALL.minSpan)
        XCTAssertEqual(V.keyboardRange([0, 3]).lo, 0)
        XCTAssertEqual(V.keyboardRange([125, 127]).hi, 127)
        let empty = V.keyboardRange([]); XCTAssertTrue(empty.lo <= 60 && empty.hi >= 72)

        let lo = 60, hi = 72
        XCTAssertEqual(V.whiteKeyCount(lo, hi), 8)
        XCTAssertEqual([60, 62, 64, 65, 72].map { V.whiteIndex($0, lo) }, [0, 1, 2, 3, 7])
        let W = 800.0, ww = W / 8
        XCTAssertEqual(V.keyRect(60, lo, hi, W), .init(x: 0, w: ww, black: false))
        XCTAssertEqual(V.keyRect(72, lo, hi, W), .init(x: 7 * ww, w: ww, black: false))
        let cs = V.keyRect(61, lo, hi, W)
        XCTAssertTrue(cs.black); XCTAssertEqual(cs.x + cs.w / 2, ww, accuracy: 1e-9); XCTAssertEqual(cs.w, ww * V.FALL.blackW, accuracy: 1e-9)
        let fs = V.keyRect(66, lo, hi, W); XCTAssertEqual(fs.x + fs.w / 2, 4 * ww, accuracy: 1e-9)
    }

    func testLanes() {
        XCTAssertEqual(V.laneTracks([VizNote(2, 0, 10, 60), VizNote(0, 5, 10, 64), VizNote(2, 50, 10, 62)]), [0, 2])
        let rows = V.laneRows(3, 300, 1)
        XCTAssertEqual(rows.count, 3); XCTAssertEqual(rows[0].y, V.LANES.padPx)
        XCTAssertEqual(rows[2].y + rows[2].h, 300 - V.LANES.padPx, accuracy: 1e-9)
        XCTAssertEqual(rows[1].y, rows[0].y + rows[0].h + V.LANES.gapPx, accuracy: 1e-9)
        XCTAssertEqual(V.laneRows(2, 600, 2)[0].y, V.LANES.padPx * 2)
        XCTAssertTrue(V.laneRows(0, 300).isEmpty)

        XCTAssertEqual(V.laneName(["Violin", "", "  "], 0), "Violin")
        XCTAssertEqual(V.laneName(["Violin", ""], 1), "Track 2")
        XCTAssertEqual(V.laneName(["Violin"], 2), "Track 3")
        XCTAssertEqual(V.laneName(nil, 0), "Track 1")

        let notes = [VizNote(0, 100, 100, 60), VizNote(1, 0, 50, 40)] // 30 s song: track 0 sounds 3.0–6.0 s
        XCTAssertEqual(V.laneLevel(notes, 0, 2.9, 30, false), 0)
        XCTAssertEqual(V.laneLevel(notes, 0, 3.0, 30, false), 1, accuracy: 1e-9)
        let later = V.laneLevel(notes, 0, 5.5, 30, false); XCTAssertTrue(later > 0.35 && later < 0.5)
        XCTAssertEqual(V.laneLevel(notes, 0, 5.5, 30, true), 1)
        XCTAssertEqual(V.laneLevel(notes, 1, 5.5, 30, false), 0)
    }

    func testPreviewDecodesOptionalTrackNames() throws {
        let d = APIClient.makeDecoder()
        let named = try d.decode(SongPreview.self, from: Data(##"{"tracks":["#fff"],"trackNames":["Lead Sax"],"lo":60,"hi":72,"end":1,"notes":[]}"##.utf8))
        XCTAssertEqual(named.trackNames, ["Lead Sax"])
        let old = try d.decode(SongPreview.self, from: Data(##"{"tracks":["#fff"],"lo":60,"hi":72,"end":1,"notes":[]}"##.utf8))
        XCTAssertNil(old.trackNames)
    }

    func testWaveform() {
        XCTAssertEqual(V.hookMarkerX(15_000, 60, 1000), 250)
        XCTAssertEqual(V.hookMarkerX(0, 60, 1000), 0)
        XCTAssertEqual(V.hookMarkerX(90_000, 60, 1000), 1000)
        XCTAssertNil(V.hookMarkerX(nil, 60, 1000)); XCTAssertNil(V.hookMarkerX(5_000, nil, 1000))
        XCTAssertNil(V.hookMarkerX(5_000, 0, 1000)); XCTAssertNil(V.hookMarkerX(Double.nan, 60, 1000))

        XCTAssertEqual(V.pitchToBar(0), 0); XCTAssertEqual(V.pitchToBar(127), 46); XCTAssertEqual(V.pitchToBar(140), 47)
        XCTAssertTrue(V.pitchToBar(69) > V.pitchToBar(57) && V.pitchToBar(81) > V.pitchToBar(69))
        let a4 = V.pitchToBar(69)
        XCTAssertEqual(a4, Int((48 * log(440.0 / 40) / log(16000.0 / 40)).rounded(.down)))
        let lv = V.noteBarLevels([VizNote(0, 100, 100, 69)], 3.0, 30)
        XCTAssertEqual(lv[a4], 1, accuracy: 1e-9); XCTAssertEqual(lv[a4 + 1], 0.5, accuracy: 1e-9)
        XCTAssertEqual(V.noteBarLevels([VizNote(0, 100, 100, 69)], 7, 30)[a4], 0)
    }

    func testRadial() {
        XCTAssertEqual(Array(V.fifths.prefix(3)), ["C", "G", "D"])
        XCTAssertEqual([60, 67, 62, 65, 66].map(V.fifthsIndex), [0, 1, 2, 11, 6])
        let deg = { (p: Int) in Int((V.fifthsAngle(p) * 180 / .pi).rounded()) }
        XCTAssertEqual([60, 67, 65, 66].map(deg), [-90, -60, 240, 90])
        XCTAssertEqual(V.fifthsIndex(48), V.fifthsIndex(72))
        let L = V.radialLayout(1000, 2000, 2)
        XCTAssertEqual(L.cx, (1000 - V.RADIAL.railPx * 2) / 2); XCTAssertEqual(L.r, (1000 - V.RADIAL.railPx * 2) * V.RADIAL.rFrac)
        let c = V.nodePos(60, L); XCTAssertEqual(c.x, L.cx, accuracy: 1e-9); XCTAssertEqual(c.y, L.cy - L.r, accuracy: 1e-9)
        XCTAssertEqual(V.nodePos(66, L).y, L.cy + L.r, accuracy: 1e-9)

        XCTAssertEqual(V.bloomScale(0, false), 1.3 + V.RADIAL.bloomK, accuracy: 1e-9)
        XCTAssertLessThan(V.bloomScale(2, false), 1.31)
        XCTAssertEqual(V.bloomScale(0, true), 1.3); XCTAssertEqual(V.bloomScale(5, true), 1.3)
    }

    func testParticles() {
        let notes = (0..<500).map { VizNote($0 % 3, 100, 50, 40 + $0 % 40) }
        let colors = ["#ff0000", "#00ff00", "#0000ff"]
        let orbs = V.spawnOrbs([], notes, 2.9, 3.1, 30, 10, colors, 40, 79)
        XCTAssertEqual(V.PARTICLES.max, 200); XCTAssertEqual(orbs.count, 200)
        XCTAssertEqual(orbs[0].color, colors[300 % 3], "oldest dropped first")
        XCTAssertTrue(V.spawnOrbs([], notes, 3.0, 3.1, 30, 10, [], 40, 79).isEmpty)
        XCTAssertTrue(V.spawnOrbs([], notes, nil, 3.1, 30, 10, [], 40, 79).isEmpty)
        XCTAssertTrue(V.spawnOrbs([], notes, 1.0, 3.1, 30, 10, [], 40, 79).isEmpty)
        XCTAssertTrue(V.spawnOrbs([], notes, 3.5, 3.1, 30, 10, [], 40, 79).isEmpty)

        let o = V.Orb(x0: 0.5, y0: 0.8, vx: 0.05, vy: -V.PARTICLES.riseFrac, r: 5, color: "#fff", born: 10)
        let a0 = V.orbAt(o, 0), mid = V.orbAt(o, V.PARTICLES.lifeSec / 2), end = V.orbAt(o, V.PARTICLES.lifeSec)
        XCTAssertEqual(a0.alpha, 1); XCTAssertEqual(a0.y, 0.8)
        XCTAssertEqual(mid.alpha, 0.5, accuracy: 1e-9); XCTAssertTrue(mid.y < 0.8 && mid.x > 0.5)
        XCTAssertEqual(end.alpha, 0)
        XCTAssertEqual(V.liveOrbs([o], 10 + V.PARTICLES.lifeSec - 0.01).count, 1)
        XCTAssertEqual(V.liveOrbs([o], 10 + V.PARTICLES.lifeSec).count, 0)
        let h = V.orbHome(3, 40, 40, 80), h2 = V.orbHome(3, 80, 40, 80)
        XCTAssertEqual(h.x, V.PARTICLES.xLo); XCTAssertEqual(h2.x, V.PARTICLES.xHi, accuracy: 1e-9); XCTAssertTrue(h.y >= 0.7 && h.y <= 0.9)
    }

    func testRailFit() {
        XCTAssertEqual(RailFit.height(6, RailFit.levels[0]), 6 * 46 + 5 * 10)
        XCTAssertEqual(RailFit.levelIndex(6, avail: 400), 0)
        XCTAssertEqual(RailFit.levelIndex(6, avail: 300), 1)
        XCTAssertEqual(RailFit.levelIndex(6, avail: 240), 2)
        XCTAssertEqual(RailFit.levelIndex(6, avail: 150), 3)
        XCTAssertEqual(RailFit.height(6, RailFit.levels[3]), 3 * 36 + 2 * 4)
        XCTAssertEqual(RailFit.levelIndex(6, avail: 10), 3)
        let phone = RailFit.Level(chip: 52, gap: 10, cols: 1)
        XCTAssertEqual(RailFit.level(6, avail: 400, base: phone), phone)
        XCTAssertEqual(RailFit.level(6, avail: 300, base: phone), RailFit.levels[1])
    }
}
