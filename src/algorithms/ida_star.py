import math


def ida_star(edges, origin, goals, h):
    """ITERATIVE DEEPENING A* on moves (CUS2).

    Runs depth-first passes, cutting off any path whose f = moves + h is over
    the bound. Each failed pass raises the bound to the smallest f that was cut off.

    Returns (path, created). path is None if no destination can be reached.
    """
    bound = h[origin]
    path = [origin]
    created = [1]
    while True:
        result = search(edges, goals, h, path, 0, bound, created)
        if result == "FOUND":
            return path, created[0]
        if result == math.inf:
            return None, created[0]
        bound = result


def search(edges, goals, h, path, g, bound, created):
    node = path[-1]
    f = g + h[node]
    if f > bound:
        return f
    if node in goals:
        return "FOUND"
    minimum = math.inf
    for neighbour in sorted(edges.get(node, {})):
        if neighbour not in path:
            path.append(neighbour)
            created[0] += 1
            result = search(edges, goals, h, path, g + 1, bound, created)
            if result == "FOUND":
                return "FOUND"
            minimum = min(minimum, result)
            path.pop()
    return minimum
