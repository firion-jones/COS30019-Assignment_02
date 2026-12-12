import math

def heuristic(coords, goals):
    h = {}
    for node in coords:
        h[node] = min(math.dist(coords[node], coords[g]) for g in goals)
    return h