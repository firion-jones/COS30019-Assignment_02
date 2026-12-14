#!/usr/bin/env bash
# Runs every search method on every test map and saves all the output
# to tests/results.txt. Run it from the project folder (where search.py is):
#     tests/run_all.sh

cd "$(dirname "$0")/.." || exit 1

{
    for f in tests/t*.txt; do
        for m in DFS BFS GBFS AS CUS1 CUS2; do
            python3 search.py "$f" "$m"
            echo
        done
    done
} > tests/results.txt

echo "Done. Results saved to tests/results.txt"
