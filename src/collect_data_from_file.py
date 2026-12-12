def read_file(filename):
    """Read the problem file and return (edges, origin, goals).

    edges is a dictionary of dictionaries:
        edges[2] = {1: 4, 3: 4}
    meaning: "from node 2 you can go to node 1 (cost 4) or node 3 (cost 4)".
    Edges are ONE WAY, so (2,1) does not give us (1,2).

    origin is the start node (an int); goals is a list of destination nodes.
    """
    edges = {}
    origin = None
    goals = []
    coords = {}
    section = ""          # remembers which part of the file we are reading

    for line in open(filename):
        line = line.strip()           # remove spaces and the newline
        if line == "":                # skip blank lines
            continue

        # A keyword line tells us which section the NEXT lines belong to.
        if line.startswith("Nodes"):
            section = "nodes"

        elif line.startswith("Edges"):
            section = "edges"

        elif line.startswith("Origin"):
            section = "origin"

        elif line.startswith("Destinations"):
            section = "goals"

        elif section == "nodes":                 # example line: 1: (4,1)
            node, xy = line.split(":")
            x, y = xy.strip("() ").split(",")
            coords[int(node)] = (int(x), int(y))

        elif section == "edges":                 # example line: (2,1): 4
            pair, cost = line.split(":")         # "(2,1)"  and  " 4"
            a, b = pair.strip("() ").split(",")  # "2" and "1"
            a, b = int(a), int(b)
            if a not in edges:                   # first edge out of node a
                edges[a] = {}
            edges[a][b] = int(cost)

        elif section == "origin":                # example line: 2
            origin = int(line)

        elif section == "goals":                 # example line: 5; 4
            for g in line.split(";"):
                goals.append(int(g))
        # (The "nodes" section holds x,y coordinates. DFS and BFS do not
        #  need them, but GBFS and A* will, so add that part later.)

    return edges, origin, goals, coords

# ---------------------------------------------------------------
# 2. CREATE THE NEXT STEPS FROM A PATH  ("expanding" a node)
# ---------------------------------------------------------------
def get_children(path, edges):
    """Given a path such as [2, 1], return every path one step longer.

    Example: from [2, 1] with 1 -> 3 and 1 -> 4 we return
             [[2, 1, 3], [2, 1, 4]]

    RULE 1 (assignment Note 2): try neighbours from the smallest node number
           to the biggest. That is what sorted() does.
    RULE 2: skip a neighbour that is already in the path. Without this the
           search could walk in circles forever (2 -> 1 -> 3 -> 2 -> 1 ...).
    """
    last = path[-1]                              # where we are standing now
    children = []
    for neighbour in sorted(edges.get(last, {})):   # {} if no edges leave here
        if neighbour not in path:                   # no going round in circles
            children.append(path + [neighbour])     # a NEW longer path
    return children

