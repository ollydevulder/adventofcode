#!/bin/python

from math import log10

with open('input') as f:
    stones = [*map(int, f.read().strip().split())]

memo = {}

def count(x, blinks):
    if (x, blinks) in memo:
        return memo[(x, blinks)]
    if not blinks:
        return 1

    if x == 0:
        val = count(1, blinks-1)
        memo[(1, blinks - 1)] = val
        return val

    length = int(log10(x)) + 1

    if length % 2 == 0:
        a, b = divmod(x, 10**(length//2))
        val1 = count(a, blinks - 1)
        val2 = count(b, blinks - 1)
        memo[(a, blinks - 1)] = val1
        memo[(b, blinks - 1)] = val2
        return val1 + val2

    # Memoising this one doesn't seem to improve performance.
    val = count(x * 2024, blinks - 1)
    return val

print(sum([count(i, 25) for i in stones]))
print(sum([count(i, 75) for i in stones]))
