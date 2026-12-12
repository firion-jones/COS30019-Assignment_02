import math


def ida_star(edges, origin, goals, h):
    bound = h[origin]
    path = [origin]
    while True:
        result = search(edges, goals, h, path, 0, bound)
        if result == "FOUND":
            return path, len(path) - 1
        if result == math.inf:
            return None, None
        bound = result


def search(edges, goals, h, path, g, bound):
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
            result = search(edges, goals, h, path, g + 1, bound)
            if result == "FOUND":
                return "FOUND"
            minimum = min(minimum, result)
            path.pop()
    return minimum
