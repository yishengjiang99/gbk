export type MetricKey = "pctNoteTimeAtOrAboveC5" | "medianPitch" | "motif3Recurrence" | "literalShare" | "variedShare" | "unrelatedShare" | "densityContrast" | "activeTrackRange" | "velocityContrast" | "lufs" | "truePeakDb" | "lowBandShare" | "centroidHz" | "durationSec" | "emptyTracks" | "gateScore" | "bpm" | "introSec" | "hookSec" | "fullTextureSec";
export type SongMetrics = Partial<Record<MetricKey, number>>;
/** Metric vector as the server sends it: unknown metrics are null. */
export type LooseMetrics = Partial<Record<MetricKey, number | null>>;
export interface FeedbackItem { slug?: string | null; title?: string | null; stars?: number; metrics?: LooseMetrics }
export interface FeedbackSummary { rejected?: { items: FeedbackItem[] }; rated?: { items: FeedbackItem[] } }
export interface Nearest { slug: string | null; title: string | null; distance: number; shared: number }
export interface Penalty { penalty: number; similarity: number; nearest: Nearest | null }
export interface PenaltyOpts { radius?: number; maxPenalty?: number; minShared?: number }
export interface RecalChange { path: string; metric: MetricKey; from: number; to: number; badMean: number; goodMean: number; nBad: number; nGood: number }
export const METRIC_KEYS: readonly MetricKey[];
export const METRIC_SCALES: Partial<Record<MetricKey, number>>;
export const RECAL_RULES: readonly { path: string[]; metric: MetricKey; kind: "min" | "max"; digits: number }[];
export function cleanMetrics(m: unknown): SongMetrics;
export function flattenGateReport(report: unknown): SongMetrics;
export function projectMetrics(project: unknown): SongMetrics;
export function metricDistance(a: LooseMetrics, b: LooseMetrics | undefined, minShared?: number): { distance: number; shared: number } | null;
export function rejectionPenalty(draft: SongMetrics | { checks: unknown[]; score?: number }, feedback: FeedbackSummary | FeedbackItem[], opts?: PenaltyOpts): Penalty;
export function adjustGateScore<T extends { checks: unknown[]; score: number }>(report: T, feedback: FeedbackSummary | FeedbackItem[], opts?: PenaltyOpts): T & { feedback: Penalty & { baseScore: number } };
export function recalibrateTargets(config: Record<string, any>, artist: string, rated: FeedbackItem[] | FeedbackSummary, opts?: { minSamples?: number; maxStep?: number; badMaxStars?: number; goodMinStars?: number }): { artist: string; changes: RecalChange[]; skipped: { path: string; why: string }[]; config: Record<string, any> };
export function tickToSec(tick: number, ppq: number, tempos: unknown): number;
export function introStats(song: unknown, leadIndex?: number): { fullTextureSec?: number; leadEntrySec?: number; introSec?: number; bpm?: number };
export function projectInfo(project: unknown): { key: string | null };
export const USAGE: { kSong: number; kArtist: number; ratingWeight: number; ownerWeight: number; minSamples: number; globalPrior: number };
export interface UsageImpression { dwell_ms: number; listen_ratio?: number; completed?: boolean | number; replay?: boolean | number; actions?: string[] }
export function impressionValue(i: UsageImpression): number | null;
export interface UsageSongInput { id: string; artist: string; values: number[]; ratings: number[]; ownerStars: number | null; rejected: boolean }
export interface ScoredSong { id: string; score: number; usage_score: number; prior: number; evidence: number; owner_stars: number | null; rejected: boolean; eligible: boolean }
export function scoreSongs(songs: UsageSongInput[], opts?: Partial<typeof USAGE>): ScoredSong[];
export function topBottom<T extends ScoredSong>(scored: T[], n?: number): { top: T[]; bottom: T[]; rejected: T[]; insufficient: number };
export interface UsageFeedbackLike { top?: FeedbackItem[]; bottom?: FeedbackItem[]; rejected?: FeedbackItem[] | { items: FeedbackItem[] } }
export interface UsageTerm { term: number; nearestTop: Nearest | null; nearestBottom: Nearest | null; nearestRejected: Nearest | null }
export function usageTerm(draft: LooseMetrics | { checks: unknown[]; score?: number }, feedback: UsageFeedbackLike, opts?: { radius?: number; good?: number; bad?: number; rejected?: number; minShared?: number }): UsageTerm;
export function adjustForFeedback<T extends { checks: unknown[]; score: number }>(report: T, feedback: UsageFeedbackLike, opts?: { radius?: number; good?: number; bad?: number; rejected?: number }): T & { feedback: UsageTerm & { baseScore: number } };
export interface RecomputeChange extends RecalChange { reason: string; badMean: number }
export function recomputeTargets(config: Record<string, any>, artist: string, feedback: UsageFeedbackLike, opts?: { minSamples?: number; maxStep?: number }): { artist: string; changes: (Omit<RecalChange, "badMean"> & { reason: string; badMean: number | null })[]; skipped: { path: string; why: string }[]; config: Record<string, any> };
