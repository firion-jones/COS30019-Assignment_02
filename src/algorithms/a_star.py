def a_star(edges, origin, goals, h):
    """A* SEARCH: always expand the open path with the smallest f = g + h.

    Returns (path, created). path is None if no destination can be reached.

    Order is used to keep track of the order in when nodes are added to the open list.
    Done by using the 'created' variable which already keeps track of the number of nodes added to the open list.
    """
    open_list = [(h[origin], origin, 0, 0, [origin])]  # tuple shape = (f, node, order, g, path)
    closed = []
    created = 1

    while open_list:
        open_list.sort()
        _, node, _, g, path = open_list.pop(0) # pop the node 
        if node in goals:
            return path, created # If the current node is a goal, return the path and the number of created nodes.
        if node in closed:
            continue # skip if the node has already been expanded. 
        closed.append(node)
        for neighbour, cost in edges.get(node, {}).items():
            if neighbour not in closed:
                open_list.append((g + cost + h[neighbour], neighbour, created, g + cost, path + [neighbour])) # 'created' added to 'order' to keep track of insertion order.
                created += 1
    return None, created
