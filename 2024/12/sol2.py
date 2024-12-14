#!/bin/python

from operator import mul

with open('input') as f:
    farm = f.read().strip().split()

X, Y = len(farm[0]), len(farm)

def get(x, y):
    if 0 <= x < X and 0 <= y < Y:
        return farm[y][x]
    return None

def get_nbs(x, y):
    nbs = []
    if x > 0: nbs.append((x - 1, y))
    if x < X - 1: nbs.append((x + 1, y))
    if y > 0: nbs.append((x, y - 1))
    if y < Y - 1: nbs.append((x, y + 1))
    return nbs

def det_region(x, y, region, crop=None):
    if not crop:
        crop = get(x, y)

    region.append((x, y))
    
    for nb in get_nbs(x, y):
        if nb in region:
            continue
        if get(*nb) != crop:
            continue
        det_region(*nb, region, crop)
    
regions = []
for y in range(Y):
    for x in range(X):
        # Check if the region that this plot lives in has already been mapped
        already_mapped = False
        for r in regions:
            if (x, y) in r:
                already_mapped = True
                break

        if already_mapped:
            continue

        r = []
        det_region(x, y, r)
        
        regions.append(r.copy())

total = 0

for reg in regions:
    # Count the corners
    crop = get(*reg[0])
    f = lambda x: x != crop
    corners = 0
    for (x, y) in reg:
        n = nb if (nb := get(x, y - 1)) else 'north'
        e = nb if (nb := get(x + 1, y)) else 'east'
        s = nb if (nb := get(x, y + 1)) else 'south'
        w = nb if (nb := get(x - 1, y)) else 'west'
        ne = nb if (nb := get(x + 1, y - 1)) else 'northeast'
        se = nb if (nb := get(x + 1, y + 1)) else 'southeast'
        sw = nb if (nb := get(x - 1, y + 1)) else 'southwest'
        nw = nb if (nb := get(x - 1, y - 1)) else 'northwest'

        corners += sum([
            f(n) and f(e),
            f(e) and f(s),
            f(s) and f(w),
            f(w) and f(n),

            f(ne) and n == e == crop,
            f(se) and e == s == crop,
            f(sw) and s == w == crop,
            f(nw) and w == n == crop
        ])
    total += len(reg) * corners
print(total)
