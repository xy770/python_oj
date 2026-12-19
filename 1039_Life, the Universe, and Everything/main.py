import sys


def main():
    strs = []
    for line in sys.stdin:
        line = line.rstrip("\r\n")
        if line == '42':
            break
        else:
            strs.append(line)
    for s in strs:
        print(s)

if __name__ == '__main__':
    main()
