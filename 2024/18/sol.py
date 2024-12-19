#!/bin/python

from dijkstra import dijkstra

SIZE = 71
N = 1024

space = [['.' for _ in range(SIZE)] for _ in range(SIZE)]
with open('input') as f:
    coords = [tuple(map(int, i.strip().split(','))) for i in f.readlines()]

# Part 1
for i in range(N):
    x, y = coords[i]
    space[y][x] = '#'

print(dijkstra(space))

# Part 2
while dijkstra(space) != -1:
    i += 1
    x, y = coords[i]
    space[y][x] = '#'
    print(x, y)

print(f'{x},{y}')
