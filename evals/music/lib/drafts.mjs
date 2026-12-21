// Draft selection by gate score, and before/after logging for revisions. Both write drafts.json.
import { readFileSync, writeFileSync, existsSync, statSync } from "node:fs";
import { checkValues } from "./files.mjs";

/** Parse "name=<folder>" or "name=<project>,<midi>,<audio>". */
export function parseDraftSpec(spec) {
  const eq = spec.indexOf("=");
  if (eq <= 0) throw new Error("draft spec must be name=<folder> or name=<project>,<midi>,<audio>: " + spec);
  const name = spec.slice(0, eq), rest = spec.slice(eq + 1);
  const parts = rest.split(",");
  if (parts.length === 1) {
    if (!existsSync(rest) || !statSync(rest).isDirectory()) throw new Error("draft folder not found: " + rest);
    return { name, dir: rest };
  }
  if (parts.length !== 3) throw new Error("draft spec needs 3 comma-separated files: " + spec);
  return { name, project: parts[0], midi: parts[1], audio: parts[2] };
}

function load(path) {
  return existsSync(path) ? JSON.parse(readFileSync(path, "utf8")) : null;
}

const summary = (name, report) => ({ name, ok: report.ok, score: report.score, hardFails: report.hardFails, warnings: report.warnings, inputs: report.inputs, values: checkValues(report), ...(report.feedback ? { feedback: report.feedback } : {}), ...(report.precheck ? { precheck: report.precheck } : {}) });

/**
 * Score every draft and pick the best: drafts with no hard fails first, then the highest score, then fewer warnings, then the earliest.
 * @param {{ name: string, report: object }[]} scored
 */
export function pickBest(scored) {
  const ranked = [...scored].map((d, i) => ({ ...d, i })).sort((a, b) => Number(b.report.ok) - Number(a.report.ok) || b.report.score - a.report.score || a.report.warnings.length - b.report.warnings.length || a.i - b.i);
  return ranked[0] && ranked[0].report.ok ? ranked[0].name : null;
}

/** Write (or update) drafts.json with every draft's scores and the pick. Earlier revisions are kept. */
export function writeDraftPick(outPath, { artist, genre, scored }) {
  const prev = load(outPath) || {};
  const picked = pickBest(scored);
  const doc = {
    artist, genre,
    rule: "pick the draft with no hard gate fails and the highest gate score (scripts/artist-gate.mjs); ties go to fewer warnings, then the earlier draft",
    drafts: scored.map((d) => summary(d.name, d.report)),
    picked,
    revisions: prev.revisions || [],
  };
  writeFileSync(outPath, JSON.stringify(doc, null, 2) + "\n");
  return doc;
}

function flatValues(report) {
  const out = {};
  for (const c of report.checks) {
    if (c.value && typeof c.value === "object" && !Array.isArray(c.value)) for (const [k, v] of Object.entries(c.value)) { if (typeof v === "number") out[c.id + "." + k] = v; }
    else if (Array.isArray(c.value)) out[c.id + ".count"] = c.value.length;
  }
  return out;
}

/** Append one revision's before/after gate values (every numeric value, plus which ones changed). */
export function appendRevision(outPath, { name, note, before, after }) {
  const doc = load(outPath) || { drafts: [], picked: null, revisions: [] };
  const b = flatValues(before), a = flatValues(after);
  const changed = Object.keys({ ...b, ...a }).filter((k) => b[k] !== a[k]).map((k) => ({ metric: k, before: b[k] ?? null, after: a[k] ?? null }));
  const rev = {
    name, note: note || "",
    before: { ok: before.ok, score: before.score, hardFails: before.hardFails, inputs: before.inputs, values: b },
    after: { ok: after.ok, score: after.score, hardFails: after.hardFails, inputs: after.inputs, values: a },
    changed,
  };
  doc.revisions = [...(doc.revisions || []).filter((r) => r.name !== name), rev];
  writeFileSync(outPath, JSON.stringify(doc, null, 2) + "\n");
  return rev;
}
