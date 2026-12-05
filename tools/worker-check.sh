#!/usr/bin/env bash
# Private compile check for one writer's chapter range.
# Usage: tools/worker-check.sh w01 1 7
set -euo pipefail

w=${1:?worker id, e.g. w01}
a=${2:?first chapter number}
b=${3:?last chapter number}
root=$(cd "$(dirname "$0")/.." && pwd)
dir=/dev/shm/emil-book/build-$w
mkdir -p "$dir"
doc=$dir/test.tex

{
  echo '\documentclass[reader]{emil-and-the-midnight-express}'
  echo '\begin{document}'
  for n in $(seq "$a" "$b"); do printf '\\input{chapters/ch%02d.ltx}\n' "$n"; done
  echo '\end{document}'
} > "$doc"

cd "$root"
if TEXINPUTS="./support//:${TEXINPUTS:-}" lualatex -interaction=nonstopmode -halt-on-error \
    -file-line-error -output-directory="$dir" "$doc" > "$dir/run.log" 2>&1; then
  pages=$(grep -o 'Output written on .* (' "$dir/run.log" | sed 's/.*(//' | tr -d ')')
  echo "OK: chapters $a-$b compile (${pages:-?} pages)"
else
  echo "FAILED: see $dir/run.log"
  tail -n 40 "$dir/run.log"
  exit 1
fi
