from src.collect_data_from_file import get_children
from src.heuristic import heuristic

def gbfs(edges, origin, goals, coords):
    """GREEDY-BEST-FIRST SEARCH: 
    always continues from the path that looks closest to a goal, using only the heuristic
   
    """
    frontier = [[origin]]
    created = 1

    while len(frontier) > 0:
        # Find the frontier path whose LAST node looks closest to a goal.
        best = 0                                           # start by assuming path 0 is best
        for i in range(1, len(frontier)):                  # check every other path
            last = frontier[i][-1]                         # last node of path i
            best_last = frontier[best][-1]                 # last node of the best so far
            if (heuristic(last, goals, coords), last) < (heuristic(best_last, goals, coords), best_last):
                best = i                                   # path i is better, remembers it
        path = frontier.pop(best)                          # take the best path out 
        if path[-1] in goals:
            return path, created
    
        # Children are added in ascending order. Ties are broken by the selection code above:
        # equal h -> smaller node number first, then the earlier-added path 
        for child in get_children(path, edges):
            frontier.append(child)
            created += 1

    return None, created
