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
initial_x, initial_y = 0, 0
for i, row in enumerate(area):
    if '^' in row:
        initial_y = i
        initial_x = row.index('^')
        break

total = 0
for j in range(Y):
    for i in range(X):
        if area[j][i] != '.':
            continue

        print(j, i)

        area[j][i] = '#'

        x = initial_x
        y = initial_y

        dx = 0
        dy = -1

        history = []

        while get(x, y):
            # Mark this place as visited
            history.append(((x, y), (dx, dy)))

            while get(x + dx, y + dy) and area[y + dy][x + dx] == '#':
                # Turn clockwise
                dx, dy = -dy, dx

            # Step forward
            x, y = x + dx, y + dy

            if ((x, y), (dx, dy)) in history:
                # We're in a loop so exit
                total += 1
                break
        area[j][i] = '.'

print(total)
