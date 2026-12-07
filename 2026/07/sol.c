#include <stdio.h>
#include <string.h>

#define BUF_LEN 50

struct Vec {
	int x, y;
};

typedef enum {
	AT, FROM, BETWEEN
} InstrType;

struct Ins {
	char label[10];
	InstrType type;
	struct Vec xy;
	char X[10], Y[10];
};

struct Ins instrs[1000];
size_t ninstrs;

struct Ins parse_ins(char *str);
struct Ins lookup(char *key);
struct Vec get_pos(char *key);
struct Vec vec_add(struct Vec v1, struct Vec v2);
struct Vec vec_between(struct Vec v1, struct Vec v2);

int main()
{
	char buf[BUF_LEN];
	struct Vec pos;

	ninstrs = 0;
	while (fgets(buf, BUF_LEN, stdin) != nullptr)
		instrs[ninstrs++] = parse_ins(buf);

	pos = get_pos("SHOVEL");
	printf("%d,%d\n", pos.x, pos.y);
}

struct Ins parse_ins(char *str)
{
	const char *AT_FMT = "%[A-Z] is at %d,%d";
	const char *FROM_FMT = "%[A-Z] is %d,%d from %[A-Z]";
	const char *BETWEEN_FMT = "%[A-Z] is between %[A-Z] and %[A-Z]";

	struct Ins out;
	char *label = out.label,
	     *X     = out.X,
	     *Y     = out.Y;
	int *x = &out.xy.x,
	    *y = &out.xy.y;

	if (sscanf(str, AT_FMT, label, x, y) == 3) {
		out.type = AT;
	} else if (sscanf(str, FROM_FMT, label, x, y, X) == 4) {
		out.type = FROM;
	} else if (sscanf(str, BETWEEN_FMT, label, X, Y) == 3) {
		out.type = BETWEEN;
	} else {
		printf("UH OH!\n");
	}
	return out;
}

struct Ins lookup(char *key)
{
	size_t i;

	for (i = 0; i < ninstrs; ++i)
		if (!strcmp(key, instrs[i].label))
			return instrs[i];
}

struct Vec get_pos(char *key)
{
	struct Ins ins = lookup(key);
	switch (ins.type) {
	case AT:
		return ins.xy;
	case FROM:
		return vec_add(ins.xy, get_pos(ins.X));
	case BETWEEN:
		return vec_between(get_pos(ins.X), get_pos(ins.Y));
	}
}

struct Vec vec_add(struct Vec v1, struct Vec v2)
{
	struct Vec res = {v1.x + v2.x, v1.y + v2.y};
	return res;
}

struct Vec vec_between(struct Vec v1, struct Vec v2)
{
	struct Vec res = vec_add(v1, v2);
	res.x /= 2;
	res.y /= 2;
	return res;
}
