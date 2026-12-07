import sys


def main():
    spaces = 0
    numbers = 0
    letters = 0
    other = 0
    article = sys.stdin.read()
    for c in article:
        if c.isdigit():
            numbers += 1
        elif c.isalpha():
            letters += 1
        elif c == ' ':
            spaces += 1
        else:
            other += 1
    print(f"{spaces} spaces, {numbers} numbers, {letters} letters, {other} other characters.")

if __name__ == '__main__':
    main()
