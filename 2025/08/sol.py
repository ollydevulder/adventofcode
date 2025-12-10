#!/bin/python

def distance(x, y):
    x1, x2, x3 = x
    y1, y2, y3 = y
    return sum(map(lambda x: x**2, [x1 - y1, x2 - y2, x3 - y3]))

class Circuit:
    def __init__(self, p):
        if type(p) == set:
            self.points = p
        else:
            self.points = {p}

if __name__ == "__main__":
    with open("input") as f:
        points = [tuple(map(int, l.split(','))) for l in f.readlines()]

    distances = [
            (points[i], points[j], distance(points[i], points[j]))
            for i in range(0, len(points) - 1)
            for j in range(i + 1, len(points))
            ]

    distances.sort(key = lambda x: x[2])

    circuits = {p: Circuit(p) for p in points}
    for x, y, _ in distances[:1000]:
        # Connect x and y
        if x in circuits[y].points or y in circuits[x].points:
            continue

        circuitUnion = circuits[y].points.union(circuits[x].points)
        newCircuit = Circuit(circuitUnion)

        for p in circuitUnion:
            circuits[p] = newCircuit

    lengths = [len(c.points) for c in set(circuits.values())]
    lengths.sort(reverse=True)
    print(lengths[0] * lengths[1] * lengths[2])

    # Part 2
    for x, y, _ in distances[1000:]:
        # Connect x and y
        if x in circuits[y].points or y in circuits[x].points:
            continue

        circuitUnion = circuits[y].points.union(circuits[x].points)
        newCircuit = Circuit(circuitUnion)

        for p in circuitUnion:
            circuits[p] = newCircuit

        if len(set(circuits.values())) == 1:
            print(x[0] * y[0])
            break
