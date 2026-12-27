#!/bin/sh
# Reproduces every check. Needs python3 (standard library) and a C compiler. About 25 seconds.
set -eu
cd "$(dirname "$0")"
mkdir -p logs build
python3 -I src/graph_check.py build/table.txt > logs/graph_check.txt || { cat logs/graph_check.txt; exit 1; }
tail -1 logs/graph_check.txt
${CC:-cc} -O2 -o build/triples src/triples.c
build/triples < build/table.txt > logs/triples.txt || { cat logs/triples.txt; exit 1; }
tail -1 logs/triples.txt
sed 's/ 144 / 143 /' build/table.txt > build/altered.txt
if build/triples < build/altered.txt > logs/triples_control.txt; then echo "FAIL: altered table accepted"; exit 1; fi
echo "control: altered table rejected"
python3 -I src/estimates.py > logs/estimates.txt || { cat logs/estimates.txt; exit 1; }
tail -2 logs/estimates.txt
echo "ALL CHECKS PASSED"
