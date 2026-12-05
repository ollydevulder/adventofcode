#include <stdio.h>
#include <string.h>

#define BUF_SIZE 24000

bool ncycle(const char *bc, size_t len, size_t n);

int main()
{
	char buf[BUF_SIZE], *view = buf;
	size_t i, len, buflen, total, max;

	total = 0;
	max = 0;
	buflen = 0;
	while (fgets(view, BUF_SIZE - buflen, stdin) != nullptr) {
		len = strlen(view);
		if (view[len - 1] == '\n')
			view[len--] = '\0';
		buflen += len;
		for (i = 1; i < len; ++i)
			if (ncycle(view, len, i))
				break;
		total += i;
		if (i > max)
			max = i;
		view += len;
	}
	printf("%d\n", total);

	for (i = 1; i < buflen; ++i)
		if (ncycle(buf, buflen - 1, i))
			break;
	printf("%d\n", i);
}

bool ncycle(const char *bc, const size_t len, const size_t n)
{
	int i, j, idx;
	char c;

	for (i = 0; i < n; ++i) {
		c = bc[i];
		for (j = 1; j <= len / n; ++j) {
			idx = i + j * n;
			if (idx >= len)
				break;
			if (c == '?')
				c = bc[idx];
			else if (bc[idx] == '?' || bc[idx] == c)
				continue;
			else
				return false;
		}
	}
	return true;
}
