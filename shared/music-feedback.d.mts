export type MetricKey = "pctNoteTimeAtOrAboveC5" | "medianPitch" | "motif3Recurrence" | "literalShare" | "variedShare" | "unrelatedShare" | "densityContrast" | "activeTrackRange" | "velocityContrast" | "lufs" | "truePeakDb" | "lowBandShare" | "centroidHz" | "durationSec" | "emptyTracks" | "gateScore";
export type SongMetrics = Partial<Record<MetricKey, number>>;
export interface FeedbackItem { slug?: string | null; title?: string | null; stars?: number; metrics?: SongMetrics }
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
export function metricDistance(a: SongMetrics, b: SongMetrics | undefined, minShared?: number): { distance: number; shared: number } | null;
export function rejectionPenalty(draft: SongMetrics | { checks: unknown[]; score?: number }, feedback: FeedbackSummary | FeedbackItem[], opts?: PenaltyOpts): Penalty;
export function adjustGateScore<T extends { checks: unknown[]; score: number }>(report: T, feedback: FeedbackSummary | FeedbackItem[], opts?: PenaltyOpts): T & { feedback: Penalty & { baseScore: number } };
export function recalibrateTargets(config: Record<string, any>, artist: string, rated: FeedbackItem[] | FeedbackSummary, opts?: { minSamples?: number; maxStep?: number; badMaxStars?: number; goodMinStars?: number }): { artist: string; changes: RecalChange[]; skipped: { path: string; why: string }[]; config: Record<string, any> };
