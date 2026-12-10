#include <stdio.h>
#include <string.h>
#include <stdlib.h>

struct Nbs {
	char right, above, left, below;
};

char *board;
size_t b_width, b_size;

struct Nbs get_nbs(size_t loc);
char infer_trace(size_t loc);
unsigned long get_pt(void);

int main()
{
	bool inferred;
	char buf[200], c;;
	size_t i;

	b_width = b_size = 0;
	while (scanf(" %[#.|-F7LJ]", buf) != EOF) {
		if (!b_width) {
			b_width = strlen(buf);
			board = malloc(b_width * b_width * sizeof(char));
		}
		strcpy(board + b_size, buf);
		b_size += b_width;
	}

	inferred = true;
	while (inferred) {
		inferred = false;

		for (i = 0; i < b_size; ++i) {
			if (board[i] != '.')
				continue;
			c = infer_trace(i);
			inferred |= board[i] != c;
			board[i] = c;
		}
	}

	for (i = 0; i < b_size; ++i) {
		printf("%c", board[i]);
		if (i % b_width == b_width - 1)
			printf("\n");
	}

	printf("%lu\n", get_pt());
}

struct Nbs get_nbs(size_t loc)
{
	size_t x, y;
	struct Nbs nbs = {};

	x = loc % b_width;
	y = loc / b_width;

	if (x > 0) {
		nbs.left = board[loc - 1];
	}
	if (x < b_width - 1) {
		nbs.right = board[loc + 1];
	}
	if (y > 0) {
		nbs.above = board[loc - b_width];
	}
	if (y < b_width - 1) {
		nbs.below = board[loc + b_width];
	}

	return nbs;
}

char infer_trace(size_t loc)
{
	// above: F7|
	//  left: -FL
	// below: |LJ
	// right: -7J
	char a, l, b, r;
	bool ca, cl, cb, cr;
	size_t total;
	struct Nbs nbs;

	nbs = get_nbs(loc);

	a = nbs.above; l = nbs.left; b = nbs.below; r = nbs.right;
	ca = a == 'F' || a == '7' || a == '|';
	cl = l == '-' || l == 'F' || l == 'L';
	cb = b == '|' || b == 'L' || b == 'J';
	cr = r == '-' || r == '7' || r == 'J';

	total = (size_t) ca + (size_t) cl + (size_t) cb + (size_t) cr;

	// this accounts for edge cases
	if (total != 2) {
		ca |= a == '.';
		cl |= l == '.';
		cb |= b == '.';
		cr |= r == '.';
		total = (size_t) ca + (size_t) cl + (size_t) cb + (size_t) cr;
		if (total != 2) {
			return '.';
		}
	}

	if (ca && cl)
		return 'J';
	if (ca && cb)
		return '|';
	if (ca && cr)
		return 'L';
	if (cl && cb)
		return '7';
	if (cl && cr)
		return '-';
	if (cb && cr)
		return 'F';
	printf("UH OH!\n");
}

unsigned long get_pt(void)
{
	size_t x, y;
	unsigned long total, pf;

	total = 0;
	for (y = 0; y < b_width; ++y) {
		for (x = 0; x < b_width; ++x) {
			pf = 1 + y + 1000 * x;
			switch (board[y * b_width + x]) {
			case '|':
				pf *= 2;
				break;
			case '-':
				pf *= 3;
				break;
			case 'F':
				pf *= 5;
				break;
			case '7':
				pf *= 7;
				break;
			case 'L':
				pf *= 11;
				break;
			case 'J':
				pf *= 13;
				break;
			default:
				continue;
			}
			total += pf;
		}
	}
	return total;
}
