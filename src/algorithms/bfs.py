from src.collect_data_from_file import get_children

def bfs(edges, origin, goals):
    """BREADTH-FIRST SEARCH: always continue from the OLDEST path.

    The frontier works as a QUEUE (first in, first out), so every path of
    length 1 is looked at before any of length 2, and so on. This means the
    first goal it finds is reached in the FEWEST STEPS.

    Returns (path, created). path is None if no destination can be reached.
    """
    frontier = [[origin]]
    created = 1

    while len(frontier) > 0:
        path = frontier.pop(0)          # pop(0) = take the FIRST item (oldest)

        if path[-1] in goals:
            return path, created

        # Children are added in ascending order. Because it is a queue, paths
        # added earlier are expanded earlier, which gives the "chronological
        # order" tie-break from Note 2 automatically.
        for child in get_children(path, edges):
            frontier.append(child)
            created += 1

    return None, created

