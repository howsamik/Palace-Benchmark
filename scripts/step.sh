#!/bin/bash
# step.sh <cell> <version> <prev chat> <prev msg key> <tokens> <tools> <ms> [<next chat> <next msg key> [extra]]
set -e
cd /home/claude/palace-benchmark; export BENCH=/mnt/user-data/outputs/bench; M=$BENCH/msgs
C=$1; VER=$2; P=$3; PK=$4
python3 -c "import json,sys;json.dump([open('$M/$PK.txt').read().strip()],open('/tmp/u.json','w'))"
python3 scripts/run.py save $C $P $5 $6 $7 /tmp/u.json
head -c 220 $BENCH/transcripts/$C/$P-t1.md | tr '\n' ' '; echo
if [ -n "$8" ]; then python3 scripts/reads.py reset "$BENCH/cells/$C/Obsidian Palace" >/dev/null; python3 scripts/run.py prompt $C $VER $8 $M/$9.txt ${10} >/dev/null; echo "next: $8"; fi
