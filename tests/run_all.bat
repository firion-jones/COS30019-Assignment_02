@echo off
rem Runs every search method on every test map and saves all the output
rem to tests\results.txt. Run it from the project folder (where search.py is):
rem     tests\run_all.bat

(for %%f in (tests\t*.txt) do (
    for %%m in (DFS BFS GBFS AS CUS1 CUS2) do (
        python search.py %%f %%m
        echo.
    )
)) > tests\results.txt

echo Done. Results saved to tests\results.txt
