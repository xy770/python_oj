import sys
from collections.abc import Iterable


def flatten_deep(lst):
    for i in lst:
        if isinstance(i, Iterable):
            yield from flatten_deep(i)
        else:
            yield i

def main():
    for row in sys.stdin:
        row = row.rstrip('\r\n')
        print([x for x in flatten_deep(eval(row))])


if __name__ == '__main__':
    main()
