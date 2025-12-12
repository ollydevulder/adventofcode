from itertools import combinations

def fewestPresses(target, buttons):
    for i in range(1, len(buttons)):
        for combs in combinations(buttons, i):
            result = combs[0]
            for b in combs[1:]:
                result = result ^ b
            
            if result == target:
                return i

    return len(buttons)

if __name__ == "__main__":
    total = 0

    with open("input") as f:
        lines = f.readlines()

    for line in lines:
        parts = line.split()
        target = {i - 1 for i, c in enumerate(parts.pop(0)) if c == '#'}
        buttons = eval(','.join(parts[:-1]).replace('(', '{').replace(')', '}'))

        total += fewestPresses(target, buttons)

    print(total)

