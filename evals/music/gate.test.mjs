// Eval harness for scripts/artist-gate.mjs: each check must fail a deliberately broken copy of a real song
// and pass the untouched song. Fixtures are real published songs (see make-fixtures.mjs), kept small.
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, mkdtempSync, writeFileSync, existsSync, rmSync } from "node:fs";
import { gunzipSync } from "node:zlib";
import { tmpdir } from "node:os";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";
import { runGate, resolveTargets } from "./lib/gate.mjs";
import { parseWav, encodeWav16, integratedLoudness } from "./lib/audio.mjs";
import { pickBest, writeDraftPick, appendRevision } from "./lib/drafts.mjs";
import { publishSong } from "../../scripts/artist-publish.mjs";

const here = dirname(fileURLToPath(import.meta.url));
const fx = (f) => join(here, "fixtures", f);
const config = JSON.parse(readFileSync(join(here, "..", "..", "artists", "gate-targets.json"), "utf8"));

const loadProject = (name) => JSON.parse(gunzipSync(readFileSync(fx(name + ".project.json.gz"))).toString("utf8"));
const loadMidi = (name) => new Uint8Array(readFileSync(fx(name + ".mid")));
const excerpt = parseWav(new Uint8Array(readFileSync(fx("undertow-hours.excerpt.wav"))));

/** The real 4 s render excerpt tiled to a length, as stereo (L = R) so loudness matches the stereo master. */
function render(seconds, map = (x) => x) {
  const src = excerpt.channels[0], n = Math.round(excerpt.sampleRate * seconds);
  const ch = new Float32Array(n);
  for (let i = 0; i < n; i++) ch[i] = map(src[i % src.length], i);
  return { sampleRate: excerpt.sampleRate, channels: [ch, ch] };
}
const clone = (x) => structuredClone(x);
const gain = (audio, db) => {
  const g = 10 ** (db / 20), c = audio.channels[0].map((v) => v * g);
  return { sampleRate: audio.sampleRate, channels: [c, c] };
};
const matchLoudness = (audio, ref) => gain(audio, integratedLoudness(ref) - integratedLoudness(audio));
function biquadHighpass(x, fs, f0) {
  const w = (2 * Math.PI * f0) / fs, alpha = Math.sin(w) / Math.SQRT2, cs = Math.cos(w), a0 = 1 + alpha;
  const b = [(1 + cs) / 2 / a0, -(1 + cs) / a0, (1 + cs) / 2 / a0], a = [(-2 * cs) / a0, (1 - alpha) / a0];
  const y = new Float32Array(x.length);
  let x1 = 0, x2 = 0, y1 = 0, y2 = 0;
  for (let i = 0; i < x.length; i++) { const v = b[0] * x[i] + b[1] * x1 + b[2] * x2 - a[0] * y1 - a[1] * y2; x2 = x1; x1 = x[i]; y2 = y1; y1 = v; y[i] = v; }
  return y;
}

const UNDERTOW_SEC = 100; // the real song is 242 s; 100 s clears the 90 s floor and keeps the suite fast
const good = () => ({ artist: "juniperblue", config, project: loadProject("undertow-hours"), midiBytes: loadMidi("undertow-hours"), audio: render(UNDERTOW_SEC) });
const gate = (input) => runGate(input);
const check = (report, id) => report.checks.find((c) => c.id === id);

/** Assert a broken copy trips exactly the named check (status fail for hard checks, warn for soft ones). */
function assertTrips(report, id, status, allow = []) {
  assert.equal(check(report, id).status, status, id + " should be " + status + ": " + JSON.stringify(check(report, id)));
  const others = report.checks.filter((c) => c.id !== id && !allow.includes(c.id) && c.status !== check(goodReport, c.id).status).map((c) => c.id);
  assert.deepEqual(others, [], "only " + id + " should change; also changed: " + others.join(", "));
  if (status === "fail") assert.equal(report.ok, false);
}

const goodReport = gate(good());

/** The same song with phrase-shaped lead velocities (deterministic accents), the fix the dynamics check asks for. */
const LEAD_ACCENTS = [12, -4, 6, -10, 9, -7, 3, -12];
function shapedLead(g) {
  const lead = g.project.tracks.find((t) => t.name === "Tenor Sax").id;
  let i = 0;
  for (const n of g.project.notes) if (n.trackId === lead) n.velocity = Math.max(1, Math.min(127, n.velocity + LEAD_ACCENTS[i++ % LEAD_ACCENTS.length]));
  return g;
}

test("untouched real song passes every hard check; its only finding is the flat tenor (velocity sd 3.8)", () => {
  assert.equal(goodReport.ok, true, JSON.stringify(goodReport.hardFails));
  assert.deepEqual(goodReport.checks.filter((c) => c.status !== "pass").map((c) => c.id), ["dynamics"]);
  assert.equal(goodReport.measured.dynamics.velocitySd, 3.8);
});

test("the same song with a phrase-shaped lead passes every check with score 100", () => {
  const r = gate(shapedLead(good()));
  assert.deepEqual(r.checks.filter((c) => c.status !== "pass").map((c) => c.id), []);
  assert.equal(r.score, 100);
});

test("targets: lowBand and brightness are hard; per-artist loudness, bass and brightness from production.md", () => {
  const t = (h) => resolveTargets(config, h).targets;
  for (const id of ["lowBand", "brightness"]) assert.ok(config.defaults.hardChecks.includes(id), id);
  assert.ok(!config.defaults.hardChecks.includes("dynamics"), "dynamics is a warning");
  assert.deepEqual(t("pixelquest").lufs, { min: -16.5, max: -14.5 });
  assert.deepEqual(t("novadrift").lufs, { min: -17.5, max: -15 });
  assert.equal(t("lofiluna").lowBandShareMin, 0.6);
  assert.equal(t("maestroaria").centroidHzMax, 1200);
  assert.equal(t("velvetrae").centroidHzMax, 1900);
  assert.equal(t("clarakeys").lengthMinSec, 60);
  for (const h of Object.keys(config.artists)) assert.equal(t(h).truePeakMaxDb, -1, h);
  assert.equal(t("lofiluna").registerPctAtOrAboveC5Max, 12, "genre register ceilings are kept");
});

test("report carries measured values for every check", () => {
  const m = goodReport.measured;
  assert.equal(m.register.pctNoteTimeAtOrAboveC5, 4.6);
  assert.equal(m.motif.lead, "Tenor Sax");
  assert.deepEqual([m.motif.literalShare, m.motif.variedShare, m.motif.unrelatedShare], [0.16, 0.56, 0.28]);
  assert.ok(m.audio.lufs >= -17 && m.audio.lufs <= -14, "lufs " + m.audio.lufs);
  assert.ok(m.audio.lowBandShare > 0.3 && m.audio.centroidHz > 500 && m.audio.centroidHz < 2500);
  for (const c of goodReport.checks) assert.ok("value" in c && "target" in c, c.id);
});

test("gate is deterministic", () => {
  assert.equal(JSON.stringify(gate(good())), JSON.stringify(goodReport));
});

test("register: lead and comp an octave up fails (fix = whole tracks down an octave)", () => {
  const g = good();
  for (const n of g.project.notes) if (n.channel !== 9 && !/bass/i.test(g.project.tracks.find((t) => t.id === n.trackId).name)) n.pitch += 12;
  const r = gate(g);
  assertTrips(r, "register", "fail");
  assert.match(check(r, "register").detail, /Shift whole tracks down an octave: .*Tenor Sax/);
});

test("thematicReturn: a lead that never repeats anything fails", () => {
  const g = good();
  const lead = g.project.tracks.find((t) => t.name === "Tenor Sax").id;
  let seed = 7;
  const rnd = () => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648);
  let p = 60;
  g.project.notes.filter((n) => n.trackId === lead).forEach((n) => {
    p = Math.max(50, Math.min(70, p + Math.round((rnd() - 0.5) * 14)));
    n.pitch = p;
    n.tick += Math.floor(rnd() * 4) * 40;
  });
  const r = gate(g);
  assert.equal(check(r, "thematicReturn").status, "fail");
  assert.equal(r.ok, false);
  assert.ok(r.measured.motif.unrelatedShare >= 0.9 && r.measured.motif.motif3Recurrence < 0.15, JSON.stringify(r.measured.motif));
});

test("motif: a hook copied note-for-note every time warns (returns must be varied)", () => {
  const g = good();
  const lead = g.project.tracks.find((t) => t.name === "Tenor Sax").id;
  const bar2 = 2 * 4 * g.project.ppq;
  const first = g.project.notes.filter((n) => n.trackId === lead && n.tick >= 4 * bar2 && n.tick < 5 * bar2);
  const end = Math.max(...g.project.notes.map((n) => n.tick));
  g.project.notes = g.project.notes.filter((n) => n.trackId !== lead);
  for (let k = 0; k * bar2 < end; k++) for (const n of first) g.project.notes.push({ ...n, tick: n.tick - 4 * bar2 + k * bar2 });
  const r = gate(g);
  assert.equal(check(r, "motif").status, "warn");
  assert.ok(r.measured.motif.literalShare > 0.6, JSON.stringify(r.measured.motif));
  assert.equal(r.ok, true, "motif is a soft check");
});

test("texture: sections that only change velocity warn", () => {
  const g = good();
  const bar = 4 * g.project.ppq;
  const first = g.project.notes.filter((n) => n.tick < 4 * bar);
  const end = Math.max(...g.project.notes.map((n) => n.tick));
  g.project.notes = [];
  g.project.meta.sections.forEach((s, si) => {
    for (let b = 0; b < s.bars; b += 4) for (const n of first) g.project.notes.push({ ...n, tick: n.tick + (s.startBar - 1 + b) * bar, velocity: Math.min(127, n.velocity + si * 6) });
  });
  const r = gate(g);
  assert.equal(check(r, "texture").status, "warn");
  assert.ok(r.measured.texture.densityContrast < 0.5 && r.measured.texture.activeTrackRange < 2, JSON.stringify(r.measured.texture));
});

test("emptyTracks: an empty track fails", () => {
  const g = good();
  g.project.tracks.push({ id: "trk_empty", name: "Track 1", channel: 5 });
  assertTrips(gate(g), "emptyTracks", "fail");
});

test("midi: missing or corrupt MIDI fails", () => {
  assertTrips(gate({ ...good(), midiBytes: null }), "midi", "fail");
  assertTrips(gate({ ...good(), midiBytes: loadMidi("undertow-hours").slice(0, 40) }), "midi", "fail");
});

test("project and audio: missing inputs fail instead of throwing", () => {
  const r = gate({ ...good(), project: null });
  assert.equal(check(r, "project").status, "fail");
  assert.equal(r.measured.register.pctNoteTimeAtOrAboveC5 >= 0, true, "falls back to the MIDI for symbolic checks");
  const r2 = gate({ ...good(), audio: null, audioError: "missing render" });
  assert.deepEqual(r2.hardFails.sort(), ["audio", "loudness", "truePeak", "lowBand", "brightness"].sort());
});

test("length: a song cut to 60 s fails the 90 s floor", () => {
  assertTrips(gate({ ...good(), audio: render(60) }), "length", "fail");
});

test("length: Clara Keys' miniatures use a 60 s floor, everyone else 90 s", () => {
  const clara = { config, project: loadProject("ropewalk-ballade"), midiBytes: loadMidi("ropewalk-ballade"), audio: render(72.5) };
  assert.equal(check(gate({ ...clara, artist: "clarakeys" }), "length").status, "pass");
  assert.equal(check(gate({ ...clara, artist: "maestroaria" }), "length").status, "fail");
  assert.equal(check(gate({ ...clara, artist: "clarakeys", audio: render(55) }), "length").status, "fail");
  assert.equal(resolveTargets(config, "clarakeys").targets.lengthMinSec, 60);
  assert.equal(resolveTargets(config, "lofiluna").targets.lengthMinSec, 90);
});

test("loudness: a master 6 dB too quiet fails", () => {
  assertTrips(gate({ ...good(), audio: gain(render(UNDERTOW_SEC), -6) }), "loudness", "fail");
});

test("truePeak: one near-full-scale sample fails", () => {
  const a = render(UNDERTOW_SEC, (x, i) => (i === 100000 ? 0.995 : x));
  assertTrips(gate({ ...good(), audio: a }), "truePeak", "fail");
});

test("lowBand: the bass high-passed away fails (loudness kept the same)", () => {
  const ref = render(UNDERTOW_SEC);
  const hp = biquadHighpass(biquadHighpass(ref.channels[0], ref.sampleRate, 400), ref.sampleRate, 400);
  const r = gate({ ...good(), audio: matchLoudness({ sampleRate: ref.sampleRate, channels: [hp, hp] }, ref) });
  // Taking the bass out also brightens the spectrum, so brightness may fail too.
  assertTrips(r, "lowBand", "fail", ["brightness"]);
  assert.ok(r.measured.audio.lowBandShare < 0.2, String(r.measured.audio.lowBandShare));
});

test("brightness: added hiss raises the centroid and fails, even though register is unchanged", () => {
  const ref = render(UNDERTOW_SEC);
  let seed = 3;
  const noise = new Float32Array(ref.channels[0].length).map(() => ((seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648 - 0.5) * 0.1);
  const hiss = biquadHighpass(biquadHighpass(noise, ref.sampleRate, 5000), ref.sampleRate, 5000);
  const mixed = ref.channels[0].map((v, i) => v + hiss[i]);
  const r = gate({ ...good(), audio: matchLoudness({ sampleRate: ref.sampleRate, channels: [mixed, mixed] }, ref) });
  assertTrips(r, "brightness", "fail");
  assert.equal(r.measured.register.pctNoteTimeAtOrAboveC5, goodReport.measured.register.pctNoteTimeAtOrAboveC5);
});

test("dynamics: a lead with one velocity for every note warns; the phrase-shaped lead passes", () => {
  const flat = shapedLead(good());
  const lead = flat.project.tracks.find((t) => t.name === "Tenor Sax").id;
  for (const n of flat.project.notes) if (n.trackId === lead) n.velocity = 90;
  const r = gate(flat);
  assert.equal(check(r, "dynamics").status, "warn");
  assert.equal(check(r, "dynamics").hard, false);
  assert.equal(r.measured.dynamics.velocitySd, 0);
  assert.equal(r.ok, true, "a warning never blocks publishing");
  assert.equal(check(gate(shapedLead(good())), "dynamics").status, "pass");
  assert.ok(gate(shapedLead(good())).measured.dynamics.velocitySd >= 6);
});

test("long intro: the band waits 8 bars behind a solo piano -> intro warns (soft check), nothing else breaks", () => {
  const g = good(), bar = 4 * g.project.ppq;
  for (const n of g.project.notes) if (g.project.tracks.find((t) => t.id === n.trackId)?.name !== "Piano") n.tick += 8 * bar;
  const r = gate(g);
  assertTrips(r, "intro", "warn", ["length", "texture", "motif", "thematicReturn"]);
  assert.ok(r.measured.intro.introSec >= 30, JSON.stringify(r.measured.intro)); // 8 bars at 64 bpm
  assert.equal(goodReport.measured.intro.introSec, 0);
  assert.equal(r.ok, true, "a warning never blocks publishing");
});

test("every check in the gate has a broken copy above", () => {
  const covered = ["project", "midi", "audio", "emptyTracks", "length", "register", "thematicReturn", "motif", "texture", "dynamics", "intro", "loudness", "truePeak", "lowBand", "brightness"];
  assert.deepEqual(goodReport.checks.map((c) => c.id).sort(), [...covered].sort());
});

// ---------- draft selection ----------
test("drafts: picks the passing draft with the best gate score and logs every draft", () => {
  const dir = mkdtempSync(join(tmpdir(), "gbk-drafts-"));
  try {
    const high = good();
    for (const n of high.project.notes) if (n.channel !== 9) n.pitch += 12;
    const quiet = { ...good(), audio: gain(render(UNDERTOW_SEC), -2.5) };
    const scored = [{ name: "d1", report: gate(high) }, { name: "d2", report: gate(quiet) }, { name: "d3", report: goodReport }];
    assert.equal(pickBest(scored), "d3");
    const out = join(dir, "drafts.json");
    const doc = writeDraftPick(out, { artist: "juniperblue", genre: "jazz", scored });
    assert.equal(doc.picked, "d3");
    assert.deepEqual(doc.drafts.map((d) => d.name), ["d1", "d2", "d3"]);
    assert.equal(doc.drafts[0].ok, false);
    assert.ok(doc.drafts[0].values.register.value.pctNoteTimeAtOrAboveC5 > 12);
    const rev = appendRevision(out, { name: "r1", note: "whole lead down an octave", before: scored[0].report, after: goodReport });
    assert.ok(rev.changed.some((c) => c.metric === "register.pctNoteTimeAtOrAboveC5" && c.before > c.after));
    const saved = JSON.parse(readFileSync(out, "utf8"));
    assert.equal(saved.revisions.length, 1);
    assert.equal(saved.revisions[0].after.ok, true);
    writeDraftPick(out, { artist: "juniperblue", genre: "jazz", scored });
    assert.equal(JSON.parse(readFileSync(out, "utf8")).revisions.length, 1, "re-picking keeps revisions");
    assert.equal(pickBest([{ name: "a", report: scored[0].report }]), null, "no pick when nothing passes");
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

// ---------- publish wiring ----------
function songDir(mutate) {
  const dir = mkdtempSync(join(tmpdir(), "gbk-publish-"));
  const g = good();
  if (mutate) mutate(g);
  writeFileSync(join(dir, "project.json"), JSON.stringify(g.project));
  writeFileSync(join(dir, "song.mid"), g.midiBytes);
  writeFileSync(join(dir, "song.wav"), encodeWav16(g.audio));
  return dir;
}

test("publish: a failing song sends nothing", async () => {
  const dir = songDir((g) => g.project.tracks.push({ id: "x", name: "Track 1", channel: 4 }));
  try {
    const calls = [];
    const { report, published } = await publishSong({ artist: "juniperblue", dir, title: "T" }, { fetchImpl: async (...a) => { calls.push(a); throw new Error("must not be called"); }, readToken: () => "tok", log: () => {} });
    assert.equal(report.ok, false);
    assert.equal(published, null);
    assert.equal(calls.length, 0);
    assert.ok(existsSync(join(dir, "gate-report.json")));
  } finally { rmSync(dir, { recursive: true, force: true }); }
});

test("publish: a passing song posts the share, audio, MIDI and meta with the bearer token, never logging it", async () => {
  const dir = songDir();
  try {
    const calls = [], logs = [];
    const fetchImpl = async (url, init) => {
      calls.push({ url, method: init.method, auth: init.headers.authorization, ctype: init.headers["content-type"] });
      const body = init.method === "POST" ? JSON.stringify({ slug: "t-abc12345", url: "https://compose.grepawk.com/s/t-abc12345" }) : "{}";
      return { ok: true, status: 200, text: async () => body };
    };
    const { published } = await publishSong({ artist: "juniperblue", dir, title: "T", labels: ["jazz"], tags: ["late-night"], promptText: "p" }, { fetchImpl, readToken: () => "SECRET-TOKEN", log: (s) => logs.push(s) });
    assert.deepEqual(published, { slug: "t-abc12345", url: "https://compose.grepawk.com/s/t-abc12345" });
    assert.deepEqual(calls.map((c) => c.method + " " + c.url.replace("https://compose.grepawk.com", "") + " " + c.ctype), [
      "POST /api/shares application/json",
      "PUT /api/shares/t-abc12345/media/wav audio/wav",
      "PUT /api/shares/t-abc12345/media/midi audio/midi",
      "PATCH /api/songs/t-abc12345/meta application/json",
      "PUT /api/shares/t-abc12345/metrics application/json",
    ]);
    assert.ok(calls.every((c) => c.auth === "Bearer SECRET-TOKEN"));
    assert.ok(!logs.join("\n").includes("SECRET-TOKEN"));
    assert.equal(readFileSync(join(dir, "share-url.txt"), "utf8").trim(), "https://compose.grepawk.com/s/t-abc12345");
  } finally { rmSync(dir, { recursive: true, force: true }); }
});

test("CLI: exit 0 on pass, 1 on a hard fail, 2 on usage; JSON report on stdout", () => {
  const ok = songDir(), bad = songDir((g) => g.project.tracks.push({ id: "x", name: "Track 1", channel: 4 }));
  const cli = join(here, "..", "..", "scripts", "artist-gate.mjs");
  try {
    const r1 = spawnSync(process.execPath, [cli, "--artist", "juniperblue", "--dir", ok], { encoding: "utf8" });
    assert.equal(r1.status, 0, r1.stderr);
    assert.equal(JSON.parse(r1.stdout).ok, true);
    const r2 = spawnSync(process.execPath, [cli, "--artist", "juniperblue", "--dir", bad, "--quiet"], { encoding: "utf8" });
    assert.equal(r2.status, 1);
    assert.match(r2.stderr, /FAIL .*emptyTracks/);
    assert.equal(spawnSync(process.execPath, [cli], { encoding: "utf8" }).status, 2);
    assert.equal(spawnSync(process.execPath, [cli, "--artist", "nobody-genre", "--genre", "polka", "--dir", ok], { encoding: "utf8" }).status, 2);
  } finally {
    rmSync(ok, { recursive: true, force: true });
    rmSync(bad, { recursive: true, force: true });
  }
});
