#!/bin/python

with open('modified_input') as f:
    lines = tuple(map(lambda x: x.split(), f.readlines()))

print(sum([eval(lines[0][i].join([l[i] for l in lines[1:]])) for i in range(len(lines[0]))]))
