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
void insert(unsigned int x, unsigned int *arr, size_t *len);

int main()
{
	char buf[10], c;
	struct Button butts[10];
	unsigned int values[1000], temp[1000];
	size_t nbutts, nvalues, ntemp, i, j, k;

	i = 0; nbutts = 0;
	while (1) {
		c = getchar();
		if (c == '\n')
			continue;
		if (c == ' ' || c == EOF) {
			buf[i] = '\0';
			printf("button %d: ", nbutts);
			butts[nbutts++] = parse_button(buf);
			i = 0;
		} else {
			buf[i++] = c;
		}

		if (c == EOF)
			break;
	}
	printf("%d buttons parsed\n", nbutts);

	values[0] = 0;
	nvalues = 1;

	unsigned int val;

	for (i = 0; i < 3; ++i){
		memcpy(temp, values, nvalues * sizeof(unsigned int));
		ntemp = nvalues;
		for (j = 0; j < nbutts; ++j)
			for (k = 0; k < ntemp; ++k) {
				val = press(butts[j], temp[k]);
				printf("%d --(%d)-> %d\n", temp[k], j, val);
				insert(val, values, &nvalues);
		}
	}
	j = 0;
	for (i = 0; i < nvalues; ++i)
		j += values[i];
	printf("%d\n", j);
}

struct Button parse_button(const char *str)
{
	struct Button temp;
	ButtonType typ;
	unsigned int arg1, arg2;
	arg1 = arg2 = 0;

	if (sscanf(str, " [%d->%d] ", &arg1, &arg2) == 2) {
		printf("MAP %d %d\n", arg1, arg2);
		typ = MAP;
	} else if (sscanf(str, " [*%d] ", &arg1) == 1) {
		printf("MUL %d\n", arg1);
		typ = MUL;
	} else if (sscanf(str, " [/%d] ", &arg1) == 1) {
		printf("DIV %d\n", arg1);
		typ = DIV;
	} else if (sscanf(str, " [%d] ", &arg1) == 1) {
		printf("VAL %d\n", arg1);
		typ = VAL;
	} else if (!strcmp("[oct]", str)) {
		printf("OCT\n", arg1, arg2);
		typ = OCT;
	} else if (!strcmp("[bksp]", str)) {
		printf("BKSP\n", arg1, arg2);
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

void insert(unsigned int x, unsigned int *arr, size_t *len)
{
	size_t i;

	for (i = 0; i < *len; ++i) {
		if (arr[i] == x)
			return;
		if (arr[i] > x)
			break;
	}

	if (i != *len)
		memmove(arr + i + 1, arr + i,
		        (*len - i) * sizeof(unsigned int));
	arr[i] = x;
	(*len)++;
}
