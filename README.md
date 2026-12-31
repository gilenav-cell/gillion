# Gillion popularity data

Median monthly English Wikipedia page views (May, Aug, Nov 2026) and the redirect table, used by `_src/pvrank.py` on `main` to rank Rare answers.
Restore with `bash _src/setup.sh pv` from a clone of `main`. Files are xz-compressed and split into parts under 50 MB.
`stage2.py` builds the lookup index (`pvindex.sqlite`); `extract*.py`, `stage1.py`, `mkredir.py` are the scripts that produced the two tables from the Wikimedia dumps.
