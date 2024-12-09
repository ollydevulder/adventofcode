#!/bin/python

with open('input') as f:
    data = list(f.read().strip())

# Represent a run of file parts as a tuple (idy, n) where n is the run length.
# E.g. (1, 3) <-> 111
disk = []

for i, c in enumerate(data):
    idy = -1 if i % 2 else i // 2
    disk.append((idy, int(c)))

# todo: part 1

# Part 2

current_file_id = disk[-1][0]

while current_file_id:
    # Step through each id in reverse order and try to move the corresponding
    # file into empty space.
    current_file_index = -1
    for i, run in enumerate(reversed(disk)):
        if run[0] == current_file_id:
            current_file_index = len(disk) - i - 1
            break
    
    current_file_length = disk[current_file_index][1]


    for i, run in enumerate(disk[:current_file_index+1]):
        if run[0] != -1:
            continue

        if run[1] < current_file_length:
            continue

        # Move the current file into the empty space we've found
        empty_run_length = run[1]
        disk[i] = disk[current_file_index]
        disk[current_file_index] = (-1, current_file_length)

        # If the file doesn't fit perfectly, reinsert the left over space
        if empty_run_length > current_file_length:
            disk.insert(i + 1, (-1, empty_run_length - current_file_length))

        break

    current_file_id -= 1
    
#print(''.join([f'{i}'*j if i != -1 else '.'*j for i, j in disk]))

checksum = 0
i = 0
for run in disk:
    for _ in range(run[1]):
        checksum += i * run[0] if run[0] != -1 else 0
        i += 1


print(checksum)
