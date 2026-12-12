import math


def heuristic(node, goals, coords):
    """Return the straight-line distance from node to the NEAREST goal."""
    distances = []  #one distance per goal
    x1, y1 = coords[node] # where we are now
    for goal in goals:
       x2, y2 = coords[goal] # where this goal is
       distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
       distances.append(distance) # keep it
    return min(distances) # nearest goal wins


def a_star_heuristic(coords, goals):
    """Return h for every node: straight-line distance to the nearest goal."""
    return {node: heuristic(node, goals, coords) for node in coords}


def ida_star_heuristic(edges, goals, coords):
    """Return h for every node: the fewest moves that could reach a goal.

    One move covers at most the longest edge, so distance / longest edge,
    rounded up, never overestimates the number of moves left.
    """
    longest = max((math.dist(coords[a], coords[b]) for a in edges for b in edges[a]), default=1)
    return {node: math.ceil(heuristic(node, goals, coords) / longest) for node in coords}
