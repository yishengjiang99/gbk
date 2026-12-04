#!/bin/bash
# setup_run.sh COND RUNDIR. Base = this branch's code with the T1/T2 fixes reverted (74f37d0, 776eef9) and
# test/agent-rules.test.ts removed, at /workspace/audit-gbk/base; node_modules from /workspace/audit-gbk/repo.
set -e
H=$(cd "$(dirname "$0")" && pwd); T=$H/texts
C=$1; D=$2
mkdir -p $D && cd /workspace/audit-gbk/base && tar --exclude=./node_modules -cf - . | tar -xf - -C $D
cd $D && ln -s /workspace/audit-gbk/repo/node_modules node_modules
case $C in
 A) git -C /workspace/audit-gbk/repo show 12daa05:AGENTS.md > AGENTS.md ;;  # pre-audit text
 B) git -C /workspace/audit-gbk/repo show agent-text-audit:AGENTS.md > AGENTS.md; rm -f WORKLOG.md docs/controller-pipeline.md docs/midi-clock-follower.md ;;
 C) cp $T/AGENTS.C.md AGENTS.md; rm -f WORKLOG.md docs/controller-pipeline.md docs/midi-clock-follower.md docs/architecture.md ;;
esac
git init -q && git add -A && git -c user.email=e@e -c user.name=eval commit -qm base
