#!/bin/python

from ast import literal_eval

with open('input') as f:
	ls = [l.strip() for l in f.readlines()]

# Part 1
total = sum([len(l) - len(literal_eval(l)) for l in ls])

print(total)

# Part 2
total = sum([2 + l.count('"') + l.count('\\') for l in ls])
print(total)
