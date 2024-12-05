#!/bin/python

import re

with open('input') as f:
    rules, updates = [l.split() for l in f.read().split('\n\n')]

# Create regex patterns
patterns = []
for r in rules:
    a, b = r.split('|')
    patterns.append(re.compile(fr'({b}).*({a})'))

# Rules dictionaries
left = {}
right = {}
for r in rules:
    a, b = r.split('|')
    if a not in left:
        left[a] = []
    if b not in right:
        right[b] = []

    left[a].append(b)
    right[b].append(a)


def middle(update):
    # Return the middle element as an int
    pages = update.split(',')
    return int(pages[len(pages)//2])

def onleft(a, b):
    # Determine whether a should go on the left of b
    if a in left and b in left[a] or b in right and a in right[b]:
        return True

def fix(update):
    # Return the correct ordering of update
    new = []
    
    for a in update.split(','):
        if not new:
            new.append(a)
            continue

        inserted = False

        for i in range(len(new)):
            if onleft(a, new[i]):
                new.insert(i, a)
                inserted = True
                break
        
        if not inserted:
            new.append(a)
        
    return ','.join(new)

t1 = 0
t2 = 0

for up in updates:
    if any(problems := [p.search(up) for p in patterns]):
        t2 += middle(fix(up))
        continue
    t1 += middle(up)

print(t1, t2)
