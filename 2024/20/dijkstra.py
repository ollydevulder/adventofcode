# dijkstra.py
# I hope to implement Dijkstra's algorithm for shortest path-finding when
# given a 2-D array of characters.

from math import inf

def dijkstra(arr, start=(0, 0), target=(-1, -1), wall='#'):
    X = len(arr[0])
    Y = len(arr)
    if target == (-1, -1):
        target = (X - 1, Y - 1)

    # Create a set of all unvisited nodes: the unvisited set.
    unvisited = []
    for y, row in enumerate(arr):
        for x, c in enumerate(row):
            if c == wall:
                continue
            i = 0
            unvisited.append((x, y))

    # Assign to every node a distance from start value
    distance = {n: 0 if n == start else inf for n in unvisited}


    while unvisited or not all([lambda n: distance[n] == inf for n in unvisited]):
        # From the unvisited set, select the current node to be the one with the
        # smallest (finite) distance
        current_node = min(unvisited, key=distance.get)
        x, y = current_node

        # For the current node, consider all of its unvisited neighbors and
        # update their distances through the current node
        nbs = [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]
        nbs = list(filter(lambda n: 0 <= n[0] < X and 0 <= n[1] < Y, nbs))
        nbs = list(filter(lambda n: n in unvisited, nbs))

        for nb in nbs:
            d = distance[current_node] + 1

            if d > distance[nb]:
                continue

            distance[nb] = d

        # After considering all of the current node's unvisited neighbors, the
        # current node is removed from the unvisited set
        unvisited.remove(current_node)

    #return distance[target] if distance[target] != inf else -1
    # I changed the return value to the shortest path dict
    return distance

