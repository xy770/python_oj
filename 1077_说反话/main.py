import re


def main():
    s = input()
    s = re.sub(r" +", lambda _: ' ', s)
    if s == ' ':
        print()
        return
    print(' '.join(s.split(' ')[::-1]).lstrip(' ').rstrip(' '))

if __name__ == '__main__':
    main()
