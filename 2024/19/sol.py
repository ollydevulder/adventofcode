#!/bin/python

from functools import cache

with open('input') as f:
    patterns, towels = f.read().strip().split('\n\n')

patterns = patterns.split(', ')
towels = towels.split('\n')


@cache
def check(t):
    if len(t) == 0:
        return True

    for p in patterns:
        if t.startswith(p):
            if check(t[len(p):]):
                return True

    return False

@cache
def count(t):
    # Assume that this design is possible.
    if len(t) == 0:
        return 1

    return sum(count(t[len(p):]) for p in patterns if t.startswith(p))

t1 = t2 = 0
for t in towels:
    if check(t):
        t1 += 1
        t2 += count(t)

print(t1, t2)
