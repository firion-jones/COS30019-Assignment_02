from src.collect_data_from_file import get_children

def dfs(edges, origin, goals):
   
    frontier = [[origin]]    # start with one path containing only the origin
    created = 1              # the origin counts as 1 node created

    while len(frontier) > 0:           #Keep looping as long as the frontier has at least one route.
        path = frontier.pop()           # pop() = take the LAST item (newest)

        if path[-1] in goals:           # goal test: are we at a destination?
            return path, created

        children = get_children(path, edges)    # smallest node first
        # We add the children in REVERSE order. pop() takes from the end, so
        # the smallest child (added last) is taken first. That keeps the
        # "ascending order" rule.
        for child in reversed(children):
            frontier.append(child)
            created += 1                # every child made is one more node

    return None, created                # frontier empty: no way to a goal

