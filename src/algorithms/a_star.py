def a_star(edges, origin, goals, h):
    """A* SEARCH: always expand the open path with the smallest f = g + h.

    Returns (path, created). path is None if no destination can be reached.
    """
    open_list = [(h[origin], origin, 0, [origin])]  # tuple shape = (f, node, g, path)
    closed = []
    created = 1

    while open_list:
        open_list.sort()
        f, node, g, path = open_list.pop(0)
        if node in goals:
            return path, created
        if node in closed:
            continue
        closed.append(node)
        for neighbour, cost in edges.get(node, {}).items():
            if neighbour not in closed:
                open_list.append((g + cost + h[neighbour], neighbour, g + cost, path + [neighbour]))
                created += 1
    return None, created
