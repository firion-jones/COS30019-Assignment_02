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