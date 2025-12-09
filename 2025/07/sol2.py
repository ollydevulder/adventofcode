#!/bin/python

from functools import cache

with open("input") as f:
    lines = f.readlines()

initialIndex = lines[0].index('S')
lines = lines[1:]
nLines = len(lines)

@cache
def countPaths(row, i):
    if row == nLines - 1:
        return 1

    if lines[row][i] == '^':
        return countPaths(row + 1, i - 1) + countPaths(row + 1, i + 1)

    return countPaths(row + 1, i)

print(countPaths(0, initialIndex))
    
