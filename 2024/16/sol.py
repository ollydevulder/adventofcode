#!/bin/python

DIRECTIONS = (1, -1, 1j, -1j)

with open('input') as f:
    inpt = f.read().strip()

spaces_to_visit = inpt.count('.')

maze = list(list(row) for row in inpt.split())

def get(pos):
    return maze[int(pos.imag)][int(pos.real)]

def get_neighbours(pos):
    # Return neighbouring spaces
    return tuple(d for d in DIRECTIONS if get(pos + d) != '#')
    
# We start in the bottom left
pos = 1 + (len(maze) - 2)*1j
facing = 1

nodes = {}

# Saves will store a position, heading, and score
saves = []

best_score = -1
score = 0

while best_score == -1 or saves:

    if get(pos) == 'E':
        # We are at the end of the maze!
        print(f'at E {score=}')
        if score < best_score or best_score == -1:
            best_score = score

        pos, facing, score = saves.pop()

    # We are only interested in neighbours which we have not just left
    nbs = tuple(filter(lambda nb: nb != -facing, get_neighbours(pos)))

    if len(nbs) == 0:
        # Dead end 
        if not saves:
            # We have looked through everything so stop
            break

        pos, facing, score = saves.pop()
        continue


    if len(nbs) > 1:
        # We're at a junction. If we have been to this junction before then
        # only go again from here if our score is less than the last time we were here.
        if pos in nodes.keys():
            if nodes[pos] < score:
                if not saves:
                    break
                pos, facing, score = saves.pop()
                continue
            nodes[pos] = score
        else:
            nodes[pos] = score

        for d in nbs[1:]:
            move_score = 1001 if d != facing else 1
            
            saves.append((pos + d, d, score + move_score))

    score += 1001 if nbs[0] != facing else 1
    facing = nbs[0]
    pos += facing

print(best_score)
