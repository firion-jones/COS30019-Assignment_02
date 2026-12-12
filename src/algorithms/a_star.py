def a_star(edges, origin, goals, h):
    
    open = [(h[origin], origin, 0, [origin])] #tuple shape = (f, node, g, path)
    closed = []


    while open:
        open.sort()
        f, node, g, path = open.pop(0)
        if node in goals:
            return path, g
        if node in closed:
            continue
        closed.append(node)
        for neighbour, cost in edges.get(node, {}).items():
            if neighbour not in closed:
                open.append((g + cost + h[neighbour], neighbour, g + cost, path + [neighbour]))
    return None, None