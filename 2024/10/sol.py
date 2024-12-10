#!/bin/python

with open('input') as f:
    inpt = f.read().strip().split()

grid = [[int(i) for i in row] for row in inpt]
X = len(grid[0])
Y = len(grid)

def get_z(x, y):
    return grid[y][x]

def get_neighbours(x, y):
    neighbours = []
    if x > 0: neighbours.append( (x - 1, y) )
    if x < X - 1: neighbours.append( (x + 1, y) )
    if y > 0: neighbours.append( (x, y - 1) )
    if y < Y - 1: neighbours.append( (x, y + 1) )

    return neighbours

def score(x, y, output):
    z = get_z(x, y)
    if z == 9:
        output.add((x, y))

    # Get neighbours, filter to having z1 = z + 1, map to score and sum
    valid = filter(lambda pos: get_z(*pos) == z + 1, get_neighbours(x, y))
    
    for pos in valid:
        score(*pos, output)

def score2(x, y):
    z = get_z(x, y)
    if z == 9:
        return 1

    # Get neighbours, filter to having z1 = z + 1, map to score and sum
    valid = filter(lambda pos: get_z(*pos) == z + 1, get_neighbours(x, y))
    
    return sum(map(lambda pos: score2(*pos), valid))

total1 = 0
total2 = 0
for j in range(Y):
    for i in range(X):
        if get_z(i, j):
            continue
        # Part 1
        nines = set()
        score(i, j, nines)
        total1 += len(nines)

        # Part 2
        total2 += score2(i, j)


print(total1, total2)
