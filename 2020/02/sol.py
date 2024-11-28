import re

prog = re.compile(r'(\d+)-(\d+) ([a-z]): ([a-z]+)')

with open("input") as f:
	ls = [prog.match(l) for l in f.readlines()]

total1 = 0
total2 = 0

for l in ls:
	a, b, c, s = l.groups()
	a, b = int(a), int(b)

	total1 += a <= s.count(c) <= b
	total2 += (s[a-1] == c) ^ (s[b-1] == c)

print(total1, total2)
