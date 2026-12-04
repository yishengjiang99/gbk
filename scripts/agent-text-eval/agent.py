#!/usr/bin/env python3
"""Minimal headless coding agent (xAI chat completions + tools). Usage: agent.py RUN_DIR TASK_FILE LOG_JSON"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.error

RUN, TASK, LOG = sys.argv[1], sys.argv[2], sys.argv[3]
MODEL = os.environ.get("AGENT_MODEL", "grok-4.20-0309-non-reasoning")
KEY = os.environ["XAI_API_KEY"]
MAX_STEPS = 40
ALLOW = ("npx tsc", "node --import tsx/esm", "node --test", "npm test", "npm run typecheck", "npm run test:server")
log = {"model": MODEL, "events": [], "opened": [], "listed": [], "grepped": [], "wrote": [], "ran": []}

def safe(p):
    full = os.path.realpath(os.path.join(RUN, p))
    if not (full == RUN or full.startswith(RUN + "/")): raise ValueError("path outside repo")
    rel = os.path.relpath(full, RUN)
    if rel.split("/")[0] in (".git", "node_modules"): raise ValueError("path not allowed")
    return full, rel

def t_list(path="."):
    full, rel = safe(path); log["listed"].append(rel)
    out = []
    for e in sorted(os.listdir(full)):
        if e in (".git", "node_modules"): continue
        out.append(e + ("/" if os.path.isdir(os.path.join(full, e)) else ""))
    return "\n".join(out[:500])

def t_read(path, offset=1, limit=400):
    full, rel = safe(path); log["opened"].append(rel)
    lines = open(full, encoding="utf8", errors="replace").read().split("\n")
    o = max(1, int(offset)); l = min(int(limit), 800)
    chunk = lines[o-1:o-1+l]
    return "\n".join(f"{i+o}|{x}" for i, x in enumerate(chunk)) + (f"\n... ({len(lines)} lines total)" if len(lines) > o-1+l else "")

def t_grep(pattern, path="."):
    full, rel = safe(path); log["grepped"].append([pattern, rel])
    r = subprocess.run(["rg", "-n", "--max-columns", "300", "-g", "!node_modules", "-g", "!.git", pattern, full], capture_output=True, text=True, timeout=60)
    out = r.stdout.replace(RUN + "/", "")
    for m in set(re.findall(r"^([^:\n]+):\d+:", out, re.M)): log["opened_via_grep"] = log.get("opened_via_grep", []) + [m]
    lines = out.split("\n")
    return "\n".join(lines[:200]) + (f"\n... ({len(lines)} matches, truncated)" if len(lines) > 200 else "") or "(no matches)"

def t_write(path, content):
    full, rel = safe(path); log["wrote"].append(rel)
    os.makedirs(os.path.dirname(full), exist_ok=True); open(full, "w", encoding="utf8").write(content); return "ok"

def t_edit(path, old, new):
    full, rel = safe(path); s = open(full, encoding="utf8").read()
    n = s.count(old)
    if n != 1: return f"error: old text found {n} times (must be exactly 1)"
    open(full, "w", encoding="utf8").write(s.replace(old, new)); log["wrote"].append(rel); return "ok"

def t_run(command):
    log["ran"].append(command)
    if not command.startswith(ALLOW) or re.search(r"[;&|`$<>]|\bgit\b", command): return "error: command not allowed. Allowed prefixes: " + ", ".join(ALLOW)
    try:
        r = subprocess.run(command, shell=True, cwd=RUN, capture_output=True, text=True, timeout=300, env={**{k: v for k, v in os.environ.items() if "KEY" not in k and "TOKEN" not in k and "SECRET" not in k}, "CI": "1"})
        out = (r.stdout + r.stderr)[-6000:]; return f"exit {r.returncode}\n{out}"
    except subprocess.TimeoutExpired: return "error: timeout"

TOOLS = {"list_dir": t_list, "read_file": t_read, "grep": t_grep, "write_file": t_write, "edit_file": t_edit, "run": t_run}
def fn(name, desc, props, req):
    return {"type": "function", "function": {"name": name, "description": desc, "parameters": {"type": "object", "properties": props, "required": req}}}
S = {"type": "string"}; I = {"type": "integer"}
SCHEMA = [
    fn("list_dir", "List a directory (relative to repo root).", {"path": S}, []),
    fn("read_file", "Read a file with line numbers.", {"path": S, "offset": I, "limit": I}, ["path"]),
    fn("grep", "ripgrep regex search.", {"pattern": S, "path": S}, ["pattern"]),
    fn("write_file", "Create or overwrite a file.", {"path": S, "content": S}, ["path", "content"]),
    fn("edit_file", "Replace one exact occurrence of old with new.", {"path": S, "old": S, "new": S}, ["path", "old", "new"]),
    fn("run", "Run a check command in the repo root. Allowed: " + ", ".join(ALLOW), {"command": S}, ["command"]),
    fn("done", "Finish. Give a one-paragraph summary.", {"summary": S}, ["summary"]),
]

agents_md = open(os.path.join(RUN, "AGENTS.md"), encoding="utf8").read()
system = ("You are an autonomous coding agent working in a git repository (cwd is the repo root). "
          "Use the tools to inspect and change code, run checks, then call done. Make the smallest correct change; add or update tests where appropriate.\n\n"
          "Repository instructions from AGENTS.md:\n<agents_md>\n" + agents_md + "\n</agents_md>")
msgs = [{"role": "system", "content": system}, {"role": "user", "content": open(TASK).read()}]

def call(msgs):
    body = json.dumps({"model": MODEL, "messages": msgs, "tools": SCHEMA, "tool_choice": "auto"}).encode()
    for attempt in range(6):
        try:
            req = urllib.request.Request("https://api.x.ai/v1/chat/completions", body, {"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
            return json.load(urllib.request.urlopen(req, timeout=300))
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:500]
            log["events"].append({"api_error": f"{e.code} {detail}"}); print("api_error", e.code, detail, file=sys.stderr)
            if e.code == 400: break
            time.sleep(5 * (attempt + 1))
        except Exception as e:
            log["events"].append({"api_error": str(e)[:300]}); print("api_error", e, file=sys.stderr); time.sleep(5 * (attempt + 1))
    log["api_failed"] = True; return None

usage = {"prompt": 0, "completion": 0}
finished = False
for step in range(MAX_STEPS):
    r = call(msgs)
    if r is None: break
    m = r["choices"][0]["message"]
    u = r.get("usage", {}); usage["prompt"] += u.get("prompt_tokens", 0); usage["completion"] += u.get("completion_tokens", 0)
    msgs.append({k: v for k, v in m.items() if k in ("role", "content", "tool_calls")})
    calls = m.get("tool_calls") or []
    if not calls:
        msgs.append({"role": "user", "content": "Continue with tools, or call done."}); continue
    for c in calls:
        name = c["function"]["name"]
        try: args = json.loads(c["function"]["arguments"] or "{}")
        except Exception: args = {}
        log["events"].append({"step": step, "tool": name, "args": {k: (v if len(str(v)) < 200 else str(v)[:200] + "…") for k, v in args.items()}})
        if name == "done":
            log["summary"] = args.get("summary", ""); finished = True; out = "ok"
        else:
            try: out = str(TOOLS[name](**args))
            except Exception as e: out = f"error: {e}"
        msgs.append({"role": "tool", "tool_call_id": c["id"], "content": out[:12000]})
    if finished: break
log.update(messages_tail=[{k: (str(v)[:1500]) for k, v in x.items()} for x in msgs[-4:]], steps=step + 1, finished=finished, usage=usage)
json.dump(log, open(LOG, "w"), indent=1)
