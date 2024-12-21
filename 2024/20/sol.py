#!/bin/python

from dijkstra import dijkstra

with open('input') as f:
    maze = [list(row) for row in f.read().strip().split()]

# Find start and end
start = end = None
for y, row in enumerate(maze):
    for x, c in enumerate(row):
        if start and end:
            break

        if c == 'S':
            start = (x, y)

        if c == 'E':
            end = (x, y)

print('path-finding...')
dist = dijkstra(maze, start, end)

def cheat(start, end):
    # Work out the time saved by cheating starting at s and en
    diff = abs(start[0] - end[0]) + abs(start[1] - end[1])
    return dist[end] - dist[start] - diff

print('cheating...')
# Part 1
total = 0
for pos in dist.keys():
    x, y = pos
    cheat_ends = [(x - 2, y), (x + 2, y), (x, y - 2), (x, y + 2)]
    
    for end in filter(lambda e: e in dist, cheat_ends):
        if cheat(pos, end) >= 100:
            total += 1

print(total)

# Part 2
print('cheating again...')
def cheats(pos):
    # Return all places that can be reached by up to 20 moves
    x, y = pos

    positions = []

    for j in range(-20, 21):
        whatsleft = 20 - abs(j)
        for i in range(-whatsleft, whatsleft + 1):
            positions.append((x + i, y + j))

    return set(positions)
            

total = 0
for pos in dist.keys():
    for end in filter(lambda e: e in dist, cheats(pos)):
        if cheat(pos, end) >= 100:
            total += 1
print(total)
