#!/bin/python

import re

with open('input') as f:
	ls = [l.strip() for l in f.readlines()]

wires = {}

for l in ls:
	if m := re.match(r'(\w+) -> (\w+)', l):
		i, o = m.groups()
		wires[o] = ((i,), lambda a: a)

	elif m:= re.match(r'(\w+) AND (\w+) -> (\w+)', l):
		(x, y, o) = m.groups()
		wires[o] = ((x, y), lambda a, b: a & b)
	
	elif m:= re.match(r'(\w+) OR (\w+) -> (\w+)', l):
		(x, y, o) = m.groups()
		wires[o] = ((x, y), lambda a, b: a | b)

	elif m:= re.match(r'(\w+) LSHIFT (\d+) -> (\w+)', l):
		(x, y, o) = m.groups()
		wires[o] = ((x, y), lambda a, b: a << b)

	elif m:= re.match(r'(\w+) RSHIFT (\d+) -> (\w+)', l):
		(x, y, o) = m.groups()
		wires[o] = ((x, y), lambda a, b: a >> b)
	
	elif m:= re.match(r'NOT (\w+) -> (\w+)', l):
		(x, o) = m.groups()
		wires[o] = ((x,), lambda a: ~a)
	else:
		print('oh no')

# Part 1
values = {}

while 'a' not in values:
	for w in wires:
		if all([i in values or i.isnumeric() for i in wires[w][0]]):
			args = [int(i) if i.isnumeric() else values[i] for i in wires[w][0]]
			values[w] = wires[w][1](*args)

print(values['a'])

# Part 2
del values
values = {}
values['b'] = 956


while 'a' not in values:
	for w in wires:
		if w == 'b':
			continue
		if all([i in values or i.isnumeric() for i in wires[w][0]]):
			args = [int(i) if i.isnumeric() else values[i] for i in wires[w][0]]
			values[w] = wires[w][1](*args)

print(values['a'])
