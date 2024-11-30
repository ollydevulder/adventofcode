#!/bin/python

import re
import json

with open('input') as f:
	txt = f.read()

# Part 1
print(sum([int(i) for i in re.findall(r'-?\d+', txt)]))

# Part 2
data = json.loads(txt)
total = 0

def add(o):
	match o:
		case int():
			return int(o)
		case list():
			return sum([add(i) for i in o])
		case dict():
			if 'red' in o.values():
				return 0
			else:
				return sum([add(o[i]) for i in o])
	return 0
print(add(data))
