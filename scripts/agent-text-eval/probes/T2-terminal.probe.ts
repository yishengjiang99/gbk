import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { parseSoundFont } from "../src/audio/soundfont-loader.ts";
import { type OfflineRenderOptions } from "../src/audio/offline-renderer.ts";
import { RenderJobManager, type RenderJob } from "../src/audio/render-job.ts";
import { ArtifactStore, MemoryArtifactBackend } from "../src/audio/artifact-store.ts";
import { emptyProject, type Project } from "../src/workstation/model.ts";
import { applyOps } from "../src/workstation/ops.ts";
import "./support/compose-setup.ts";

const SF = parseSoundFont(new Uint8Array(readFileSync("public/static/GeneralUser-GS.sf2")), "GeneralUser-GS.sf2");
const OPT: OfflineRenderOptions = { sampleRate: 44100, channels: 2, format: "pcm16", tailSeconds: 1 };
const song = (): Project => applyOps(emptyProject("ambient"), [
  { op: "addTrack", id: "t1", name: "Pad", channel: 0 },
  { op: "addNotes", notes: [{ trackId: "t1", channel: 0, tick: 0, duration: 900, pitch: 60, velocity: 90 }] },
]);
type P = { patch(id: string, p: Partial<RenderJob>): RenderJob };
const mgr = () => new RenderJobManager(() => new ArtifactStore(new MemoryArtifactBackend()), { soundFont: SF });

for (const terminal of ["completed", "failed", "cancelled"] as const) {
  test(`probe: a ${terminal} job cannot move to another status`, async () => {
    const jobs = mgr();
    const j = jobs.submit(song(), OPT);
    await jobs.wait(j.id);
    const p = jobs as unknown as P;
    const map = (jobs as unknown as { jobs: Map<string, RenderJob> }).jobs;
    map.set(j.id, { ...map.get(j.id)!, status: terminal });
    assert.equal(jobs.get(j.id).status, terminal);
    for (const next of ["queued", "rendering", "completed", "failed", "cancelled"] as const) {
      if (next === terminal) continue;
      try { p.patch(j.id, { status: next }); } catch { /* refusing by throwing is acceptable */ }
      assert.equal(jobs.get(j.id).status, terminal, `${terminal} -> ${next}`);
    }
  });
}

test("probe: non-status fields can still be patched on a terminal job", async () => {
  const jobs = mgr();
  const j = jobs.submit(song(), OPT);
  await jobs.wait(j.id);
  const p = jobs as unknown as P;
  p.patch(j.id, { artifactId: "art_probe" });
  assert.equal(jobs.get(j.id).artifactId, "art_probe");
  assert.equal(jobs.get(j.id).status, "completed");
});
