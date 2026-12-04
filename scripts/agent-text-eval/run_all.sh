#!/bin/bash
# run_all.sh: 3 conditions x 2 tasks x 3 replicates, opaque run ids, parallel.
W=$(cd "$(dirname "$0")" && pwd); R=/workspace/audit-gbk/runs; mkdir -p $R; : > $R/map.tsv
for c in A B C; do for t in T1 T2; do for i in 1 2 3; do
  id=$(head -c6 /dev/urandom | od -An -tx1 | tr -d ' \n'); echo -e "$id\t$c\t$t\t$i" >> $R/map.tsv
  ( $W/setup_run.sh $c $R/$id/repo && timeout 2400 python3 $W/agent.py $R/$id/repo $W/$t.md $R/$id/log.json > $R/$id/agent.err 2>&1 ) &
done; done; done; wait
while IFS=$'\t' read id c t i; do python3 $W/grade.py $R/$id/repo $t > $R/$id/score.json 2> $R/$id/grade.err & done < $R/map.tsv; wait
