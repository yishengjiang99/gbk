import SwiftUI

/// Web `VIZ_THEME_EXTRA` (viz-drawers.ts) on top of the asset-catalog viz palette.
struct VizPalette {
    let keyWhite: Color, keyBlack: Color, text: Color, label: Color, specFrom: Color, specTo: Color

    init(_ scheme: ColorScheme) {
        if scheme == .dark {
            keyWhite = Color(hex: 0xc9d1d9); keyBlack = Color(hex: 0x21262d); text = Color(hex: 0xe6f0f8)
            label = Color(red: 15 / 255, green: 29 / 255, blue: 42 / 255).opacity(0.82)
            specFrom = Color(hex: 0x4cbaf0); specTo = Color(hex: 0xf25f90)
        } else {
            keyWhite = Color(hex: 0xf7f7f7); keyBlack = Color(hex: 0x3a3f4a); text = Color(hex: 0x16324a)
            label = Color.white.opacity(0.82)
            specFrom = Color(hex: 0x39b2ef); specTo = Color(hex: 0xef3976)
        }
    }
}

private extension Color {
    init(hex: UInt32) {
        self.init(red: Double((hex >> 16) & 0xff) / 255, green: Double((hex >> 8) & 0xff) / 255, blue: Double(hex & 0xff) / 255)
    }
}

/// One frame's inputs, the same for every mode (web `VizFrame`). Sizes are points.
struct VizFrame {
    let notes: [VizNote]
    let lo: Int, hi: Int
    let colors: [String]
    let trackNames: [String]
    let t: Double, dur: Double, playing: Bool
    let pal: VizPalette
    let analyzer: SpectrumAnalyzer?
    let reducedMotion: Bool
    let W: Double, H: Double
    let now: Double
    let hookMs: Double?
    /// Real audio duration if this song has played, else nil (only a real duration places the hook).
    let knownDur: Double?

    func hex(_ track: Int) -> String? { track >= 0 && track < colors.count ? colors[track] : nil }
}

/// Per-card drawer state (bar decay, waveform smoothing, orbs). Reset when the mode changes, like web's fresh drawer.
final class VizRuntime {
    private(set) var mode: FeedVizMode?
    var levels = [Double](repeating: 0, count: FeedVisuals.barCount)
    var shown = [Double](repeating: 0, count: FeedVisuals.waveformPoints)
    var last: Double?
    var orbs: [VizMath.Orb] = []
    var prevT: Double?

    func use(_ m: FeedVizMode) {
        guard m != mode else { return }
        mode = m; levels = .init(repeating: 0, count: levels.count); shown = .init(repeating: 0, count: shown.count)
        last = nil; orbs = []; prevT = nil
    }
}

private typealias V = VizMath

private func rect(_ x: Double, _ y: Double, _ w: Double, _ h: Double) -> Path { Path(CGRect(x: x, y: y, width: w, height: h)) }
private func circle(_ x: Double, _ y: Double, _ r: Double) -> Path {
    Path(ellipseIn: CGRect(x: x - r, y: y - r, width: 2 * r, height: 2 * r))
}

enum FeedVizDrawers {
    // MARK: Falling (Synthesia-style)

    static func falling(_ ctx: inout GraphicsContext, _ f: VizFrame) {
        let W = f.W, H = f.H, kh = V.keyboardHeight(H), fh = H - kh
        let (lo, hi) = V.keyboardRange(f.notes.map(\.pitch))
        // Paused: the whole song stacked above the keyboard; nothing lit.
        let t = f.playing ? f.t : 0, dur = f.playing ? f.dur : 1, span = f.playing ? V.FALL.fallSec : 1, u = dur / 1000
        ctx.fill(rect(0, 0, W, H), with: .color(Theme.vizBg))
        let ww = W / Double(max(1, V.whiteKeyCount(lo, hi)))
        var guides = Path()
        for p in lo...hi where p % 12 == 0 { guides.addRect(CGRect(x: (Double(V.whiteIndex(p, lo)) * ww).rounded(), y: 0, width: 1, height: fh)) }
        ctx.fill(guides, with: .color(Theme.vizGrid))
        var lit: [Int: String?] = [:]
        let rmStatic = f.reducedMotion && f.playing
        for n in f.notes {
            let t0 = n.start * u, t1 = (n.start + n.length) * u
            let on = f.playing && t0 <= t && t1 > t
            if on { lit[n.pitch] = .some(f.hex(n.track)) }
            if rmStatic { continue }
            if t1 < t || t0 > t + span { continue }
            let yb = min(fh, V.fallY(t0, t, fh, span)), yt = max(0, V.fallY(t1, t, fh, span))
            guard yb > yt else { continue }
            let k = V.keyRect(n.pitch, lo, hi, W), ins = V.FALL.noteInsetPx
            let r = rect(k.x + ins, yt, max(1, k.w - 2 * ins), max(FeedVisuals.minNoteSize, yb - yt - ins))
            ctx.fill(r, with: .color(on ? Theme.trackLit(f.hex(n.track)) : Theme.track(f.hex(n.track)).opacity(V.FALL.upcomingAlpha)))
        }
        if rmStatic {
            for (p, hex) in lit { let k = V.keyRect(p, lo, hi, W); ctx.fill(rect(k.x + 1, 0, max(1, k.w - 2), fh), with: .color(Theme.track(hex).opacity(0.28))) }
        }
        // Keyboard: white keys, then black keys; lit keys take the sounding note's track colour.
        for p in lo...hi where !V.isBlack(p) {
            let k = V.keyRect(p, lo, hi, W)
            let c: Color = lit[p].map { Theme.trackLit($0, k: V.FALL.litLighten) } ?? f.pal.keyWhite
            ctx.fill(rect(k.x, fh, k.w, kh), with: .color(c))
            ctx.fill(rect(k.x.rounded(), fh, 1, kh), with: .color(Theme.vizGrid))
        }
        for p in lo...hi where V.isBlack(p) {
            let k = V.keyRect(p, lo, hi, W)
            ctx.fill(rect(k.x, fh, k.w, kh * V.FALL.blackH), with: .color(lit[p].map { Theme.track($0) } ?? f.pal.keyBlack))
        }
        ctx.fill(rect(0, fh - 1, W, 2), with: .color(Theme.vizHead)) // the hit line
    }

    // MARK: Lanes

    static func lanes(_ ctx: inout GraphicsContext, _ f: VizFrame) {
        let W = f.W, H = f.H
        ctx.fill(rect(0, 0, W, H), with: .color(Theme.vizBg))
        let tracks = V.laneTracks(f.notes), rows = V.laneRows(tracks.count, H)
        let t = f.playing ? f.t : 0, dur = f.playing ? f.dur : 1
        let win = f.playing ? V.LANES.windowSec : 1, ph = f.playing ? V.LANES.playheadFrac : 0
        let pps = W / win, hx = W * ph, u = dur / 1000
        var range: [Int: (Int, Int)] = [:]
        for n in f.notes { let r = range[n.track]; range[n.track] = r.map { (min($0.0, n.pitch), max($0.1, n.pitch)) } ?? (n.pitch, n.pitch) }
        for (i, tr) in tracks.enumerated() {
            let (y, h) = rows[i], hex = f.hex(tr), col = Theme.track(hex)
            let level = f.playing ? V.laneLevel(f.notes, tr, t, dur, f.reducedMotion) : 0
            ctx.fill(rect(0, y, W, h), with: .color(Theme.vizRow))
            ctx.fill(rect(0, y, W, h), with: .color(col.opacity(V.LANES.restAlpha + V.LANES.pulseAlpha * level)))
            ctx.fill(rect(0, y, V.LANES.accentPx, h), with: .color(col.opacity(0.45 + 0.55 * level)))
            let (pLo, pHi0) = range[tr]!
            let pHi = max(pHi0, pLo + V.LANES.minPitchSpan - 1), rh = (h - 4) / Double(pHi - pLo + 1)
            for n in f.notes where n.track == tr {
                let t0 = n.start * u, t1 = (n.start + n.length) * u, x0 = hx + (t0 - t) * pps, x1 = hx + (t1 - t) * pps
                if x1 < 0 || x0 > W { continue }
                let on = f.playing && t0 <= t && t1 > t
                let r = rect(x0, y + 2 + Double(pHi - n.pitch) * rh, max(FeedVisuals.minNoteSize, x1 - x0 - FeedVisuals.noteGap),
                             max(FeedVisuals.minNoteSize, rh - FeedVisuals.noteGap))
                ctx.fill(r, with: .color(on ? Theme.trackLit(hex)
                                            : col.opacity(f.playing && t1 <= t ? FeedVisuals.pastAlpha : FeedVisuals.upcomingAlpha)))
            }
            // Label: plain text only (track names are user content).
            let fs = min(V.LANES.labelPx, max(8, h * 0.5)).rounded()
            let maxW = W * 0.6, lx = V.LANES.accentPx + 6, ly = y + 3
            let (label, tw) = fitted(ctx, V.laneName(f.trackNames, tr), size: fs, maxWidth: maxW, color: f.pal.text)
            ctx.fill(rect(lx - 3, ly - 2, tw + 6, fs + 4), with: .color(f.pal.label))
            ctx.draw(label, at: CGPoint(x: lx, y: ly), anchor: .topLeading)
        }
        if ph > 0 { ctx.fill(rect(hx.rounded() - 1, 0, 2, H), with: .color(Theme.vizHead)) }
    }

    /// Resolved label truncated with "…" to `maxWidth` (web fillText's maxWidth).
    private static func fitted(_ ctx: GraphicsContext, _ s: String, size: Double, maxWidth: Double, color: Color) -> (GraphicsContext.ResolvedText, Double) {
        func make(_ x: String) -> GraphicsContext.ResolvedText {
            ctx.resolve(Text(x).font(.system(size: size, weight: .semibold, design: .monospaced)).foregroundColor(color))
        }
        var str = s, r = make(str), w = Double(r.measure(in: CGSize(width: 10_000, height: 100)).width)
        while w > maxWidth && str.count > 1 {
            str.removeLast(); r = make(str + "…"); w = Double(r.measure(in: CGSize(width: 10_000, height: 100)).width)
        }
        return (r, min(w, maxWidth))
    }

    // MARK: Waveform (full card)

    static func waveform(_ ctx: inout GraphicsContext, _ f: VizFrame, _ s: VizRuntime) {
        let W = f.W, H = f.H, rm = f.reducedMotion, bars = FeedVisuals.barCount, pts = FeedVisuals.waveformPoints
        ctx.fill(rect(0, 0, W, H), with: .color(Theme.vizBg))
        let top = (H * V.WAVE.barsTopFrac).rounded(), areaH = H - top, mid = (H * V.WAVE.waveMidFrac).rounded(), amp = H * V.WAVE.waveAmpFrac
        let dt = min(FeedVisuals.maxFrameDt, f.now - (s.last ?? f.now)) * 1000; s.last = f.now
        if !f.playing { // paused: the song's pitch spread as a faint silhouette
            var target = [Double](repeating: 0, count: bars)
            for n in f.notes { target[V.pitchToBar(n.pitch)] += 1 }
            let m = max(1, target.max() ?? 0)
            s.levels = target.map { $0 > 0 ? 0.15 + 0.6 * ($0 / m) : 0.15 }
            s.shown = .init(repeating: 0, count: pts)
        } else {
            let an = f.analyzer
            let raw: [Double] = an?.bars(now: f.now).map { Double($0) } ?? []
            let target = raw.count == bars ? raw : V.noteBarLevels(f.notes, f.t, f.dur)
            let up = rm ? 1 - exp(-dt / V.WAVE.calmAttackMs) : 1, down = exp(-dt / (rm ? V.WAVE.calmDecayMs : FeedVisuals.decaySeconds * 1000))
            for b in 0..<bars { s.levels[b] = target[b] >= s.levels[b] ? s.levels[b] + (target[b] - s.levels[b]) * up : s.levels[b] * down }
            // Waveform: the analyzer's, else a calm sum of the sounding pitches.
            let samples = raw.count == bars ? an?.waveform() : nil
            let u = f.dur / 1000
            let on = samples == nil ? Array(f.notes.filter { $0.sounding(at: f.t, unit: u) }.prefix(6)) : []
            let phase = rm ? 0 : f.t * .pi
            for k in 0..<pts {
                var v: Double = 0
                if let samples, !samples.isEmpty { v = Double(samples[min(samples.count - 1, k * samples.count / pts)]) }
                else if !on.isEmpty {
                    let x = Double(k) / Double(pts - 1)
                    for n in on { v += sin(2 * .pi * (2 + Double(n.pitch % 24) / 3) * x + phase) }
                    v = v / Double(on.count) * 0.5
                }
                s.shown[k] = rm ? s.shown[k] + (v - s.shown[k]) * V.WAVE.calmWaveLerp : v
            }
        }
        // Bars: full card, spectrum gradient.
        let bw = W / Double(bars)
        var barPath = Path()
        for b in 0..<bars { let h = max(1, s.levels[b] * (areaH - 4)); barPath.addRect(CGRect(x: Double(b) * bw + 1, y: H - h, width: max(1, bw - 2), height: h)) }
        ctx.fill(barPath, with: .linearGradient(Gradient(colors: [f.pal.specFrom.opacity(f.playing ? V.WAVE.barAlpha : V.WAVE.idleAlpha),
                                                                  f.pal.specTo.opacity(f.playing ? V.WAVE.barAlpha : V.WAVE.idleAlpha)]),
                                                 startPoint: CGPoint(x: 0, y: H), endPoint: CGPoint(x: 0, y: top)))
        var wave = Path()
        for k in 0..<pts {
            let p = CGPoint(x: Double(k) / Double(pts - 1) * W, y: mid - s.shown[k] * amp)
            if k == 0 { wave.move(to: p) } else { wave.addLine(to: p) }
        }
        ctx.stroke(wave, with: .color(f.playing ? Theme.vizWave : Theme.vizDim), lineWidth: V.WAVE.lineW)
        // Timeline strip: progress + hook marker.
        let sy = V.WAVE.stripTopPx, sh = V.WAVE.stripPx
        ctx.fill(rect(0, sy, W, sh), with: .color(Theme.vizGrid))
        if f.playing, let d = f.knownDur, d > 0 { ctx.fill(rect(0, sy, min(1, f.t / d) * W, sh), with: .color(Theme.vizBar)) }
        if let hx = V.hookMarkerX(f.hookMs, f.knownDur, W) {
            let mw = V.WAVE.markerW, o = V.WAVE.markerOverPx
            ctx.fill(rect(min(W - mw, max(0, hx - mw / 2)), sy - o, mw, sh + 2 * o), with: .color(Theme.vizHead))
        }
    }

    // MARK: Radial (circle of fifths)

    static func radial(_ ctx: inout GraphicsContext, _ f: VizFrame) {
        let W = f.W, H = f.H, L = V.radialLayout(W, H), base = L.r * V.RADIAL.nodeFrac * 2.4
        ctx.fill(rect(0, 0, W, H), with: .color(Theme.vizBg))
        ctx.stroke(circle(L.cx, L.cy, L.r), with: .color(Theme.vizGrid), lineWidth: 2)
        let t = f.t, u = f.dur / 1000
        // Pitch class -> its latest sounding note; recently released ones fade (not under reduced motion).
        var on: [Int: (hex: String?, t0: Double)] = [:], rel: [Int: (hex: String?, a: Double)] = [:]
        var count = [Int](repeating: 0, count: 12)
        for n in f.notes {
            let pc = ((n.pitch % 12) + 12) % 12; count[pc] += 1
            guard f.playing else { continue }
            let t0 = n.start * u, t1 = (n.start + n.length) * u, hex = f.hex(n.track)
            if t0 <= t && t1 > t { if on[pc].map({ t0 > $0.t0 }) ?? true { on[pc] = (hex, t0) } }
            else if !f.reducedMotion && t1 <= t && t - t1 < V.RADIAL.releaseSec {
                let a = 1 - (t - t1) / V.RADIAL.releaseSec
                if (rel[pc]?.a ?? 0) < a { rel[pc] = (hex, a) }
            }
        }
        // Chord shape: polygon through the sounding pitch classes in circle order.
        let maxCount = max(1, count.max() ?? 0)
        let shape: [Int] = f.playing ? Array(on.keys) : (0..<12).filter { Double(count[$0]) >= Double(maxCount) * 0.5 }
        if shape.count >= 2 {
            let ptsXY = shape.sorted { V.fifthsIndex($0) < V.fifthsIndex($1) }.map { V.nodePos($0, L) }
            let latest: Color = f.playing ? Theme.track(on.values.max { $0.t0 < $1.t0 }!.hex) : Theme.vizHead
            var poly = Path()
            for (i, q) in ptsXY.enumerated() { let p = CGPoint(x: q.x, y: q.y); if i == 0 { poly.move(to: p) } else { poly.addLine(to: p) } }
            poly.closeSubpath()
            ctx.fill(poly, with: .color(latest.opacity(0.18)))
            ctx.stroke(poly, with: .color(latest.opacity(0.75)), lineWidth: 2)
        }
        let fs = max(10, min(14, base * 0.7)).rounded()
        for pc in 0..<12 {
            let q = V.nodePos(pc, L)
            ctx.fill(circle(q.x, q.y, base), with: .color(Theme.vizRow))
            ctx.stroke(circle(q.x, q.y, base), with: .color(Theme.vizGrid), lineWidth: 1)
            if let o = on[pc] {
                let k = V.bloomScale(t - o.t0, f.reducedMotion), col = Theme.track(o.hex)
                if !f.reducedMotion { ctx.fill(circle(q.x, q.y, base * k * 1.5), with: .color(col.opacity(0.22))) }
                ctx.fill(circle(q.x, q.y, base * k), with: .color(col))
                ctx.stroke(circle(q.x, q.y, base * k), with: .color(Theme.vizHead), lineWidth: 1.5)
            } else if let r0 = rel[pc] {
                ctx.fill(circle(q.x, q.y, base * (1 + 0.3 * r0.a)), with: .color(Theme.track(r0.hex).opacity(0.6 * r0.a)))
            } else if !f.playing && count[pc] > 0 {
                let c = Double(count[pc]) / Double(maxCount)
                ctx.fill(circle(q.x, q.y, base * (0.6 + 0.5 * c)), with: .color(Theme.vizBar.opacity(0.25 + 0.55 * c)))
            }
            let label = Text(V.fifths[V.fifthsIndex(pc)]).font(.system(size: fs, weight: .semibold, design: .monospaced))
                .foregroundColor(on[pc] != nil ? f.pal.text : Theme.vizDim)
            ctx.draw(label, at: CGPoint(x: q.x, y: q.y), anchor: .center)
        }
    }

    // MARK: Particles

    static func particles(_ ctx: inout GraphicsContext, _ f: VizFrame, _ s: VizRuntime) {
        let W = f.W, H = f.H, now = f.now
        ctx.fill(rect(0, 0, W, H), with: .color(Theme.vizBg))
        let ps = f.notes.map(\.pitch), lo = ps.min() ?? f.lo, hi = ps.max() ?? f.hi
        func dot(_ x: Double, _ y: Double, _ r: Double, _ hex: String?, _ a: Double, glow: Bool) {
            let col = Theme.track(hex)
            if glow { ctx.fill(circle(x, y, r * 2.2), with: .color(col.opacity(a * 0.25))) }
            ctx.fill(circle(x, y, r), with: .color(col.opacity(a)))
        }
        if !f.playing { // paused: the song as a still constellation (x = time, y = pitch)
            s.orbs = []; s.prevT = nil
            let span = Double(max(1, hi - lo)), step = max(1, (f.notes.count + 599) / 600)
            for i in stride(from: 0, to: f.notes.count, by: step) {
                let n = f.notes[i]
                dot((0.04 + 0.74 * (n.start / 1000)) * W, (0.88 - 0.76 * (Double(n.pitch - lo) / span)) * H, 2.5, f.hex(n.track), 0.55, glow: false)
            }
            return
        }
        if f.reducedMotion { // no drift: the sounding notes as static dots at their home positions
            s.orbs = []; s.prevT = f.t
            let u = f.dur / 1000
            for (i, n) in f.notes.enumerated() where n.sounding(at: f.t, unit: u) {
                let h = V.orbHome(i, n.pitch, lo, hi)
                dot(h.x * W, h.y * H, V.PARTICLES.baseR * 1.4, f.hex(n.track), V.PARTICLES.staticAlpha, glow: false)
            }
            return
        }
        s.orbs = V.liveOrbs(V.spawnOrbs(s.orbs, f.notes, s.prevT, f.t, f.dur, now, f.colors, lo, hi), now); s.prevT = f.t
        for o in s.orbs { let q = V.orbAt(o, now - o.born); dot(q.x * W, q.y * H, o.r * q.scale, o.color, q.alpha, glow: true) }
    }
}
