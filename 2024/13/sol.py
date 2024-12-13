#!/bin/python

import re
from numpy import array, round
from numpy.linalg import det, solve

with open('input') as f:
    raw_inpt = f.read().split('\n\n')

r = re.compile(r'(\d+)')
data = []
for i in raw_inpt:
    data.append(tuple(map(int, r.findall(i))))


tokens1 = 0
tokens2 = 0
for game in data:
    A = array([[game[0], game[2]], [game[1], game[3]]])
    X1 = array([[game[4]], [game[5]]])
    X2 = array([[game[4] + 10000000000000], [game[5] + 10000000000000]])
    if not det(A):
        # No solution
        continue

    # Part 1
    a, b = solve(A, X1)
    a = round(a[0], 4)
    b = round(b[0], 4)
    if a == int(a) and b == int(b) and 0 <= a <= 100 and 0 <= b <= 100:
        tokens1 += 3 * int(a) + int(b)

    # Part 2
    a, b = solve(A, X2)
    a = round(a[0], 4)
    b = round(b[0], 4)
    if a == int(a) and b == int(b) and 0 <= a and 0 <= b:
        tokens2 += 3 * int(a) + int(b)

print(tokens1, tokens2)
