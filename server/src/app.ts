// Fastify app factory (used by index.ts and the tests).
import Fastify, { type FastifyInstance } from "fastify";
import { join } from "node:path";
import { mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import type { Config } from "./config.ts";
import { SessionStore } from "./security/authentication.ts";
import { RateLimiter } from "./security/rate-limit.ts";
import { ToolCatalog } from "./agent/tool-catalog.ts";
import { AccountLimits, UsageLedger } from "./agent/limits.ts";
import { AccountStore } from "./persistence/accounts.ts";
import { signinRoutes } from "./routes/signin.ts";
import { AgentRuntime } from "./agent/runtime.ts";
import { RunTraceStore } from "./agent/trace.ts";
import { createModelClient, type ModelClient } from "./agent/model-client.ts";
import { ConversationStore } from "./persistence/conversations.ts";
import { ShareStore } from "./persistence/shares.ts";
import { AgentHub } from "./bridge/websocket.ts";
import { healthRoutes } from "./routes/health.ts";
import { pricingRoutes, WaitlistStore } from "./routes/pricing.ts";
import { pageRoutes, openaiChallengeRoute } from "./routes/pages.ts";
import { seoRoutes } from "./routes/seo.ts";
import { reviewerRoutes } from "./routes/reviewer.ts";
import { configRoutes } from "./routes/config.ts";
import { agentRoutes } from "./routes/agent.ts";
import { shareRoutes } from "./routes/shares.ts";
import { clientErrorRoutes } from "./routes/client-errors.ts";
import { ClientErrorStore } from "./persistence/client-errors.ts";
import { StripePro } from "./billing/stripe-pro.ts";
import { UsageStore } from "./persistence/usage.ts";
import { FunnelStore } from "./persistence/funnel.ts";
import { BillingLog, BillingRecorder } from "./persistence/billing.ts";
import { funnelRoutes } from "./routes/funnel.ts";
import { billingRoutes } from "./routes/billing.ts";
import { paywallRoutes } from "./routes/paywall.ts";
import { adminReadRoutes } from "./routes/admin-read.ts";
import { AdsConversions, adsConfig } from "./ads/conversions.ts";
import { galleryRoutes } from "./routes/gallery.ts";
import { McpStore } from "./mcp/store.ts";
import { CompositionService } from "./mcp/service.ts";
import { RenderService, resolveSoundFontPath } from "./mcp/browser-render.ts";
import { ServerRenderPool } from "./mcp/server-render.ts";
import { mcpRoutes } from "./mcp/routes.ts";
import { SocialStore } from "./persistence/social.ts";
import { NativeStore } from "./persistence/native.ts";
import { createNotifier } from "./push/notifier.ts";
import type { ApnsSender } from "./push/apns.ts";
import { nativeRoutes } from "./routes/native.ts";
import { IapStore } from "./persistence/iap.ts";
import { iapRoutes } from "./routes/iap.ts";
import { appleRoot } from "./iap/apple-jws.ts";
import { currentSession } from "./routes/agent.ts";
import { authExtraRoutes } from "./routes/auth-extra.ts";
import { socialRoutes } from "./routes/social.ts";
import { eventRoutes } from "./routes/events.ts";
import { EventStore } from "./persistence/events.ts";
import { Ranker, trainInWorker } from "./ranking/ranker.ts";
import { isGuest, resolveGuestCapability } from "./mcp/guest.ts";
import type { McpMetrics } from "./mcp/server.ts";
import { JamRooms } from "./jam/rooms.ts";
import { JamSignaling } from "./jam/signaling.ts";
import { jamRoutes } from "./routes/jam.ts";
import { withTraffic, classifyTraffic, isExcludedRequest } from "./security/traffic.ts";

export const VERSION = process.env.GBK_COMPOSER_VERSION ?? "dev";

export interface AppDeps { iapRoots?: import("node:crypto").X509Certificate[]; model?: ModelClient; persist?: boolean; logger?: boolean | object; fetch?: typeof fetch; now?: () => number; apns?: ApnsSender }
export interface McpHandle { store: McpStore; service: CompositionService; renders: RenderService; metrics: McpMetrics; close: () => Promise<void> }
export async function buildApp(cfg: Config, deps: AppDeps = {}): Promise<{ app: FastifyInstance; hub: AgentHub; sessions: SessionStore; ledger: UsageLedger; limits: AccountLimits; shares: ShareStore; mcp: McpHandle; accounts: AccountStore; clientErrors: ClientErrorStore; usage: UsageStore }> {
  const app = Fastify({ logger: deps.logger ?? { level: process.env.LOG_LEVEL ?? "info", redact: ["req.headers.cookie", "req.headers.authorization", "req.headers[\"x-gbk-project-token\"]", "req.headers[\"x-gbk-csrf\"]"] }, bodyLimit: 64 * 1024, trustProxy: "127.0.0.1", disableRequestLogging: false });
  const sessions = new SessionStore(cfg, deps.now, deps.persist !== false ? join(cfg.dataDir, "sessions.sqlite") : ":memory:");
  const catalog = new ToolCatalog();
  const persistEarly = deps.persist !== false;
  const accounts = new AccountStore(persistEarly ? join(cfg.dataDir, "accounts.sqlite") : ":memory:", deps.now);
  const limits = new AccountLimits(cfg, accounts, deps.now);
  const ledger = new UsageLedger(cfg, deps.now, accounts, limits);
  const model = deps.model ?? createModelClient(cfg.llm.apiStyle, { baseUrl: cfg.llm.baseUrl, apiKey: cfg.llm.apiKey, timeoutMs: cfg.llm.requestTimeoutMs, maxRetries: cfg.llm.maxRetries, stream: cfg.llm.stream, log: (o) => app.log.warn(o) });
  const runtime = new AgentRuntime(cfg, model, catalog, ledger);
  // #163 #11: persisted per-run traces (JSONL per day) for evals / failure analysis.
  const traceStore = new RunTraceStore(persistEarly ? cfg.dataDir : null);
  runtime.onTrace = (t) => traceStore.write(t);
  const persist = deps.persist !== false;
  const convs = new ConversationStore(persist ? cfg.dataDir : null);
  const shares = new ShareStore(persist ? join(cfg.dataDir, "shares.sqlite") : ":memory:");
  const hub = new AgentHub(cfg, sessions, runtime, catalog, convs, new RateLimiter(cfg.security.messagesPerMinute), new RateLimiter(cfg.security.ipRequestsPerMinute), (o) => app.log.info(o));
  const ipLimiter = new RateLimiter(cfg.security.ipRequestsPerMinute);
  // Telemetry audit: crawler UAs and X-GBK-Test traffic stay out of aggregate analytics. Callback-style so the
  // rest of the request (hooks + handler) runs inside the AsyncLocalStorage scope.
  app.addHook("onRequest", (req, _reply, done) => withTraffic(classifyTraffic(req.headers, req.url), done));
  app.addHook("onRequest", async (req, reply) => {
    if (req.url.startsWith("/api/health")) return;
    // MCP + OAuth discovery are exempt from the per-IP limiter: hosted MCP clients share egress IPs and
    // poll render status legitimately; abuse is bounded per authenticated user (render quotas, job caps).
    if (req.url.startsWith("/mcp") || req.url.startsWith("/.well-known/") || req.url.startsWith("/oauth/") || req.url.startsWith("/api/mcp/")) return;
    if (!ipLimiter.take(req.ip)) return reply.code(429).header("retry-after", String(ipLimiter.retryAfterSec(req.ip))).send({ code: "RATE_LIMITED", message: "too many requests" });
  });
  app.addHook("onSend", async (_req, reply, payload) => { reply.header("x-content-type-options", "nosniff"); if (!reply.getHeader("cache-control")) reply.header("cache-control", "no-store"); return payload; });
  healthRoutes(app, cfg, () => ({ connections: hub.registry.size, activeRuns: hub.activeRuns }), VERSION);
  configRoutes(app, cfg);
  const funnel = new FunnelStore(persist ? join(cfg.dataDir, "analytics.sqlite") : ":memory:");
  pageRoutes(app, cfg, funnel);
  const proWaitlist = new WaitlistStore(persist ? join(cfg.dataDir, "pro-waitlist.sqlite") : ":memory:");
  pricingRoutes(app, cfg, sessions, accounts, proWaitlist, undefined, (u) => limits.recheck(u));
  funnelRoutes(app, cfg, sessions, funnel);
  galleryRoutes(app, cfg, funnel);
  openaiChallengeRoute(app, cfg.openaiAppsChallenge);
  agentRoutes(app, cfg, sessions, new RateLimiter(cfg.security.loginPerMinute), accounts, limits, ledger);
  reviewerRoutes(app, cfg, sessions, accounts);
  signinRoutes(app, cfg, sessions, accounts, new RateLimiter(cfg.security.loginPerMinute), deps.fetch);
  const clientErrors = new ClientErrorStore(persistEarly ? join(cfg.dataDir, "accounts.sqlite") : ":memory:");
  clientErrorRoutes(app, cfg, sessions, clientErrors);
  // Remote MCP (ChatGPT/Codex): durable compositions, OAuth, Studio-tab rendering, signed artifacts.
  const mcpStore = new McpStore(persist ? join(cfg.dataDir, "mcp.sqlite") : ":memory:", persist ? cfg.dataDir : mkdtempSync(join(tmpdir(), "gbk-mcp-")));
  // Private Studio links for account-free MCP projects carry the read capability (sent as x-gbk-project-token).
  shareRoutes(app, cfg, sessions, shares, new RateLimiter(cfg.security.sharesPerMinute), model, (token, projectId, owner) => {
    try { const g = resolveGuestCapability(cfg, mcpStore, token); return g.compositionId === projectId && g.user === owner; } catch { return false; }
  }, (id) => {
    social.markPublished(id);
    social.fillHook(id);
    const r = shares.byId(id); const parent = r?.parent_id ? shares.byId(r.parent_id) : null;
    if (r && parent && parent.owner !== r.owner && !isGuest(r.owner)) notify(parent.owner, { kind: "fork", title: `${social.ensureProfile(r.owner, accounts.get(r.owner)?.name ?? r.owner).display_name} remixed ${parent.title}`, body: r.title, link: `${cfg.publicOrigin}/s/${r.slug}` });
  });
  const social = new SocialStore(shares.database, deps.now);
  seoRoutes(app, cfg, shares.database, { proOf: (u) => limits.pro(u) });
  const native = new NativeStore(persist ? join(cfg.dataDir, "native.sqlite") : ":memory:", deps.now);
  const notify = createNotifier(cfg, native, (o) => app.log.info(o), deps.apns);
  const events = new EventStore(shares.database, deps.now);
  const ranker = new Ranker(shares.database, deps.now);
  const iap = new IapStore(shares.database, deps.now);
  const stripePro = new StripePro(shares.database, accounts, { origin: cfg.stripe.entitlementOrigin, token: cfg.stripe.entitlementToken, fetch: deps.fetch, now: deps.now, log: (o) => app.log.warn(o) });
  limits.proSource = (u) => (iap.pro(u).pro ? "apple" : stripePro.pro(u) ? "stripe" : null);
  limits.pro = (u) => limits.proSource(u) !== null;
  limits.refresh = (u) => stripePro.ensure(u);
  limits.recheck = (u) => stripePro.recheck(u);
  const usage = new UsageStore(shares.database, deps.now);
  // Billing funnel telemetry (#118): aggregates in the funnel DB, per-account log in the shares DB.
  const billingLog = new BillingLog(shares.database, deps.now);
  const billing = new BillingRecorder(funnel, billingLog, deps.now);
  accounts.onCreated = (a) => billing.record("signup", { account: a.id, detail: `provider=${a.provider}` });
  const billComposition = (u: string, surface: string, platform: string) => {
    billing.record("composition_created", { account: u, surface, platform });
    if (usage.usage(u).compositions === 1) billing.record("first_composition", { account: u, surface, platform });
  };
  runtime.onUsage = (u, c) => { usage.bump(u, c); if (c === "compositions") billComposition(u, "studio", "web"); };
  app.addHook("onResponse", async (req, reply) => { if (req.method === "POST" && req.routeOptions.url === "/api/shares" && reply.statusCode < 300) { const s = currentSession(req, sessions); if (s) { usage.bump(s.user, "shares"); if (!isExcludedRequest(req.headers, req.url)) billing.record("share_published", { account: s.user, surface: "studio", platform: "web" }); } } });
  iapRoutes(app, cfg, { sessions, iap, roots: deps.iapRoots ?? [appleRoot()], now: deps.now, billing });
  const aiLimit = (u: string) => ledger.snapshot(u).dayTokens >= limits.for(u).dailyTokens;
  const renderLimit = (u: string) => mcpStore.countJobsSince(u, 86_400_000) >= limits.for(u).dailyRenders;
  const socialApi = socialRoutes(app, cfg, sessions, shares, accounts, social, notify, ranker, iap, limits, { usage, billing, aiLimit, renderLimit });
  // Paywall plan (2026-11-16): export is Pro only; the same unified Pro predicate /api/me uses (Apple OR Stripe OR admin).
  paywallRoutes(app, cfg, sessions, { pro: (u) => !!limits.for(u).pro || !!iap.pro(u).pro, refresh: (u) => limits.refresh(u), aiLimit, renderLimit });
  eventRoutes(app, cfg, sessions, shares, events, cfg.adminUsers, billing);
  // #130: server-side X/Reddit conversions, off unless the pixel ids + API credentials are in env (same env as /pricing pixels).
  const ads = new AdsConversions(adsConfig(process.env), { fetch: deps.fetch, log: (o) => app.log.warn(o) });
  app.log.info({ evt: "ads_capi", ...ads.status() });
  billingRoutes(app, cfg, sessions, { funnel, billing, log: billingLog, ads });
  adminReadRoutes(app, cfg, sessions, { events, funnel, billingLog, clientErrors, social });
  // P3: suggested prompt for opt-in prompt sharing = the owner's first AI Composer prompt (owner edits before sharing).
  app.get("/api/songs/:slug/prompt-suggestion", async (req, reply) => {
    const s = currentSession(req, sessions); const row = shares.bySlug((req.params as { slug: string }).slug);
    if (!s || !row || row.owner !== s.user || row.rejected_at) return reply.code(404).send({ code: "NOT_FOUND", message: "no such song of yours" });
    const c = convs.get(s.user); const first = c.messages.find((m) => m.role === "user");
    const text = typeof first?.content === "string" ? first.content : Array.isArray(first?.content) ? (first!.content as { text?: string }[]).map((x) => x.text ?? "").join(" ") : "";
    return { prompt: text.trim().slice(0, 4000) || null, sameProject: !!row.project_id && c.projectId === row.project_id };
  });
  // Live Jam: rooms in SQLite, signaling on its own WebSocketServer (independent of the agent bridge and LLM config).
  const jamRooms = new JamRooms(persist ? join(cfg.dataDir, "jam.sqlite") : ":memory:", cfg.jam, deps.now);
  const jamSignaling = new JamSignaling(cfg, jamRooms, (o) => app.log.info(o), deps.now);
  jamRoutes(app, cfg, { sessions, accounts, rooms: jamRooms, signaling: jamSignaling, now: deps.now });
  // Unknown /api routes: Fastify's {message,error,statusCode} plus our `code` so clients can rely on one shape.
  app.all("/api/*", async (req, reply) => reply.code(404).send({ code: "NOT_FOUND", message: `Route ${req.method}:${req.url.split("?")[0]} not found`, error: "Not Found", statusCode: 404 }));
  const nativeApi = nativeRoutes(app, cfg, { sessions, accounts, native, shares, social, iap, usage, me: socialApi.me, fetch: deps.fetch });
  authExtraRoutes(app, cfg, { sessions, accounts, pair: nativeApi.pair, fetch: deps.fetch });
  // Nightly (03:30 server time) retrain of the ranking model in a worker thread; one run per day (lastTrain guard).
  // Every tick also re-reads the promoted model, so a manual train run is served within 10 minutes without a restart.
  let lastTrain = ""; let training = false;
  const trainTimer = setInterval(() => { const d = new Date(); const day = d.toISOString().slice(0, 10);
    if (!training) { const was = ranker.version; try { ranker.reload(); } catch { /* best effort */ } if (ranker.version !== was) app.log.info({ evt: "rank_model_reloaded", version: ranker.version, previous: was }); }
    if (d.getHours() !== 3 || d.getMinutes() < 30 || d.getMinutes() >= 40 || lastTrain === day || training) return; lastTrain = day; training = true;
    try { events.prune(); } catch { /* best effort */ }
    trainInWorker(ranker, shares.database.location()).then((r) => { if (r && "skipped" in r) app.log.info({ evt: "rank_train_skipped", reason: r.skipped, impressions: r.impressions, n: r.n, holdout: r.holdout, min: r.min, labels: r.labels }); else if (r) app.log.info({ evt: "rank_train", version: r.version, n: r.n, holdout: r.holdout, labels: r.labels, auc: r.auc, auc_heur: r.auc_heur, auc_prev: r.auc_prev, win: r.win, lift: r.lift, lift_ci: r.lift_ci, l2: r.l2, cv: r.cv, folds: r.folds, prev: r.prev, promoted: r.promoted, demoted: r.demoted, previous: r.previous, serving: ranker.version, ms: r.ms }); })
      .catch((e) => app.log.warn({ evt: "rank_train_error", message: (e as Error).message })).finally(() => { training = false; }); }, 600_000); trainTimer.unref();
  const rescoreTimer = setInterval(() => { try { social.rescoreAll(); } catch { /* best effort */ } }, 600_000); rescoreTimer.unref();
  // Weekly usage feedback (docs/social-api.md "Usage feedback"): Mondays 04:00-05:00 server time (clear of the 03:30
  // retrain and the 03:30-03:40 UTC no-restart window), one run per ISO week; it only writes usage_feedback_runs rows.
  const usageTimer = setInterval(() => { const d = new Date(); if (d.getDay() !== 1 || d.getHours() !== 4) return;
    try { const r = socialApi.usageWeekly(); if (r.ran) app.log.info({ evt: "usage_feedback_run", ...r }); } catch (e) { app.log.warn({ evt: "usage_feedback_error", message: (e as Error).message }); } }, 600_000); usageTimer.unref();
  const mcpService = new CompositionService(cfg, mcpStore, shares, (o) => app.log.info(o));
  mcpService.proOf = (u) => limits.pro(u);
  // MCP renders run in the user's connected Studio tab or the in-chat player; with no tab (Codex, guests, headless
  // clients) they run on the server in worker threads (SERVER_RENDER=0 turns that off).
  const serverPool = new ServerRenderPool(cfg, () => resolveSoundFontPath(cfg), (o) => app.log.info(o));
  const mcpRenders = new RenderService(cfg, mcpStore, (u) => hub.registry.get(u), (o) => { const e = o as { evt?: string; executor?: string }; if (e.evt === "mcp_render_completed") { const ru = (o as { user?: string }).user; if (ru) usage.bump(ru, "renders");  if (e.executor === "server") funnel.bump("server_render_completed", "server"); else funnel.bump("browser_render_completed", e.executor === "widget" ? "widget" : "studio-tab"); } if (e.evt === "mcp_render_failed") funnel.bump("render_failed"); app.log.info(o); }, (u) => limits.for(u).dailyRenders, serverPool);
  mcpRenders.isPro = (u) => !isGuest(u) && limits.pro(u); mcpRenders.refreshPro = (u) => limits.refresh(u);
  // Migration from invite-code login: every access-code user and every existing song/composition owner becomes an
  // established account with the same id, so their songs, compositions and OAuth grants keep working unchanged.
  const legacy = new Set([...cfg.security.accessCodes.map((e) => { const i = e.indexOf(":"); return (i > 0 ? e.slice(0, i) : "user").replace(/[^\w.-]/g, "").slice(0, 40) || "user"; }), ...shares.owners(), ...mcpStore.owners()]);
  let migrated = 0; for (const u of legacy) if (!isGuest(u) && accounts.ensureLegacy(u)) migrated++;
  if (migrated) app.log.info({ evt: "accounts_migrated", count: migrated });
  await mcpRenders.start();
  if (process.env.NODE_ENV === "production") void serverPool.start(); // warm the workers + SoundFont at boot
  // Artifact expiry: bytes + rows past MCP_ARTIFACT_RETENTION_DAYS are deleted at startup and hourly.
  const prune = () => { try { const n = mcpStore.pruneArtifacts(cfg.mcp.artifactRetentionDays, cfg.mcp.tierProArtifactRetentionDays, (owner) => limits.pro(owner)); if (n) app.log.info({ evt: "mcp_artifacts_pruned", count: n }); } catch (e) { app.log.warn({ evt: "mcp_artifact_prune_failed", message: (e as Error).message }); } };
  // Guest MCP expiry: renders after MCP_GUEST_ARTIFACT_RETENTION_DAYS; unpublished projects untouched for
  // MCP_GUEST_PROJECT_TTL_DAYS. Startup + daily. Signed-in owners and public compositions are never touched.
  const pruneGuests = () => { try { const a = mcpStore.pruneGuestArtifacts(cfg.mcp.guestArtifactRetentionDays), c = mcpStore.pruneGuestCompositions(cfg.mcp.guestProjectTtlDays);
    app.log.info({ evt: "mcp_guest_pruned", artifacts: a.count, compositions: c.count, freedBytes: a.bytes + c.bytes, guestBytes: mcpStore.guestStorageBytes() }); } catch (e) { app.log.warn({ evt: "mcp_guest_prune_failed", message: (e as Error).message }); } };
  prune(); pruneGuests(); const pruneTimer = setInterval(prune, 3_600_000); pruneTimer.unref(); const guestTimer = setInterval(pruneGuests, 86_400_000); guestTimer.unref();
  const mcpMetrics: McpMetrics = { calls: 0, errors: 0, authFailures: 0, byTool: {} };
  const mcpHttp = mcpRoutes(app, cfg, sessions, { store: mcpStore, service: mcpService, renders: mcpRenders, metrics: mcpMetrics, funnel, usage: (u, c) => { usage.bump(u, c); if (c === "compositions") billComposition(u, "mcp", "server"); else billing.record("export", { account: u, surface: "mcp", platform: "server" }); }, log: (o) => app.log.info(o) });
  const mcp: McpHandle = { store: mcpStore, service: mcpService, renders: mcpRenders, metrics: mcpMetrics,
    close: async () => { clearInterval(pruneTimer); clearInterval(guestTimer); clearInterval(rescoreTimer); native.close(); await mcpHttp.close(); await mcpRenders.stop(); await serverPool.stop(); mcpStore.close(); accounts.close(); clientErrors.close(); funnel.close(); proWaitlist.close(); sessions.close(); } };
  app.addHook("onClose", async () => { await mcp.close(); });
  app.server.on("upgrade", (req, socket, head) => {
    const path = (req.url ?? "").split("?")[0];
    if (path === "/api/agent/ws") hub.handleUpgrade(req, socket, head);
    else if (path === "/api/jam/ws") jamSignaling.handleUpgrade(req, socket, head);
    else socket.destroy();
  });
  const sweepSessions = () => { try { sessions.sweep(); } catch (e) { app.log.warn({ evt: "session_sweep_failed", message: (e as Error).message }); } };
  sweepSessions(); const sweep = setInterval(sweepSessions, 3_600_000); sweep.unref?.();
  app.addHook("preClose", async () => { clearInterval(sweep); for (const c of hub.wss.clients) c.terminate(); jamSignaling.close(); jamRooms.close(); });
  return { app, hub, sessions, ledger, limits, shares, mcp, accounts, clientErrors, usage };
}
