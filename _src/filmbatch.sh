#!/bin/bash
# ./filmbatch.sh ds... : film/TV/song lists (auto hints) with --blend; prints AMBIG where the exact page title equals the answer, MULTI count, mismatches
cd /home/claude/gillion
for d in "$@"; do python3 pvrank.py $d --blend --write $EXTRA > /tmp/fb_$d.txt 2>&1; echo "## $d $(sed -n 1p /tmp/fb_$d.txt | grep -o 'resolved.*')  $(sed -n 2p /tmp/fb_$d.txt | cut -c1-200)"; sed -n '/AMBIG/,/MULTI/p' /tmp/fb_$d.txt | grep -v "AMBIG\|MULTI" | cut -c1-120; python3 mism.py $d | tail -1 | cut -c1-600; done
