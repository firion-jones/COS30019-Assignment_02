import heapq
from src.collect_data_from_file import get_children
from src.heuristic import heuristic

def cus1(edges, origin, goals):
    """UNIFORM COST SEARCH: always continue from the cheapest path.
       It is uninformed, uses edge costs, and is guaranteed to find the cheapest path"""
                
    counter = 0                                 # counts paths as they are added 
    frontier = [(0, origin, counter, [origin])] #start: cost 0, path = just the origin
    created = 1 #the origin counts as 1 node created

    while len(frontier) > 0:
        cost, node, order, path = heapq.heappop(frontier)
         # cheapest comes out, heapq is a list that always hands back smallest item first.

        #goal test happens when a path is taken out, not when added
        if path[-1] in goals:
            return path, created
        

        for child in get_children(path,edges): # smmallest noded first
            # cost of the new path = cost so far + cost of the one new edge
            child_cost = cost + edges[path[-1]][child[-1]] 
            created += 1 # one more node made
            counter += 1 # this child is the next one added 
            heapq.heappush(frontier, (child_cost, child[-1], counter, child))
    return None, created #frontier empty: no way to goal
