from src.collect_data_from_file import get_children

def dfs(edges, origin, goals):
    """DEPTH-FIRST SEARCH: always continue from the NEWEST path.

    The frontier works as a STACK (last in, first out), so the search keeps
    going deeper down one branch. When a branch is a dead end it backs up
    to the most recent branch that still has options (backtracking).

    Returns (path, created). path is None if no destination can be reached.
    """
    frontier = [[origin]]    # start with one path containing only the origin
    created = 1              # the origin counts as 1 node created

    while len(frontier) > 0:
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

