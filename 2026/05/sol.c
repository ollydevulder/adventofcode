#include <stdio.h>
#include <string.h>
#include <math.h>

typedef enum {
	VAL, MUL, DIV, MAP, OCT, BKSP
} ButtonType;

struct Button {
	ButtonType typ;
	unsigned int arg1;
	unsigned int arg2;
};

struct Button parse_button(const char *str);
unsigned int press(struct Button butt, unsigned int value);
bool insert(unsigned int x, unsigned int *arr, size_t *len);

int main()
{
	char buf[10], c;
	struct Button butts[10];
	unsigned int values[10000], temp[10000], val, total;
	size_t nbutts, nvalues, ntemp, i, j, k;
	bool inserted;

	i = 0; nbutts = 0;
	while (1) {
		c = getchar();
		if (c == '\n')
			continue;
		if (c == ' ' || c == EOF) {
			buf[i] = '\0';
			butts[nbutts++] = parse_button(buf);
			i = 0;
		} else {
			buf[i++] = c;
		}

		if (c == EOF)
			break;
	}

	values[0] = 0;
	nvalues = 1;
	i = 0;
	inserted = true;
	while (inserted) {
		inserted = false;
		memcpy(temp, values, nvalues * sizeof(unsigned int));
		ntemp = nvalues;
		for (j = 0; j < nbutts; ++j) {
			for (k = 0; k < ntemp; ++k) {
				val = press(butts[j], temp[k]);
				if (val > 9999)
					continue;
				if (insert(val, values, &nvalues)) {
					inserted = true;
					total += val;
				}
			}
		}

		if (i++ == 2)
			printf("%d\n", total);

	}
	printf("%d\n", total);
}

struct Button parse_button(const char *str)
{
	struct Button temp;
	ButtonType typ;
	unsigned int arg1, arg2;
	arg1 = arg2 = 0;

	if (sscanf(str, " [%d->%d] ", &arg1, &arg2) == 2) {
		typ = MAP;
	} else if (sscanf(str, " [*%d] ", &arg1) == 1) {
		typ = MUL;
	} else if (sscanf(str, " [/%d] ", &arg1) == 1) {
		typ = DIV;
	} else if (sscanf(str, " [%d] ", &arg1) == 1) {
		typ = VAL;
	} else if (!strcmp("[oct]", str)) {
		typ = OCT;
	} else if (!strcmp("[bksp]", str)) {
		typ = BKSP;
	} else {
		printf("UH OH\n");
	}

	temp.typ = typ;
	temp.arg1 = arg1;
	temp.arg2 = arg2;

	return temp;
}

unsigned int press(struct Button butt, unsigned int value)
{
	unsigned int res, i, digit;
	switch (butt.typ) {
	case VAL:
		res = value * pow(10, (int) log10(butt.arg1) + 1) + butt.arg1;
		break;
	case MUL:
		res = value * butt.arg1;
		break;
	case DIV:
		res = value / butt.arg1;
		break;
	case MAP:
		// assuming that args are one digit
		res = 0;
		for (i = 0; value || i == 0; ++i) { // i == 0: for maps 0->x
			digit = value % 10;
			if (digit == butt.arg1)
				res += pow(10, i) * butt.arg2;
			else
				res += pow(10, i) * digit;

			value /= 10;
		}
		break;
	case OCT:
		res = 0;
		for (i = 0; value; ++i) {
			res += pow(10, i) * (value % 8);
			value /= 8;
		}
		break;
	case BKSP:
		res = value / 10;
		break;
	}

	return res;
}

// returns bool depending on whether x was inserted into arr
bool insert(unsigned int x, unsigned int *arr, size_t *len)
{
	size_t i;

	for (i = 0; i < *len; ++i) {
		if (arr[i] == x)
			return false;
		if (arr[i] > x)
			break;
	}

	if (i != *len)
		memmove(arr + i + 1, arr + i,
		        (*len - i) * sizeof(unsigned int));
	arr[i] = x;
	(*len)++;
	return true;
}
