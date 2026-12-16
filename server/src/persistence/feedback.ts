// Song metrics + owner rejections: the server half of the artist feedback loop (docs/social-api.md "Artist feedback").
// song_metrics is one row per song (gate report from the artist, or what the server measured from the project) and is
// meant to grow into the general usage feedback store; song_rejections is the private archive of songs the owner
// rated 1 star (metadata, project and MIDI snapshot plus the metrics at the time). Nothing here is publicly reachable.
import type { DatabaseSync } from "node:sqlite";
import { cleanMetrics, projectMetrics, type SongMetrics } from "../../../shared/music-feedback.mjs";

export const FEEDBACK_SCHEMA = "gbk.feedback.v1";
export type MetricsSource = "gate" | "server";
export interface MetricsRow { metrics: SongMetrics; source: MetricsSource; gate_ok: boolean | null; gate_score: number | null; updated_at: number }
export interface RejectionRow { share_id: string; slug: string; owner: string; title: string; stars: number; rated_by: string; reason: string; rejected_at: number; metrics: SongMetrics; metrics_source: string | null; restored_at: number | null }

const parse = (s: unknown): SongMetrics => { try { return cleanMetrics(JSON.parse(String(s ?? "{}"))); } catch { return {}; } };

export class FeedbackStore {
  constructor(private db: DatabaseSync, private now: () => number = Date.now) {
    db.exec(`
      CREATE TABLE IF NOT EXISTS song_metrics (share_id TEXT PRIMARY KEY, owner TEXT NOT NULL, source TEXT NOT NULL, metrics_json TEXT NOT NULL,
        gate_ok INTEGER, gate_score REAL, updated_at INTEGER NOT NULL);
      CREATE INDEX IF NOT EXISTS song_metrics_owner ON song_metrics(owner);
      CREATE TABLE IF NOT EXISTS song_rejections (share_id TEXT PRIMARY KEY, slug TEXT NOT NULL, owner TEXT NOT NULL, title TEXT NOT NULL,
        stars INTEGER NOT NULL, rated_by TEXT NOT NULL, reason TEXT NOT NULL, rejected_at INTEGER NOT NULL, metrics_json TEXT NOT NULL,
        metrics_source TEXT, project_json TEXT, midi BLOB, restored_at INTEGER, restored_by TEXT);
      CREATE INDEX IF NOT EXISTS song_rejections_owner ON song_rejections(owner, rejected_at DESC);
      CREATE TRIGGER IF NOT EXISTS song_feedback_cleanup AFTER DELETE ON shares BEGIN
        DELETE FROM song_metrics WHERE share_id = OLD.id; DELETE FROM song_rejections WHERE share_id = OLD.id; END;`);
  }

  metrics(shareId: string): MetricsRow | null {
    const r = this.db.prepare("SELECT metrics_json, source, gate_ok, gate_score, updated_at FROM song_metrics WHERE share_id = ?").get(shareId) as { metrics_json: string; source: MetricsSource; gate_ok: number | null; gate_score: number | null; updated_at: number } | undefined;
    return r ? { metrics: parse(r.metrics_json), source: r.source, gate_ok: r.gate_ok === null ? null : !!r.gate_ok, gate_score: r.gate_score, updated_at: r.updated_at } : null;
  }

  /** Store a song's metrics. A gate report replaces what the server measured; server metrics only fill gaps. */
  putMetrics(shareId: string, owner: string, source: MetricsSource, metrics: SongMetrics, gate?: { ok?: boolean | null; score?: number | null }) {
    const cur = this.metrics(shareId);
    const clean = cleanMetrics(metrics);
    const keepSource: MetricsSource = cur?.source === "gate" && source === "server" ? "gate" : source;
    const merged = source === "server" ? { ...clean, ...(cur?.metrics ?? {}) } : { ...(cur?.metrics ?? {}), ...clean };
    const ok = gate?.ok ?? cur?.gate_ok ?? null, score = gate?.score ?? cur?.gate_score ?? null;
    this.db.prepare(`INSERT INTO song_metrics (share_id, owner, source, metrics_json, gate_ok, gate_score, updated_at) VALUES (?,?,?,?,?,?,?)
      ON CONFLICT(share_id) DO UPDATE SET owner = excluded.owner, source = excluded.source, metrics_json = excluded.metrics_json, gate_ok = excluded.gate_ok, gate_score = excluded.gate_score, updated_at = excluded.updated_at`)
      .run(shareId, owner, keepSource, JSON.stringify(merged), ok === null ? null : ok ? 1 : 0, typeof score === "number" && Number.isFinite(score) ? score : null, this.now());
    return this.metrics(shareId)!;
  }

  /** Fill in what the server can measure from the project JSON (register, length, empty tracks). */
  measure(shareId: string, owner: string, projectJson: string): MetricsRow | null {
    let m: SongMetrics = {};
    try { m = projectMetrics(JSON.parse(projectJson)); } catch { m = {}; }
    if (!Object.keys(m).length) return this.metrics(shareId);
    return this.putMetrics(shareId, owner, "server", m);
  }

  /** Archive one owner rejection. Idempotent: a second call keeps the first record (a restored one is re-armed). */
  reject(o: { shareId: string; slug: string; owner: string; title: string; stars: number; ratedBy: string; reason: string; projectJson: string; midi: Uint8Array | null; metrics: MetricsRow | null }): boolean {
    const r = this.db.prepare(`INSERT INTO song_rejections (share_id, slug, owner, title, stars, rated_by, reason, rejected_at, metrics_json, metrics_source, project_json, midi)
      VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
      ON CONFLICT(share_id) DO UPDATE SET stars = excluded.stars, rated_by = excluded.rated_by, reason = excluded.reason, rejected_at = excluded.rejected_at,
        metrics_json = excluded.metrics_json, metrics_source = excluded.metrics_source, restored_at = NULL, restored_by = NULL WHERE song_rejections.restored_at IS NOT NULL`)
      .run(o.shareId, o.slug, o.owner, o.title, o.stars, o.ratedBy, o.reason, this.now(), JSON.stringify(o.metrics?.metrics ?? {}), o.metrics?.source ?? null, o.projectJson, o.midi);
    return Number(r.changes) > 0;
  }

  rejection(shareId: string): RejectionRow | null {
    const r = this.db.prepare("SELECT share_id, slug, owner, title, stars, rated_by, reason, rejected_at, metrics_json, metrics_source, restored_at FROM song_rejections WHERE share_id = ?").get(shareId) as (Omit<RejectionRow, "metrics"> & { metrics_json: string }) | undefined;
    if (!r) return null; const { metrics_json, ...rest } = r; return { ...rest, metrics: parse(metrics_json) };
  }
  /** The archived MIDI snapshot (kept even if the share row's media changes). */
  archivedMidi(shareId: string): Uint8Array | null { const r = this.db.prepare("SELECT midi FROM song_rejections WHERE share_id = ?").get(shareId) as { midi: Uint8Array | null } | undefined; return r?.midi ?? null; }

  restore(shareId: string, by: string) { this.db.prepare("UPDATE song_rejections SET restored_at = ?, restored_by = ? WHERE share_id = ? AND restored_at IS NULL").run(this.now(), by, shareId); }

  /** Active (not restored) rejections of one artist, newest first. Metrics: the live song_metrics row, else the snapshot. */
  rejections(owner: string, limit: number): { count: number; items: (RejectionRow & { metrics_updated_at: number | null })[] } {
    const count = Number((this.db.prepare("SELECT COUNT(*) AS n FROM song_rejections WHERE owner = ? AND restored_at IS NULL").get(owner) as { n: number }).n);
    const rows = this.db.prepare(`SELECT j.share_id, j.slug, j.owner, j.title, j.stars, j.rated_by, j.reason, j.rejected_at, j.restored_at,
        COALESCE(m.metrics_json, j.metrics_json) AS metrics_json, COALESCE(m.source, j.metrics_source) AS metrics_source, m.updated_at AS metrics_updated_at
      FROM song_rejections j LEFT JOIN song_metrics m ON m.share_id = j.share_id WHERE j.owner = ? AND j.restored_at IS NULL ORDER BY j.rejected_at DESC LIMIT ?`).all(owner, limit) as (Omit<RejectionRow, "metrics"> & { metrics_json: string; metrics_updated_at: number | null })[];
    return { count, items: rows.map(({ metrics_json, ...r }) => ({ ...r, metrics: parse(metrics_json) })) };
  }

  /** One rater's star ratings on one artist's songs (rejected ones included), with each song's metrics. */
  ratedBy(rater: string, owner: string, limit: number): { slug: string; title: string; stars: number; rated_at: number; rejected: boolean; metrics: SongMetrics; metrics_source: string | null }[] {
    const rows = this.db.prepare(`SELECT s.slug, s.title, r.stars, r.updated_at AS rated_at, s.rejected_at IS NOT NULL AS rejected, COALESCE(m.metrics_json, j.metrics_json) AS metrics_json, COALESCE(m.source, j.metrics_source) AS metrics_source
      FROM ratings r JOIN shares s ON s.id = r.share_id LEFT JOIN song_metrics m ON m.share_id = r.share_id LEFT JOIN song_rejections j ON j.share_id = r.share_id
      WHERE r.user_id = ? AND s.owner = ? ORDER BY r.updated_at DESC LIMIT ?`).all(rater, owner, limit) as { slug: string; title: string; stars: number; rated_at: number; rejected: number; metrics_json: string | null; metrics_source: string | null }[];
    return rows.map((r) => ({ slug: r.slug, title: r.title, stars: Number(r.stars), rated_at: r.rated_at, rejected: !!r.rejected, metrics: parse(r.metrics_json), metrics_source: r.metrics_source }));
  }
}
