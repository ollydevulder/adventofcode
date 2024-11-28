import re

with open('input') as f:
	s = f.read()

ls = s.split('\n'*2)

fs = {
	"byr": (
		re.compile(r'byr:(\d*)'),
		lambda gs: 1920 <= int(gs[0]) <= 2002),
	"iyr": (
		re.compile(r'iyr:(\d*)'),
		lambda gs: 2010 <= int(gs[0]) <= 2020),
	"eyr": (
		re.compile(r'eyr:(\d*)'),
		lambda gs: 2020 <= int(gs[0]) <= 2030),
	"hgt": (
		re.compile(r'hgt:(\d*)(in|cm)'),
		lambda gs: (150 <= int(gs[0]) <= 193) and gs[1] == 'cm' or (59 <= int(gs[0]) <= 76) and gs[1] == 'in'),
	"hcl": (
		re.compile(r'hcl:#([0-9a-f]*)'),
		lambda gs: len(gs[0]) == 6),
	"ecl": (
		re.compile(r'ecl:(amb|blu|brn|gry|grn|hzl|oth)'),
		lambda gs: True),
	"pid": (
		re.compile(r'pid:(\d*)'),
		lambda gs: len(gs[0]) == 9)
}

t1 = 0
t2 = 0

for l in ls:
	if all([k in s for k in fs]):
		t1 += 1

		if all([fs[i][0].search(l) for i in fs]):
			t2 += all([fs[i][1](fs[i][0].search(l).groups()) for i in fs])

print(t1, t2)
