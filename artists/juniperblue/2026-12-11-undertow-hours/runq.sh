# wait for any running render.mjs in this folder, then run q.sh with args
while pgrep -f "node render.mjs" >/dev/null; do sleep 3; done
bash q.sh "$@"
