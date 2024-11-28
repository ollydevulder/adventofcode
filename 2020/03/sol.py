with open('input') as f:
	ls = [l.strip() for l in f.readlines()] 

width = len(ls[0])

def ct(r, d):
	t = 0
	x = r
	for l in ls[d::d]:
		t += l[x] == '#'
		x = (x + r) % width
	return t

# Part 1
print(ct(3, 1))

# Part 2
total = 1
for i in [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]:
	total *= ct(*i)

print(total)
