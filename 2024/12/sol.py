#!/bin/python

from operator import mul

with open('input') as f:
    farm = f.read().strip().split()

X, Y = len(farm[0]), len(farm)

def get(x, y):
    if 0 <= x < X and 0 <= y < Y:
        return farm[y][x]
    return None

def get_neighbours(x, y):
    neighbours = []
    neighbours.append( (x - 1, y) if x > 0 else None )
    neighbours.append( (x + 1, y) if x < X - 1 else None )
    neighbours.append( (x, y - 1) if y > 0 else None )
    neighbours.append( (x, y + 1) if y < Y - 1 else None)

    return neighbours

def get_perimeter_and_area(x, y, visited=[], area=True):
    if (x, y) in visited:
        return 0

    p = 0
    crop = get(x, y)
    visited.append((x, y))

    for n in get_neighbours(x, y):
        if n == None:
            p += 1
            continue

        if get(*n) == crop:
            p += get_perimeter_and_area(*n, visited, False)
            continue

        p += 1

    if not area:
        return p

    return (p, len(visited))

total = 0
global_visited = []
for j in range(Y):
    for i in range(X):
        if (i, j) in global_visited:
            continue
        visited = []
        pa = get_perimeter_and_area(i, j, visited)
        if pa != 0:
            p, a = pa
            total += p * a
        global_visited.extend(visited)
print(total)
