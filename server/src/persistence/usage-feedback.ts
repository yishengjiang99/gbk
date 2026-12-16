// Usage feedback (docs/social-api.md "Usage feedback"): per-song listening signals and a smoothed score per song,
// the per-artist "what worked / what didn't" summary, intro-skip stats, and the weekly target recompute log.
// Reads impressions (crawler and X-GBK-Test traffic is never stored there), ratings, plays and song metrics; the only
// table it writes is usage_feedback_runs (the weekly job). Self-impressions, scripted swipe bursts and the pre-fix iOS
// CI installs are dropped, as for ranking.
import type { DatabaseSync } from "node:sqlite";
import { BURST_MIN, BURST_GAP_MS, CI_IMPRESSIONS_STOPPED } from "../ranking/ranker.ts";
import { impressionValue, scoreSongs, topBottom, projectMetrics, projectInfo, cleanMetrics, recomputeTargets, METRIC_KEYS, USAGE, type SongMetrics } from "../../../shared/music-feedback.mjs";

export const USAGE_SCHEMA = "gbk.usage-feedback.v1";
export const WINDOW_DAYS = 60; // impressions are kept 60 days (EventStore.prune)
const DAY = 86_400_000;

interface ImpRow { actor: string; session: string; share_id: string; dwell_ms: number; listen_ratio: number; completed: number; replay: number; actions: string; position: number; client: string; created_at: number }
interface SongRow { id: string; slug: string; title: string; owner: string; project_json: string; hook_start_ms: number | null; play_count: number; rejected_at: number | null; published_at: number | null; created_at: number }
export interface SongUsage { impressions: number; plays: number; listen_through: number | null; skip_under_2s: number | null; skip_under_10s: number | null; completed: number; replays: number; likes: number; shares: number; listener_rating_avg: number | null; listener_rating_count: number }

const r3 = (x: number) => Math.round(x * 1000) / 1000;
const acts = (s: string): string[] => { try { const v = JSON.parse(s); return Array.isArray(v) ? v.map(String) : []; } catch { return []; } };

/** Drop scripted swipe bursts and the pre-fix iOS CI installs (same rules as ranking's trainable(), all feeds kept). */
export function cleanImpressions<T extends Pick<ImpRow, "actor" | "session" | "client" | "created_at">>(rows: T[]): T[] {
  const per = new Map<string, number>(); for (const i of rows) per.set(i.actor, (per.get(i.actor) ?? 0) + 1);
  const by = new Map<string, T[]>();
  for (const i of rows) { if (i.client === "ios" && Number(i.created_at) < CI_IMPRESSIONS_STOPPED && per.get(i.actor) === 1) continue; const k = i.actor + "\u0001" + i.session; (by.get(k) ?? by.set(k, []).get(k)!).push(i); }
  const out: T[] = [];
  for (const g of by.values()) { const ts = g.map((i) => Number(i.created_at)); if (g.length >= BURST_MIN && Math.max(...ts) - Math.min(...ts) < g.length * BURST_GAP_MS) continue; out.push(...g); }
  return out;
}

export class UsageFeedbackStore {
  private cache: { at: number; key: string; data: ReturnType<UsageFeedbackStore["load"]> } | null = null;
  constructor(private db: DatabaseSync, private now: () => number = Date.now) {
    db.exec("CREATE TABLE IF NOT EXISTS usage_feedback_runs (week TEXT NOT NULL, artist TEXT NOT NULL, created_at INTEGER NOT NULL, report_json TEXT NOT NULL, PRIMARY KEY (week, artist))");
  }
  private hasImpressions() { return !!this.db.prepare("SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'impressions'").get(); }

  /** Everything the scores need, over the window (cached 60 s: the summary is read by bots before composing). */
  private load(siteOwner: string | null) {
    const since = this.now() - WINDOW_DAYS * DAY;
    const songs = this.db.prepare("SELECT id, slug, title, owner, project_json, hook_start_ms, play_count, rejected_at, published_at, created_at FROM shares WHERE public = 1 OR rejected_at IS NOT NULL").all() as unknown as SongRow[];
    const imps = this.hasImpressions() ? cleanImpressions(this.db.prepare("SELECT i.actor, i.session, i.share_id, i.dwell_ms, i.listen_ratio, i.completed, i.replay, i.actions, i.position, i.client, i.created_at FROM impressions i JOIN shares s ON s.id = i.share_id WHERE i.created_at >= ? AND i.actor <> s.owner").all(since) as unknown as ImpRow[]) : [];
    const ratings = this.db.prepare("SELECT r.share_id, r.user_id, r.stars FROM ratings r JOIN shares s ON s.id = r.share_id WHERE r.user_id <> s.owner").all() as { share_id: string; user_id: string; stars: number }[];
    const byShare = new Map<string, ImpRow[]>(); for (const i of imps) (byShare.get(i.share_id) ?? byShare.set(i.share_id, []).get(i.share_id)!).push(i);
    const rBy = new Map<string, number[]>(); const owner = new Map<string, number>();
    for (const r of ratings) { if (siteOwner && r.user_id === siteOwner) owner.set(r.share_id, Number(r.stars)); else (rBy.get(r.share_id) ?? rBy.set(r.share_id, []).get(r.share_id)!).push(Number(r.stars)); }
    const scored = scoreSongs(songs.map((s) => ({ id: s.id, artist: s.owner, values: (byShare.get(s.id) ?? []).map((i) => impressionValue({ ...i, actions: acts(i.actions) })).filter((v): v is number => v !== null), ratings: rBy.get(s.id) ?? [], ownerStars: owner.get(s.id) ?? null, rejected: s.rejected_at !== null })));
    return { songs, byShare, rBy, scored: new Map(scored.map((x) => [x.id, x])), imps };
  }
  private data(siteOwner: string | null) {
    const key = String(siteOwner);
    if (!this.cache || this.cache.key !== key || this.now() - this.cache.at > 60_000) this.cache = { at: this.now(), key, data: this.load(siteOwner) };
    return this.cache.data;
  }
  invalidate() { this.cache = null; }

  usageOf(rows: ImpRow[], ratings: number[], plays: number): SongUsage {
    const seen = rows.filter((i) => i.dwell_ms > 0 && i.position >= 0), n = seen.length;
    const a = rows.map((i) => acts(i.actions));
    return { impressions: n, plays, listen_through: n ? r3(seen.reduce((s, i) => s + Math.min(1, Math.max(0, i.listen_ratio)), 0) / n) : null,
      skip_under_2s: n ? r3(seen.filter((i) => i.dwell_ms < 2000).length / n) : null, skip_under_10s: n ? r3(seen.filter((i) => i.dwell_ms < 10000).length / n) : null,
      completed: seen.filter((i) => i.completed).length, replays: rows.filter((i) => i.replay).length, likes: a.filter((x) => x.includes("like")).length, shares: a.filter((x) => x.includes("share")).length,
      listener_rating_avg: ratings.length ? Math.round((ratings.reduce((s, x) => s + x, 0) / ratings.length) * 10) / 10 : null, listener_rating_count: ratings.length };
  }

  /** Every metric key (null when unknown): the artist's gate report first, then what the server measures from the project. */
  metricsOf(s: SongRow, stored: { metrics: SongMetrics; source: string } | null) {
    let proj: unknown = null; try { proj = JSON.parse(s.project_json); } catch { proj = null; }
    const merged: Record<string, number> = { ...cleanMetrics(projectMetrics(proj)), ...(s.hook_start_ms !== null ? { hookSec: Math.round(s.hook_start_ms / 100) / 10 } : {}), ...(stored?.metrics ?? {}) } as Record<string, number>;
    return { metrics: Object.fromEntries(METRIC_KEYS.map((k) => [k, typeof merged[k] === "number" ? merged[k] : null])), key: projectInfo(proj).key, metrics_source: stored?.source ?? "server" };
  }

  /** The per-artist summary served by GET /api/artists/:handle/feedback. */
  summary(artist: { user_id: string; handle: string }, siteOwner: string | null, metricsOf: (shareId: string) => { metrics: SongMetrics; source: string } | null, n = 5) {
    const d = this.data(siteOwner);
    const mine = d.songs.filter((s) => s.owner === artist.user_id);
    const item = (s: SongRow) => { const sc = d.scored.get(s.id)!; return { slug: s.slug, title: s.title, published_at: s.published_at ?? s.created_at, score: sc.score, usage_score: sc.usage_score, evidence: sc.evidence, owner_stars: sc.owner_stars, rejected: sc.rejected,
      usage: this.usageOf(d.byShare.get(s.id) ?? [], d.rBy.get(s.id) ?? [], Number(s.play_count) || 0), ...this.metricsOf(s, metricsOf(s.id)) }; };
    const scoredMine = mine.map((s) => ({ ...d.scored.get(s.id)!, row: s }));
    const tb = topBottom(scoredMine, n);
    const all = mine.flatMap((s) => d.byShare.get(s.id) ?? []);
    const sc0 = scoredMine[0];
    return {
      schema: USAGE_SCHEMA, artist: { handle: artist.handle }, generated_at: this.now(), window_days: WINDOW_DAYS,
      scoring: { formula: "docs/social-api.md#usage-feedback", artist_prior: sc0 ? sc0.prior : null, constants: USAGE },
      totals: { songs: mine.length, ...this.usageOf(all, mine.flatMap((s) => d.rBy.get(s.id) ?? []), mine.reduce((a, s) => a + (Number(s.play_count) || 0), 0)), insufficient_evidence: tb.insufficient },
      top: tb.top.map((x) => item(x.row)), bottom: tb.bottom.map((x) => item(x.row)), rejected: tb.rejected.map((x) => item(x.row)),
    };
  }

  /** How many feed impressions end in under 2 s / 10 s (all songs, and AI-artist songs only), over the last days. */
  introStats(days = 30) {
    const since = this.now() - days * DAY;
    const artistIds = new Set((this.db.prepare("SELECT user_id FROM profiles WHERE badge = 'AI artist'").all() as { user_id: string }[]).map((r) => r.user_id));
    const owners = new Map((this.db.prepare("SELECT id, owner FROM shares").all() as { id: string; owner: string }[]).map((r) => [r.id, r.owner]));
    const rows = this.data(null).imps.filter((i) => i.created_at >= since && i.dwell_ms > 0 && i.position >= 0);
    const stat = (xs: ImpRow[]) => ({ impressions: xs.length, under_2s: xs.length ? r3(xs.filter((i) => i.dwell_ms < 2000).length / xs.length) : null, under_10s: xs.length ? r3(xs.filter((i) => i.dwell_ms < 10000).length / xs.length) : null,
      over_30s: xs.length ? r3(xs.filter((i) => i.dwell_ms >= 30000).length / xs.length) : null, median_dwell_ms: xs.length ? [...xs.map((i) => i.dwell_ms)].sort((a, b) => a - b)[Math.floor(xs.length / 2)] : null });
    return { days, all: stat(rows), ai_artists: stat(rows.filter((i) => artistIds.has(owners.get(i.share_id) ?? ""))), web: stat(rows.filter((i) => i.client !== "ios")), ios: stat(rows.filter((i) => i.client === "ios")) };
  }

  /** Weekly job: per AI artist, the summary's top/bottom/rejected and the proposed target changes (never applied here). */
  weeklyRun(targets: Record<string, unknown>, siteOwner: string | null, metricsOf: (shareId: string) => { metrics: SongMetrics; source: string } | null, force = false) {
    const week = isoWeek(this.now());
    if (!force && this.db.prepare("SELECT 1 FROM usage_feedback_runs WHERE week = ?").get(week)) return { week, ran: false, artists: 0 };
    this.invalidate();
    const artists = this.db.prepare("SELECT user_id, handle FROM profiles WHERE badge = 'AI artist' ORDER BY handle").all() as { user_id: string; handle: string }[];
    const put = this.db.prepare("INSERT OR REPLACE INTO usage_feedback_runs (week, artist, created_at, report_json) VALUES (?,?,?,?)");
    for (const a of artists) {
      const s = this.summary(a, siteOwner, metricsOf);
      const res = recomputeTargets(targets, a.handle, s);
      put.run(week, a.handle, this.now(), JSON.stringify({ totals: s.totals, top: s.top.map((x) => [x.slug, x.score]), bottom: s.bottom.map((x) => [x.slug, x.score]), rejected: s.rejected.map((x) => x.slug), changes: res.changes, skipped: res.skipped }));
    }
    put.run(week, "*", this.now(), JSON.stringify({ intro: this.introStats(30) }));
    return { week, ran: true, artists: artists.length };
  }
  runs(week?: string) {
    const w = week ?? (this.db.prepare("SELECT MAX(week) AS w FROM usage_feedback_runs").get() as { w: string | null }).w;
    if (!w) return { week: null, rows: [] };
    return { week: w, rows: (this.db.prepare("SELECT artist, created_at, report_json FROM usage_feedback_runs WHERE week = ? ORDER BY artist").all(w) as { artist: string; created_at: number; report_json: string }[]).map((r) => ({ artist: r.artist, created_at: r.created_at, ...JSON.parse(r.report_json) })) };
  }
}

/** ISO-8601 week key, e.g. 2026-W51 (UTC). */
export function isoWeek(t: number) {
  const d = new Date(t); const day = (d.getUTCDay() + 6) % 7; d.setUTCDate(d.getUTCDate() - day + 3);
  const y = d.getUTCFullYear(), jan4 = new Date(Date.UTC(y, 0, 4)); const w = 1 + Math.round(((d.getTime() - jan4.getTime()) / DAY - 3 + ((jan4.getUTCDay() + 6) % 7)) / 7);
  return y + "-W" + String(w).padStart(2, "0");
}
