#!/bin/python

def solve(target, rt, *args):
    if not args:
        return target == rt

    b = args[0]
    return any([
        solve(target, x, *args[1:]) if (x := rt + b) <= target else 0,
        solve(target, y, *args[1:]) if (y := rt * b) <= target else 0,
        solve(target, z, *args[1:]) if (z := int(f'{rt}{b}')) <= target else 0
    ])


with open('input') as f:
    eqs = [l.strip() for l in f.readlines()]

total = 0

for eq in eqs:
    raw = eq.split(': ')
    target = int(raw[0])
    inputs = map(int, raw[1].split())

    # Comment out line 15 for part 1 solution
    if solve(target, *inputs):
        total += target

print(total)
