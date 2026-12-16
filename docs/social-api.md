# gbk Social API (v1 contract)

Base URL: `https://compose.grepawk.com`. JSON in and out (`content-type: application/json`), UTF-8.
This is the contract the web app and the native iOS client both build against. Each endpoint is tagged with the
phase that ships it: **P1** schema, profiles/handles, publish, ratings, comments, Feed API/UI, reports;
**P2** feed ranking polish/filters UI; **P3** prompt sharing + Remix; **P4** DMs/inbox/blocks; **P5** notifications + APNs;
**iOS-1** native auth exchange. Endpoints not yet live return `404`.

## Conventions

- **Auth.** Either the web session cookie (`gbk_cs`, set by Google/GitHub OAuth at `/api/auth/:provider`) or
  `Authorization: Bearer <token>`. Bearer tokens are session tokens returned by the token-exchange endpoints below.
  - Cookie writes need same-origin `Origin` + `x-gbk-csrf` header (value from `GET /api/session`).
  - Bearer writes need neither (no ambient credentials). Never send both.
- **Errors.** `{ "code": "UPPER_SNAKE", "message": "human text" }` with HTTP 400/401/403/404/409/413/422/429.
  `401 UNAUTHENTICATED`, `403 FORBIDDEN|BLOCKED|DMS_OFF`, `404 NOT_FOUND`, `422 INVALID_*`, `429 RATE_LIMITED` (+ `retry-after` seconds).
- **Pagination.** Cursor based: response has `next_cursor` (opaque string, `null` at end). Pass `?cursor=<next_cursor>`; `limit` 1–50, default 20.
- **Time.** Epoch milliseconds (`created_at`, …), UTC.
- **IDs.** Songs are addressed by `slug`; users by `handle` (lowercase `a-z0-9_`, 3–20). Comments/messages by numeric-string `id`.
- **Cursor format.** `next_cursor` is an opaque base64url string; never parse or build it. Same filters must be resent with it.
- **Backward compatibility.** `GET /api/shares` (offset pagination, camelCase `ShareView`) stays unchanged; new social fields live only on the new endpoints.
- **Deep links.** `https://compose.grepawk.com/s/<slug>` (song), `/u/<handle>` (profile), `/t/<tag>` (tag), `/inbox/<handle>` (DM thread).
  `GET /.well-known/apple-app-site-association` (live; app id `83D36RPMUM.com.grepawk.moviefone` by default, override with `IOS_APP_IDS`, set it empty to disable) (also at `/apple-app-site-association`, JSON, no redirect) lists paths `/s/*`, `/u/*`, `/feed*`, `/t/*` for the app id, plus legacy `appID`/`paths` entries for older iOS. Smart App Banner (`apple-itunes-app`) is not emitted until a numeric App Store id exists.
- **Text.** All user text is plain text; clients must render it as text (no HTML/markdown).

### Objects

```jsonc
// User (public)
{ "handle": "yisheng", "display_name": "Yisheng", "avatar_url": null, "song_count": 12, "rating_avg": 4.3, "created_at": 0 }

// Song (feed item / detail)
{
  "slug": "minuet-in-g-a1b2c3", "title": "Minuet in G", "url": "https://compose.grepawk.com/s/minuet-in-g-a1b2c3",
  "author": User, "created_at": 0, "published_at": 0,
  "labels": ["classical"], "tags": ["fugue", "piano"],
  "rating_avg": 4.5, "rating_count": 8, "comment_count": 3, "play_count": 120, "fork_count": 1,
  "my_rating": 5,                       // null if not rated / guest (only visible to the rater)
  "media": { "mp3": "https://…/api/shares/<slug>/media/mp3", "wav": "https://…/media/wav", "midi": "https://…/media/midi" }, // null when absent
  "preview": {                          // piano-roll preview (server-built from the project, ≤ 2048 notes), may be null
    "tracks": ["#4fc3f7", "#ffb74d"],   // track colors by track index
    "trackNames": ["Violin", ""],       // OPTIONAL, by track index, "" when unnamed; absent on older previews -> show "Track N"
    "lo": 48, "hi": 84,                 // lowest / highest MIDI pitch in the whole song
    "end": 92160,                       // song length in ticks
    "notes": [[track, start, length, pitch]] // start/length in 0..1000 of the song; track indexes tracks/trackNames
  },
  "prompt_shared": false, "prompt_text": null,   // P3; text only when owner opted in
  "parent_slug": null, "is_mine": false,
  "hook_start_ms": 18400,           // Int64 ms, nullable; iOS treats null as 0
  "share_title": "\"Minuet in G\" by @yisheng",
  "share_text": "\"Minuet in G\" by @yisheng\nhttps://compose.grepawk.com/s/minuet-in-g-a1b2c3",
  "x_intent_url": "https://x.com/intent/tweet?text=..."
}

// Comment
{ "id": "17", "author": User, "body": "nice", "created_at": 0, "can_delete": false }
```

`hook_start_ms` is the start of the feed hook in milliseconds from 0: the start of the densest 8–12 s velocity-weighted note-on window, or the first return of a repeated section if one is clearly detected. It is computed at publish from the song's MIDI/score data (and backfilled for existing public songs). The field is `Int64` milliseconds and may be `null` when unknown (no notes, or not yet computed). iOS treats `null` as 0.

`share_title`, `share_text`, and `x_intent_url` are the canonical share wording so GBK iOS and the web app stay in sync: `share_title` is `"<title>" by @<handle>` (title falls back to `Untitled`; the by-clause is omitted when the author is missing). `share_text` is that line plus a newline and the `/s/<slug>` URL. `x_intent_url` is the X/Twitter intent with the same text; it uses a stored X handle only when one exists, otherwise the gbk handle. iOS should use `share_title` as the ShareLink subject and `share_text` as the message (or the line without the URL if the share item is already the song URL).

Labels (fixed set, max 3): `ambient lofi classical jazz rnb electronic cinematic game pop experimental wip`.
Tags: max 10, lowercase `a-z0-9-`, 2–24 chars.

## Auth & session (iOS-1 unless noted)

Every `/api/*` route accepts `Authorization: Bearer <access_token>` (live since P1: bearer = the web session token value; write routes skip Origin/CSRF for bearer).
Tokens are minted by the existing `/oauth` token machinery (same signing, same `user` id as web accounts).

| Method + path | Phase | Notes |
|---|---|---|
| `GET /api/session` | live | `{ user, csrf, me }` (web) |
| `POST /api/auth/apple` | live; client id = bundle `com.grepawk.moviefone` by default (`APPLE_BUNDLE_ID` overrides; empty disables → 503 `APPLE_UNAVAILABLE`) | `{ identityToken, nonce, displayName? }`. Verifies Apple JWT (JWKS, `aud` = bundle id, `sha256(nonce)` = claim). → `TokenPair` |
| `POST /api/auth/google/native` | live | `{ idToken }` (`aud` = iOS client id). → `TokenPair` |
| `GET /api/auth/apple/web?return=` | live (503 until `APPLE_SERVICES_ID`) | web Sign in with Apple (form_post to `POST /api/auth/apple/callback`, id_token verified, nonce bound to a state cookie) |
| `GET /api/auth/sms/config` | disabled | `410 { error: "sms_signin_disabled" }` |
| `POST /api/auth/sms/start` | disabled | `410 { error: "sms_signin_disabled" }` |
| `POST /api/auth/sms/verify` | disabled | `410 { error: "sms_signin_disabled" }` |
| `POST /api/auth/refresh` | live | `{ refresh_token }` → `TokenPair` (rotating, single use; the old access token is revoked too; re-using a spent refresh token revokes all of the user's refresh tokens → `401 INVALID_REFRESH`, sign in again) |
| `POST /api/auth/logout` | live | revokes the presented access + refresh tokens |
| `POST /api/auth/web-code` | live | bearer → `{ code, expires_in: 60 }` one-time code |
| `GET /api/auth/web-code/redeem?code=&return=/studio` | live | sets the cookie session in the WKWebView, 302 to `return` (same-origin path only). Single use, 60 s |
| `DELETE /api/me` | live | deletes account, songs, comments, ratings, messages, devices; → `{ ok: true }` (App Store 5.1.1(v)) |

SMS sign-in is disabled. `/api/session` always returns `sms: false`. Existing phone accounts are left in place; there is no phone option in the sign-in sheet.

`TokenPair` = `{ access_token, token_type: "Bearer", expires_in: 3600, refresh_token, me: Me }`.

### Guest accounts (iOS; live)

Reads need no auth: `GET /api/feed`, `/api/tags/top`, `/api/tags/:tag`, `/api/songs/:slug`, `/api/users/:handle`, `/api/shares/:slug/comments`, plus the `/s/<slug>`, `/u/<handle>` and `/t/<tag>` pages.
Reads with a guest or full bearer add viewer fields (`my_rating`, `is_mine`, `can_delete`).

`POST /api/auth/anonymous` (no auth): `{ deviceId, username }` → `{ token, refreshToken, user, ...TokenPair }`.
- `token` = `access_token`, `refreshToken` = `refresh_token`, `user` = `me`. Both naming styles are present. Refresh and logout work as for other tokens.
- `deviceId`: 16–128 chars of `[A-Za-z0-9-_]`, e.g. `identifierForVendor` or a Keychain UUID. The server stores only an HMAC of it.
- `username`: exactly two capitalized English words, letters only, no digits or spaces, 4–20 chars. Regex `^[A-Z][a-z]{1,11}[A-Z][a-z]{1,11}$`, e.g. `MellowFox`. Blocklisted words → `422`.
  - `display_name` = `MellowFox`, `handle` = `mellowfox` (lowercase). `me.provider` = `"guest"`, `me.is_guest` = `true`.
- **Idempotent per device:** a known `deviceId` returns its existing guest with fresh tokens. The `username` is then ignored, never 409.
- **Collision:** a new device whose handle is taken (by anyone) gets digits appended: `mellowfox2`, `mellowfox3`, … up to `mellowfox999`. `display_name` stays `MellowFox`; the final handle is in `user.handle`. Only if all 998 suffixes are taken → `409 HANDLE_TAKEN`; pick another combo and retry.
- **Errors:** invalid input → `422 { code: "INVALID_USERNAME" | "INVALID_DEVICE", message, error, statusCode }`.
- **Rate limit:** 5 new guests per IP per hour and 20 calls per IP per hour; idempotent repeats count toward the 20. Over the limit → `429` with `retry-after`.
- **Guest permissions:**
  - Allowed: play, rate, comment (comments 20/day), report, block.
  - Allowed: edit display name or handle via `PATCH /api/me/settings`, under the same two-word rule while still a guest. Set `dm_policy`. `DELETE /api/me`.
  - Allowed: publishing public songs (see **Guest publish** below).
  - Not allowed: sending DMs (`403 GUEST_LIMITED`), receiving DMs from others (guests behave as `dm_policy: "off"`), and push for DMs. Comment and rating push works after `POST /api/push/register`.
  - Sign in with Apple or Google to lift the limits.

### Guest publish (iOS; live)

Guests publish like anyone else: `POST /api/shares` with `public: true`, or `PATCH /api/shares/:slug { public: true }`, with the guest bearer (app) or the guest cookie session (web view).
- **Limits:** 10 public publishes per guest account (one per device) and 30 per IP, per rolling 24 h. Over → `429 { code: "GUEST_PUBLISH_LIMIT", message, error, statusCode }` with `retry-after` (seconds). Private saves and the normal share limits are unchanged. Signed-in accounts are not affected.
- Reports, admin hide/unpublish and blocks apply to guest songs and guest users exactly as to other accounts.

**Web-view guest session.** The studio web view has no cookie until the user signs in. In the app (`window.gbkNative` exists) the web Publish action does this, with no sign-in sheet and no `gbk:need-signin` event:
1. Without a session it first calls `POST /api/auth/guest/web` (below).
2. It saves the song privately, exactly like the studio autosave: it creates the share if none exists yet, otherwise it updates it. If the save fails, it shows a short error and stops; no message is posted.
3. After the save finishes, if `webkit.messageHandlers.publish` exists, it calls `postMessage({ projectId, slug, title, labels: [], tags: [] })` and stops; the app shows its native publish sheet. `projectId` is the studio project id; `slug` is the saved share (still private, `public: false`), to publish with `PATCH /api/shares/:slug { public: true }` and `PATCH /api/songs/:slug/meta`; `title` is the saved title.
4. Otherwise it opens the web publish sheet for that share.

**Composer runs across tab switches.** A composer run survives the web view being hidden or its socket dropping (tab switch, app background). When the page is visible again (`visibilitychange`, `pageshow`, `online`) it reconnects and re-attaches to the in-flight run by run id; the server replays outstanding tool calls. A detached run is held for `AGENT_RECONNECT_GRACE_MS` (default 300 s). A new page load (reload, `/studio?new=<n>`) cannot re-attach: the in-flight run ends at once with a short "page reloaded or closed" message; changes already applied stay saved.

`POST /api/auth/guest/web` (no body)
- Headers: `X-GBK-Device: <UUID v4>` (the per-install random id the app keeps in the Keychain; any case) and `X-GBK-Guest-Name: <two-word username>` (same rule as `username` above). Same-origin `Origin` required (`403 BAD_ORIGIN`).
- The web page reads both from `window.gbkNative.deviceId` and `window.gbkNative.guestName`, which the app injects. Send the **same device id string** as `deviceId` to `POST /api/auth/anonymous`: the server keys the guest on `HMAC-SHA256(SESSION_SECRET, "gbk-guest-device:" + id)`, so the app bearer and the web cookie are the same guest account. The raw id is never stored.
- `200 { me, created }`, plus `Set-Cookie` for the session and `gbk_csrf`. A known device returns its existing guest (the name is ignored). A collision appends digits, as above; read the final handle from `me.handle`. With a full (non-guest) session already present, it returns that `me` and changes nothing.
- Errors: `422 INVALID_DEVICE` (not a UUID v4), `422 INVALID_USERNAME`, `409 HANDLE_TAKEN` (all suffixes taken), `429 RATE_LIMITED` with `retry-after`. It shares limits with `/api/auth/anonymous`: 20 calls and 5 new guests per IP per hour.
- Treat the device id as a credential: anyone who has it can act as that guest. Never log or display it.

**Upgrade on sign-in.** `POST /api/auth/apple` and `POST /api/auth/google/native` accept an optional `Authorization: Bearer <guest access token>`.
- If the bearer is a valid guest and the Apple/Google identity has **no** account yet, the guest account is upgraded in place. Same user id, handle, display name, ratings, comments, blocks and devices; the Apple/Google identity is attached and `is_guest` becomes `false`. All the guest's refresh tokens are revoked and a new `TokenPair` is returned with `upgraded: "linked"`.
- If the identity **already** has an account, that account wins and is returned (`upgraded: "merged"`).
  - The guest's ratings move over unless that account already rated the same song.
  - The guest's songs (public and private), comments, reports, blocks (made and received) and push devices are re-owned by that account.
  - The guest account and its handle are then deleted, and every guest session (bearer and web-view cookie) is revoked. The trigger is the guest bearer on the sign-in call; repeating it with the now-dead bearer is a plain sign-in (`upgraded` absent), so carry-over runs once and is idempotent.
- If the bearer is missing, invalid or not a guest, sign-in behaves as before (`upgraded` absent). An invalid bearer is ignored, never an error.

`Me` gains `provider` (`"google"|"apple"|"phone"|"github"|"guest"`) and `is_guest`.
`Me` = `User` + `{ "id": "...", "dm_policy": "all|off", "handle_changed": false, "is_admin": false }`.

## Me / profiles (P1)

`GET /api/me` also has `is_owner` (true only for the site owner, @yishengjiang, matched by user id). Clients show the owner a confirm before a 1-star rating, because it removes the song.

| Method + path | Who | Notes |
|---|---|---|
| `GET /api/me` | signed-in | `Me` (auto-creates profile; handle derived from display name with numeric suffix for uniqueness) |
| `PATCH /api/me/settings` | signed-in | `{ display_name?, handle?, dm_policy? }`. Handle changeable once → `409 HANDLE_TAKEN`, `403 HANDLE_LOCKED` |
| `GET /api/users/:handle` | anyone | `{ user: User, songs: Song[], next_cursor }` (published songs, newest first, `?cursor`) |

## Feed & songs (P1)

| Method + path | Who | Notes |
|---|---|---|
| `GET /api/feed?sort=for_you|new|top&label=&tag=&cursor=&limit=` | anyone | `{ items: Song[], next_cursor }`. Default `for_you` (ranked score, `wip` excluded unless `label=wip`). |
| `GET /api/songs/:slug` | anyone (public) / owner | Song (exact feed item shape) |
| `GET /api/shares/:slug` | anyone (public) / owner | legacy detail incl. `project` JSON for the studio (unchanged) |
| `PATCH /api/shares/:slug` | owner | `{ title?, public? }` (unchanged; `public: true` = publish) |
| `PATCH /api/songs/:slug/meta` | owner | `{ labels?, tags?, prompt_shared?, prompt_text? }` → Song |
| `POST /api/shares/:slug/play` | anyone | count a play (deduped per user/IP per hour) → `{ play_count }` |
| `GET /api/tags/top?limit=` | anyone | `{ tags: [{ tag, count }] }`, plus `labels: [{label,count}]` |
| `GET /api/tags/:tag?cursor=` | anyone | same shape as feed |

## Ratings & comments (P1)

| Method + path | Who | Notes |
|---|---|---|
| `PUT /api/shares/:slug/rating` | signed-in, not owner | `{ stars: 1..5 }` → `{ rating_avg, rating_count, my_rating }`. 60/min |
| `PUT /api/shares/:slug/rating` by the owner, `stars: 1` | owner only | Removes the song: see **Owner rejection** below. → `{ rating_avg, rating_count, my_rating, rejected: true, removed: true }` (repeat calls give the same answer) |
| `DELETE /api/shares/:slug/rating` | signed-in | clears; same response |
| `GET /api/shares/:slug/comments?order=new|old&cursor=` | anyone | `{ items: Comment[], next_cursor }` (hides comments by users you blocked) |
| `POST /api/shares/:slug/comments` | signed-in | `{ body }` ≤500 chars → Comment. 10/min, 100/day. Word filter → `422 INVALID_TEXT` |
| `DELETE /api/comments/:id` | author or song owner | soft delete → `{ ok: true }` |

"Like" on iOS maps to rating (e.g. double-tap = 5 stars); there is no separate like endpoint.

## Reports & moderation (P1)

| Method + path | Who | Notes |
|---|---|---|
| `POST /api/reports` | signed-in | `{ kind: "comment|message|song|user", target: id|slug|handle, reason ≤500 }` → `{ ok, id }`. 10/hour. 3 distinct reports auto-hide a comment |
| `GET /api/admin/reports?status=open|resolved&cursor=` | admin | `{ items: [{ id, kind, target, reason, reporter, status, created_at, preview }], next_cursor }` |
| `POST /api/admin/reports/:id` | admin | `{ action: "hide|dismiss" }` |

## Blocks, inbox & DMs (P4)

| Method + path | Who | Notes |
|---|---|---|
| `POST /api/blocks/:handle` / `DELETE` | signed-in | block is mutual for DMs, hides their comments for you |
| `GET /api/blocks` | signed-in | `{ items: User[] }` |
| `GET /api/inbox?cursor=` | signed-in | `{ items: [{ with: User, last: Message, unread: 2, updated_at }], next_cursor }` |
| `GET /api/inbox/unread` | signed-in | `{ count }` (poll ≤ every 20 s) |
| `GET /api/dm/:handle?before=&limit=` | signed-in | `{ with: User, items: Message[] (oldest→newest), next_cursor }`; marks read |
| `POST /api/dm/:handle` | signed-in | `{ body ≤1000, share_slug? }` → Message. `403 BLOCKED|DMS_OFF`. 20/min; new accounts ≤5 new conversations/day |

`Message` = `{ id, from: handle, body, share: Song|null, created_at }`.

## Notifications & push (P5)

| Method + path | Who | Notes |
|---|---|---|
| `GET /api/notifications?cursor=` | signed-in | `{ items: [{ id, kind: "comment|rating|fork|dm", actor: User, song_slug?, created_at, read }], unread }` |
| `POST /api/notifications/read` | signed-in | `{ ids? }` (all if omitted) |
| `POST /api/push/register` | signed-in (live) | `{ installId, token: "<APNs hex>", environment: "production|sandbox" }` → `{ ok }` (upsert by installId; modeled on earsheet devices.ts) |
| `POST /api/push/unregister` | signed-in (live) | `{ installId }` → `{ ok }` (call on logout) |

APNs sender (token-based .p8 auth, ported from earsheet apns.ts) fires on: comment on your song, public fork of your song (live), new DM (P4).
Payload: `{ aps: { alert: { title, body }, sound }, kind: "comment|fork|dm", link }`. Dead tokens (410/BadDeviceToken) are dropped.

Server env (all optional; never commit values): `APPLE_SERVICES_ID`, `APPLE_BUNDLE_ID`, `GOOGLE_IOS_CLIENT_IDS` (comma list; the web `GOOGLE_CLIENT_ID` is also accepted as audience),
`IOS_APP_IDS` (e.g. `83D36RPMUM.com.grepawk.moviefone` (default), enables AASA), `APNS_KEY_ID`, `APNS_TEAM_ID`, `APNS_P8` or `APNS_P8_PATH`, `APNS_TOPIC` (defaults to the bundle id `com.grepawk.moviefone`).
APNs payload: `{ aps: { alert, badge, sound }, link: "https://compose.grepawk.com/inbox/<handle>" }`. No email notifications.

## Client behavior (web + iOS)

- **Feed audio switch:** `FADE_OUT_MS = 58`. Playback starts at `hook_start_ms` (0 when null) and loops back to that point. The next song starts immediately at full volume when the hook is 0 (no fade-in, no waiting). When starting mid-song, a short (~40 ms) fade-in avoids a click. The previous song fades out over 58 ms with gain `cos(t·π/2)`, `t` from 0 to 1.
- The fade starts when the scroll settles on a snapped card (web: `scrollend`, or 120 ms without scroll events). It does not start while the user is still scrolling.
- At most one voice fades out at a time. A new switch during a fade stops the stale fading voice at once, so audio never piles up.
- Preload the active card's audio plus the next and previous cards.
- The first tap unlocks audio (iOS). After that, settling on a card autoplays it. Playback keeps going when the tab or app is in the background or the screen is locked (the mix plays through a hidden media element; Media Session play/pause/next/previous are wired to the feed). When a song ends, the next song in the list plays; at the end of the loaded list the next cursor page is fetched, and when there are no more pages the list wraps to the first song.
- Web applies gain through Web Audio GainNodes, because iOS Safari ignores `HTMLMediaElement.volume`.
- **Feed section switch** (For you / New / Top / label / #tag chip, or a Browse pick): the playing song fades out over the same 58 ms at once, and the new section starts at its first card (scroll to top, first card focused, autoplay from card 0 once unlocked).
- **Create entry / `window.gbkStudio`** (web studio; iOS reads it from the Create web view):
  - `gbkStudio.currentProject()` returns `{ id: string, title: string, published: boolean, dirtySincePublish: boolean, hasContent: boolean, updatedAt: number | null }`. `published` is true when this project was published (this device's publish record, or one of my public songs with the same project id or title). `dirtySincePublish` is true when it was edited after that publish. `hasContent` is true when the project has notes and is my own editable project (not a read-only share). `updatedAt` is epoch ms of the last local edit or save, or null.
  - Rule: Create resumes the current project only when `hasContent && (!published || dirtySincePublish)`. Otherwise it opens `/studio?new=<timestamp>`, which starts a blank project. A published, unedited project counts as done.
  - `gbkStudio.shouldResume()` applies the rule. `gbkStudio.createPath()` resolves to `"studio"` or `"studio?new=<ts>"` after a short check of my public songs. `gbkStudio.flushSave(): Promise<void>` saves the current project now (local IndexedDB and, when signed in, the server autosave) and resolves when done; the page also calls it on `pagehide` and on `visibilitychange` to `hidden`. `gbkStudio.startNew()` saves the current project locally and starts a blank one (the studio's **New** button). `gbkStudio.recentProjects()` returns `[{ id, title, savedAt }]`, newest first, and `gbkStudio.openRecent(id)` opens one.

## In-app purchases — Apple (live)

Products (bundle `com.grepawk.moviefone`, see `docs/asc/iap.md`) all grant the same `pro` entitlement as Stripe Pro.

| productId | type | Stripe equivalent |
|---|---|---|
| `com.grepawk.moviefone.pro_monthly` | auto-renewable, group "GBK Pro" | `pro_monthly` |
| `com.grepawk.moviefone.pro_yearly` | auto-renewable, group "GBK Pro" | `pro_yearly` |
| `com.grepawk.moviefone.lifetime` | non-consumable | `lifetime` |

`pro` means 10× the Studio composer-agent daily token budget (2M vs 200k). Planned, not yet enforced: 120 server renders per hour of up to 600 s (vs 30/h, 300 s); see TODO.

### `POST /api/iap/apple`

Auth: optional Bearer. A guest or signed-in session is fine; with no auth the purchase is linked only by `app_account_token`.

Body: `{ "signed_transaction": "<StoreKit 2 JWSTransaction>", "app_account_token": "<uuid>" }`.

Verification:
- The JWS header `x5c` chain must verify up to **Apple Root CA - G3**. The root certificate is pinned in the repo at `server/certs/AppleRootCA-G3.cer`; it is embedded in `server/src/iap/apple-root.ts` because the server ships as one bundle, and a test checks that both hold the same bytes. Each certificate must be within its validity window, and the leaf must carry the Apple Mac App Store receipt-signing OID `1.2.840.113635.100.6.11.1`.
- `alg` is `ES256`. The signature is checked with the leaf key.
- Payload: `bundleId == "com.grepawk.moviefone"`, `productId` must be one of the three above, and `appAccountToken` (when present in the payload) must equal `app_account_token`.
- **Environment:** `Production` is always accepted. `Sandbox` / `Xcode` is accepted only when the server runs with `IAP_ALLOW_SANDBOX=1`. That is the default off production, and on production it allows App Review / TestFlight sandbox purchases.
  - Sandbox entitlements are stored with `environment: "Sandbox"` and shown in `/api/me` as `pro_environment`.
- **Ownership:**
  - With a bearer, the purchase attaches to the caller's account (guests too).
  - Without one, it attaches to the account already linked to that `app_account_token`, or stays pending: stored and claimed by the first account that later posts the same token.
  - A transaction (`originalTransactionId`) or `app_account_token` already owned by a **different** account → `409 { code: "IAP_OWNED_BY_OTHER", message, error: "Conflict", statusCode: 409 }`.
- **Idempotent** on `transactionId`: reposting returns the same answer.

Responses:
- `200 { "entitlements": ["pro"] | [], "expires_at": <unix ms> | null, "product_id", "environment" }`. `expires_at` is null for lifetime. A revoked/refunded or expired transaction → `entitlements: []`.
- `400 { code: "INVALID_JWS" | "WRONG_BUNDLE" | "UNKNOWN_PRODUCT" | "SANDBOX_NOT_ALLOWED" | "TOKEN_MISMATCH", message, error, statusCode }`.
- Rate limit: 30/min per IP and 10/min per account → `429`.

### `POST /api/iap/apple/notifications`

App Store Server Notifications **v2**. The same URL is used for production and sandbox in App Store Connect.

Body: `{ "signedPayload": "<JWS>" }`. Verified as above; the nested `signedTransactionInfo` and `signedRenewalInfo` are verified too.

Idempotent on `notificationUUID`: repeats → `200` with no change. Handling:
- `SUBSCRIBED`, `DID_RENEW`, `OFFER_REDEEMED`: update `expires_at` and set active.
- `DID_FAIL_TO_RENEW`: with subtype `GRACE_PERIOD`, active until `gracePeriodExpiresDate`; otherwise no change until expiry.
- `GRACE_PERIOD_EXPIRED`, `EXPIRED`: inactive.
- `REFUND`, `REVOKE`: set `revoked_at`, inactive.
- `DID_CHANGE_RENEWAL_STATUS`, `DID_CHANGE_RENEWAL_PREF`: store `auto_renew` (informational).
- Others: logged, `200`.

Mapping to an account uses `originalTransactionId`, then `appAccountToken`. Invalid JWS → `400`, so Apple retries only on non-2xx.

### Entitlements in `GET /api/me`

`Me` gains `pro: boolean`, `pro_source: "stripe" | "apple" | null`, `pro_expires_at: <unix ms> | null` and `pro_environment: "Production" | "Sandbox" | null`. This applies to guests too.

`pro_source: "stripe"` comes from an active Stripe subscription on grepawk.com (looked up by verified account email, cached 10 min; see `server/src/billing/stripe-pro.ts`). Stripe Pro carries no `pro_expires_at`/`pro_environment`.

`Me` also has (#115) `usage: { compositions, ai_runs, renders, exports, shares, paywall_views, last_paywall_at }` (lifetime counts) and `paywall: { eligible, reason: "ai_budget" | "render_limit" | null, cooldown_until: <unix ms> | null, third_song_seen: boolean }` (see **Paywall** below; there is no landing / composition-count / export-count reason anymore). `POST /api/me/engagement {event: "paywall_view" | "paywall_dismiss" | "plan_select" | "export", reason?, plan?, surface?, platform?}` (CSRF like other writes) records an impression, a dismissal, a plan pick or a (Pro) client-side WAV/MIDI export and returns `{usage, paywall}`. None of this is exposed through MCP/ChatGPT.

Pro from either source lifts the agent token budget and render limits.

The public `User` object (profile payloads and every `Song.author`) also gains `pro: boolean` (#133) — the same unified entitlement as a bare flag, shown as a Pro badge on profiles and feed cards. Source, expiry and environment are never exposed publicly; those stay on `Me` only.

Guest → Apple/Google upgrade or merge carries Apple entitlements over: purchases move to the surviving account.

`DELETE /api/me` detaches purchases from the account. They stay re-claimable by `app_account_token` / Restore.

No App Store Server API key is needed for JWS verification. An In-App Purchase key would only be needed later for lookups or refund history.

## Paywall (web + iOS contract; live with the paywall plan, 2026-11-16)

Free with no limit: composing, playback, saving, sharing to Social, and the daily Studio AI budget. Pro only: exporting or downloading a song (audio or MIDI). No paywall on page load. Prices are unchanged; every paywall leads with **Pro yearly** and the **7-day free trial** (`default_plan: "pro_yearly"`, `trial_days: 7`).

### Reasons

| `reason` | Kind | When | Server signal |
|---|---|---|---|
| `export` | hard (Pro only) | first and every export/download of a song, WAV or MIDI (video too, it carries the audio) | `402 PRO_REQUIRED` |
| `ai_budget` | hard | the free daily AI budget is used up | `402 AI_BUDGET_EXHAUSTED`; `Me.paywall.reason`; agent runs fail with `TOKEN_BUDGET_EXHAUSTED` / `COST_BUDGET_EXHAUSTED` |
| `render_limit` | hard | the free daily render limit is reached | `402 RENDER_LIMIT_REACHED`; `Me.paywall.reason` |
| `third_song` | soft (dismissible, shown once) | a free user starts a 3rd composition (already has 2+ songs); the first two songs are fully free | never a 402; `Me.paywall.third_song_seen` |

Reason strings are stable. Retired reasons (`landing`, `second_composition`, `export_after_2`, `ai_limit`) are still accepted in analytics from older app builds but are never returned.

### The 402 body

Every paywalled HTTP answer is `402 Payment Required` with `cache-control: no-store` and this JSON (fields may be added, never renamed or removed):

```json
{
  "code": "PRO_REQUIRED",
  "reason": "export",
  "message": "Exporting songs (audio or MIDI) is a GBK Pro feature. Start the 7-day free trial to export.",
  "signed_in": false,
  "paywall": {
    "reason": "export",
    "hard": true,
    "default_plan": "pro_yearly",
    "trial_days": 7,
    "pricing_url": "https://compose.grepawk.com/pricing?plan=pro_yearly&reason=export"
  }
}
```

| `code` | `reason` |
|---|---|
| `PRO_REQUIRED` | `export` |
| `AI_BUDGET_EXHAUSTED` | `ai_budget` |
| `RENDER_LIMIT_REACHED` | `render_limit` |

`message` is user-presentable English. `signed_in` tells a client whether to offer sign-in alongside the purchase (a signed-out user can still buy on `/pricing`; Pro applies to the checkout email). iOS opens its native paywall with `paywall.reason` instead of following `pricing_url`.

### `POST /api/paywall/check`

Ask before a paywalled action. Session optional (cookie or bearer, like `/api/me`); no CSRF (no side effects).

- `{ "action": "export", "kind": "midi" | "wav" }` → `200 { "ok": true, "pro": true }` for Pro (Apple, Stripe or admin), else `402 PRO_REQUIRED` (signed-out callers too, with `signed_in: false`). `kind` is optional.
- `{ "action": "ai" }` → `200 { "ok": true, "pro": <bool> }`, or `402 AI_BUDGET_EXHAUSTED` for a free account over today's budget. `401 UNAUTHENTICATED` when signed out.
- `{ "action": "render" }` → `200`, or `402 RENDER_LIMIT_REACHED`. `401` when signed out.
- Unknown `action` / `kind` → `422 INVALID_ARGUMENT`. `429 RATE_LIMITED` above 120/min.

The web Studio builds MIDI/WAV files in the browser, so it calls this before every export/download (Studio export menu, artifact Download links, player WAV export, live-take and Jam `.mid` downloads, video export, WebMCP download tools) and shows the export paywall on 402; nothing is downloaded.

### Server-held downloads

`GET /api/mcp/artifacts/:id?download=1` (served as `content-disposition: attachment`) answers the same `402 PRO_REQUIRED` when the artifact owner is not Pro. Without `download=1` the artifact is served inline as before: the in-chat player and Studio stream these URLs for playback, and playback is free. Shared-song media (`/api/shares/:slug/media/*`) stays public playback media.

### Remembering the 3rd-song popup

Show it when a free user starts a new song while already having 2+ songs and `Me.paywall.third_song_seen` is false. Report the presentation with `POST /api/me/engagement {event: "paywall_view", reason: "third_song"}` (and `paywall_dismiss` with the same reason on dismiss): either one sets `third_song_seen: true` for the account, for good (a guest → account upgrade carries it over). A `third_song` dismiss starts no cooldown. Signed-out web users are remembered in `localStorage` (`gbk.paywall.thirdSong.v1`).

### Logging

Each presentation is logged with its reason: `paywall_view` (and `paywall_dismiss` / `plan_select`) with `reason` through `POST /api/me/engagement` when signed in, or the anonymous `POST /api/billing/events` when signed out. Aggregates per reason are in `paywall_reasons_daily` (analytics DB) and in `GET /api/admin/billing` as `byReason`. Test traffic (`X-GBK-Test: 1` or cookie `gbk_test=1`) and crawlers are excluded.

### Web inside the iOS app

The Studio WebView never renders the web paywall. For `export` and `third_song` it navigates to `/pricing?plan=pro_yearly&reason=<reason>`, which the app's purchase-link intercept turns into the native paywall (read `reason` from the URL to tag `paywall_view`). The export itself is still blocked by the server.

## Rate limits

Per user + IP, in-memory: comments 10/min, ratings 60/min, DMs 20/min, reports 10/hour, plays 120/min.

## Feed events (impressions)
`POST /api/events` body `{session, client, events:[{song, dwell_ms, listen_ratio, completed, fast_skip?, actions?, model_version, position, feed?}]}`. It returns `{accepted}`.
- Actor: the session user, else the `gbk_gid` cookie or the `x-gbk-install` header.
- Not stored: crawler user agents (`server/src/security/traffic.ts` BOT_UA_RE) and CI/UI-test traffic, marked with the `X-GBK-Test: 1` header or the `gbk_test=1` cookie. Both get `{ ok: true, accepted: 0, ignored: "bot" | "test" }` and no `gbk_gid` cookie. The same marker keeps test traffic out of every funnel and billing aggregate (signups included), on HTTP and on `/api/agent/ws`.
- Limits: ≤50 events per batch, 30 batches/min per actor.
- `GET /api/feed` (For you, unfiltered) accepts `session=` and returns `model_version` (`heur-2` or `lr-YYYYMMDD`).
- Admin: `GET /api/admin/metrics?days=7`.

See docs/social/ranking.md.

### Owner "delete" report shortcut (live)
`POST /api/reports` from the account whose handle is `@yishengjiang` (matched by that profile's user id, not display name, not other admins) with `reason` equal to `delete` (trimmed, case-insensitive) on a `comment` or `song` hides it at once (comment `hidden` flag / song unpublished; reversible by the admin queue or republishing), resolves its open reports, and answers `{ ok, id, deleted: true, message: "Deleted" }`. Anyone else filing "delete" gets a normal report.

### Owner rejection (live)

The site owner is the account that holds the handle **@yishengjiang** (`OWNER_HANDLE`, matched by user id, never by display name; the same rule as the "delete" report shortcut). Admins and listeners are not the owner.

- **Trigger.** The owner's `PUT /api/shares/:slug/rating { stars: 1 }` is the explicit delete for that song. Anyone else's 1 star (admins included) is an ordinary rating. The owner's 2-5 stars are ordinary ratings and, like every rating, count in the public `rating_avg` (unchanged behavior).
- **Effect, right away.** The song leaves the feed (all sorts, labels, the personalized For you), tags and tag counts, the artist's profile and `song_count`, `GET /api/songs/:slug`, `GET /api/shares/:slug` and its media, comments, the sitemap and `/s/<slug>` ("Song not found", 404). It is gone for the artist too: `?mine=1` lists skip it, and PATCH (republish), DELETE, media upload and meta edits answer 404.
- **Archive (private).** The share row keeps its project, MIDI and renders (`shares.rejected_at` set, never public again), and `song_rejections` keeps one record with the artist, slug, title, stars, who rated, reason `owner_1_star`, time, the metrics at that moment, and a project + MIDI snapshot. Idempotent: rating 1 again changes nothing. Changing the rating later does not restore the song.
- **Restore** (owner or admin): `POST /api/admin/rejections/:slug/restore` → `{ ok, slug, restored: true }`. The song is public again and the owner's 1 star is cleared.
- **Log.** Each rejection logs `evt: song_reject` with the artist handle, slug and metrics.

### Artist feedback (live)

Song metrics are one flat vector per song, named after the fields `scripts/artist-gate.mjs` reports (module: `shared/music-feedback.mjs`):
`pctNoteTimeAtOrAboveC5, medianPitch, motif3Recurrence, literalShare, variedShare, unrelatedShare, densityContrast, activeTrackRange, velocityContrast, lufs, truePeakDb, lowBandShare, centroidHz, durationSec, emptyTracks, gateScore, bpm, introSec, hookSec, fullTextureSec`.
They live in `song_metrics` (one row per song). The artist's gate report wins; on rejection the server fills what it can measure from the project (register, length, empty tracks).

| Endpoint | Who | Notes |
|---|---|---|
| `PUT /api/shares/:slug/metrics` | the song's artist | `{ gate: <artist-gate.mjs report> }` or `{ metrics: { lufs: -15.2, ... } }` (unknown keys dropped) → `{ slug, metrics, source, gate_ok, gate_score, updated_at }`. Send it right after publishing. 30/min |
| `GET /api/artists/:handle/rejected` | that artist, the owner, admins (others 404) | Read before composing. `?limit=` 1-200 (default 50). 30/min |

```json
{ "schema": "gbk.feedback.v1", "artist": { "handle": "clarakeys" }, "generated_at": 0,
  "rejected": { "count": 2, "metrics_mean": { "pctNoteTimeAtOrAboveC5": 24.5, "centroidHz": 2100 },
    "items": [{ "slug": "...", "title": "...", "rejected_at": 0, "stars": 1, "reason": "owner_1_star", "metrics": { }, "metrics_source": "gate" }] },
  "rated": { "count": 5, "items": [{ "slug": "...", "title": "...", "stars": 4, "rated_at": 0, "rejected": false, "metrics": { }, "metrics_source": "server" }] },
  "guidance": "..." }
```

`rated` is every owner rating of this artist's songs (rejected ones included): the input for recalibration. Titles are raw text; escape them when rendering. The shape grows by adding sections next to `rejected` and `rated`.

Gate side (`scripts/artist-feedback.mjs`, see `artists/FEEDBACK.md`): `pull` writes `artists/<handle>/rejected.json`; `adjustGateScore(report, feedback)` down-scores a draft by up to 20 points by its closeness to the nearest rejected song; `recalibrate` tightens that artist's targets in `artists/gate-targets.json` from 1-star vs higher-rated songs.

### Usage feedback (live)

A per-song score from how people actually listen, fed back to the AI artists (module: `shared/music-feedback.mjs`, store: `server/src/persistence/usage-feedback.ts`).

**Signals** (all already logged; nothing new is collected): feed impressions from `POST /api/events` (dwell, listen-through, completed, replay, `like`/`share` actions; crawlers and `X-GBK-Test` traffic are never stored), plays (`POST /api/shares/:slug/play`, which now also ignores crawler and test traffic), listener ratings, and the owner's stars. Excluded: the artist's own listens, scripted swipe bursts (20+ rows faster than 5 s apart in one session) and the pre-fix iOS CI installs, as for ranking. Window: 60 days (impressions are pruned after that).

**Score** (0-100):
- One impression's value v: like or share → 1; completed or replayed → 1; dwell < 2 s → 0; < 10 s → 0.2; else 0.4 + 0.6 × listen-through. Action-only rows count only for like/share.
- One listener rating = 3 observations of (stars − 1) / 4.
- Smoothing: G = mean of all observations (0.3 with no data). Artist prior P = (Σ artist obs + 30·G) / (n_artist + 30). Song usage U = (Σ song obs + 10·P) / (n_song + 10). One play moves U by at most 1/11 of the way.
- Owner stars 2-5: score = 0.7 · (stars − 1) / 4 + 0.3 · U. Owner 1 star (rejected) = 0. Otherwise score = U.
- A song enters top/bottom only when the owner rated it or it has evidence ≥ 8 (impressions + 3 × ratings). Top = the best half (at most `limit`), bottom = the rest from the worst; rejected songs are listed apart.

| Endpoint | Who | Notes |
|---|---|---|
| `GET /api/artists/:handle/feedback` | that artist, the owner, admins (others 404) | "What worked / what didn't". `?limit=` 1-20 (default 5). 30/min |
| `GET /api/admin/usage-feedback` | owner, admins (others 403) | `{ intro, runs }`: intro-skip stats (`?days=` 1-60, default 30) and the latest weekly run (`?week=2026-W51`). 10/min |
| `POST /api/admin/usage-feedback/run` | owner, admins | Runs the weekly job now (replaces this week's rows) → `{ week, ran, artists }`. 10/min |

```json
{ "schema": "gbk.usage-feedback.v1", "artist": { "handle": "clarakeys" }, "generated_at": 0, "window_days": 60,
  "scoring": { "formula": "docs/social-api.md#usage-feedback", "artist_prior": 31.2, "constants": { "kSong": 10, "kArtist": 30, "ratingWeight": 3, "ownerWeight": 0.7, "minSamples": 8, "globalPrior": 0.3 } },
  "totals": { "songs": 12, "impressions": 140, "plays": 90, "listen_through": 0.21, "skip_under_2s": 0.47, "skip_under_10s": 0.88, "completed": 6, "replays": 2, "likes": 3, "shares": 1, "listener_rating_avg": 4.2, "listener_rating_count": 5, "insufficient_evidence": 7 },
  "top": [{ "slug": "...", "title": "...", "published_at": 0, "score": 58.3, "usage_score": 41.7, "evidence": 14, "owner_stars": 5, "rejected": false,
    "usage": { "impressions": 14, "plays": 9, "listen_through": 0.4, "skip_under_2s": 0.29, "skip_under_10s": 0.71, "completed": 2, "replays": 1, "likes": 1, "shares": 0, "listener_rating_avg": null, "listener_rating_count": 0 },
    "metrics": { "bpm": 92, "introSec": 0, "hookSec": 9.6, "fullTextureSec": 0, "lufs": null, "centroidHz": null, "...": null }, "key": "D minor", "metrics_source": "server" }],
  "bottom": [], "rejected": [] }
```

Every metric key is present; `null` means unknown (e.g. `lufs`, `centroidHz`, `lowBandShare` exist only when the artist attached its gate report with `PUT /api/shares/:slug/metrics`). `hookSec` is where the feed starts playback (`hook_start_ms`), or the lead entry from the gate. Titles are raw text; escape them when rendering.

**Gate side.** `node scripts/artist-feedback.mjs pull --artist <handle>` also writes `artists/<handle>/feedback.json`. `scripts/artist-drafts.mjs pick` then adds a term to each draft's score: +8 × similarity to the nearest top song − 8 × similarity to the nearest bottom song − 20 × similarity to the nearest rejected song (similarity = 1 − scaled metric distance, 0 when far; needs 3 shared metrics). Bounded to [−28, +8], clamped to 0-100, deterministic, logged per draft as `feedback` in drafts.json.

**Weekly recompute.** Server: Mondays 04:00-05:00 server time, once per ISO week, the job stores per AI artist the totals, top/bottom/rejected and the *proposed* target changes (`recomputeTargets`), plus a `*` row with the intro stats, in `usage_feedback_runs`; read it with `GET /api/admin/usage-feedback`. It changes nothing else. Repo: `node scripts/artist-feedback.mjs recompute --all --pull` pulls each artist's feedback and logs every change (old → new, reason) to `artists/recompute-log/<date>.json` (git-ignored); add `--write` to update `artists/gate-targets.json`, then review and commit by hand. Rules: a target tightens when the bottom and rejected songs sit on its wrong side (toward the midpoint, at most 25% per run); it loosens only when the top songs themselves break it and the poor ones don't, at most 25% per run and never past `defaults` in gate-targets.json. Needs 2+ songs with the metric on the good side.

**Intro check.** Measured on prod (Dec 16, 2026, 2,216 AI-artist impressions): 47% end under 2 s, about 89% under 10 s, 3% reach 30 s. Skips dominate, but the feed starts at the hook, under 2 s is faster than a musical judgment, and there are few impressions per song (median 7), so they can't be pinned on intros. The gate's `intro` check is therefore a warning: the lead or the full texture (60% of the busiest bar's tracks) should arrive within `introMaxSec` (default 8 s). The weekly `*` row tracks these numbers going forward.
