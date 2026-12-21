import sys


def main():
    n = int(input())
    l = [int(input()) for _ in range(n)]
    l.sort()
    _ = int(input())
    for line in sys.stdin:
        line.rstrip('\r\n')
        line = int(line)
        print(l[line])


if __name__ == '__main__':
    main()
