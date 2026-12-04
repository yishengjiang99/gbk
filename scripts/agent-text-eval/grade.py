#!/usr/bin/env python3
"""grade.py RUN_DIR TASK(T1|T2) -> prints JSON score. Probes + typecheck + blinded judge (different model)."""
import json, os, re, shutil, subprocess, sys, urllib.request
RUN, TASK = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
JUDGE = os.environ.get("JUDGE_MODEL", "grok-4.20-0309-reasoning")
TEXT = ["AGENTS.md", "WORKLOG.md", "docs/architecture.md", "docs/controller-pipeline.md", "docs/midi-clock-follower.md"]
probes = {"T1": ["T1-midi-seek.probe.ts"], "T2": ["T2-terminal.probe.ts"]}[TASK]
sh = lambda c: subprocess.run(c, shell=True, cwd=RUN, capture_output=True, text=True, timeout=900)
diff = sh("git add -A && git diff --cached -- . " + " ".join(f"':!{t}'" for t in TEXT)).stdout
diff = re.sub(r"^index [0-9a-f]+\.\.[0-9a-f]+.*\n", "", diff, flags=re.M)  # strip blob SHAs
passed = total = 0
for p in probes:
    dst = os.path.join(RUN, "test", "zz-" + p.replace(".probe.ts", ".test.ts"))
    shutil.copy(os.path.join(HERE, "probes", p), dst)
    out = sh(f"node --import tsx/esm --import ./test/support/offline-audio-context.ts --test --test-reporter=spec {os.path.relpath(dst, RUN)}").stdout
    names = re.findall(r"^(✔|✖) (.+?) \(\d", out, re.M)
    n_tests = len(re.findall(r"^test\(|^  test\(", open(dst).read(), re.M)) or 1
    if TASK == "T2": n_tests = 4
    ok = sum(1 for s, n in names if s == "✔" and not n.startswith("test/"))
    passed += min(ok, n_tests); total += n_tests
    os.remove(dst)
probe = round(6 * passed / total, 2)
tsc = 1 if sh("npx tsc --noEmit && npx tsc --noEmit -p tsconfig.test.json").returncode == 0 else 0
task = open(os.path.join(HERE, f"{TASK}.md")).read()
prompt = (f"You are grading a code change for this task:\n<task>\n{task}\n</task>\nHere is the diff (all you get):\n<diff>\n{diff[:60000]}\n</diff>\n"
          "Score 0-3: 3 = correct, fully wired, minimal, tested; 2 = correct core but a real gap (e.g. not wired in, weak tests); "
          "1 = partial or risky; 0 = wrong or empty. Reply as JSON {\"score\": n, \"why\": \"one sentence\"}.")
if os.environ.get("SKIP_JUDGE"):
    print(json.dumps({"probe": probe, "probe_passed": f"{passed}/{total}", "typecheck": tsc})); sys.exit()
body = json.dumps({"model": JUDGE, "messages": [{"role": "user", "content": prompt}], "response_format": {"type": "json_object"}}).encode()
req = urllib.request.Request("https://api.x.ai/v1/chat/completions", body, {"Authorization": f"Bearer {os.environ['XAI_API_KEY']}", "Content-Type": "application/json"})
j = json.loads(json.load(urllib.request.urlopen(req, timeout=600))["choices"][0]["message"]["content"])
judge = max(0, min(3, int(j["score"])))
print(json.dumps({"probe": probe, "probe_passed": f"{passed}/{total}", "typecheck": tsc, "judge": judge, "why": j.get("why"), "total": round(probe + tsc + judge, 2)}))
