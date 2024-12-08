#!/bin/python

from itertools import combinations

with open('input') as f:
    data = f.read().strip().split()

# Assume that the grid is square
SIZE = len(data)

def in_bounds(v):
    return all([0 <= i < SIZE for i in v])

def add(v1, v2):
    return (v1[0] + v2[0], v1[1] + v2[1])

# Construct a dict with antenna positions
antennas = {}

for y, l in enumerate(data):
    for x, c in enumerate(l):
        if c == '.':
            continue

        if c not in antennas:
            antennas[c] = []

        antennas[c].append((x, y))

def get_antinodes1(a1, a2):
    # Given two antennas (positions) return positions of antinodes for part 1
    dx = a2[0] - a1[0]
    dy = a2[1] - a1[1]

    return [add(a1, (-dx, -dy)), add(a2, (dx, dy))]

def get_antinodes2(a1, a2):

    # Given two antennas (positions) return positions of all the antinodes
    dx = a2[0] - a1[0]
    dy = a2[1] - a1[1]

    output = []

    # Go backwards (a2->a1) until almost out of bounds
    while in_bounds(a1):
        output.append(a1)
        a1 = add(a1, (-dx, -dy))
    
    # Same but forwards (a1->a2)
    while in_bounds(a2):
        output.append(a2)
        a2 = add(a2, (dx, dy))

    return output

antinodes1 = []
antinodes2 = []

for a in antennas:
    for a1, a2 in combinations(antennas[a], 2):
        antinodes1.extend(get_antinodes1(a1, a2))
        antinodes2.extend(get_antinodes2(a1, a2))

# Part 1
t1 = len(set(filter(in_bounds, antinodes1)))

# Part 2
t2 = len(set(antinodes2))

print(t1, t2)
