import Foundation

/// Feed view visualization modes, a port of web `viz-mode.ts` (gbk #254/#255). One choice for every card,
/// saved on the device under the web's key; an unknown value falls back to piano.
enum FeedVizMode: String, CaseIterable {
    case piano, falling, waveform, lanes, radial, particles

    static let storageKey = "gbk_feed_viz_mode"
    static let defaultMode: FeedVizMode = .piano

    static func parse(_ raw: String?) -> FeedVizMode { raw.flatMap(FeedVizMode.init(rawValue:)) ?? defaultMode }

    /// Picker label (web `VIZ_MODE_LABELS`).
    var label: String {
        switch self {
        case .piano: "Piano"
        case .falling: "Falling"
        case .waveform: "Waveform"
        case .lanes: "Lanes"
        case .radial: "Radial"
        case .particles: "Particles"
        }
    }

    /// The canvas's description (web `VIZ_ARIA`).
    var vizDescription: String {
        switch self {
        case .piano: "piano-roll and spectrum"
        case .falling: "falling notes"
        case .waveform: "waveform and spectrum"
        case .lanes: "instrument lanes"
        case .radial: "circle of fifths"
        case .particles: "note particles"
        }
    }

    /// The rail's viz button cycles in picker order.
    var next: FeedVizMode {
        let all = Self.allCases
        return all[(all.firstIndex(of: self)! + 1) % all.count]
    }
}

/// Web `rail-fit.ts`: the card's right rail compacts on short screens so it ends above the bottom of the viz.
enum RailFit {
    struct Level: Equatable { let chip: CGFloat; let gap: CGFloat; let cols: Int }
    static let levels: [Level] = [
        Level(chip: 46, gap: 10, cols: 1), // default
        Level(chip: 40, gap: 6, cols: 1),
        Level(chip: 36, gap: 4, cols: 1),
        Level(chip: 36, gap: 4, cols: 2), // two columns, growing to the left
    ]

    static func height(_ n: Int, _ level: Level) -> CGFloat {
        let rows = (n + level.cols - 1) / level.cols
        return CGFloat(rows) * level.chip + CGFloat(max(0, rows - 1)) * level.gap
    }

    /// The loosest level whose rail of n chips fits in `avail` pt (the tightest when none does).
    /// `base` replaces level 0 (the phone card's rail is 52 pt chips).
    static func level(_ n: Int, avail: CGFloat, base: Level = levels[0]) -> Level {
        let ls = [base] + levels.dropFirst()
        return ls.first { height(n, $0) <= avail } ?? ls[ls.count - 1]
    }

    static func levelIndex(_ n: Int, avail: CGFloat) -> Int {
        levels.firstIndex { height(n, $0) <= avail } ?? levels.count - 1
    }
}

/// A preview note in web units: `[track, start 0..1000, len 0..1000, pitch]`.
struct VizNote: Equatable {
    let track: Int
    let start: Double
    let length: Double
    let pitch: Int

    init(_ track: Int, _ start: Double, _ length: Double, _ pitch: Int) {
        self.track = track; self.start = start; self.length = length; self.pitch = pitch
    }

    /// Same validation as `PianoRollMath.notes`: bad server values never reach the per-frame draw.
    static func from(_ preview: SongPreview?) -> [VizNote] {
        (preview?.notes ?? []).compactMap { n in
            guard n.count >= 4, n.allSatisfy(\.isFinite), (0...1023).contains(n[0]), (0...127).contains(n[3]) else { return nil }
            return VizNote(Int(n[0]), n[1], n[2], Int(n[3]))
        }
    }

    func sounding(at t: Double, unit u: Double) -> Bool { start * u <= t && (start + length) * u > t }
}

/// Constants and layout helpers from web `src/components/social/viz-drawers.ts`. Units are points (web: css px · dpr).
enum VizMath {
    static func isBlack(_ p: Int) -> Bool { [1, 3, 6, 8, 10].contains(((p % 12) + 12) % 12) }

    // MARK: Falling

    enum FALL {
        static let fallSec: Double = 2.0
        static let keyboardFrac: Double = 0.18
        static let pitchPad = 1, minSpan = 25
        static let blackW: Double = 0.62, blackH: Double = 0.62
        static let upcomingAlpha: Double = 0.9, litLighten: Double = 0.25, noteInsetPx: Double = 1
    }

    /// The song's pitch span plus a key of padding, at least FALL.minSpan keys, ends snapped to white keys.
    static func keyboardRange(_ pitches: [Int]) -> (lo: Int, hi: Int) {
        var lo = pitches.min() ?? 60, hi = pitches.max() ?? 72
        lo -= FALL.pitchPad; hi += FALL.pitchPad
        let short = FALL.minSpan - (hi - lo + 1)
        if short > 0 { lo -= short / 2; hi += (short + 1) / 2 }
        if lo < 0 { hi -= lo; lo = 0 }
        if hi > 127 { lo = max(0, lo - (hi - 127)); hi = 127 }
        while lo > 0 && isBlack(lo) { lo -= 1 }
        while hi < 127 && isBlack(hi) { hi += 1 }
        return (lo, hi)
    }

    static func whiteKeyCount(_ lo: Int, _ hi: Int) -> Int {
        guard hi >= lo else { return 0 }
        return (lo...hi).filter { !isBlack($0) }.count
    }

    /// Index of the white key at or just below p, counting from lo (lo is white).
    static func whiteIndex(_ p: Int, _ lo: Int) -> Int {
        guard p >= lo else { return -1 }
        return (lo...p).filter { !isBlack($0) }.count - 1
    }

    struct KeyRect: Equatable { let x: Double; let w: Double; let black: Bool }

    /// White keys tile the width; a black key straddles the boundary after its white neighbour.
    static func keyRect(_ p: Int, _ lo: Int, _ hi: Int, _ W: Double) -> KeyRect {
        let ww = W / Double(max(1, whiteKeyCount(lo, hi))), i = Double(whiteIndex(p, lo))
        return isBlack(p) ? KeyRect(x: (i + 1) * ww - ww * FALL.blackW / 2, w: ww * FALL.blackW, black: true)
                          : KeyRect(x: i * ww, w: ww, black: false)
    }

    /// y of a moment `at` s while the clock reads t: at == t on the keyboard (fallH), at == t + fallSec at the top.
    static func fallY(_ at: Double, _ t: Double, _ fallH: Double, _ fallSec: Double = FALL.fallSec) -> Double {
        fallH * (1 - (at - t) / fallSec)
    }

    static func keyboardHeight(_ H: Double) -> Double { (H * FALL.keyboardFrac).rounded() }

    // MARK: Lanes

    enum LANES {
        static let padPx: Double = 8, gapPx: Double = 4, labelPx: Double = 12, accentPx: Double = 4
        static let windowSec: Double = 4, playheadFrac: Double = 0.25
        static let pulseSec: Double = 0.35
        static let restAlpha: Double = 0.08, pulseAlpha: Double = 0.32, minPitchSpan = 6
    }

    /// Track i's own name, else "Track N" (old cached previews carry no names).
    static func laneName(_ names: [String]?, _ i: Int) -> String {
        let n = (names.flatMap { i >= 0 && i < $0.count ? $0[i] : nil } ?? "").trimmingCharacters(in: .whitespacesAndNewlines)
        return n.isEmpty ? "Track \(i + 1)" : n
    }

    /// Tracks with notes, in track order.
    static func laneTracks(_ notes: [VizNote]) -> [Int] { Array(Set(notes.map(\.track))).sorted() }

    /// Equal-height rows filling H with outer padding and gaps.
    static func laneRows(_ n: Int, _ H: Double, _ dpr: Double = 1) -> [(y: Double, h: Double)] {
        guard n > 0 else { return [] }
        let pad = LANES.padPx * dpr, gap = LANES.gapPx * dpr
        let h = max(1, (H - 2 * pad - Double(n - 1) * gap) / Double(n))
        return (0..<n).map { (y: pad + Double($0) * (h + gap), h: h) }
    }

    /// 0..1 from that track's sounding notes: a fresh note hits 1 and decays to a 0.35 floor while it holds;
    /// reduced motion is a steady 1 while anything sounds.
    static func laneLevel(_ notes: [VizNote], _ track: Int, _ t: Double, _ durationSec: Double, _ reducedMotion: Bool) -> Double {
        let u = durationSec / 1000
        var m: Double = 0
        for n in notes where n.track == track && n.sounding(at: t, unit: u) {
            if reducedMotion { return 1 }
            m = max(m, 0.35 + 0.65 * exp(-(t - n.start * u) / LANES.pulseSec))
        }
        return m
    }

    // MARK: Waveform

    enum WAVE {
        static let stripTopPx: Double = 12, stripPx: Double = 4, markerW: Double = 3, markerOverPx: Double = 5
        static let barsTopFrac: Double = 0.12, barAlpha: Double = 0.85, idleAlpha: Double = 0.35
        static let waveMidFrac: Double = 0.56, waveAmpFrac: Double = 0.26, lineW: Double = 2
        static let calmAttackMs: Double = 140, calmDecayMs: Double = 700, calmWaveLerp: Double = 0.15
        static let noteDecaySec: Double = 0.3
    }

    /// x of the hook marker on the timeline strip; nil when the hook or the duration is unknown.
    static func hookMarkerX(_ hookMs: Double?, _ durationSec: Double?, _ W: Double) -> Double? {
        guard let hookMs, hookMs.isFinite, let d = durationSec, d > 0 else { return nil }
        return min(1, max(0, hookMs / 1000 / d)) * W
    }

    /// Which of the 48 log-spaced bars (40 Hz…16 kHz) a MIDI pitch's fundamental falls in.
    static func pitchToBar(_ p: Int, bars: Int = FeedVisuals.barCount) -> Int {
        let f = 440 * pow(2, Double(p - 69) / 12)
        let b = Int((Double(bars) * log(f / FeedVisuals.minHz) / log(FeedVisuals.maxHz / FeedVisuals.minHz)).rounded(.down))
        return max(0, min(bars - 1, b))
    }

    /// Bar levels from sounding notes (no analyser).
    static func noteBarLevels(_ notes: [VizNote], _ t: Double, _ durationSec: Double, bars: Int = FeedVisuals.barCount) -> [Double] {
        var out = [Double](repeating: 0, count: bars)
        let u = durationSec / 1000
        for n in notes where n.sounding(at: t, unit: u) {
            let v = 0.4 + 0.6 * exp(-(t - n.start * u) / WAVE.noteDecaySec), b = pitchToBar(n.pitch, bars: bars)
            out[b] = max(out[b], v)
            if b > 0 { out[b - 1] = max(out[b - 1], v * 0.5) }
            if b < bars - 1 { out[b + 1] = max(out[b + 1], v * 0.5) }
        }
        return out
    }

    // MARK: Radial

    static let fifths = ["C", "G", "D", "A", "E", "B", "F#", "C#", "G#", "D#", "A#", "F"]
    enum RADIAL {
        static let railPx: Double = 72, cyFrac: Double = 0.47, rFrac: Double = 0.34, nodeFrac: Double = 0.085
        static let bloomSec: Double = 0.35, bloomK: Double = 0.9, releaseSec: Double = 0.5
    }

    /// Position on the circle of fifths (C = 0, G = 1, … F = 11).
    static func fifthsIndex(_ p: Int) -> Int { ((((p % 12) + 12) % 12) * 7) % 12 }
    /// Radians in screen coords: C at 12 o'clock, clockwise by fifths, 30° apart.
    static func fifthsAngle(_ p: Int) -> Double { -Double.pi / 2 + Double(fifthsIndex(p)) * Double.pi / 6 }

    struct RadialLayout: Equatable { let cx: Double; let cy: Double; let r: Double }
    /// Circle centered in the part of the card left of the action rail.
    static func radialLayout(_ W: Double, _ H: Double, _ dpr: Double = 1) -> RadialLayout {
        let uw = max(W * 0.6, W - RADIAL.railPx * dpr)
        return RadialLayout(cx: uw / 2, cy: H * RADIAL.cyFrac, r: min(uw, H) * RADIAL.rFrac)
    }
    static func nodePos(_ p: Int, _ l: RadialLayout, _ k: Double = 1) -> (x: Double, y: Double) {
        let a = fifthsAngle(p)
        return (l.cx + cos(a) * l.r * k, l.cy + sin(a) * l.r * k)
    }
    /// Bloom for a node whose latest note started `age` s ago (reduced motion: a steady highlight).
    static func bloomScale(_ age: Double, _ reducedMotion: Bool) -> Double {
        reducedMotion ? 1.3 : 1.3 + RADIAL.bloomK * exp(-max(0, age) / RADIAL.bloomSec)
    }

    // MARK: Particles

    enum PARTICLES {
        static let max = 200
        static let lifeSec: Double = 2.4, riseFrac: Double = 0.45, driftFrac: Double = 0.08
        static let baseR: Double = 5, maxR: Double = 11, backlogSec: Double = 0.5
        static let spawnY: (Double, Double) = (0.7, 0.9)
        static let xLo: Double = 0.08, xHi: Double = 0.76 // left of the action rail
        static let staticAlpha: Double = 0.85
    }

    /// Normalized (0..1 of the canvas); position is a pure function of age.
    struct Orb: Equatable { let x0: Double; let y0: Double; let vx: Double; let vy: Double; let r: Double; let color: String?; let born: Double }

    static func hash(_ i: Int) -> Double { let v = sin(Double(i) * 12.9898 + 78.233) * 43758.5453; return v - v.rounded(.down) }

    /// Where note i (pitch p) appears: x by pitch across lo..hi, y jittered in the lower band.
    static func orbHome(_ i: Int, _ p: Int, _ lo: Int, _ hi: Int) -> (x: Double, y: Double) {
        let span = Double(max(1, hi - lo))
        let x = PARTICLES.xLo + (PARTICLES.xHi - PARTICLES.xLo) * min(1, max(0, Double(p - lo) / span))
        return (x, PARTICLES.spawnY.0 + (PARTICLES.spawnY.1 - PARTICLES.spawnY.0) * hash(i))
    }

    /// One orb per note-on in (prevT, t]; a jump (seek, first frame, stall over backlogSec) spawns nothing. Keeps the newest `max`.
    static func spawnOrbs(_ orbs: [Orb], _ notes: [VizNote], _ prevT: Double?, _ t: Double, _ durationSec: Double,
                          _ nowSec: Double, _ colors: [String], _ lo: Int, _ hi: Int) -> [Orb] {
        guard let prevT, t > prevT, t - prevT <= PARTICLES.backlogSec else { return orbs }
        let u = durationSec / 1000
        var out = orbs
        for (i, n) in notes.enumerated() {
            let t0 = n.start * u
            guard t0 > prevT && t0 <= t else { continue }
            let h = orbHome(i, n.pitch, lo, hi)
            out.append(Orb(x0: h.x, y0: h.y, vx: (hash(i + 7) - 0.5) * 2 * PARTICLES.driftFrac, vy: -PARTICLES.riseFrac,
                           r: min(PARTICLES.maxR, PARTICLES.baseR + n.length * u * 2),
                           color: n.track < colors.count ? colors[n.track] : nil, born: nowSec))
        }
        if out.count > PARTICLES.max { out.removeFirst(out.count - PARTICLES.max) }
        return out
    }

    static func liveOrbs(_ orbs: [Orb], _ nowSec: Double) -> [Orb] { orbs.filter { nowSec - $0.born < PARTICLES.lifeSec } }

    /// Drifts up and sideways, fades out linearly over lifeSec.
    static func orbAt(_ o: Orb, _ age: Double) -> (x: Double, y: Double, alpha: Double, scale: Double) {
        let k = min(1, max(0, age / PARTICLES.lifeSec))
        return (o.x0 + o.vx * k, o.y0 + o.vy * k, 1 - k, 1 + 0.4 * k)
    }
}
