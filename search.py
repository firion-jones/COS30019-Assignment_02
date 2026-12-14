import sys
from src.collect_data_from_file import read_file
from src.heuristic import a_star_heuristic, ida_star_heuristic
from src.algorithms.bfs import bfs
from src.algorithms.dfs import dfs
from src.algorithms.a_star import a_star
from src.algorithms.ida_star import ida_star
from src.algorithms.gbfs import gbfs
from src.algorithms.ucs import cus1


def main():
    # sys.argv = ["search.py", "<filename>", "<method>"], so it must have 3 items
    if len(sys.argv) != 3:
        print("Usage: python search.py <filename> <method>")
        return

    filename = sys.argv[1]
    method = sys.argv[2].upper()        # accept dfs, Dfs, DFS ...
    edges, origin, goals, coords = read_file(filename)

    # Choose the search method the user asked for.
    
    if method == "DFS": # Depth-First Search
        path, created = dfs(edges, origin, goals)
    
    elif method == "BFS": # Breadth-First Search
        path, created = bfs(edges, origin, goals)
    
    elif method == "GBFS": # Greedy Best-First Search
        path, created = gbfs(edges, origin, goals, coords)
    
    elif method == "AS": # A Star Search
        h = a_star_heuristic(coords, goals)
        path, created = a_star(edges, origin, goals, h)

    elif method == "CUS1": # Uniform Cost Search
        path, created = cus1(edges, origin, goals)
        return
    
    elif method == "CUS2": # Iterative Deepening A*
        h = ida_star_heuristic(edges, goals, coords)
        path, created = ida_star(edges, origin, goals, h)
    
    else:
        print("Unknown method:", method)
        return

    # Output format required by the assignment:
    #   filename method
    #   goal number_of_nodes
    #   path
    print(filename, method)
    if path is None:
        print("No goal is reachable;", created)
    else:
        print(path[-1], created)                  # the goal we reached
        print(" ".join(str(n) for n in path))     # e.g. "2 1 3 5"


main()
