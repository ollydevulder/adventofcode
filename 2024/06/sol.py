#!/bin/python

with open('input') as f:
    area = [list(l) for l in f.read().split()]

X = len(area[0])
Y = len(area)

def get(x, y):
    # Return area[y][x] if it exists
    if 0 <= x < X and 0 <= y < Y:
        return area[y][x]
    return False

# Find guard's position
x, y = 0, 0
for i, row in enumerate(area):
    if '^' in row:
        y = i
        x = row.index('^')
        break

dx = 0
dy = -1

while get(x, y):
    # Mark this place as visited
    area[y][x] = '*'

    while get(x + dx, y + dy) and area[y + dy][x + dx] == '#':
        # Turn clockwise
        dx, dy = -dy, dx

    # Step forward
    x, y = x + dx, y + dy

    #input('\n'.join([''.join(row) for row in area]) + '\n')

# Count up visited places
total = sum([row.count('*') for row in area])
print(total)
